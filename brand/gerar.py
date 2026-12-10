"""Gera os SVGs da identidade Topologia a partir do brand/tokens.json.

Saída (assets/banner/):
  banner-{desktop,celular}-{claro,escuro}.svg
  rodape-{desktop,celular}-{claro,escuro}.svg
  digitando-{claro,escuro}.svg            (desktop)
  digitando-celular-{claro,escuro}.svg    (frases mais curtas)

Os textos viram contornos (cada glifo é definido uma vez em <defs> e reusado
com <use>), então o SVG não depende de fonte instalada. As animações são CSS
dentro do SVG e só rodam com prefers-reduced-motion: no-preference; sem
movimento, o desenho fica estático e completo.

Uso:  python brand/gerar.py      (requer: pip install fonttools)
"""
import json
import math
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

RAIZ = Path(__file__).resolve().parent.parent
TOKENS = json.loads((RAIZ / "brand" / "tokens.json").read_text(encoding="utf-8"))
SAIDA = RAIZ / "assets" / "banner"

# --------------------------------------------------------------------------
# Textos (só fatos confirmados no README e nos repositórios)
# --------------------------------------------------------------------------
NOME = "Arthur Lima"
CURSO = "Engenharia de Redes de Comunicação · UnB"
LINHA_PT = "Brasília, DF · buscando estágio em redes ou desenvolvimento"
LINHA_EN = "Network Engineering student at UnB · seeking an internship"
RODAPE_PT = "obrigado pela visita"
RODAPE_EN = "thanks for visiting"
DIGITANDO = [
    "Engenharia de Redes de Comunicação · UnB",
    "Network Engineering student at UnB",
    "C++ · estruturas de dados · métodos numéricos",
    "Buscando estágio em redes ou desenvolvimento",
]
DIGITANDO_CELULAR = [
    "Eng. de Redes de Comunicação · UnB",
    "Network Engineering at UnB",
    "C++ · estruturas de dados",
    "Estágio em redes ou desenvolvimento",
]


def fmt(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Fonte:
    """Fonte variável instanciada num peso, com glifos convertidos em path."""

    def __init__(self, chave, prefixo):
        info = TOKENS["fontes"][chave]
        tt = TTFont(RAIZ / info["arquivo"])
        if "fvar" in tt:
            tt = instancer.instantiateVariableFont(tt, {"wght": info["peso"]})
        self.tt = tt
        self.prefixo = prefixo
        self.upm = tt["head"].unitsPerEm
        self.cmap = tt.getBestCmap()
        self.gs = tt.getGlyphSet()
        self.hmtx = tt["hmtx"]
        self.usados = {}

    def _glifo(self, ch):
        nome = self.cmap.get(ord(ch))
        if nome is None:
            raise ValueError(f"A fonte {self.prefixo!r} não tem o caractere {ch!r}")
        if nome not in self.usados:
            pen = SVGPathPen(self.gs, ntos=fmt)
            # y para baixo, unidades da fonte
            self.gs[nome].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
            self.usados[nome] = pen.getCommands()
        return nome

    def largura(self, texto, tam):
        return sum(self.hmtx[self._glifo(c)][0] for c in texto) * tam / self.upm

    def texto(self, texto, x, y, tam, cor, ancora="start", classe=None):
        """Devolve um <g> com <use> por glifo. y é a linha de base."""
        if ancora == "middle":
            x -= self.largura(texto, tam) / 2
        elif ancora == "end":
            x -= self.largura(texto, tam)
        s = tam / self.upm
        partes, cx = [], 0.0
        for c in texto:
            nome = self._glifo(c)
            if self.usados[nome]:
                partes.append(f'<use href="#{self.prefixo}{nome}" x="{fmt(cx)}"/>')
            cx += self.hmtx[nome][0]
        attr = f' class="{classe}"' if classe else ""
        return (f'<g{attr} fill="{cor}" transform="translate({fmt(x)} {fmt(y)}) '
                f'scale({s:.5f})">{"".join(partes)}</g>')

    def defs(self):
        out = "".join(f'<path id="{self.prefixo}{n}" d="{d}"/>'
                      for n, d in self.usados.items() if d)
        self.usados = {}
        return out


TITULO = Fonte("titulo", "t-")
MONO = Fonte("mono", "m-")


def svg(w, h, titulo, desc, corpo, css):
    defs = TITULO.defs() + MONO.defs()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" role="img" aria-labelledby="titulo desc">'
            f'<title id="titulo">{titulo}</title><desc id="desc">{desc}</desc>'
            f'<style>{css}</style><defs>{defs}</defs>{corpo}</svg>\n')


