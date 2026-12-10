"""Painel de estatísticas do GitHub, gerado com o GITHUB_TOKEN do workflow.

Saída (pasta passada em --saida, padrão saida/):
  estatisticas-{desktop,celular}-{claro,escuro}.svg

Uso no workflow:  GITHUB_TOKEN=... python .github/scripts/estatisticas.py --saida saida
Uso local, sem token, com dados salvos:  python .github/scripts/estatisticas.py --dados dados.json

Só lê dados públicos do perfil (calendário de contribuições, pull requests,
repositórios públicos e linguagens). Não grava nada fora da pasta de saída.
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "brand"))
from gerar import MONO, TITULO, TOKENS, fmt, svg  # noqa: E402

USUARIO = "arthurlima1407"
FUSO = dt.timezone(dt.timedelta(hours=-3))  # Brasília

CONSULTA = """
query($login: String!) {
  user(login: $login) {
    createdAt
    contributionsCollection {
      totalCommitContributions
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
    pullRequests { totalCount }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100) {
      totalCount
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}
"""


def buscar():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("Defina GITHUB_TOKEN ou use --dados")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": CONSULTA, "variables": {"login": USUARIO}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "perfil-estatisticas"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        resposta = json.load(r)
    if "errors" in resposta:
        sys.exit(f"Erro da API: {resposta['errors']}")
    u = resposta["data"]["user"]
    dias = [(d["date"], d["contributionCount"])
            for w in u["contributionsCollection"]["contributionCalendar"]["weeks"]
            for d in w["contributionDays"]]
    linguagens = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            linguagens[e["node"]["name"]] = linguagens.get(e["node"]["name"], 0) + e["size"]
    return {
        "contribuicoes": u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "commits": u["contributionsCollection"]["totalCommitContributions"],
        "pull_requests": u["pullRequests"]["totalCount"],
        "repositorios": u["repositories"]["totalCount"],
        "dias": dias,
        "linguagens": linguagens,
    }


def sequencias(dias):
    """Sequência atual (hoje sem contribuição ainda não quebra) e maior sequência."""
    contagens = [n for _, n in sorted(dias)]
    maior = atual = 0
    for n in contagens:
        atual = atual + 1 if n else 0
        maior = max(maior, atual)
    atual = 0
    for i, n in enumerate(reversed(contagens)):
        if n:
            atual += 1
        elif i > 0:
            break
    return atual, maior


def top_linguagens(ling, n=3):
    total = sum(ling.values()) or 1
    ordem = sorted(ling.items(), key=lambda kv: -kv[1])
    top = [(k, v / total) for k, v in ordem[:n]]
    resto = sum(v for _, v in ordem[n:]) / total
    if resto > 0:
        top.append(("Outras", resto))
    return top


def cores_linguagens(c):
    # Ordem fixa (brand/tokens.json, "graficos"); "Outras" usa o texto-suave.
    return c["graficos"]


def pct(x):
    return f"{x * 100:.1f}%".replace(".", ",")


def cabe(fonte, texto, tam, largura):
    """Diminui o tamanho da letra só o necessário para o texto caber na largura."""
    return min(tam, tam * largura / fonte.largura(texto, tam))


def tile(c, x, y, w, h, numero, rotulo_pt, rotulo_en, tam_num, tam_rot):
    livre = w - 36  # 18 de margem de cada lado
    return (f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" rx="10" fill="{c["fundo"]}"/>'
            + TITULO.texto(str(numero), x + 18, y + tam_num + 14, cabe(TITULO, str(numero), tam_num, livre), c["texto"])
            + TITULO.texto(rotulo_pt, x + 18, y + h - tam_rot * 2.2, cabe(TITULO, rotulo_pt, tam_rot, livre),
                           c["texto-suave"])
            + MONO.texto(rotulo_en, x + 18, y + h - tam_rot * .9, cabe(MONO, rotulo_en, tam_rot * .85, livre),
                         c["texto-suave"]))


def barra_linguagens(c, x, y, w, h, top, tam, colunas):
    out, cx = [], x
    cores = cores_linguagens(c)
    for i, (nome, frac) in enumerate(top):
        cor = c["texto-suave"] if nome == "Outras" else cores[i]
        lw = max(w * frac - 2, 2)
        out.append(f'<rect x="{fmt(cx)}" y="{fmt(y)}" width="{fmt(lw)}" height="{h}" rx="4" fill="{cor}"/>')
        cx += lw + 2
    # legenda (texto em cor de texto; a cor fica só no marcador)
    lx, ly = x, y + h + tam * 2
    for i, (nome, frac) in enumerate(top):
        cor = c["texto-suave"] if nome == "Outras" else cores[i]
        col, lin = i % colunas, i // colunas
        px, py = lx + col * (w / colunas), ly + lin * tam * 1.9
        out.append(f'<rect x="{fmt(px)}" y="{fmt(py - tam * .8)}" width="{fmt(tam * .9)}" height="{fmt(tam * .9)}" rx="2" fill="{cor}"/>')
        out.append(TITULO.texto(f"{nome} {pct(frac)}", px + tam * 1.4, py, tam, c["texto"]))
    return "".join(out)


def metricas(d):
    atual, maior = sequencias(d["dias"])
    dia = lambda n: "dia" if n == 1 else "dias"  # noqa: E731
    day = lambda n: "day" if n == 1 else "days"  # noqa: E731
    return [
        (d["contribuicoes"], "contribuições em 1 ano", "contributions, 1 year"),
        (f"{atual} {dia(atual)}", "sequência atual", f"current streak ({day(atual)})"),
        (f"{maior} {dia(maior)}", "maior sequência", f"longest streak ({day(maior)})"),
        (d["pull_requests"], "pull requests", "pull requests"),
    ]


def alt(d):
    atual, maior = sequencias(d["dias"])
    ling = ", ".join(f"{n} {pct(f)}" for n, f in top_linguagens(d["linguagens"]))
    return (f"Estatísticas do GitHub: {d['contribuicoes']} contribuições no último ano, sequência atual de "
            f"{atual} dias, maior sequência de {maior} dias, {d['pull_requests']} pull requests, "
            f"{d['repositorios']} repositórios públicos. Linguagens: {ling}")


def rodape(d, agora):
    return (f"{d['repositorios']} repositórios públicos · {d['commits']} commits no último ano · "
            f"atualizado em {agora:%d/%m/%Y %H:%M} (Brasília)")


def desktop(c, d, agora):
    w, h = 880, 300
    corpo = [f'<rect width="{w}" height="{h}" rx="14" fill="{c["superficie"]}"/>',
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="13.5" fill="none" stroke="{c["borda"]}"/>']
    tw, gap = (w - 56 - 3 * 14) / 4, 14
    for i, (num, pt, en) in enumerate(metricas(d)):
        corpo.append(tile(c, 28 + i * (tw + gap), 24, tw, 116, num, pt, en, 34, 14))
    corpo.append(TITULO.texto("Linguagens por tamanho de código · Languages by code size", 28, 176, 14, c["texto-suave"]))
    corpo.append(barra_linguagens(c, 28, 190, w - 56, 12, top_linguagens(d["linguagens"]), 14, 4))
    corpo.append(MONO.texto(rodape(d, agora), 28, h - 18, 11.5, c["texto-suave"]))
    return svg(w, h, alt(d), "Painel de estatísticas do perfil.", "".join(corpo), "")


def celular(c, d, agora):
    w, h = 720, 700
    corpo = [f'<rect width="{w}" height="{h}" rx="16" fill="{c["superficie"]}"/>',
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{c["borda"]}"/>']
    tw, th, gap = (w - 64 - 18) / 2, 160, 18
    for i, (num, pt, en) in enumerate(metricas(d)):
        corpo.append(tile(c, 32 + (i % 2) * (tw + gap), 32 + (i // 2) * (th + gap), tw, th, num, pt, en, 44, 21))
    corpo.append(TITULO.texto("Linguagens · Languages", 32, 440, 22, c["texto-suave"]))
    corpo.append(barra_linguagens(c, 32, 460, w - 64, 18, top_linguagens(d["linguagens"]), 22, 2))
    corpo.append(MONO.texto(f"{d['repositorios']} repositórios públicos", 32, h - 52, 18, c["texto-suave"]))
    corpo.append(MONO.texto(f"atualizado em {agora:%d/%m/%Y %H:%M}", 32, h - 24, 18, c["texto-suave"]))
    return svg(w, h, alt(d), "Painel de estatísticas do perfil.", "".join(corpo), "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", default="saida")
    ap.add_argument("--dados", help="JSON com os dados já buscados (para testar sem token)")
    ap.add_argument("--salvar-dados", help="Salva os dados buscados neste JSON")
    args = ap.parse_args()
    d = json.loads(Path(args.dados).read_text(encoding="utf-8")) if args.dados else buscar()
    if args.salvar_dados:
        Path(args.salvar_dados).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    agora = dt.datetime.now(FUSO)
    saida = Path(args.saida)
    saida.mkdir(parents=True, exist_ok=True)
    for tema, c in TOKENS["cores"].items():
        for nome, fn in (("desktop", desktop), ("celular", celular)):
            (saida / f"estatisticas-{nome}-{tema}.svg").write_text(fn(c, d, agora), encoding="utf-8")
    print(alt(d))


if __name__ == "__main__":
    main()
