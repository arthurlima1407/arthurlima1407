"""Globo do banner: a Terra em pontos, com capitais marcadas e dois satélites em órbita.

Quem gira o globo é só CSS. Cada meridiano é um <path> com os pontos de terra daquela
longitude, e a largura dele (scaleX) vai de -1 a 1 em ritmo de seno, com um atraso por
longitude. O traço usa non-scaling-stroke, então os pontos continuam redondos quando a
coluna estreita. Sem movimento, o globo fica parado com FRENTE virada para a tela.

O gerar.py define as capitais e chama globo().
"""
import math

VOLTA = 26     # segundos para o globo dar uma volta
EIXO = -16     # inclinação do eixo, em graus
FRENTE = -20   # longitude virada para a tela no começo e no desenho parado
PASSO = 4      # distância entre os pontos de terra, em graus
SENO = "cubic-bezier(.37,0,.63,1)"   # meia volta em ritmo de seno

# Contornos aproximados dos continentes (longitude, latitude), só para decidir
# quais pontos da malha caem em terra.
TERRA = [
    # América do Sul
    [(-77.9, 8.5), (-75.5, 10.7), (-72, 12), (-68, 11), (-62, 10.7), (-57, 6), (-52, 5), (-50, 1), (-48, -1),
     (-44, -2.5), (-39, -3), (-35.2, -6), (-35, -9), (-38, -13), (-39, -18), (-41, -22), (-45, -23.5),
     (-48.5, -26), (-48.7, -28.5), (-52, -33), (-54, -35), (-57.5, -36), (-57.5, -38), (-62, -39), (-65, -41),
     (-65, -45), (-67.5, -46.5), (-66, -48), (-69, -51), (-68.5, -53), (-66, -55), (-71, -54.5), (-74, -52),
     (-75.5, -47), (-73.5, -42), (-73.5, -37), (-71.5, -32), (-70.5, -25), (-70.3, -18.5), (-76, -14),
     (-79, -8), (-81.2, -5), (-80, -2.5), (-80, .8), (-77.5, 3), (-77.5, 7)],
    # África
    [(-17, 14.7), (-16.5, 19), (-17, 21), (-13, 27.7), (-9.8, 31), (-6, 35.5), (-2, 35), (3, 36.8), (10, 37.3),
     (11, 33.5), (15, 32.3), (20, 30.8), (20, 32.7), (23, 32.6), (29, 31), (32.5, 31.2), (34, 28), (35.5, 24),
     (37.3, 21), (37.5, 18.5), (39.5, 15.5), (43, 12), (44.5, 10.5), (51, 11.8), (49, 7), (46, 3), (42, -1.5),
     (39.3, -5), (39.5, -9), (40.7, -14.5), (36.5, -18.5), (35, -20), (35.5, -23.5), (32.8, -26), (31, -29.5),
     (27, -33.5), (22, -34.2), (18.4, -34.2), (17.5, -31), (15, -26.5), (14.5, -22.5), (12, -17.5), (13.5, -12),
     (13, -8.5), (11.5, -4.5), (9, -1), (9.5, 3.5), (8.5, 4.6), (6, 4.3), (4, 6.3), (1, 6), (-4, 5.2),
     (-7.5, 4.4), (-11, 6.8), (-13.3, 9), (-15, 11)],
    # Europa e Ásia
    [(-9, 37), (-9.3, 39), (-8.8, 43.2), (-2, 43.4), (-1.2, 46), (-4.5, 48.4), (-1.5, 49.7), (2.5, 51),
     (4.5, 52.5), (8.5, 53.8), (8.2, 57), (10.5, 57.7), (10, 54.5), (14, 54), (19, 54.5), (21, 57), (23.5, 59.2),
     (29, 60), (25, 60.2), (22, 60.5), (21.5, 63), (25, 65.5), (22, 65.7), (18, 62), (17.5, 60.5), (18.8, 59.8),
     (16.5, 57), (14.2, 55.4), (12.8, 55.5), (11.5, 58.8), (10.5, 59.2), (7, 58), (5, 60), (5.5, 62.3),
     (10.5, 64.5), (14, 67.5), (18.5, 69.8), (25.5, 71), (31, 70.3), (41, 67), (40, 66), (34, 66.5), (38, 64),
     (44, 66), (44, 68.5), (54, 68.5), (60, 69), (68, 68.7), (67, 71.5), (72, 72.8), (73, 68), (80, 72.5),
     (87, 75), (98, 76), (104, 77.7), (113, 74), (127, 73), (140, 72.5), (150, 71.5), (160, 69.7), (170, 69.5),
     (180, 68.8), (180, 65), (178, 62.5), (170, 60), (163, 58), (162.5, 56), (158, 51.5), (156, 55), (156, 58),
     (163, 62), (155, 59.3), (143, 59.3), (137, 54.5), (141, 52.5), (140, 48), (135, 43.5), (131, 42.5),
     (129.5, 40.8), (129.3, 36), (126.5, 34.5), (126.5, 37.5), (121.5, 39), (121, 40.8), (118, 39), (122.5, 37),
     (119.5, 35), (122, 31), (120, 26.5), (117, 23.5), (110.5, 21.2), (108.5, 21.7), (106, 19), (109, 13.5),
     (107, 10.5), (105, 8.7), (104.5, 10.5), (101, 12.8), (99.5, 9.5), (103.3, 4.5), (104, 1.4), (101, 3),
     (98.5, 8), (98.5, 13), (97.3, 16.5), (94.3, 16), (91.5, 22.7), (87, 21.3), (82, 16.5), (80.2, 13),
     (79.8, 10.3), (77.5, 8), (73, 17), (72.7, 21.2), (70, 21), (68, 23.7), (66.5, 25.3), (57, 26.8), (51.5, 27.8),
     (48.5, 30.2), (50, 27), (51.5, 25), (54.5, 24.3), (56.3, 26.2), (59.8, 22.5), (57.7, 19), (55, 17),
     (52, 15.6), (45, 12.8), (43, 13), (42.5, 16.5), (39, 21.5), (35, 28), (34.5, 31.5), (36, 35.5), (36, 36.8),
     (30.5, 36.5), (27.5, 37), (26.5, 39.5), (29, 41), (35, 42), (41.5, 41.5), (38, 44.5), (39, 47), (35, 46),
     (33.5, 44.5), (31, 46.5), (28.5, 44), (28, 41.5), (26, 40.8), (23, 40.4), (24, 38), (22.5, 36.5), (21, 38.5),
     (19.4, 41.5), (15.5, 43.8), (13.6, 45.6), (12.4, 44.5), (14, 42.5), (18.3, 40), (16.5, 39.5), (16, 38),
     (15.5, 40), (12.3, 41.8), (10, 44), (7.5, 43.7), (3.2, 43), (0, 40), (-.7, 38), (-2.2, 36.8), (-5.5, 36),
     (-6.5, 37)],
    # América do Norte e Central
    [(-168, 65.7), (-163, 67), (-166, 68.3), (-157, 71.3), (-141, 69.7), (-128, 70), (-115, 68.5), (-108, 68),
     (-95, 68), (-94, 72), (-85, 69.5), (-81.5, 68), (-86, 66.3), (-87.5, 64.5), (-94.5, 61), (-94.5, 58.8),
     (-92.5, 57), (-85, 55.3), (-82, 55), (-82, 52.5), (-79, 51.5), (-79, 54.5), (-76.5, 57), (-78.5, 60),
     (-77.5, 62.5), (-70, 61), (-67, 58.5), (-64.5, 60.3), (-61, 56), (-56, 52.5), (-60, 50), (-66, 50.2),
     (-64.5, 48.5), (-65, 46.3), (-60.5, 46), (-66, 43.6), (-67, 45), (-70.5, 43), (-70, 41.6), (-74, 40.5),
     (-75.5, 37), (-75.7, 35.3), (-81, 31.7), (-80.2, 27), (-80.5, 25.2), (-82, 27.5), (-83.8, 30), (-89.5, 30),
     (-94, 29.5), (-97.3, 27), (-97.7, 22), (-95.5, 18.8), (-91.5, 18.5), (-90.3, 21), (-87, 21.4), (-88.3, 16),
     (-83.5, 15), (-83.7, 11), (-79.7, 9.5), (-77.5, 8.3), (-80.3, 7.4), (-83, 8.3), (-85.8, 10.5), (-88, 13),
     (-94.5, 16.2), (-101, 17.5), (-105.5, 20.3), (-105.5, 22.7), (-109.5, 26.5), (-113, 31), (-114.7, 31.7),
     (-111.5, 27), (-109.6, 23), (-112.2, 25.5), (-115, 28), (-117.1, 32.5), (-120.6, 34.6), (-124, 40),
     (-124.5, 43), (-124.5, 48.3), (-123, 49), (-128, 51.5), (-130.5, 55), (-135, 58.5), (-140, 59.8), (-147, 61),
     (-151.5, 59.5), (-154, 58), (-162, 55), (-158, 58.5), (-162, 59), (-165.5, 61.5), (-161, 64.2)],
    # Ártico canadense, Groenlândia e Islândia
    [(-80, 73.5), (-72, 71), (-62, 66.5), (-66, 62), (-78, 64.5), (-73, 68), (-85, 70), (-89, 73)],
    [(-117, 73), (-105, 73), (-102, 69), (-115, 69.3)],
    [(-90, 76.5), (-78, 76.5), (-64, 82.5), (-90, 82)],
    [(-73, 78.3), (-60, 82), (-30, 83.5), (-18, 80), (-20, 74), (-25, 70), (-38, 65.7), (-44, 60), (-49, 62),
     (-53.5, 67), (-55, 71), (-61, 76)],
    [(-24, 65.5), (-22, 64), (-18.5, 63.4), (-13.7, 65), (-16, 66.4), (-22, 66.3)],
    # Austrália, Tasmânia e Nova Zelândia
    [(114, -22), (114, -26), (115.5, -32), (118, -35), (124, -33.5), (131, -31.5), (135.5, -34.8), (138, -33.5),
     (140, -37.5), (146.5, -38.8), (150, -37.2), (153, -31), (153.2, -26), (146.5, -19), (145.5, -15), (142.5, -11),
     (141.5, -13), (140.8, -17.5), (136, -15.5), (136.5, -12), (131, -11.8), (129.5, -15), (126, -14), (122.3, -18),
     (118, -20.3)],
    [(145, -41), (148, -41), (147.5, -43.5), (146, -43.3)],
    [(172.7, -34.5), (178.4, -37.7), (175.3, -41.6), (174, -39.3)],
    [(172.7, -40.6), (174.2, -41.7), (170.7, -45.8), (168.5, -46.6), (166.6, -45.8)],
    # Ilhas
    [(-5.5, 50.2), (1, 51), (1.5, 52.8), (-1.5, 55), (-2, 57.5), (-5, 58.5), (-5.5, 56), (-3, 54), (-5, 52)],
    [(-10, 51.7), (-6.3, 52.2), (-6, 55), (-9.5, 54.3)],
    [(130.5, 31.3), (132, 33.5), (136, 33.6), (140.5, 35.5), (141.8, 39.5), (145, 43.5), (142, 45.4), (140, 42.5),
     (139.8, 39.5), (136.5, 37), (131, 34.5), (129.7, 33)],
    [(142, 46), (143.5, 49.5), (143, 54), (142, 53.5), (142, 49)],
    [(120.3, 18.3), (122.2, 18.4), (121.8, 14), (125.5, 11.5), (126.3, 7), (124, 6.3), (122.3, 8), (122.5, 11.5),
     (120, 14.5)],
    [(95.3, 5.6), (98.5, 3.5), (103.5, -.8), (106, -3), (105.8, -5.9), (102.3, -4), (98.7, 1.5)],
    [(105.2, -6.8), (108.5, -6.7), (114.5, -7.6), (114.4, -8.7), (108, -7.8)],
    [(109, 1.5), (111.5, 2.5), (115, 5), (117, 7), (119, 5), (117.8, 1), (116, -3.9), (110.3, -2.9)],
    [(119.5, -5.5), (119, -2.5), (120.8, 1.3), (125, 1.5), (121, -1), (123, -4.5), (121, -3)],
    [(131, -.8), (134.5, -3), (138, -1.7), (145, -4.3), (147.5, -6), (150.5, -10.5), (146, -8.5), (143, -9),
     (138.5, -8), (137.8, -5.3), (133, -4)],
    [(49.3, -12), (50.3, -15.5), (47, -25), (44, -25), (43.5, -21.5), (44.5, -16.3)],
    [(80, 9.7), (81.8, 7.5), (80.5, 6), (79.8, 7.5)],
    [(-84.8, 21.9), (-82, 23.1), (-77, 21.5), (-74.2, 20.2), (-77.5, 19.9), (-78.5, 21.5)],
    [(-74.4, 18.4), (-73, 19.9), (-68.4, 18.7), (-71.5, 17.8)],
    [(52, 71), (56, 73.5), (68, 77), (60, 75.5), (57, 71)],
    [(12, 79), (20, 80), (25, 79.5), (17, 76.7)],
]
CASPIO = [(47, 45), (51, 47), (53, 45), (51, 43), (53.5, 40.5), (53.8, 37), (50, 37.3), (49, 40.5), (47.5, 43)]