# --------------------------------------------------------------------------
# Rede: nós, enlaces e pacotes
# --------------------------------------------------------------------------
def rede(nos, enlaces, rotas, c, escala=1.0, prefixo="r"):
    """nos: {id: (x, y, r)}; enlaces: [(a, b)]; rotas: [(lista de nós, duração s, atraso s)]."""
    css, corpo = [], []
    corpo.append(f'<g stroke="{c["primaria"]}" stroke-width="{fmt(1.4 * escala)}" '
                 f'stroke-opacity=".38" fill="none">')
    for a, b in enlaces:
        (x1, y1, _), (x2, y2, _) = nos[a], nos[b]
        corpo.append(f'<path d="M{fmt(x1)} {fmt(y1)}L{fmt(x2)} {fmt(y2)}"/>')
    corpo.append("</g>")
    # fluxo tracejado sobre os enlaces
    corpo.append(f'<g class="{prefixo}-fluxo" stroke="{c["primaria"]}" '
                 f'stroke-width="{fmt(1.4 * escala)}" stroke-opacity=".7" '
                 f'stroke-dasharray="{fmt(3 * escala)} {fmt(14 * escala)}" fill="none">')
    for a, b in enlaces:
        (x1, y1, _), (x2, y2, _) = nos[a], nos[b]
        corpo.append(f'<path d="M{fmt(x1)} {fmt(y1)}L{fmt(x2)} {fmt(y2)}"/>')
    corpo.append("</g>")
    # nós
    for i, (n, (x, y, r)) in enumerate(nos.items()):
        corpo.append(f'<circle class="{prefixo}-pulso" style="animation-delay:{fmt(i * .45)}s" '
                     f'cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r + 5 * escala)}" fill="none" '
                     f'stroke="{c["primaria"]}" stroke-opacity=".5" stroke-width="{fmt(escala)}"/>')
        corpo.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r)}" fill="{c["superficie"]}" '
                     f'stroke="{c["primaria"]}" stroke-width="{fmt(2 * escala)}"/>')
        corpo.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r * .38)}" fill="{c["primaria"]}"/>')
    # pacotes: cada um percorre uma rota com velocidade constante
    anim = []
    for k, (rota, dur, atraso) in enumerate(rotas):
        pts = [nos[n][:2] for n in rota]
        segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        total = sum(segs)
        quadros, acum = [], 0.0
        for i, p in enumerate(pts):
            if i:
                acum += segs[i - 1]
            pct = 6 + 88 * acum / total
            quadros.append(f"{fmt(pct)}%{{transform:translate({fmt(p[0])}px,{fmt(p[1])}px);opacity:1}}")
        x0, y0 = pts[0]
        xm, ym = [(a + b) / 2 for a, b in zip(pts[0], pts[1])]
        cls = f"{prefixo}-p{k}"
        cor = c["destaque"] if k % 2 == 0 else c["primaria"]
        css.append(f".{cls}{{transform:translate({fmt(xm)}px,{fmt(ym)}px)}}")
        anim.append(
            f"@keyframes {cls}{{0%{{transform:translate({fmt(x0)}px,{fmt(y0)}px);opacity:0}}"
            f"{''.join(quadros)}"
            f"100%{{transform:translate({fmt(pts[-1][0])}px,{fmt(pts[-1][1])}px);opacity:0}}}}"
            f".{cls}{{animation:{cls} {fmt(dur)}s linear {fmt(atraso)}s infinite both}}")
        corpo.append(f'<g class="{cls}"><circle r="{fmt(9 * escala)}" fill="{cor}" fill-opacity=".25"/>'
                     f'<circle r="{fmt(4.5 * escala)}" fill="{cor}"/></g>')
    css.append(f".{prefixo}-pulso{{opacity:0;transform-box:fill-box;transform-origin:center}}")
    anim.append(
        f"@keyframes {prefixo}-pulso{{0%{{opacity:.9;transform:scale(.6)}}70%,100%{{opacity:0;transform:scale(1.9)}}}}"
        f".{prefixo}-pulso{{animation:{prefixo}-pulso 3.6s ease-out infinite}}"
        f"@keyframes {prefixo}-fluxo{{to{{stroke-dashoffset:{fmt(-34 * escala)}}}}}"
        f".{prefixo}-fluxo{{animation:{prefixo}-fluxo 1.6s linear infinite}}")
    return "".join(corpo), "".join(css), "".join(anim)


