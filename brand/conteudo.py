"""Gera os SVGs de conteúdo do perfil na identidade Topologia.

Saída:
  assets/agora/card-{1,2,3}-{claro,escuro}.svg      cards da seção "Agora"
  assets/projetos/{mini-tcpdump,triagem,calculadora}[-celular]-{claro,escuro}.svg   capturas de terminal
  assets/tecnologias/{uso,aprendendo}-{claro,escuro}.svg     chips de tecnologias
  assets/contato/{linkedin,email,instagram}-{claro,escuro}.svg  selos de contato

Os textos das capturas são saídas reais dos programas (resultados_benchmark.txt
do ProjComp e exemplos do README da Calculadora-C1-C2). Para trocar um card,
uma tecnologia ou um selo, edite as listas abaixo e rode:

    python brand/conteudo.py      (requer: pip install fonttools)
"""
from pathlib import Path

from gerar import MONO, RAIZ, TITULO, TOKENS, fmt, movimento, svg

# --------------------------------------------------------------------------
# Conteúdo (só fatos confirmados)
# --------------------------------------------------------------------------
CARDS = [
    {
        "rotulo": "estudando · studying",
        "titulo": ["Engenharia de Redes", "de Comunicação"],
        "sub": "UnB · 2 de 10 semestres / 2 of 10",
        "selo": "Cursando · In progress",
        "cor": "primaria",
        "alt": "Estudando Engenharia de Redes de Comunicação na UnB, 2 de 10 semestres concluídos (cursando) / "
               "Studying Network Engineering at UnB, 2 of 10 semesters done (in progress)",
    },
    {
        "rotulo": "carreira · career",
        "titulo": ["Busco estágio em redes", "ou desenvolvimento"],
        "sub": "Internship: networking or software",
        "selo": "Disponível · Available",
        "cor": "destaque",
        "alt": "Busco estágio em redes ou desenvolvimento (disponível) / "
               "Seeking an internship in networking or software (available)",
    },
    {
        "rotulo": "projetos · projects",
        "titulo": ["mini-tcpdump", "+ ping em C"],
        "sub": "Network packet analyzer in C",
        "selo": "Em andamento · In progress",
        "cor": "primaria",
        "alt": "mini-tcpdump + ping em C, analisador de pacotes de rede (em andamento) / "
               "mini-tcpdump + ping in C, a network packet analyzer (in progress)",
    },
]

# (estilo, texto). Estilos: cmd (comando), com (comentário), out (saída), hl (destaque)
TRIAGEM = {
    "titulo": "ProjComp — benchmark da tabela hash",
    "linhas": [
        ("cmd", "make benchmark && ./benchmark"),
        ("out", ""),
        ("out", " EXPERIMENTO 3 - busca linear contra tabela hash"),
        ("com", " tempo medio de UMA busca de CPF existente, em nanossegundos"),
        ("out", ""),
        ("out", "pacientes        linear (ns)     hash (ns)   quantas vezes"),
        ("com", "----------------------------------------------------------"),
        ("out", "100                    140.1           9.6           14.6x"),
        ("out", "500                    728.6           9.9           73.7x"),
        ("out", "1000                  1695.4          10.1          167.9x"),
        ("out", "2000                  3893.3          10.9          357.4x"),
        ("out", "5000                 11305.8          11.4          992.4x"),
        ("hl",  "10000                24008.6          14.0         1714.4x"),
    ],
    "alt": "Saída do benchmark da Triagem PS: com 10.000 pacientes, a busca linear leva 24.008,6 ns "
           "e a tabela hash 14,0 ns, 1.714 vezes mais rápida / Triage PS benchmark output: with 10,000 "
           "patients, linear search takes 24,008.6 ns and the hash table 14.0 ns, 1,714x faster",
}

