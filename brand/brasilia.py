"""Rodapé: a silhueta de Brasília, com a Torre de TV transmitindo.

Cada prédio é desenhado com o pé em (0, 0) e a altura para cima. A função brasilia() põe
todos no chão, com a cidade ao fundo, os carros embaixo e o lago à direita. O movimento é
só CSS: o sinal da torre, as janelas do Congresso, os carros, a água e o satélite.

O gerar.py define o tamanho do cartão e a posição de cada prédio.
"""
import math

from globo import satelite

# Cidade ao fundo, num trecho que se repete até o lago: superquadras (x, largura, altura) e árvores (x, raio)
TRECHO = 474
QUADRAS = [(9, 58, 20), (62, 44, 26), (128, 66, 18), (190, 40, 24), (237, 60, 19), (313, 52, 25), (374, 62, 18), (427, 40, 22)]
ARVORES = [(2, 8), (47, 9), (54, 6), (118, 8), (180, 7), (187, 9), (246, 6), (299, 8), (365, 9), (372, 6), (417, 8), (462, 7)]
# Reflexos na água: (distância da margem, profundidade, largura)
REFLEXOS = [(16, 8, 34), (86, 13, 52), (166, 7, 40), (226, 14, 30), (278, 9, 36)]


def _torre(c):
    """Torre de TV: pés, mezanino, treliça, mirante e antena, com o sinal em arcos dos dois lados."""
    pri, dest, sup = c["primaria"], c["destaque"], c["superficie"]
    alturas = (24, 36, 47, 57, 66, 74, 81, 87.5, 93, 98, 102, 106)

    def meia(y):
        """Metade da largura da treliça na altura y."""
        return 7.5 - 5.6 * (y - 24) / 82

    trelica = "".join(f"M{-meia(a):.4g} {-a}L{meia(b):.4g} {-b}M{meia(a):.4g} {-a}L{-meia(b):.4g} {-b}"
                      for a, b in zip(alturas, alturas[1:]))
    sinal = ""
    for i, r in enumerate((13, 23, 33)):
        x, y = r * math.cos(math.radians(40)), r * math.sin(math.radians(40))
        sinal += (f'<path class="sinal" style="animation-delay:{i * .32:.4g}s" '
                  f'd="M{x:.4g} {-y:.4g}A{r} {r} 0 0 1 {x:.4g} {y:.4g}M{-x:.4g} {-y:.4g}A{r} {r} 0 0 0 {-x:.4g} {y:.4g}"/>')
    return (f'<g stroke="{pri}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M-13 -18L-20 0M-13 -18L-5 0M13 -18L20 0M13 -18L5 0" stroke-width="2.2"/>'
            f'<path d="{trelica}" stroke-opacity=".75"/>'
            f'<path d="M-7.5 -24L-1.9 -106M7.5 -24L1.9 -106" stroke-width="1.9"/>'
            f'<rect x="-22" y="-25" width="44" height="7" rx="1.5" fill="{sup}" stroke-width="1.8"/>'
            f'<rect x="-9.5" y="-52" width="19" height="5" rx="1.5" fill="{sup}" stroke-width="1.6"/>'
            f'<path d="M0 -106V-124" stroke-width="2.4"/></g>'
            f'<g transform="translate(0 -126)"><circle r="3.6" fill="{dest}"/>'
            f'<g fill="none" stroke="{dest}" stroke-width="2.6" stroke-linecap="round">{sinal}</g></g>')


def _catedral(c):
    """Catedral: colunas curvas que se fecham no alto e abrem na coroa."""
    pri, sup = c["primaria"], c["superficie"]

    def coluna(graus):
        s = math.sin(math.radians(graus))
        return (f"M{38 * s:.4g} 0C{24 * s:.4g} -10 {9 * s:.4g} -26 {9 * s:.4g} -43"
                f"S{13 * s:.4g} -56 {18 * s:.4g} -62")

    contorno = coluna(-90) + "L18 -62C13 -56 9 -51 9 -43C9 -26 24 -10 38 0Z"
    return (f'<path d="{contorno}" fill="{sup}"/><path d="{contorno}" fill="{pri}" fill-opacity=".16"/>'
            f'<g fill="none" stroke="{pri}" stroke-linecap="round">'
            f'<path d="{"".join(map(coluna, (-60, -38, -18, 0, 18, 38, 60)))}" stroke-width="1.5"/>'
            f'<path d="{coluna(-90)}{coluna(90)}" stroke-width="2.2"/>'
            f'<path d="M0 -58V-76M-4.5 -70.5H4.5" stroke-width="1.8"/></g>')