def grade(w, h, c, passo=32):
    return (f'<pattern id="pontos" width="{passo}" height="{passo}" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1.1" fill="{c["primaria"]}" fill-opacity=".14"/></pattern>'
            f'<rect width="{w}" height="{h}" fill="url(#pontos)"/>')


def movimento(anim):
    return f"@media (prefers-reduced-motion:no-preference){{{anim}}}"


# --------------------------------------------------------------------------
# Banner do topo
# --------------------------------------------------------------------------
ALT_BANNER = ("Arthur Lima. Engenharia de Redes de Comunicação na UnB, Brasília, DF. "
              "Buscando estágio em redes ou desenvolvimento / Network Engineering student at UnB, "
              "seeking an internship")
DESC_BANNER = "Topologia de rede com nós ligados por enlaces e pacotes de dados percorrendo a rede."


def banner_desktop(c):
    w, h = 1280, 320
    nos = {
        "a": (760, 92, 9), "b": (880, 58, 7), "c": (905, 172, 12), "d": (1030, 96, 9),
        "e": (1150, 60, 7), "f": (1180, 178, 10), "g": (1050, 250, 8), "h": (840, 262, 7),
        "i": (1225, 270, 6),
    }
    enl = [("a", "b"), ("a", "c"), ("b", "d"), ("c", "d"), ("d", "e"), ("d", "f"), ("e", "f"),
           ("c", "g"), ("g", "f"), ("c", "h"), ("h", "g"), ("f", "i"), ("g", "i")]
    rotas = [(["a", "c", "d", "f", "i"], 5.2, 0), (["h", "g", "c", "b", "d", "e"], 6.4, 1.3),
             (["e", "f", "g", "h"], 4.6, 2.6), (["b", "a", "c", "g", "i"], 5.8, 3.4)]
    r_corpo, r_css, r_anim = rede(nos, enl, rotas, c, prefixo="r")
    corpo = (f'<rect width="{w}" height="{h}" rx="18" fill="{c["fundo"]}"/>'
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{c["borda"]}"/>'
             + grade(w, h, c) + r_corpo
             + f'<rect x="64" y="70" width="6" height="40" rx="3" fill="{c["destaque"]}"/>'
             + TITULO.texto(NOME, 86, 108, 54, c["texto"])
             + MONO.texto(CURSO, 64, 160, 22, c["primaria"])
             + TITULO.texto(LINHA_PT, 64, 210, 21, c["texto"])
             + TITULO.texto(LINHA_EN, 64, 242, 17, c["texto-suave"]))
    return svg(w, h, ALT_BANNER, DESC_BANNER, corpo, r_css + movimento(r_anim))