def _n(v):
    """Número curto para o SVG: até duas casas, sem zeros sobrando."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _dentro(poligono, x, y):
    ok = False
    for (x1, y1), (x2, y2) in zip(poligono, poligono[1:] + poligono[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            ok = not ok
    return ok


def _em_terra(lon, lat):
    # Antártida, por faixas de latitude
    if lat <= -78:
        return True
    if lat <= -74:
        return -30 < lon < 165 or -150 < lon < -60
    if lat <= -69:
        return -12 < lon < 165 or -75 < lon < -61
    return any(_dentro(p, lon, lat) for p in TERRA) and not _dentro(CASPIO, lon, lat)


def _volta(lon):
    """Fração da volta em que a longitude começa: 0 e .5 são as bordas, .25 é a frente."""
    return ((lon - FRENTE + 90) % 360) / 360


def _terra(c, raio, ponto):
    meridianos = []
    for i in range(360 // PASSO):
        lon, d = -180 + i * PASSO, ""
        for lat in range(-84, 85, PASSO):
            cos = math.cos(math.radians(lat))
            # perto dos polos os meridianos se juntam: fica 1 a cada 2, depois 1 a cada 4
            salto = 1 if cos > .62 else 2 if cos > .32 else 4
            # o .01 evita que um ponto caia exatamente em cima de um contorno
            if i % salto == 0 and _em_terra(lon + .01, lat + .01):
                d += f"M{raio * cos:.1f} {-raio * math.sin(math.radians(lat)):.1f}h.01"
        if d:
            inicio = _volta(lon)
            meridianos.append(
                f'<path class="mer" vector-effect="non-scaling-stroke" '
                f'transform="scale({_n(math.sin(math.radians(lon - FRENTE)))} 1)" '
                f'stroke-opacity="{1 if inicio < .5 else .1}" style="animation-delay:{_n(-inicio * VOLTA)}s" d="{d}"/>')
    return (f'<g transform="rotate({EIXO})" fill="none" stroke="{c["primaria"]}" stroke-width="{ponto}" '
            f'stroke-linecap="round">{"".join(meridianos)}</g>')


def _capital(c, fonte, capital, raio, k, destaque):
    """Ponto e nome de uma capital, que acompanham o meridiano dela."""
    nome, lon, lat = capital
    inicio = _volta(lon)
    amplitude = raio * math.cos(math.radians(lat))
    tam = (19 if destaque else 17) * k
    larg = fonte.largura(nome, tam)
    if destaque:
        anel = f'r="{_n(7 * k)}" fill="none" stroke="{c["destaque"]}" stroke-width="{_n(2 * k)}"'
        marca = (f'<circle class="anel" {anel}/><circle class="anel depois" {anel}/>'
                 f'<circle r="{_n(5.5 * k)}" fill="{c["destaque"]}" stroke="{c["superficie"]}" '
                 f'stroke-width="{_n(1.5 * k)}"/>'
                 f'<rect x="{_n(12 * k)}" y="{_n(-14 * k)}" width="{_n(larg + 18 * k)}" height="{_n(28 * k)}" '
                 f'rx="{_n(14 * k)}" fill="{c["superficie"]}" stroke="{c["destaque"]}" stroke-width="1.2"/>')
        x = 21 * k
    else:
        marca = (f'<rect x="{_n(7 * k)}" y="{_n(-11.5 * k)}" width="{_n(larg + 12 * k)}" height="{_n(23 * k)}" '
                 f'rx="{_n(11.5 * k)}" fill="{c["superficie"]}" fill-opacity=".86"/>'
                 f'<circle r="{_n(4.2 * k)}" fill="{c["texto"]}" stroke="{c["superficie"]}" '
                 f'stroke-width="{_n(1.6 * k)}"/>')
        x = 13 * k
    return (f'<g transform="rotate({EIXO})"><g class="cap" style="--a:{_n(amplitude)}px;'
            f'animation-delay:{_n(-inicio * VOLTA)}s;opacity:{1 if .05 < inicio < .45 else 0};'
            f'transform:translateX({_n(amplitude * math.sin(math.radians(lon - FRENTE)))}px)">'
            f'<g transform="translate(0 {_n(-raio * math.sin(math.radians(lat)))}) rotate({-EIXO})">'
            f'{marca}{fonte.texto(nome, x, tam * .345, tam, c["texto"])}</g></g></g>')


def _satelite(c, k):
    d = c["destaque"]
    return (f'<g transform="rotate(-24) scale({_n(k)})"><path d="M-9 0H9" stroke="{d}" stroke-width="2"/>'
            f'<g fill="{c["superficie"]}" stroke="{d}" stroke-width="1.8">'
            f'<rect x="-24" y="-5.5" width="15" height="11" rx="1.5"/>'
            f'<rect x="9" y="-5.5" width="15" height="11" rx="1.5"/></g>'
            f'<path d="M-16.5 -5.5V5.5M16.5 -5.5V5.5" stroke="{d}" stroke-width="1.4"/>'
            f'<rect x="-6" y="-7.5" width="12" height="15" rx="2.5" fill="{d}"/></g>')


def _orbita(nome, a, b, giro, dur, inicio, sentido=1, passos=36):
    """Elipse de semieixos a e b. Na primeira metade da volta o satélite passa na frente do globo.

    Devolve (arco da frente, arco de trás, css parado, animação). O satélite é desenhado
    duas vezes, atrás e na frente do globo, e só uma delas aparece por vez.
    """
    ang = math.radians(giro)

    def pos(volta):
        x, y = a * math.cos(2 * math.pi * volta) * sentido, b * math.sin(2 * math.pi * volta)
        return x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang)

    def mover(volta):
        x, y = pos(volta)
        return f"transform:translate({_n(x)}px,{_n(y)}px)"

    def arco(ini):
        return "M" + "L".join(f"{_n(x)} {_n(y)}" for x, y in (pos(ini + i / 80) for i in range(41)))

    quadros = "".join(f"{_n(100 * i / passos)}%{{{mover(i / passos)}}}" for i in range(passos + 1))
    tempo = f"{_n(dur)}s {{}} {_n(-inicio * dur)}s infinite"
    css = f".{nome}{{{mover(inicio)}}}.{nome}-{'tras' if inicio < .5 else 'frente'}{{opacity:0}}"
    anim = (f"@keyframes {nome}{{{quadros}}}.{nome}{{animation:{nome} {tempo.format('linear')}}}"
            f".{nome}-frente{{animation:frente {tempo.format('step-end')}}}"
            f".{nome}-tras{{animation:tras {tempo.format('step-end')}}}")
    return arco(0), arco(.5), css, anim


def globo(c, fonte, cx, cy, capitais, raio=122, k=1.0, ponto=2.6):
    """capitais: [(nome, longitude, latitude)], a primeira em destaque. k: escala dos nomes e satélites."""
    pri, dest = c["primaria"], c["destaque"]
    orbitas = {"s1": _orbita("s1", raio * 1.82, raio * .5, -20, 14, .9),
               "s2": _orbita("s2", raio * 1.5, raio * .7, 40, 19, .95, sentido=-1)}
    linha = f'fill="none" stroke="{pri}" stroke-width="1.3" stroke-dasharray="2 7" stroke-linecap="round"'
    sat = _satelite(c, k)
    sinal = "".join(f'<circle class="sinal{extra}" r="{_n(14 * k)}" fill="none" stroke="{dest}" stroke-width="1.6"/>'
                    for extra in ("", " depois"))
    corpo = [
        f'<radialGradient id="halo"><stop offset=".62" stop-color="{pri}" stop-opacity=".2"/>'
        f'<stop offset="1" stop-color="{pri}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="esfera" cx=".34" cy=".28" r=".85"><stop offset="0" stop-color="{pri}" stop-opacity=".2"/>'
        f'<stop offset="1" stop-color="{pri}" stop-opacity=".02"/></radialGradient>'
        f'<g transform="translate({cx} {cy})"><circle r="{_n(raio * 1.42)}" fill="url(#halo)"/>']
    # de trás para a frente: linhas e satélites de trás, globo, linhas e satélites da frente, nomes
    corpo += [f'<path d="{tras}" {linha} opacity=".45"/>' for _, tras, _, _ in orbitas.values()]
    corpo += [f'<g class="{o}-tras"><g class="{o}">{sat}</g></g>' for o in orbitas]
    corpo += [f'<circle r="{raio + 3}" fill="{c["fundo"]}"/><circle r="{raio + 3}" fill="url(#esfera)" '
              f'stroke="{pri}" stroke-opacity=".55" stroke-width="1.6"/>', _terra(c, raio, ponto)]
    corpo += [f'<path d="{frente}" {linha}/>' for frente, _, _, _ in orbitas.values()]
    corpo += [f'<g class="{o}-frente"><g class="{o}">{sinal}{sat}</g></g>' for o in orbitas]
    corpo += [_capital(c, fonte, cap, raio, k, False) for cap in capitais[1:]]
    corpo.append(_capital(c, fonte, capitais[0], raio, k, True))
    corpo.append("</g>")

    css = ".anel,.sinal{opacity:0}" + "".join(o[2] for o in orbitas.values())
    anim = (
        "@keyframes mer{0%,100%{transform:scaleX(-1)}50%{transform:scaleX(1)}}"
        # opacidade do traço, e não do elemento: o navegador não precisa de uma camada por meridiano
        "@keyframes mer-luz{0%,50%,100%{stroke-opacity:.3}7%,43%{stroke-opacity:1}50.1%,99.9%{stroke-opacity:.1}}"
        f".mer{{animation:mer {VOLTA}s {SENO} infinite,mer-luz {VOLTA}s linear infinite}}"
        "@keyframes cap{0%,100%{transform:translateX(calc(var(--a)*-1))}50%{transform:translateX(var(--a))}}"
        "@keyframes cap-luz{0%,5%{opacity:0}9%,41%{opacity:1}45%,100%{opacity:0}}"
        f".cap{{animation:cap {VOLTA}s {SENO} infinite,cap-luz {VOLTA}s linear infinite}}"
        "@keyframes anel{0%{opacity:.9;transform:scale(.7)}80%,100%{opacity:0;transform:scale(3.2)}}"
        "@keyframes sinal{0%{opacity:.8;transform:scale(.6)}75%,100%{opacity:0;transform:scale(2.3)}}"
        ".anel{animation:anel 2.4s ease-out infinite}.sinal{animation:sinal 2.4s ease-out infinite}"
        ".depois{animation-delay:1.2s}"
        "@keyframes frente{0%{opacity:1}50%,100%{opacity:0}}@keyframes tras{0%{opacity:0}50%,100%{opacity:1}}"
        + "".join(o[3] for o in orbitas.values()))
    return "".join(corpo), css, anim
