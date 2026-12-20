"""Painel de estudos: lê o estudos.yml e gera o painel em SVG e a lista do README.

Saída:
  assets/estudos/painel-{desktop,celular}-{claro,escuro}.svg
  README.md, entre <!-- ESTUDOS:INICIO --> e <!-- ESTUDOS:FIM -->

Uso:  python .github/scripts/painel.py      (requer fonttools e pyyaml)
Roda sozinho pelo workflow painel-estudos.yml quando o estudos.yml muda.
"""
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "brand"))
from gerar import MONO, TITULO, TOKENS, fmt, movimento, svg  # noqa: E402

DADOS = yaml.safe_load((RAIZ / "estudos.yml").read_text(encoding="utf-8"))
SAIDA = RAIZ / "assets" / "estudos"
README = RAIZ / "README.md"
INICIO, FIM = "<!-- ESTUDOS:INICIO -->", "<!-- ESTUDOS:FIM -->"
RAW = "https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/estudos/"

STATUS = {
    "concluida": ("✅", "concluída", "done"),
    "cursando": ("🔄", "cursando", "in progress"),
    "disponivel": ("🟢", "disponível", "available"),
    "bloqueada": ("🔒", "bloqueada", "locked"),
}


def resumo():
    tot = {k: 0 for k in STATUS}
    for s in DADOS["semestres"]:
        for d in s["disciplinas"]:
            tot[d["status"]] += d["creditos"]
    total = sum(tot.values())
    return tot, total, round(100 * tot["concluida"] / total)


def bloco(c, x, y, w, h, status, raio=4):
    """Um bloco por disciplina, com tamanho proporcional aos créditos."""
    if status == "concluida":
        return f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" rx="{raio}" fill="{c["primaria"]}"/>'
    if status == "cursando":
        return (f'<rect class="cursando" x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" '
                f'rx="{raio}" fill="{c["destaque"]}"/>')
    if status == "disponivel":
        return (f'<rect x="{fmt(x + .75)}" y="{fmt(y + .75)}" width="{fmt(w - 1.5)}" height="{fmt(h - 1.5)}" '
                f'rx="{raio}" fill="none" stroke="{c["primaria"]}" stroke-width="1.5"/>')
    return (f'<rect x="{fmt(x + .75)}" y="{fmt(y + .75)}" width="{fmt(w - 1.5)}" height="{fmt(h - 1.5)}" '
            f'rx="{raio}" fill="none" stroke="{c["texto-suave"]}" stroke-opacity=".55" stroke-width="1.2" '
            f'stroke-dasharray="3 3"/>')


