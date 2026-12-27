# Manutenção do perfil

Guia para atualizar cada parte do README sem quebrar o visual. Tudo que é imagem é um SVG gerado por script a partir de dados fáceis de editar. Ninguém desenha nada à mão.

## Mapa rápido

| Parte do perfil | Onde editar | Como regenerar |
|---|---|---|
| Banner, texto digitando e rodapé | `brand/gerar.py` (constantes no topo) | `python brand/gerar.py` |
| Cards "Agora", capturas dos projetos, tecnologias e contato | `brand/conteudo.py` (listas no topo) | `python brand/conteudo.py` |
| Painel de estudos e lista de disciplinas | `estudos.yml` | sozinho, pelo workflow `painel-estudos` |
| Estatísticas | nada a editar; o `.gitattributes` tira os scripts Python deste repositório da contagem de linguagens | sozinho, a cada 6 h (workflow `estatisticas`) |
| Cobrinha | cores em `.github/workflows/cobrinha.yml`; trajeto e moldura em `.github/scripts/moldura_cobrinha.py` | sozinho, todo dia (workflow `cobrinha`) |
| Cores e fontes | `brand/tokens.json` | rode os dois scripts de `brand/` |
| Textos corridos (apresentação, descrição dos projetos) | `README.md` direto | não precisa |

## Antes de começar (uma vez)

Os scripts precisam de Python 3.12 e de duas bibliotecas. Rode na raiz do repositório:

```powershell
pip install -r .github/scripts/requirements.txt
```

Rode os scripts sempre **da raiz do repositório**, porque o `conteudo.py` e o `painel.py` importam funções do `gerar.py`.

## Atualizar o status de uma disciplina

1. No `estudos.yml`, troque o `status` da disciplina. Os valores possíveis são `concluida`, `cursando`, `disponivel` e `bloqueada`.
2. Atualize a data em `atualizado`.
3. Faça o commit e o push no `main`.

O workflow `painel-estudos` regenera o painel e a lista do README e faz um commit sozinho. Não edite o trecho entre `<!-- ESTUDOS:INICIO -->` e `<!-- ESTUDOS:FIM -->` no README: ele é sobrescrito.

> Para incluir um semestre novo, copie o bloco de um `- numero:` e mude o número e as disciplinas. O painel se ajusta sozinho ao número de semestres.

> Exemplo: no começo do semestre, marque as matérias em que se matriculou como `cursando`. Quando for aprovado, troque para `concluida` e veja no PPC quais matérias ela libera, para passá-las de `bloqueada` para `disponivel`.

Se a mudança for por um PR, rode `python .github/scripts/painel.py` antes e commite o resultado. No PR o workflow só confere se o painel está em dia; ele não commita.

## Trocar um card de "Agora"

1. Em `brand/conteudo.py`, edite a lista `CARDS`. Cada card tem:
   - `rotulo`: a linha pequena de cima, em português · inglês;
   - `titulo`: duas linhas curtas (até uns 22 caracteres cada);
   - `sub`: a linha de baixo;
   - `selo`: o texto do selo;
   - `cor`: `primaria` (verde) ou `destaque` (laranja, para chamar atenção);
   - `alt`: a descrição completa para leitores de tela, em português / inglês.
2. Rode `python brand/conteudo.py`.
3. Faça o commit dos SVGs em `assets/agora/` junto com o `conteudo.py`.

Ao terminar um semestre, por exemplo, mude o `sub` e o `alt` do primeiro card. No README, atualize o `alt` do card e a frase da apresentação que diz quantos semestres você concluiu.

Se a fonte não tiver algum caractere (um emoji, por exemplo), o script para com um erro dizendo qual é. Troque o caractere por outro.

## Adicionar um projeto

1. **Captura.** Em `brand/conteudo.py`, crie um dicionário igual ao `CALCULADORA`:
   - `titulo`: o título da janela do terminal;
   - `linhas`: pares `(estilo, texto)`. Os estilos são `cmd` (comando), `com` (comentário), `out` (saída) e `hl` (linha em destaque);
   - `alt`: o que a captura mostra, com os números.

   Use só saídas reais do programa. Crie também uma versão `_CELULAR` mais curta, com no máximo uns 45 caracteres por linha.
2. Em `main()`, acrescente as duas linhas de saída, seguindo o padrão das outras:
   ```python
   saida[f"projetos/NOME-{tema}.svg"] = terminal(c, NOME)
   saida[f"projetos/NOME-celular-{tema}.svg"] = terminal(c, NOME_CELULAR, 420, 16, 26)
   ```
3. Rode `python brand/conteudo.py`.
4. No README, copie o bloco de um projeto existente, da linha `#### ...` até a linha do repositório. Depois troque:
   - os 4 endereços `projetos/...svg` do `<picture>`;
   - o link do repositório;
   - o `alt`;
   - o texto, a linha "Minha parte", a legenda em inglês e as tags.

## Mudar o banner, o texto digitando ou o rodapé

Em `brand/gerar.py`, as constantes do topo são:

- `NOME`, `CURSO`, `LINHA_PT` e `LINHA_EN`: o texto do banner;
- `CAPITAIS`: as cidades marcadas no globo do banner, com nome, longitude e latitude. A primeira fica em destaque;
- `DIGITANDO`: as 4 frases do desktop;
- `DIGITANDO_CELULAR`: as versões curtas do celular, com até uns 36 caracteres;
- `RODAPE_PT` e `RODAPE_EN`: o texto do rodapé.

