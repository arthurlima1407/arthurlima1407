"""Mantém a cobrinha do Platane/snk dentro do gráfico e a põe num cartão da identidade.

O snk deixa a cobra passar por fora do gráfico: ela começa e termina o ciclo numa linha
acima das contribuições. Aqui cada trecho de fora é trocado por um desvio por dentro, com o
mesmo número de passos, então os quadrados continuam sumindo na hora certa.

Depois o SVG ganha um fundo com borda igual ao do painel de estatísticas e passa a respeitar
prefers-reduced-motion.

No fim, todos os passos de todos os segmentos são conferidos. Se algum ficar fora do gráfico,
o script para com erro, e a imagem publicada antes continua no ar.

Uso:  python .github/scripts/moldura_cobrinha.py saida/cobrinha-claro.svg saida/cobrinha-escuro.svg
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CASA = 16    # px entre duas casas do gráfico
PASSO = 100  # ms por passo da cobra
FOLGA = 12   # quantos passos vizinhos um desvio pode refazer


def ler_casas(svg):
    """Casas do gráfico, com o passo em que cada uma é comida (0 se não tem contribuição)."""
    total = int(re.search(r"\.s\{[^}]*?(\d+)ms", svg).group(1)) // PASSO
    comidas = {n: float(p) * total / 100
               for n, p in re.findall(r"@keyframes (c\w+)\{([\d.]+)%", svg)}
    casas = {}
    for classe, x, y in re.findall(r'<rect class="c ?(\w*)" x="(\d+)" y="(\d+)"', svg):
        casas[int(x) // CASA, int(y) // CASA] = comidas.get(classe, 0)
    return casas, total


def ler_segmento(svg, n, total):
    """Posição do segmento n em cada passo, de 0 a total - 1."""
    quadros_css = re.search(r"@keyframes s%d\{((?:[^{}]*\{[^{}]*\})*)\}" % n, svg).group(1)
    pontos = {}
    for tempos, x, y in re.findall(r"([^{}]+)\{transform:translate\((-?[\d.]+)px, ?(-?[\d.]+)px\)\}", quadros_css):
        for t in tempos.split(","):
            pontos[round(float(t.strip().rstrip("%")) * total / 100)] = (float(x) / CASA, float(y) / CASA)
    ts = sorted(pontos)
    caminho = []
    for a, b in zip(ts, ts[1:]):
        (xa, ya), (xb, yb) = pontos[a], pontos[b]
        caminho += [(round(xa + (xb - xa) * i / (b - a)), round(ya + (yb - ya) * i / (b - a))) for i in range(b - a)]
    return (caminho + [pontos[ts[-1]]] * total)[:total]


def desvio(casas, antes, fixos, depois, passos, inicio, n_seg, ciclo):
    """Caminho de `passos` casas por dentro do gráfico, ligando antes[-1] a depois[0].

    `fixos` diz em que passo a cabeça precisa estar numa casa, por comer um quadrado ali.
    Devolve (custo, caminho). O custo conta, nesta ordem: vezes em que a cabeça passa por cima
    do corpo, casas atravessadas antes de serem comidas e curvas.
    """
    corpo = n_seg - 1
    camada = {tuple(antes[-max(corpo, 2):]): ((0, 0, 0), None)}
    camadas = [camada]
    for i in range(passos + len(depois)):
        nova = {}
        for est, (custo, _) in camada.items():
            x, y = est[-1]
            if i >= passos:
                opcoes = [depois[i - passos]]
            elif i in fixos:
                opcoes = [fixos[i]]
            else:
                opcoes = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            for p in opcoes:
                if p not in casas or abs(p[0] - x) + abs(p[1] - y) != 1:
                    continue
                inteira = i < passos and casas[p] > (inicio + i) % ciclo
                curva = (p[0] - x, p[1] - y) != (x - est[-2][0], y - est[-2][1])
                c = (custo[0] + (p in est[-corpo:]), custo[1] + inteira, custo[2] + curva)
                chave = est[1:] + (p,)
                if chave not in nova or c < nova[chave][0]:
                    nova[chave] = (c, est)
        camada = nova
        camadas.append(camada)
        if not camada:
            return None
    est = min(camada, key=lambda e: camada[e][0])
    custo, caminho = camada[est][0], []
    for camada in reversed(camadas[1:]):
        caminho.append(est[-1])
        est = camada[est][1]
    return custo, caminho[::-1][:passos]


def por_dentro(cabeca, casas, n_seg):
    """Troca cada trecho de fora do caminho (que é um ciclo) por um desvio por dentro."""
    cabeca, n = list(cabeca), len(cabeca)
    if not any(p in casas for p in cabeca):
        sys.exit("a cobra nunca passa pelo gráfico: formato do snk diferente do esperado")
    entradas = [i for i in range(n) if cabeca[i] in casas and cabeca[i - 1] not in casas]
    if not entradas:
        return cabeca
    i = entradas[0]
    while i < entradas[0] + n:
        if cabeca[i % n] in casas:
            i += 1
            continue
        fim = i
        while cabeca[fim % n] not in casas:
            fim += 1
        melhor = None
        # Se não couber sem passar por cima do corpo, refaz também alguns passos vizinhos.
        # Se nem assim couber, fica o caminho em que isso acontece menos vezes.
        for folga in range(max(0, min(FOLGA, n - (fim - i) - 2)) + 1):
            for a in range(folga + 1):
                ini, ate = i - a, fim + folga - a
                refeitos = [cabeca[k % n] for k in range(ini, ate)]
                # O quadrado some no passo anterior à chegada da cabeça; ela tem de chegar na hora.
                fixos = {k: p for k, p in enumerate(refeitos)
                         if casas.get(p) and abs(casas[p] - (ini + k) % n) < 1.5}
                antes = [cabeca[k % n] for k in range(ini - max(n_seg, 3), ini)]
                depois = [cabeca[k % n] for k in range(ate, ate + n_seg)]
                if antes[-1] not in casas or depois[0] not in casas:
                    continue
                # Da continuação, só conta o que já está dentro do gráfico.
                corte = next((k for k, p in enumerate(depois) if p not in casas), len(depois))
                r = desvio(casas, antes, fixos, depois[:corte], ate - ini, ini % n, n_seg, n)
                if r and (melhor is None or r[0] < melhor[0]):
                    melhor = (r[0], ini, r[1])
            if melhor and melhor[0][0] == 0:
                break
        if not melhor:
            sys.exit(f"não achei desvio por dentro do gráfico para os passos {i % n} a {fim % n}")
        for k, p in enumerate(melhor[2]):
            cabeca[(melhor[1] + k) % n] = p
        i = fim
    return cabeca


def quadros(nome, posicoes, total):
    """Keyframes só nas curvas; no último passo a cobra espera o ciclo recomeçar."""
    n = len(posicoes)
    linha = []
    for t in range(n):
        x, y = posicoes[t]
        if 0 < t < n - 1:
            (xa, ya), (xb, yb) = posicoes[t - 1], posicoes[t + 1]
            if (x - xa, y - ya) == (xb - x, yb - y):
                continue
        tempo = f"{round(100 * t / total, 2):g}%" + (",100%" if t == n - 1 else "")
        linha.append(f"{tempo}{{transform:translate({x * CASA}px,{y * CASA}px)}}")
    return f"@keyframes {nome}{{{''.join(linha)}}}"


def corrigir_trajeto(svg):
    casas, total = ler_casas(svg)
    n_seg = len(re.findall(r'<rect class="s s\d+"', svg))
    segmentos = [ler_segmento(svg, i, total) for i in range(n_seg)]
    # O último quadro repete o primeiro: o ciclo tem total - 1 posições.
    ciclo = total - 1
    cabeca = segmentos[0][:ciclo]
    if any(seg[t] != cabeca[(t - i) % ciclo] for i, seg in enumerate(segmentos) for t in range(total)):
        sys.exit("o corpo não segue a cabeça: formato do snk diferente do esperado")
    fora = sum(p not in casas for p in cabeca)
    cabeca = por_dentro(cabeca, casas, n_seg)
    for i in range(n_seg):
        pos = [cabeca[(t - i) % ciclo] for t in range(total)]
        svg = re.sub(r"@keyframes s%d\{(?:[^{}]*\{[^{}]*\})*\}" % i, quadros(f"s{i}", pos, total), svg)
        x, y = pos[0]
        svg = re.sub(r"\.s\.s%d\{transform:translate\([^)]*\)" % i,
                     f".s.s{i}{{transform:translate({x * CASA}px,{y * CASA}px)", svg)
        # Confere o SVG já escrito, e não a conta em memória.
        if ler_segmento(svg, i, total) != pos or any(p not in casas for p in pos):
            sys.exit(f"o segmento {i} ainda sai do gráfico")
    return svg, fora


def emoldurar(svg, c):
    m = re.match(r'<svg viewBox="(-?[\d.]+) (-?[\d.]+) ([\d.]+) ([\d.]+)" width="[\d.]+" height="[\d.]+"', svg)
    if not m:
        sys.exit("cabeçalho do SVG diferente do esperado")
    x, y, w, h = (float(v) for v in m.groups())
    # O snk já deixa espaço em cima, para a cobra passar por fora, mas encosta a barra de
    # progresso embaixo. Com estas folgas a margem fica igual nos quatro lados.
    x, w, h = x - 16, w + 32, h + 30
    svg = f'<svg viewBox="{x:g} {y:g} {w:g} {h:g}" width="{w:g}" height="{h:g}"' + svg[m.end():]
    fundo = (f'<rect x="{x + .5:g}" y="{y + .5:g}" width="{w - 1:g}" height="{h - 1:g}" rx="14" '
             f'fill="{c["superficie"]}" stroke="{c["borda"]}"/>')
    svg = re.sub(r"(<svg[^>]*>)", lambda k: k.group(1) + fundo, svg, count=1)
    return svg.replace("</style>", "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>", 1)


def main():
    cores = json.loads((RAIZ / "brand" / "tokens.json").read_text(encoding="utf-8"))["cores"]
    for arquivo in map(Path, sys.argv[1:]):
        svg, fora = corrigir_trajeto(arquivo.read_text(encoding="utf-8"))
        svg = emoldurar(svg, cores["escuro" if "escuro" in arquivo.name else "claro"])
        arquivo.write_text(svg, encoding="utf-8")
        print(f"{arquivo.name}: {fora} passos estavam fora do gráfico; agora nenhum")


if __name__ == "__main__":
    main()
