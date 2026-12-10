"""Põe a cobrinha do Platane/snk dentro de um cartão nas cores da identidade.

O snk começa e termina o trajeto numa linha acima do gráfico e desenha a barra de
progresso encostada na borda de baixo. Aqui o SVG ganha margem em volta e um fundo
com borda igual ao do painel de estatísticas, para o trajeto inteiro ficar dentro.

Uso:  python .github/scripts/moldura_cobrinha.py saida/cobrinha-claro.svg saida/cobrinha-escuro.svg
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CORES = json.loads((RAIZ / "brand" / "tokens.json").read_text(encoding="utf-8"))["cores"]
MARGEM = 16


def emoldurar(arquivo):
    tema = "escuro" if "escuro" in arquivo.name else "claro"
    c = CORES[tema]
    s = arquivo.read_text(encoding="utf-8")
    m = re.match(r'<svg viewBox="(-?[\d.]+) (-?[\d.]+) ([\d.]+) ([\d.]+)" width="[\d.]+" height="[\d.]+"', s)
    if not m:
        sys.exit(f"{arquivo}: cabeçalho do SVG diferente do esperado")
    x, y, w, h = (float(v) for v in m.groups())
    x, y, w, h = x - MARGEM, y - MARGEM, w + 2 * MARGEM, h + 2 * MARGEM
    fmt = lambda v: f"{v:g}"  # noqa: E731
    cabecalho = f'<svg viewBox="{fmt(x)} {fmt(y)} {fmt(w)} {fmt(h)}" width="{fmt(w)}" height="{fmt(h)}"'
    fundo = (f'<rect x="{fmt(x + .5)}" y="{fmt(y + .5)}" width="{fmt(w - 1)}" height="{fmt(h - 1)}" rx="14" '
             f'fill="{c["superficie"]}" stroke="{c["borda"]}"/>')
    s = cabecalho + s[m.end():]
    s = re.sub(r"(<svg[^>]*>)", r"\1" + fundo, s, count=1)
    arquivo.write_text(s, encoding="utf-8")
    print(f"{arquivo.name}: viewBox {fmt(x)} {fmt(y)} {fmt(w)} {fmt(h)}")


for nome in sys.argv[1:]:
    emoldurar(Path(nome))