def barra(c, x, y, w, h, tot, total):
    out = [f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{h}" rx="{h / 2}" fill="{c["borda"]}"/>']
    cx = x
    for chave, cor in (("concluida", c["primaria"]), ("cursando", c["destaque"])):
        lw = w * tot[chave] / total
        out.append(f'<rect x="{fmt(cx)}" y="{fmt(y)}" width="{fmt(lw)}" height="{h}" rx="{h / 2}" fill="{cor}"/>')
        cx += lw
    return "".join(out)


def legenda(c, x, y, tam, vertical=False):
    out, cx, cy = [], x, y
    for chave, (_, pt, en) in STATUS.items():
        out.append(bloco(c, cx, cy - tam * .8, tam, tam, chave, 3))
        texto = f"{pt} / {en}"
        out.append(TITULO.texto(texto, cx + tam * 1.5, cy, tam, c["texto-suave"]))
        if vertical:
            cy += tam * 1.9
        else:
            cx += tam * 1.5 + TITULO.largura(texto, tam) + tam * 1.6
    return "".join(out)


ANIM = ("@keyframes pisca{50%{opacity:.45}}.cursando{animation:pisca 1.8s ease-in-out infinite}")


def alt():
    tot, total, pct = resumo()
    cursando = f", {tot['cursando']} cursando" if tot["cursando"] else ""  # entre semestres não há nada em curso
    return (f"Painel de estudos de {DADOS['curso']} na {DADOS['universidade']}: {tot['concluida']} de "
            f"{total} créditos concluídos ({pct}%){cursando}, por semestre / Study dashboard: "
            f"{tot['concluida']} of {total} credits done ({pct}%)")


def desktop(c):
    tot, total, pct = resumo()
    w, gap, esc = 880, 11, 6
    sems = DADOS["semestres"]
    col = (w - 56 - gap * (len(sems) - 1)) / len(sems)  # as colunas dividem a largura, com qualquer nº de semestres
    alto = max(sum(d["creditos"] for d in s["disciplinas"]) * esc + 3 * (len(s["disciplinas"]) - 1) for s in sems)
    y0 = 128
    h = y0 + 30 + alto + 34 + 46
    corpo = [f'<rect width="{w}" height="{h}" rx="14" fill="{c["superficie"]}"/>',
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="13.5" fill="none" stroke="{c["borda"]}"/>',
             TITULO.texto(f"{DADOS['curso']} · {DADOS['universidade']}", 28, 44, 20, c["texto"]),
             MONO.texto(f"{tot['concluida']}/{total} créditos · {pct}%", w - 28, 44, 15, c["primaria"], "end"),
             barra(c, 28, 62, w - 56, 10, tot, total),
             TITULO.texto(f"{tot['concluida']} of {total} credits done"
                          + (f" · {tot['cursando']} in progress" if tot["cursando"] else ""),
                          28, 98, 13.5, c["texto-suave"])]
    x = 28
    for s in sems:
        feitos = sum(d["creditos"] for d in s["disciplinas"] if d["status"] == "concluida")
        cred = sum(d["creditos"] for d in s["disciplinas"])
        corpo.append(MONO.texto(f"S{s['numero']}", x + col / 2, y0 + 8, 14, c["texto"], "middle"))
        y = y0 + 24
        for d in s["disciplinas"]:
            hh = d["creditos"] * esc
            corpo.append(bloco(c, x, y, col, hh, d["status"]))
            y += hh + 3
        corpo.append(MONO.texto(f"{feitos}/{cred}", x + col / 2, y0 + 30 + alto + 16, 12.5, c["texto-suave"], "middle"))
        x += col + gap
    corpo.append(legenda(c, 28, h - 24, 13))
    return svg(w, h, alt(), "Blocos por disciplina, com altura proporcional aos créditos.", "".join(corpo),
               movimento(ANIM))


def celular(c):
    tot, total, pct = resumo()
    w, esc, alt_linha = 720, 19, 40
    sems = DADOS["semestres"]
    y0 = 196
    h = y0 + alt_linha * len(sems) + 214
    corpo = [f'<rect width="{w}" height="{h}" rx="16" fill="{c["superficie"]}"/>',
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{c["borda"]}"/>',
             TITULO.texto("Eng. de Redes de Comunicação", 32, 58, 30, c["texto"]),
             MONO.texto(f"UnB · {tot['concluida']}/{total} créditos · {pct}%", 32, 100, 24, c["primaria"]),
             barra(c, 32, 124, w - 64, 14, tot, total),
             TITULO.texto(f"{tot['concluida']} of {total} credits done", 32, 172, 22, c["texto-suave"])]
    y = y0
    for s in sems:
        corpo.append(MONO.texto(f"S{s['numero']}", 32, y + 26, 22, c["texto"]))
        x = 92
        for d in s["disciplinas"]:
            ww = d["creditos"] * esc
            corpo.append(bloco(c, x, y + 6, ww, 28, d["status"], 5))
            x += ww + 4
        y += alt_linha
    corpo.append(legenda(c, 32, y + 40, 22, vertical=True))
    return svg(w, h, alt(), "Uma linha por semestre, com blocos proporcionais aos créditos.", "".join(corpo),
               movimento(ANIM))


def lista():
    tot, total, pct = resumo()
    linhas = [
        INICIO,
        "<!-- Gerado por .github/scripts/painel.py a partir do estudos.yml. Não edite aqui: edite o estudos.yml. -->",
        "",
        '<p align="center">',
        "  <picture>",
        f'    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="{RAW}painel-celular-escuro.svg">',
        f'    <source media="(max-width: 767px)" srcset="{RAW}painel-celular-claro.svg">',
        f'    <source media="(prefers-color-scheme: dark)" srcset="{RAW}painel-desktop-escuro.svg">',
        f'    <img src="{RAW}painel-desktop-claro.svg" width="100%" alt="{alt()}">',
        "  </picture>",
        "</p>",
        "",
        "<details>",
        f"<summary><b>Disciplinas por semestre · Courses by semester</b> — {tot['concluida']}/{total} créditos "
        f"({pct}%)</summary>",
        "",
    ]
    for s in DADOS["semestres"]:
        ds = s["disciplinas"]
        feitos = sum(d["creditos"] for d in ds if d["status"] == "concluida")
        cred = sum(d["creditos"] for d in ds)
        linhas.append(f"**{s['numero']}º semestre · Semester {s['numero']}** · {feitos}/{cred} créditos")
        linhas.append("")
        for d in ds:
            emoji, pt, en = STATUS[d["status"]]
            livre = " · módulo livre" if d.get("livre") else ""
            linhas.append(f"- {emoji} {d['nome']} <sub>`{d['codigo']}` · {d['creditos']} cr · {pt} / {en}"
                          f"{livre} · <em>{d['en']}</em></sub>")
        linhas.append("")
    data = DADOS["atualizado"]
    data = data.strftime("%d/%m/%Y") if hasattr(data, "strftime") else str(data)
    linhas += [
        "</details>",
        "",
        f"<sub>✅ concluída / done · 🔄 cursando / in progress · 🟢 disponível / available · 🔒 bloqueada / locked"
        f"<br>Dados de {data} · gerado automaticamente a partir do <a href=\"estudos.yml\">estudos.yml</a> / "
        f"auto-generated from estudos.yml</sub>",
        "",
        FIM,
    ]
    return "\n".join(linhas)


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    for tema, c in TOKENS["cores"].items():
        for nome, fn in (("desktop", desktop), ("celular", celular)):
            conteudo = fn(c)
            (SAIDA / f"painel-{nome}-{tema}.svg").write_text(conteudo, encoding="utf-8")
            print(f"painel-{nome}-{tema}.svg  {len(conteudo.encode()) / 1024:.1f} KB")
    texto = README.read_text(encoding="utf-8")
    if INICIO not in texto or FIM not in texto:
        sys.exit("README sem os marcadores ESTUDOS:INICIO/FIM")
    antes, resto = texto.split(INICIO, 1)
    _, depois = resto.split(FIM, 1)
    README.write_text(antes + lista() + depois, encoding="utf-8", newline="")
    print("README atualizado")


if __name__ == "__main__":
    main()
