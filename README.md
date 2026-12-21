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

Estudante de **Engenharia de Redes de Comunicação** na **Universidade de Brasília (UnB)**, com os 2 primeiros semestres concluídos.
Ainda estou explorando as áreas do curso, de redes e telecomunicações a desenvolvimento de software, e aprendendo na prática.

- 🎯 Buscando: estágio em redes ou desenvolvimento
- 📡 Em andamento: [mini-tcpdump + ping em C](https://github.com/arthurlima1407/mini-tcpdump-c), um analisador de pacotes de rede escrito do zero
- 📍 Brasília, DF

<p align="center">
  <a href="#agora">Agora&nbsp;/&nbsp;Now</a> ·
  <a href="#projetos">Projetos&nbsp;/&nbsp;Projects</a> ·
  <a href="#tecnologias">Tecnologias&nbsp;/&nbsp;Tech&nbsp;stack</a> ·
  <a href="#estudos">Estudos&nbsp;/&nbsp;Studies</a> ·
  <a href="#estatisticas">Estatísticas&nbsp;/&nbsp;Stats</a> ·
  <a href="#contato">Contato&nbsp;/&nbsp;Contact</a>
</p>

---

<a id="agora"></a>
### 📍 Agora · Now

<!-- Cards gerados por brand/conteudo.py (lista CARDS). -->
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-1-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-1-claro.svg" width="264" alt="Estudando Engenharia de Redes de Comunicação na UnB, 2 de 10 semestres concluídos (cursando) / Studying Network Engineering at UnB, 2 of 10 semesters done (in progress)"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-2-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-2-claro.svg" width="264" alt="Busco estágio em redes ou desenvolvimento (disponível) / Seeking an internship in networking or software (available)"></picture>
  <a href="https://github.com/arthurlima1407/mini-tcpdump-c"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-3-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/agora/card-3-claro.svg" width="264" alt="mini-tcpdump + ping em C, analisador de pacotes de rede (em andamento) / mini-tcpdump + ping in C, a network packet analyzer (in progress)"></picture></a>
</p>

---

<a id="projetos"></a>
### 🚧 Em andamento · In progress

#### 📡 mini-tcpdump + ping em C · em andamento

<a href="https://github.com/arthurlima1407/mini-tcpdump-c"><picture><source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/mini-tcpdump-celular-escuro.svg"><source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/mini-tcpdump-celular-claro.svg"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/mini-tcpdump-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/projetos/mini-tcpdump-claro.svg" width="100%" alt="Trechos da saída do mini-tcpdump ao ler uma captura .pcap: Ethernet, little-endian, uma linha por pacote com horário e tamanho, e o total de 43 pacotes e 25.091 bytes / mini-tcpdump output excerpt reading a .pcap capture: one line per packet with time and size, 43 packets and 25,091 bytes in total"></picture></a>

Estou escrevendo do zero, em C11 e sem `libpcap`, um analisador de pacotes no estilo do `tcpdump` e um `ping` próprio para Linux. É um projeto de estudo: quero aprender como os pacotes são organizados byte a byte e como o Linux os entrega a um programa.

- **Pronto (M0):** a tabela hash que vai guardar as estatísticas. No stress test, 100 mil operações aleatórias bateram com um modelo de busca linear, sem nenhuma divergência.
- **Agora (M1):** leitura de arquivos `.pcap`. O programa já lista os pacotes de uma captura, com horário e tamanho, nas duas ordens de bytes. Ele recusa arquivos inválidos e avisa em qual pacote uma captura cortada parou.
- **A seguir:** Ethernet e IPv4. Depois vêm TCP, UDP, ICMP e ARP, a captura ao vivo e o `ping`.

Início: dez. 2026 · [Roteiro completo](https://github.com/arthurlima1407/mini-tcpdump-c#roteiro)

<em>Work in progress: a tcpdump-style packet analyzer and a ping tool for Linux, being written from scratch in C11, without libpcap. Done: the hash table for traffic statistics, stress-tested with 100,000 random operations, and a .pcap reader that lists each packet with its time and size. Next: Ethernet and IPv4.</em>

`C` `Linux` `Redes` · [Repositório](https://github.com/arthurlima1407/mini-tcpdump-c)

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
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/uso-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/uso-claro.svg" alt="Uso / I use: C++, Git"></picture>
</p>
<p align="center"><b>Aprendendo · Learning</b></p>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/aprendendo-escuro.svg"><img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/tecnologias/aprendendo-claro.svg" alt="Aprendendo / Learning: C, Linux"></picture>
</p>

---

<a id="estudos"></a>
### 🎓 Painel de estudos · Study dashboard

<!-- ESTUDOS:INICIO -->
<!-- Gerado por .github/scripts/painel.py a partir do estudos.yml. Não edite aqui: edite o estudos.yml. -->

<p align="center">
  <picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/estudos/painel-celular-escuro.svg">
    <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/estudos/painel-celular-claro.svg">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/estudos/painel-desktop-escuro.svg">
    <img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/main/assets/estudos/painel-desktop-claro.svg" width="100%" alt="Painel de estudos de Engenharia de Redes de Comunicação na UnB: 48 de 182 créditos concluídos (26%), por semestre / Study dashboard: 48 of 182 credits done (26%)">
  </picture>
</p>

<details>
<summary><b>Disciplinas por semestre · Courses by semester</b> — 48/182 créditos (26%)</summary>

**1º semestre · Semester 1** · 20/20 créditos

- ✅ Cálculo 1 <sub>`MAT0025` · 6 cr · concluída / done · <em>Calculus 1</em></sub>
- ✅ Computação para Engenharia <sub>`ENE0334` · 4 cr · concluída / done · <em>Computing for Engineering</em></sub>
- ✅ Física 1 <sub>`IFD0171` · 4 cr · concluída / done · <em>Physics 1</em></sub>
- ✅ Ciências do Ambiente <sub>`ECL0014` · 2 cr · concluída / done · <em>Environmental Sciences</em></sub>
- ✅ Física 1 Experimental <sub>`IFD0173` · 2 cr · concluída / done · <em>Physics 1 Lab</em></sub>
- ✅ Introdução à Engenharia de Redes de Comunicação <sub>`ENE0454` · 2 cr · concluída / done · <em>Introduction to Network Engineering</em></sub>

**2º semestre · Semester 2** · 28/28 créditos

- ✅ Probabilidade e Estatística <sub>`EST0023` · 4 cr · concluída / done · <em>Probability and Statistics</em></sub>
- ✅ Cálculo 2 <sub>`MAT0026` · 6 cr · concluída / done · <em>Calculus 2</em></sub>
- ✅ Sistemas Digitais <sub>`ENE0039` · 4 cr · concluída / done · <em>Digital Systems</em></sub>
- ✅ Laboratório de Sistemas Digitais <sub>`ENE0040` · 2 cr · concluída / done · <em>Digital Systems Lab</em></sub>
- ✅ Física 2 <sub>`IFD0175` · 4 cr · concluída / done · <em>Physics 2</em></sub>
- ✅ Algoritmos e Estrutura de Dados <sub>`ENE0013` · 4 cr · concluída / done · <em>Algorithms and Data Structures</em></sub>
- ✅ Vigilância Epidemiológica Participativa <sub>`DSC0172` · 2 cr · concluída / done · módulo livre · <em>Participatory Epidemiological Surveillance</em></sub>
- ✅ Monitoria em Cálculo 1 <sub>`MAT0373` · 2 cr · concluída / done · módulo livre · <em>Teaching Assistant in Calculus 1</em></sub>

**3º semestre · Semester 3** · 0/24 créditos

- 🟢 Cálculo 3 <sub>`MAT0027` · 6 cr · disponível / available · <em>Calculus 3</em></sub>
- 🟢 Introdução à Álgebra Linear <sub>`MAT0031` · 4 cr · disponível / available · <em>Introduction to Linear Algebra</em></sub>
- 🟢 Fundamentos de Redes <sub>`ENE0274` · 4 cr · disponível / available · <em>Networking Fundamentals</em></sub>
- 🟢 Sistemas Microprocessados <sub>`ENE0056` · 4 cr · disponível / available · <em>Microprocessor Systems</em></sub>
- 🟢 Laboratório de Sistemas Microprocessados <sub>`ENE0440` · 2 cr · disponível / available · <em>Microprocessor Systems Lab</em></sub>
- 🟢 Projeto Integrador de Fundamentos <sub>`ENE0450` · 4 cr · disponível / available · <em>Fundamentals Capstone Project</em></sub>

**4º semestre · Semester 4** · 0/24 créditos

- 🔒 Introdução aos Circuitos Elétricos <sub>`ENE0066` · 2 cr · bloqueada / locked · <em>Introduction to Electric Circuits</em></sub>
- 🔒 Sinais e Sistemas em Tempo Contínuo <sub>`ENE0067` · 4 cr · bloqueada / locked · <em>Continuous-Time Signals and Systems</em></sub>
- 🔒 Eletromagnetismo 1 <sub>`ENE0177` · 4 cr · bloqueada / locked · <em>Electromagnetism 1</em></sub>
- 🟢 Física 2 Experimental <sub>`IFD0177` · 4 cr · disponível / available · <em>Physics 2 Lab</em></sub>
- 🔒 Fundamentos de Redes 2 <sub>`ENE0015` · 4 cr · bloqueada / locked · <em>Networking Fundamentals 2</em></sub>
- 🔒 Sistemas Operacionais de Redes <sub>`ENE0091` · 4 cr · bloqueada / locked · <em>Network Operating Systems</em></sub>
- 🟢 Impactos Sociais da Tecnologia <sub>`FTD0018` · 2 cr · disponível / available · <em>Social Impacts of Technology</em></sub>

**5º semestre · Semester 5** · 0/16 créditos

- 🔒 Circuitos Elétricos <sub>`ENE0304` · 4 cr · bloqueada / locked · <em>Electric Circuits</em></sub>
- 🔒 Laboratório de Circuitos Elétricos <sub>`ENE0282` · 2 cr · bloqueada / locked · <em>Electric Circuits Lab</em></sub>
- 🔒 Laboratório de Redes <sub>`ENE0011` · 2 cr · bloqueada / locked · <em>Networking Lab</em></sub>
- 🔒 Protocolos de Transporte e Roteamento <sub>`ENE0025` · 4 cr · bloqueada / locked · <em>Transport and Routing Protocols</em></sub>
- 🔒 Sinais e Sistemas em Tempo Discreto <sub>`ENE0068` · 4 cr · bloqueada / locked · <em>Discrete-Time Signals and Systems</em></sub>

**6º semestre · Semester 6** · 0/20 créditos

- 🔒 Eletrônica <sub>`ENE0045` · 4 cr · bloqueada / locked · <em>Electronics</em></sub>
- 🔒 Laboratório de Eletrônica <sub>`ENE0046` · 2 cr · bloqueada / locked · <em>Electronics Lab</em></sub>
- 🔒 Laboratório de Princípios de Comunicação <sub>`ENE0295` · 2 cr · bloqueada / locked · <em>Communication Principles Lab</em></sub>
- 🔒 Princípios de Comunicação <sub>`ENE0306` · 4 cr · bloqueada / locked · <em>Communication Principles</em></sub>
- 🔒 Projeto Integrador em Redes de Comunicação <sub>`ENE0456` · 4 cr · bloqueada / locked · <em>Network Engineering Capstone Project</em></sub>
- 🔒 Atividade de Extensão 1 <sub>`FTD0019` · 4 cr · bloqueada / locked · <em>Community Outreach 1</em></sub>

**7º semestre · Semester 7** · 0/12 créditos

- 🟢 Introdução à Economia <sub>`ECO0019` · 4 cr · disponível / available · <em>Introduction to Economics</em></sub>
- 🔒 Redes Locais <sub>`ENE0352` · 4 cr · bloqueada / locked · <em>Local Area Networks</em></sub>
- 🔒 Avaliação de Desempenho de Redes e Sistemas <sub>`ENE0017` · 4 cr · bloqueada / locked · <em>Network and System Performance Evaluation</em></sub>

**8º semestre · Semester 8** · 0/16 créditos

- 🟢 Noções de Direito <sub>`FDD0155` · 4 cr · disponível / available · <em>Introduction to Law</em></sub>
- 🔒 Gerência de Redes e Sistemas <sub>`ENE0016` · 4 cr · bloqueada / locked · <em>Network and Systems Management</em></sub>
- 🔒 Segurança de Redes <sub>`ENE0090` · 4 cr · bloqueada / locked · <em>Network Security</em></sub>
- 🔒 Atividade de Extensão 2 <sub>`FTD0020` · 4 cr · bloqueada / locked · <em>Community Outreach 2</em></sub>

**9º semestre · Semester 9** · 0/13 créditos

- 🔒 Projeto Final de Graduação 1 <sub>`ENE0358` · 2 cr · bloqueada / locked · <em>Capstone Thesis 1</em></sub>
- 🟢 Estágio Supervisionado em Engenharia de Redes de Comunicação <sub>`ENE0453` · 11 cr · disponível / available · <em>Supervised Internship in Network Engineering</em></sub>

**10º semestre · Semester 10** · 0/9 créditos

- 🔒 Atividade de Extensão 3 <sub>`ENE0457` · 2 cr · bloqueada / locked · <em>Community Outreach 3</em></sub>
- 🔒 Projeto Final de Graduação 2 <sub>`ENE0458` · 7 cr · bloqueada / locked · <em>Capstone Thesis 2</em></sub>

</details>

<sub>✅ concluída / done · 🔄 cursando / in progress · 🟢 disponível / available · 🔒 bloqueada / locked<br>Dados de 20/12/2026 · gerado automaticamente a partir do <a href="estudos.yml">estudos.yml</a> / auto-generated from estudos.yml</sub>

<!-- ESTUDOS:FIM -->

---

<a id="estatisticas"></a>
### 📊 Estatísticas · Stats

<!-- Painel gerado pelo workflow estatisticas.yml (.github/scripts/estatisticas.py) a cada 6 h,
     com o GITHUB_TOKEN e as cores do brand/tokens.json. Publicado no branch saida-estatisticas. -->
<p align="center">
  <picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/saida-estatisticas/estatisticas-celular-escuro.svg">
    <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/saida-estatisticas/estatisticas-celular-claro.svg">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/saida-estatisticas/estatisticas-desktop-escuro.svg">
    <img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/saida-estatisticas/estatisticas-desktop-claro.svg" width="100%" alt="Estatísticas do GitHub: contribuições no último ano, sequência atual e maior sequência, commits, pull requests, repositórios públicos e linguagens por tamanho de código / GitHub stats: contributions in the last year, streaks, commits, pull requests, public repositories and languages by code size">
  </picture>
</p>

<!-- Cobrinha gerada pelo workflow cobrinha.yml (Platane/snk) todo dia, nas cores da identidade.
     Publicada no branch saida-cobrinha. -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/saida-cobrinha/cobrinha-escuro.svg">
    <img src="https://raw.githubusercontent.com/arthurlima1407/arthurlima1407/saida-cobrinha/cobrinha-claro.svg" width="100%" alt="Cobrinha percorrendo e comendo o gráfico de contribuições do último ano / Snake eating the contribution graph of the last year">
  </picture>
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