Depois de editar, rode `python brand/gerar.py` e faça o commit de `assets/banner/`.

O globo é desenhado pelo `brand/globo.py`. Ao trocar uma capital, acompanhe uma volta inteira (26 s) nas versões de computador e de celular, porque nomes de cidades próximas podem se encostar. Estas trocas já foram testadas (longitude, latitude):
- Paris (2.4, 48.9) ou Roma (12.5, 41.9) no lugar de Londres;
- Pretória (28.2, -25.7), Luanda (13.2, -8.8) ou Maputo (32.6, -25.9) no lugar de Nairóbi;
- Seul (127.0, 37.6) no lugar de Tóquio.

A cidade do rodapé é desenhada pelo `brand/brasilia.py`, com uma função para cada prédio. A posição e o tamanho deles ficam em `rodape_desktop` e `rodape_celular`, no `gerar.py`.

Confira o resultado abrindo os SVGs no navegador. As animações só rodam quando o sistema não pede movimento reduzido. Sem animação, cada imagem mostra o estado final completo.

## Rodar os workflows à mão

1. Abra a aba **Actions** do repositório.
2. Escolha o workflow na lateral: `estatisticas`, `cobrinha` ou `painel-estudos`.
3. Clique em **Run workflow**, deixe o branch `main` e confirme.

Cada execução leva menos de 30 segundos. As imagens novas podem demorar alguns minutos para aparecer no perfil, por causa do cache do GitHub.

Se um workflow falhar, o GitHub manda um e-mail. Abra a execução e veja o passo em vermelho. Os erros mais prováveis são:
- **API do GitHub fora do ar:** rode de novo mais tarde.
- **`estudos.yml` com erro de formatação:** confira a indentação e as chaves `{}` da linha que você mudou.

## Cobrinha e a moldura

O workflow `cobrinha` tem três passos:

1. O **Platane/snk** desenha a cobrinha a partir do gráfico de contribuições. As cores ficam na lista `outputs` do `.github/workflows/cobrinha.yml`:
   - `color_snake` é a cobrinha;
   - `color_dots` são 5 cores, da casa sem contribuição até a de mais contribuições.

   O `#` das cores vai escrito como `%23`.
2. O script `.github/scripts/moldura_cobrinha.py` corrige o trajeto e emoldura o SVG:
   - **Trajeto:** o snk começa e termina o ciclo numa linha acima do gráfico. O script troca cada trecho de fora por um desvio por dentro, com o mesmo número de passos, para os quadrados sumirem na hora certa. Se o espaço for pouco, a cobra pode passar por cima do próprio corpo por um instante. No fim, confere todos os passos de todos os segmentos.
   - **Moldura:** aumenta o `viewBox` para a margem ficar igual nos quatro lados e põe atrás um cartão com o fundo (`superficie`) e a borda (`borda`) do tema, lidos do `brand/tokens.json`. Assim a cobrinha fica no mesmo cartão do painel de estatísticas.

   O script só usa a biblioteca padrão do Python, então não precisa instalar nada. Para testar no seu computador, rode-o em cópias de SVGs do snk:
   ```powershell
   python .github/scripts/moldura_cobrinha.py cobrinha-claro.svg cobrinha-escuro.svg
   ```
   Ele altera os arquivos no lugar e espera a saída original do snk. Os SVGs do branch `saida-cobrinha` já passaram por ele: rodar de novo não muda o trajeto, mas soma outra moldura.

   Se a cobra ainda sair do gráfico, ou se o snk mudar o formato do SVG numa versão nova, o script para com erro. Nesse caso a imagem anterior continua no ar.
3. O resultado é publicado no branch `saida-cobrinha`. Num PR, o workflow só testa: a imagem do perfil muda depois do merge, na próxima execução.

Ao trocar as cores da identidade no `tokens.json`, a moldura acompanha sozinha. As cores da cobrinha e dos quadrados precisam ser trocadas à mão no `cobrinha.yml`.

## Onde ficam as imagens automáticas

- `saida-estatisticas` e `saida-cobrinha` são branches só de imagens, reescritos a cada execução. Não faça commits neles.
- O painel de estudos fica no próprio `main`, em `assets/estudos/`.

## Regras que mantêm o perfil bom

- **Toda imagem tem versão clara e escura.** As que mudam no celular têm também a versão `-celular`, escolhida pelo `<picture>`.
- **Todo `<img>` tem `alt`** descrevendo o conteúdo, não a aparência.
- **Contraste mínimo de 4,5:1** nos dois temas. As cores do `brand/tokens.json` já passam. Se mudar alguma, confira de novo.
- **Animação só dentro de `@media (prefers-reduced-motion: no-preference)`.**
- **Nada de imagem de serviço externo.** Os geradores ficam no repositório e rodam pelo GitHub Actions.
- **Actions fixadas por SHA**, com a versão num comentário. Para atualizar, pegue o SHA da nova tag no repositório da Action e troque os dois.
- **Os workflows usam só o `GITHUB_TOKEN`**, com permissão `contents: write`. Não crie token pessoal para eles.