CALCULADORA = {
    "titulo": "Calculadora-C1-C2 — calculadora.exe",
    "linhas": [
        ("com", "# Pontos críticos de x^3 - 3x em [-3, 3]"),
        ("out", "x = -1.000000  | f(x) = 2.000000  → MÁXIMO local"),
        ("out", "x = 1.000000  | f(x) = -2.000000  → MÍNIMO local"),
        ("out", ""),
        ("com", "# Integral de sin(x^2) de 0 a 1, por série de Taylor"),
        ("out", "F(x) ≈ C + 0.333333x³ - 0.0238095x⁷ + 0.000757576x¹¹ - ..."),
        ("hl",  "∫[0, 1] f(x) dx ≈ 0.31026830  (termos até o grau 27)"),
        ("out", "Conferência pela Regra de Simpson: 0.31026830"),
        ("out", ""),
        ("com", "# Convergência da série de 1/x^1.5"),
        ("out", "Teste da razão: L = lim |a(n+1)/a(n)| ≈ 0.998128"),
        ("out", "Análise do decaimento: |a(n)| se comporta como 1/n^p, com p ≈ 1.500 > 1."),
        ("hl",  "→ A série CONVERGE."),
    ],
    "alt": "Saídas da Calculadora de Cálculo 1 e 2: pontos críticos de x³ − 3x (máximo em x = −1, mínimo "
           "em x = 1), integral de sin(x²) de 0 a 1 igual a 0,31026830 por série de Taylor e conferida por "
           "Simpson, e a série de 1/x^1,5 convergindo / Calculus calculator output: critical points, a Taylor "
           "series integral checked with Simpson's rule, and a convergent series",
}

MINITCPDUMP = {
    "titulo": "mini-tcpdump-c — M1: pacotes de um .pcap",
    "linhas": [
        ("com", "# Lê os pacotes de uma captura de rede, sem libpcap"),
        ("cmd", "./build/minidump samples/http.cap"),
        ("out", "magic:        d4 c3 b2 a1 -> little-endian, timestamps em microssegundos"),
        ("com", "..."),
        ("out", "linktype:     1 (Ethernet)"),
        ("out", ""),
        ("out", "    1  1084443427.311224  62 bytes"),
        ("out", "    2  1084443428.222534  62 bytes"),
        ("com", "..."),
        ("hl",  "43 pacotes, 25091 bytes capturados"),
    ],
    "alt": "Trechos da saída do mini-tcpdump ao ler uma captura .pcap: Ethernet, little-endian, uma linha por "
           "pacote com horário e tamanho, e o total de 43 pacotes e 25.091 bytes / mini-tcpdump output excerpt "
           "reading a .pcap capture: one line per packet with time and size, 43 packets and 25,091 bytes in total",
}

# Versões para celular: mesmos números, menos colunas, para caber com letra legível.
TRIAGEM_CELULAR = {
    "titulo": "benchmark · resumo",
    "linhas": [
        ("cmd", "./benchmark"),
        ("com", "busca linear x tabela hash (ns)"),
        ("out", ""),
        ("out", "pacientes    linear    hash"),
        ("out", "100           140.1     9.6"),
        ("out", "1000         1695.4    10.1"),
        ("out", "10000       24008.6    14.0"),
        ("hl",  "→ 1714.4x mais rápida"),
    ],
    "alt": TRIAGEM["alt"],
}

CALCULADORA_CELULAR = {
    "titulo": "calculadora · resumo",
    "linhas": [
        ("com", "# pontos críticos de x^3 - 3x"),
        ("out", "x = -1.000000  → MÁXIMO local"),
        ("out", "x = 1.000000  → MÍNIMO local"),
        ("out", ""),
        ("com", "# ∫ sin(x^2) de 0 a 1, por Taylor"),
        ("hl",  "∫[0, 1] f(x) dx ≈ 0.31026830"),
        ("out", "Simpson: 0.31026830"),
        ("out", ""),
        ("com", "# série de 1/x^1.5"),
        ("hl",  "→ A série CONVERGE."),
    ],
    "alt": CALCULADORA["alt"],
}

