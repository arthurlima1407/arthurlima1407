<!-- Banner da identidade Topologia (brand/tokens.json). Gerado por brand/gerar.py;
     para mudar texto ou cores, edite o script ou os tokens e rode de novo. -->
<p align="center">
  <picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/banner-celular-escuro.svg">
    <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/banner-celular-claro.svg">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/banner-desktop-escuro.svg">
    <img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/banner-desktop-claro.svg" width="100%" alt="Arthur Lima. Engenharia de Redes de Comunicação na UnB, Brasília, DF. Buscando estágio em redes ou desenvolvimento / Network Engineering student at UnB, seeking an internship">
  </picture>
</p>

## Olá, eu sou o Arthur 👋

<p align="center">
  <picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/digitando-celular-escuro.svg">
    <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/digitando-celular-claro.svg">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/digitando-escuro.svg">
    <img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/digitando-claro.svg" width="600" alt="Engenharia de Redes de Comunicação · UnB · Network Engineering student at UnB · C++, estruturas de dados, métodos numéricos · Buscando estágio em redes ou desenvolvimento">
  </picture>
</p>

Estudante do 2º semestre de **Engenharia de Redes de Comunicação** na **Universidade de Brasília (UnB)**.
Ainda estou explorando as áreas do curso, de redes e telecomunicações a desenvolvimento de software, e aprendendo na prática.

- 🎯 Buscando: estágio em redes ou desenvolvimento
- 📍 Brasília, DF

<p align="center">
  <a href="#agora">Agora&nbsp;/&nbsp;Now</a> ·
  <a href="#projetos">Projetos&nbsp;/&nbsp;Projects</a> ·
  <a href="#tecnologias">Tecnologias&nbsp;/&nbsp;Tech&nbsp;stack</a> ·
  <a href="#contato">Contato&nbsp;/&nbsp;Contact</a>
</p>

---

<a id="agora"></a>
### 📍 Agora · Now

<!-- Cards gerados por brand/conteudo.py (lista CARDS). -->
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-1-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-1-claro.svg" width="264" alt="Estudando Engenharia de Redes de Comunicação na UnB, 2º semestre (cursando) / Studying Network Engineering at UnB, 2nd semester (in progress)"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-2-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-2-claro.svg" width="264" alt="Busco estágio em redes ou desenvolvimento (disponível) / Seeking an internship in networking or software (available)"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-3-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-3-claro.svg" width="264" alt="Aberto a novos projetos / Open to new projects"></picture>
</p>

---

<a id="projetos"></a>
### 📂 Projetos acadêmicos · Academic projects

<!-- Capturas geradas por brand/conteudo.py com as saídas reais dos programas. -->

#### 🏥 Triagem PS · concluído

<a href="https://github.com/arthurlima1407/ProjComp"><picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/triagem-celular-escuro.svg"><source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/triagem-celular-claro.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/triagem-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/triagem-claro.svg" width="100%" alt="Saída do benchmark da Triagem PS: com 10.000 pacientes, a busca linear leva 24.008,6 ns e a tabela hash 14,0 ns, 1.714 vezes mais rápida / Triage PS benchmark output: with 10,000 patients, linear search takes 24,008.6 ns and the hash table 14.0 ns, 1,714x faster"></picture></a>

Sistema de triagem de pronto-socorro em linha de comando, com classificação de risco pelo Protocolo de Manchester, filas de atendimento, histórico por paciente e consulta por período.
Minha parte: uma **tabela hash genérica implementada do zero** que indexa pacientes por CPF, a validação do cadastro, a persistência em arquivo, a integração dos módulos e um **benchmark**: com 10.000 pacientes, cada busca leva cerca de 24 µs na busca linear e 14 ns na tabela hash, aproximadamente **1.700 vezes mais rápida**.
Projeto em grupo · Algoritmos e Estruturas de Dados · ago.–nov. 2026

<em>ER triage system in C++. My part: a generic hash table built from scratch (about 1,700x faster than linear search with 10,000 patients), input validation, file persistence, module integration and the benchmark. Group project.</em>

`C++` `Estruturas de dados` · [Repositório](https://github.com/arthurlima1407/ProjComp)

#### 🧮 Calculadora de Cálculo 1 e 2 · concluído

<a href="https://github.com/arthurlima1407/Calculadora-C1-C2"><picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/calculadora-celular-escuro.svg"><source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/calculadora-celular-claro.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/calculadora-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/calculadora-claro.svg" width="100%" alt="Saídas da Calculadora de Cálculo 1 e 2: pontos críticos de x³ − 3x (máximo em x = −1, mínimo em x = 1), integral de sin(x²) de 0 a 1 igual a 0,31026830 por série de Taylor e conferida por Simpson, e a série de 1/x^1,5 convergindo / Calculus calculator output: critical points, a Taylor series integral checked with Simpson's rule, and a convergent series"></picture></a>

Calculadora de terminal com **parser de expressões próprio** (algoritmo Shunting-yard), derivação e integração simbólicas, séries de Taylor, testes de convergência, pontos críticos e métodos numéricos (Newton-Raphson, Simpson, Euler).
Minha parte: sou o autor do projeto e fiz a revisão de nov. 2026, com 12 correções e a nova integração por série de Taylor.
Projeto final de Computação para Engenharia · jun. 2026 · revisado e publicado em nov. 2026

<em>Terminal calculator in C++ with its own expression parser, symbolic differentiation and integration, Taylor series and numerical methods. Final project for Computing for Engineering.</em>

`C++` `Métodos numéricos` · [Repositório](https://github.com/arthurlima1407/Calculadora-C1-C2)

---

<a id="tecnologias"></a>
### 🛠️ Tecnologias · Tech stack

<!-- Chips gerados por brand/conteudo.py (listas USO e APRENDENDO). -->
<p align="center"><b>Uso · I use</b></p>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/uso-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/uso-claro.svg" alt="Uso / I use: C++, Python, Git"></picture>
</p>
<p align="center"><b>Aprendendo · Learning</b></p>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/aprendendo-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/aprendendo-claro.svg" alt="Aprendendo / Learning: C, Linux"></picture>
</p>

---

<a id="contato"></a>
### 📬 Contato · Contact

<p align="center">
  Quer conversar sobre redes, um projeto ou uma vaga de estágio? É só chamar.<br>
  <em>Want to talk about networking, a project or an internship? Just reach out.</em>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/arthur-lima07/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/contato/linkedin-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/contato/linkedin-claro.svg" alt="LinkedIn: in/arthur-lima07"></picture></a>
  <a href="mailto:arthurlima020207@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/contato/email-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/contato/email-claro.svg" alt="E-mail: arthurlima020207@gmail.com"></picture></a>
  <a href="https://www.instagram.com/limetaxd/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/contato/instagram-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/contato/instagram-claro.svg" alt="Instagram: @limetaxd"></picture></a>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/rodape-celular-escuro.svg">
    <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/rodape-celular-claro.svg">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/rodape-desktop-escuro.svg">
    <img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/banner/rodape-desktop-claro.svg" width="100%" alt="Obrigado pela visita / Thanks for visiting">
  </picture>
</p>
