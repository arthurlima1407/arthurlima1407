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
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

from brasilia import brasilia
from globo import globo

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
# Capitais marcadas no globo do banner: (nome, longitude, latitude). A primeira fica em destaque.
CAPITAIS = [
    ("Brasília", -47.9, -15.8),
    ("Washington", -77.0, 38.9),
    ("Londres", -0.1, 51.5),
    ("Nairóbi", 36.8, -1.3),
    ("Nova Délhi", 77.2, 28.6),
    ("Tóquio", 139.7, 35.7),
    ("Camberra", 149.1, -35.3),
]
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
DESC_BANNER = ("Globo terrestre girando, com Brasília em destaque, outras capitais marcadas "
               "e dois satélites em órbita.")


def recorte(w, h, arte):
    """Prende a arte por dentro da borda do cartão."""
    return (f'<clipPath id="quadro"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17"/></clipPath>'
            f'<g clip-path="url(#quadro)">{arte}</g>')


def banner_desktop(c):
    w, h = 1280, 320
    g_corpo, g_css, g_anim = globo(c, TITULO, 985, 162, CAPITAIS)
    corpo = (f'<rect width="{w}" height="{h}" rx="18" fill="{c["fundo"]}"/>'
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{c["borda"]}"/>'
             + grade(w, h, c) + recorte(w, h, g_corpo)
             + f'<rect x="64" y="70" width="6" height="40" rx="3" fill="{c["destaque"]}"/>'
             + TITULO.texto(NOME, 86, 108, 54, c["texto"])
             + MONO.texto(CURSO, 64, 160, 22, c["primaria"])
             + TITULO.texto(LINHA_PT, 64, 210, 21, c["texto"])
             + TITULO.texto(LINHA_EN, 64, 242, 17, c["texto-suave"]))
    return svg(w, h, ALT_BANNER, DESC_BANNER, corpo, g_css + movimento(g_anim))


def banner_celular(c):
    w, h = 720, 650
    g_corpo, g_css, g_anim = globo(c, TITULO, 360, 481, CAPITAIS, raio=138, k=1.28, ponto=2.1)
    corpo = (f'<rect width="{w}" height="{h}" rx="18" fill="{c["fundo"]}"/>'
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{c["borda"]}"/>'
             + grade(w, h, c) + recorte(w, h, g_corpo)
             + f'<rect x="48" y="50" width="7" height="46" rx="3.5" fill="{c["destaque"]}"/>'
             + TITULO.texto(NOME, 72, 93, 64, c["texto"])
             + MONO.texto("Eng. de Redes de Comunicação", 48, 150, 30, c["primaria"])
             + MONO.texto("UnB · Brasília, DF", 48, 192, 30, c["primaria"])
             + TITULO.texto("Buscando estágio em redes", 48, 248, 32, c["texto"])
             + TITULO.texto("ou desenvolvimento", 48, 290, 32, c["texto"]))
    return svg(w, h, ALT_BANNER, DESC_BANNER, corpo, g_css + movimento(g_anim))


# --------------------------------------------------------------------------
# Rodapé: Brasília, com a Torre de TV transmitindo
# --------------------------------------------------------------------------
ALT_RODAPE = "Obrigado pela visita / Thanks for visiting"
DESC_RODAPE = ("Silhueta de Brasília, com a Torre de TV transmitindo, a Catedral, "
               "o Congresso Nacional e a Ponte JK.")


def rodape_desktop(c):
    w, h = 1280, 200
    b_corpo, b_anim = brasilia(c, w, h, chao=180, lago=948, torre=508, catedral=630, congresso=816, ponte=1098, ceu=24)
    corpo = (f'<rect width="{w}" height="{h}" rx="18" fill="{c["fundo"]}"/>'
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{c["borda"]}"/>'
             + grade(w, h, c, 28) + recorte(w, h, b_corpo)
             + TITULO.texto(RODAPE_PT, 64, 100, 30, c["texto"])
             + MONO.texto(RODAPE_EN, 64, 127, 16, c["texto-suave"]))
    return svg(w, h, ALT_RODAPE, DESC_RODAPE, corpo, movimento(b_anim))


def rodape_celular(c):
    w, h = 720, 330
    b_corpo, b_anim = brasilia(c, w, h, chao=300, lago=468, torre=66, catedral=158, congresso=332, ponte=590,
                               k=1.12, k_ponte=.74)
    corpo = (f'<rect width="{w}" height="{h}" rx="18" fill="{c["fundo"]}"/>'
             f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{c["borda"]}"/>'
             + grade(w, h, c, 28) + recorte(w, h, b_corpo)
             + TITULO.texto(RODAPE_PT, w / 2, 66, 44, c["texto"], "middle")
             + MONO.texto(RODAPE_EN, w / 2, 106, 26, c["texto-suave"], "middle"))
    return svg(w, h, ALT_RODAPE, DESC_RODAPE, corpo, movimento(b_anim))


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
        arquivos[f"rodape-desktop-{tema}.svg"] = rodape_desktop(c)
        arquivos[f"rodape-celular-{tema}.svg"] = rodape_celular(c)
        arquivos[f"digitando-{tema}.svg"] = digitando(c)
        arquivos[f"digitando-celular-{tema}.svg"] = digitando(c, DIGITANDO_CELULAR, 640, 28)
    for nome, conteudo in arquivos.items():
        (SAIDA / nome).write_text(conteudo, encoding="utf-8")
        print(f"{nome:32} {len(conteudo.encode()) / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