MINITCPDUMP_CELULAR = {
    "titulo": "mini-tcpdump · resumo",
    "linhas": [
        ("cmd", "./build/minidump http.cap"),
        ("com", "..."),
        ("out", "1  1084443427.311224  62 bytes"),
        ("out", "2  1084443428.222534  62 bytes"),
        ("com", "..."),
        ("hl",  "43 pacotes, 25091 bytes"),
    ],
    "alt": MINITCPDUMP["alt"],
}

USO = ["C++", "Git"]
APRENDENDO = ["C", "Linux"]

CONTATOS = {
    "linkedin": ("LinkedIn", "in/arthur-lima07"),
    "email": ("E-mail", "arthurlima020207@gmail.com"),
    "instagram": ("Instagram", "@limetaxd"),
}


# --------------------------------------------------------------------------
def mistura(hex1, hex2, t):
    """Cor sólida: hex1 misturado com hex2 na proporção t de hex2."""
    a = [int(hex1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def moldura(w, h, c, raio=14):
    return (f'<rect width="{w}" height="{h}" rx="{raio}" fill="{c["superficie"]}"/>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{raio - .5}" fill="none" '
            f'stroke="{c["borda"]}"/>')


def card(c, d):
    w, h = 264, 172
    cor = c[d["cor"]]
    fundo_selo = mistura(c["superficie"], cor, .14)
    larg_selo = MONO.largura(d["selo"], 12) + 40
    corpo = [moldura(w, h, c),
             f'<rect x="0" y="18" width="4" height="22" rx="2" fill="{cor}"/>',
             MONO.texto(d["rotulo"], 20, 34, 12, c["texto-suave"])]
    for i, linha in enumerate(d["titulo"]):
        corpo.append(TITULO.texto(linha, 20, 66 + i * 23, 18, c["texto"]))
    corpo += [TITULO.texto(d["sub"], 20, 122, 13, c["texto-suave"]),
              f'<rect x="20" y="136" width="{fmt(larg_selo)}" height="24" rx="12" fill="{fundo_selo}"/>',
              f'<circle class="pulso" cx="34" cy="148" r="7" fill="{cor}" fill-opacity=".35"/>',
              f'<circle cx="34" cy="148" r="3.5" fill="{cor}"/>',
              MONO.texto(d["selo"], 46, 152, 12, cor)]
    css = ".pulso{opacity:0;transform-box:fill-box;transform-origin:center}"
    anim = ("@keyframes pulso{0%{opacity:.9;transform:scale(.5)}80%,100%{opacity:0;transform:scale(1.6)}}"
            ".pulso{animation:pulso 2.4s ease-out infinite}")
    return svg(w, h, d["alt"], "Card da seção Agora.", "".join(corpo), css + movimento(anim))


def terminal(c, d, w=880, tam=15, passo=24):
    h = 64 + passo * len(d["linhas"]) + 14
    estilos = {"cmd": c["texto"], "com": c["texto-suave"], "out": c["texto"], "hl": c["primaria"]}
    corpo = [moldura(w, h, c, 12),
             f'<path d="M.5 40.5H{w - .5}" stroke="{c["borda"]}"/>']
    for i, cor in enumerate((c["destaque"], c["primaria"], c["texto-suave"])):
        corpo.append(f'<circle cx="{22 + i * 18}" cy="20" r="5.5" fill="{cor}"/>')
    corpo.append(MONO.texto(d["titulo"], w / 2, 25, 12.5, c["texto-suave"], "middle"))
    y = 72
    for estilo, texto in d["linhas"]:
        if estilo == "cmd":
            corpo.append(MONO.texto("$", 24, y, tam, c["primaria"]))
            corpo.append(MONO.texto(texto, 24 + MONO.largura("$ ", tam), y, tam, c["texto"]))
        elif estilo == "hl" and texto:
            largura = MONO.largura(texto, tam)
            corpo.append(f'<rect x="18" y="{y - 17}" width="{fmt(largura + 12)}" height="23" rx="4" '
                         f'fill="{mistura(c["superficie"], c["primaria"], .12)}"/>')
            corpo.append(MONO.texto(texto, 24, y, tam, estilos[estilo]))
        elif texto:
            corpo.append(MONO.texto(texto, 24, y, tam, estilos[estilo]))
        y += passo
    return svg(w, h, d["alt"], "Captura de terminal com a saída real do programa.", "".join(corpo), "")


def chips(c, nomes, aprendendo):
    tam, alt_chip, gap = 16, 40, 12
    largs = [TITULO.largura(n, tam) + 52 for n in nomes]
    w = sum(largs) + gap * (len(nomes) - 1) + 2
    corpo, x = [], 1
    for n, lw in zip(nomes, largs):
        traco = ' stroke-dasharray="5 4"' if aprendendo else ""
        corpo.append(f'<rect x="{fmt(x)}" y="1" width="{fmt(lw)}" height="{alt_chip}" rx="20" '
                     f'fill="{c["superficie"]}" stroke="{c["primaria"]}" stroke-width="1.5"{traco}/>')
        cor_no = c["destaque"] if aprendendo else c["primaria"]
        corpo.append(f'<circle cx="{fmt(x + 20)}" cy="21" r="5" fill="none" stroke="{cor_no}" stroke-width="2"/>')
        corpo.append(f'<circle cx="{fmt(x + 20)}" cy="21" r="2" fill="{cor_no}"/>')
        corpo.append(TITULO.texto(n, x + 34, 27, tam, c["texto"]))
        x += lw + gap
    grupo = "Aprendendo / Learning" if aprendendo else "Uso / I use"
    return svg(round(w), alt_chip + 2, f"{grupo}: {', '.join(nomes)}", "Tecnologias.",
               "".join(corpo), "")


def selo(c, nome, detalhe):
    tam = 14
    w = round(MONO.largura(detalhe, 12) + 40)
    w = max(w, round(TITULO.largura(nome, tam) + 40))
    h = 50
    corpo = (moldura(w, h, c, 10)
             + f'<circle cx="16" cy="18" r="3.5" fill="{c["primaria"]}"/>'
             + TITULO.texto(nome, 27, 23, tam, c["texto"])
             + MONO.texto(detalhe, 16, 40, 12, c["texto-suave"]))
    return svg(w, h, f"{nome}: {detalhe}", "Selo de contato.", corpo, "")


def main():
    saida = {}
    for tema, c in TOKENS["cores"].items():
        for i, d in enumerate(CARDS, 1):
            saida[f"agora/card-{i}-{tema}.svg"] = card(c, d)
        saida[f"projetos/triagem-{tema}.svg"] = terminal(c, TRIAGEM)
        saida[f"projetos/calculadora-{tema}.svg"] = terminal(c, CALCULADORA)
        saida[f"projetos/triagem-celular-{tema}.svg"] = terminal(c, TRIAGEM_CELULAR, 420, 16, 26)
        saida[f"projetos/calculadora-celular-{tema}.svg"] = terminal(c, CALCULADORA_CELULAR, 420, 16, 26)
        saida[f"projetos/mini-tcpdump-{tema}.svg"] = terminal(c, MINITCPDUMP)
        saida[f"projetos/mini-tcpdump-celular-{tema}.svg"] = terminal(c, MINITCPDUMP_CELULAR, 420, 16, 26)
        saida[f"tecnologias/uso-{tema}.svg"] = chips(c, USO, False)
        saida[f"tecnologias/aprendendo-{tema}.svg"] = chips(c, APRENDENDO, True)
        for chave, (nome, det) in CONTATOS.items():
            saida[f"contato/{chave}-{tema}.svg"] = selo(c, nome, det)
    for nome, conteudo in saida.items():
        destino = RAIZ / "assets" / nome
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(conteudo, encoding="utf-8")
        print(f"{nome:36} {len(conteudo.encode()) / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