def _congresso(c):
    """Congresso Nacional: as torres, a cúpula do Senado à esquerda e a da Câmara à direita."""
    pri, dest, sup = c["primaria"], c["destaque"], c["superficie"]
    janelas = ""
    for t, x0 in enumerate((-17.8, 8.2)):
        for i in range(10):
            for j in range(3):
                laranja = (i * 7 + j * 5 + t * 3) % 6 == 0
                pisca = (i + j * 2 + t) % 4 == 0
                atraso = -.9 * ((i * 5 + j * 3 + t) % 9)
                janelas += (f'<rect x="{x0 + j * 3.6:.4g}" y="{-93 + i * 7.2:.4g}" width="2.4" height="3.6" '
                            f'fill="{dest if laranja else pri}"'
                            + (f' class="janela" style="animation-delay:{atraso:.4g}s"' if pisca else "" if laranja else ' opacity=".45"')
                            + "/>")
    pilares = "".join(f"M{x} -11V0" for x in range(-100, 101, 10))
    predio = f'<g fill="{sup}" stroke="{pri}" stroke-width="1.9" stroke-linejoin="round">'
    return (f'{predio}<rect x="-6" y="-64" width="12" height="12"/><rect x="-20" y="-99" width="14" height="99"/>'
            f'<rect x="6" y="-99" width="14" height="99"/></g>{janelas}'
            f'{predio}<path d="M-86 -17A25 18 0 0 1 -36 -17Z"/>'
            f'<path d="M29 -40H105C100 -26 88 -17 81 -17H53C46 -17 34 -26 29 -40Z"/>'
            f'<rect x="-106" y="-11" width="212" height="11"/>'
            f'<path d="{pilares}" stroke-width="1.2" stroke-opacity=".6"/>'
            f'<rect x="-116" y="-17" width="232" height="6" rx="1"/></g>')


def _ponte(c):
    """Ponte JK: três arcos inclinados, com os cabos presos ao tabuleiro."""
    pri, sup = c["primaria"], c["superficie"]
    arcos, cabos, tabuleiro = "", "", "M-134 -14Q0 -33 134 -14"
    for x0 in (-122, -41, 40):
        arcos += f"M{x0} 0C{x0 + 12} -58 {x0 + 50} -70 {x0 + 82} 0"
        for i, t in enumerate((.26, .36, .46, .56, .66, .75)):
            # ponto do arco (curva de Bézier) e ponto do tabuleiro ligados pelo cabo
            x = x0 + 36 * t * (1 - t) ** 2 + 150 * t * t * (1 - t) + 82 * t ** 3
            y = -174 * t * (1 - t) ** 2 - 210 * t * t * (1 - t)
            xt = x0 + 14 + i * 10.5
            cabos += f"M{x:.4g} {y:.4g}L{xt:.4g} {-24 + 9 * (xt / 128) ** 2:.4g}"
    return (f'<g fill="none" stroke="{pri}" stroke-linecap="round"><path d="{cabos}" stroke-width=".9" stroke-opacity=".65"/>'
            f'<path d="{arcos}" stroke-width="3"/><path d="{tabuleiro}" stroke="{sup}" stroke-width="7"/>'
            f'<path d="{tabuleiro}" stroke-width="2.6"/></g>')