def banner_celular(c):
    w, h = 720, 520
    nos = {
        "a": (90, 390, 8), "b": (220, 350, 10), "c": (330, 440, 7), "d": (420, 360, 12),
        "e": (560, 410, 9), "f": (650, 340, 7), "g": (610, 470, 6), "h": (180, 470, 6),
    }
    enl = [("a", "b"), ("b", "d"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("e", "g"),
           ("d", "f"), ("a", "h"), ("h", "c")]
    rotas = [(["a", "b", "d", "e", "g"], 4.8, 0), (["f", "d", "c", "h"], 4.2, 1.6),
             (["h", "a", "b", "c", "d", "f"], 6, 2.8)]
    r_corpo, r_css, r_anim = rede(nos, enl, rotas, c, escala=1.1, prefixo="r")
    corpo = (f'<rect width="{w}" height="{h}" rx="18" fill="{c["fundo"]}"/>'
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{c["borda"]}"/>'
             + grade(w, h, c) + r_corpo
             + f'<rect x="48" y="50" width="7" height="46" rx="3.5" fill="{c["destaque"]}"/>'
             + TITULO.texto(NOME, 72, 93, 64, c["texto"])
             + MONO.texto("Eng. de Redes de Comunicação", 48, 150, 30, c["primaria"])
             + MONO.texto("UnB · Brasília, DF", 48, 192, 30, c["primaria"])
             + TITULO.texto("Buscando estágio em redes", 48, 248, 32, c["texto"])
             + TITULO.texto("ou desenvolvimento", 48, 290, 32, c["texto"]))
    return svg(w, h, ALT_BANNER, DESC_BANNER, corpo, r_css + movimento(r_anim))


# --------------------------------------------------------------------------
# Rodapé: um pacote atravessa a rede e chega ao último nó
# --------------------------------------------------------------------------
ALT_RODAPE = "Obrigado pela visita / Thanks for visiting"
DESC_RODAPE = "Um pacote de dados atravessa uma linha de nós de rede até o destino."


def rodape(c, w, h, tam_pt, tam_en, empilhado=False):
    y = h * (.3 if empilhado else .42)
    fr = (.1, .26, .42, .58, .74, .9) if empilhado else (.05, .15, .25, .35, .45, .56)
    k = w / 1280 if not empilhado else .9
    nos = {f"n{i}": (w * f, y + (14 if i % 2 else -14) * k, 7 if i < 5 else 11)
           for i, f in enumerate(fr)}
    enl = [(f"n{i}", f"n{i + 1}") for i in range(5)]
    rotas = [([f"n{i}" for i in range(6)], 5, 0)]
    r_corpo, r_css, r_anim = rede(nos, enl, rotas, c, escala=k + .3, prefixo="f")
    if empilhado:
        yt = h * .68
        textos = (TITULO.texto(RODAPE_PT, w / 2, yt, tam_pt, c["texto"], "middle")
                  + MONO.texto(RODAPE_EN, w / 2, yt + tam_en * 1.7, tam_en, c["texto-suave"], "middle"))
    else:
        xt = w * .62
        textos = (TITULO.texto(RODAPE_PT, xt, y + tam_pt * .1, tam_pt, c["texto"])
                  + MONO.texto(RODAPE_EN, xt, y + tam_pt * .1 + tam_en * 1.6, tam_en, c["texto-suave"]))
    corpo = (f'<rect width="{w}" height="{h}" rx="18" fill="{c["fundo"]}"/>'
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{c["borda"]}"/>'
             + grade(w, h, c, 28) + r_corpo + textos)
    return svg(w, h, ALT_RODAPE, DESC_RODAPE, corpo, r_css + movimento(r_anim))


# --------------------------------------------------------------------------
# Texto digitando (fundo transparente; uma versão por tema)
# --------------------------------------------------------------------------
def digitando(c, linhas=DIGITANDO, w=720, tam=22):
    """Uma frase de cada vez. Cada linha tem a sua fatia do ciclo: digita, segura, apaga."""
    DIGITANDO_ = linhas
    h = round(tam * 2.5)
    y = round(tam * 1.62)
    n_lin = len(linhas)
    ciclo = 4.5 * n_lin
    fatia = 100 / n_lin
    css, anim, corpo, defs = [".cursor{opacity:0}"], [], [], []
    for i, linha in enumerate(DIGITANDO_):
        larg = MONO.largura(linha, tam)
        x = (w - larg) / 2
        n = len(linha)
        s0 = i * fatia
        t_dig, t_seg, t_apaga, t_fim = (s0 + fatia * f for f in (.45, .85, .97, 1))
        defs.append(f'<clipPath id="c{i}"><rect class="d{i}" x="{fmt(x - larg)}" y="0" '
                    f'width="{fmt(larg)}" height="{h}"/></clipPath>')
        corpo.append(f'<g class="l{i}"><g clip-path="url(#c{i})">'
                     + MONO.texto(linha, x, y, tam, c["primaria"]) + "</g>"
                     f'<g class="d{i}"><rect class="cursor" x="{fmt(x + 2)}" y="{fmt(y - tam * .9)}" width="{fmt(tam / 9)}" '
                     f'height="{fmt(tam * 1.18)}" fill="{c["destaque"]}"/></g></g>')
        # sem movimento: só a primeira frase, inteira
        css.append(f".d{i}{{transform:translate({fmt(larg) if i == 0 else 0}px,0)}}")
        if i:
            css.append(f".l{i}{{opacity:0}}")
        vazio, cheio = "transform:translate(0,0)", f"transform:translate({fmt(larg)}px,0)"
        antes = f"0%,{fmt(s0)}%{{{vazio}}}" if i else f"0%{{{vazio}}}"
        anim.append(
            f"@keyframes d{i}{{{antes}{fmt(t_dig)}%{{{cheio}}}{fmt(t_seg)}%{{{cheio}}}"
            f"{fmt(t_apaga)}%,100%{{{vazio}}}}}"
            f".d{i}{{animation:d{i} {fmt(ciclo)}s steps({n}) infinite}}")
        vis = (f"0%{{opacity:0}}{fmt(s0)}%{{opacity:1}}" if i else "0%{opacity:1}") + \
              f"{fmt(t_fim)}%,100%{{opacity:0}}"
        anim.append(f"@keyframes v{i}{{{vis}}}.l{i}{{animation:v{i} {fmt(ciclo)}s step-end infinite}}")
    anim.append(".cursor{opacity:1;animation:pisca 1s steps(1) infinite}@keyframes pisca{50%{opacity:0}}")
    titulo = " · ".join(DIGITANDO_)
    return svg(w, h, titulo, "Frases digitadas uma de cada vez.",
               f'<defs>{"".join(defs)}</defs>' + "".join(corpo),
               "".join(css) + movimento("".join(anim)))


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    arquivos = {}
    for tema, c in TOKENS["cores"].items():
        arquivos[f"banner-desktop-{tema}.svg"] = banner_desktop(c)
        arquivos[f"banner-celular-{tema}.svg"] = banner_celular(c)
        arquivos[f"rodape-desktop-{tema}.svg"] = rodape(c, 1280, 150, 30, 16)
        arquivos[f"rodape-celular-{tema}.svg"] = rodape(c, 720, 250, 44, 26, empilhado=True)
        arquivos[f"digitando-{tema}.svg"] = digitando(c)
        arquivos[f"digitando-celular-{tema}.svg"] = digitando(c, DIGITANDO_CELULAR, 640, 28)
    for nome, conteudo in arquivos.items():
        (SAIDA / nome).write_text(conteudo, encoding="utf-8")
        print(f"{nome:32} {len(conteudo.encode()) / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