def brasilia(c, w, h, chao, lago, torre, catedral, congresso, ponte, k=1.0, k_ponte=1.0, ceu=None):
    """Devolve (corpo, animação).

    chao: altura da avenida; lago: onde a água começa; torre, catedral, congresso e ponte: o centro
    de cada um. k: escala dos prédios; k_ponte: escala só da ponte. ceu: altura do satélite, se houver.
    """
    pri, dest = c["primaria"], c["destaque"]
    brilho = .19 if int(c["fundo"][1:3], 16) > 127 else .34    # mais fraco no tema claro

    fundo = ""
    for inicio in range(0, math.ceil(lago / k), TRECHO):
        fundo += "".join(f'<rect x="{(inicio + x) * k:.4g}" y="{chao - (a + 5) * k:.4g}" width="{lg * k:.4g}" height="{a * k:.4g}" rx="1.5"/>'
                         for x, lg, a in QUADRAS if (inicio + x + lg) * k <= lago)
        fundo += "".join(f'<circle cx="{(inicio + x) * k:.4g}" cy="{chao - 4 * k:.4g}" r="{r * k:.4g}"/>'
                         for x, r in ARVORES if (inicio + x + r) * k <= lago)
    agua = "".join(f'<path class="agua" style="animation-delay:{-1.3 * i:.4g}s" d="M{lago + x * k:.4g} {chao + y * k:.4g}h{lg * k:.4g}"/>'
                   for i, (x, y, lg) in enumerate(REFLEXOS) if lago + (x + lg) * k < w)
    predios = "".join(f'<g transform="translate({x} {chao}) scale({escala:.4g})">{desenho(c)}</g>'
                      for x, escala, desenho in ((ponte, k * k_ponte, _ponte), (congresso, k, _congresso),
                                                 (catedral, k, _catedral), (torre, k, _torre)))
    corpo = (
        f'<radialGradient id="ceu" gradientUnits="userSpaceOnUse" cx="{congresso}" cy="{chao}" r="{225 * k:.4g}">'
        f'<stop stop-color="{dest}" stop-opacity="{brilho}"/><stop offset=".5" stop-color="{dest}" stop-opacity="{brilho * .3:.4g}"/>'
        f'<stop offset="1" stop-color="{dest}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="lago" x2="0" y2="1"><stop stop-color="{pri}" stop-opacity=".26"/>'
        f'<stop offset="1" stop-color="{pri}" stop-opacity=".06"/></linearGradient>'
        f'<rect width="{w}" height="{chao}" fill="url(#ceu)"/>'
        f'<g fill="{pri}" opacity=".11">{fundo}</g>'
        f'<rect x="{lago}" y="{chao}" width="{w - lago}" height="{h - chao}" fill="url(#lago)"/>{predios}'
        f'<path d="M0 {chao}H{lago}" stroke="{pri}" stroke-width="{2 * k:.4g}"/>'
        f'<g fill="none" stroke-width="{2.6 * k:.4g}" stroke-linecap="round">'
        f'<path class="vai" d="M0 {chao + 7 * k:.4g}H{lago - 6}" stroke="{dest}" stroke-dasharray="9 61"/>'
        f'<path class="vem" d="M0 {chao + 13 * k:.4g}H{lago - 6}" stroke="{pri}" stroke-dasharray="9 81"/></g>'
        f'<g fill="none" stroke="{pri}" stroke-opacity=".7" stroke-width="{1.8 * k:.4g}" stroke-linecap="round">{agua}</g>')
    anim = ("@keyframes sinal{0%,70%,100%{opacity:.12}18%{opacity:1}}.sinal{animation:sinal 2.2s ease-out infinite both}"
            "@keyframes janela{0%,45%,100%{opacity:1}55%,90%{opacity:.15}}.janela{animation:janela 8s steps(3) infinite}"
            "@keyframes vai{to{stroke-dashoffset:-70}}.vai{animation:vai 2.6s linear infinite}"
            "@keyframes vem{to{stroke-dashoffset:90}}.vem{animation:vem 3.9s linear infinite}"
            "@keyframes agua{0%,100%{transform:translateX(-7px)}50%{transform:translateX(7px)}}"
            ".agua{animation:agua 5s ease-in-out infinite}")
    if ceu is not None:
        # atravessa o cartão de fora a fora; parado, fica à direita das torres do Congresso
        x = congresso + 60
        corpo += f'<g class="sat"><g transform="translate({x} {ceu})">{satelite(c, .62)}</g></g>'
        anim += (f"@keyframes sat{{from{{transform:translateX({-x - 30}px)}}to{{transform:translateX({w - x + 30}px)}}}}"
                 ".sat{animation:sat 40s linear -19s infinite}")
    return corpo, anim
