# Artigo do Starmind

Duas versões do artigo "Um milhão de satélites no céu noturno".

| Pasta | Conteúdo | Situação |
|---|---|---|
| `pt/` | Versão consolidada em português, no formato ABNT: `starmind-artigo-pt.pdf` (49 páginas, gerado por `gerar_pdf_abnt.py`), `starmind-artigo-pt.md` e `starmind-artigo-pt.html` (exportações do documento) e `figuras/` | Consolidada em 28/11/2026 e revista em 29/11/2026 com os itens 1 a 12 da revisão por três avaliadores (luz que atravessa o painel, camada 4, teste da luz espalhada, comparações e descrição do modelo) e, no mesmo dia, com a correção do módulo da luz espalhada dos satélites, que passou a incluir o espalhamento múltiplo e a luz refletida pelo solo: todas as análises foram refeitas, e as tabelas, os gráficos, as imagens do céu e os números do texto, trocados. Revista em 30/11/2026 após a leitura do autor: saiu a vista de órbita (antiga Seção 2.7 e Figura 5, com renumeração das figuras e das seções seguintes), a introdução passou a dizer o que cada trabalho de 2026 inclui no modelo, a Seção 2.1 e as limitações passaram a dizer que as posições dos satélites são sorteadas, a Seção 2.8 cita este repositório, e os gráficos das Figuras 8 e 11 ganharam uma cor e um traço por série. No mesmo dia o PDF passou a ser gerado nesta pasta, no formato da ABNT e com as fórmulas desenhadas (a exportação em PDF do Claude Docs imprimia o código LaTeX). As correções de conteúdo entram primeiro nesta versão, no Claude Docs, e depois na versão em inglês. |
| `en/` | Cópia de trabalho em inglês, encurtada, em LaTeX, no estilo do Open Journal of Astrophysics | Revista em 29/11/2026 com os itens 1 a 17 da revisão por três avaliadores e com a correção do módulo da luz espalhada (tabelas, gráficos, imagens e números refeitos), e em 30/11/2026 com as mudanças da leitura do autor que se aplicam a ela (introdução, posições sorteadas e disponibilidade dos dados): compila sem erros (`starmind.pdf`, 21 páginas; `starmind.bbl` incluído para o arXiv). Ainda não revisada pelo autor. |

A versão em português continua editável no Claude Docs; os arquivos `.md` e `.html` de `pt/` são a exportação do dia do fechamento e não são editados à mão.

## Onde depositar (plano de 09/12/2026)

Ordem: primeiro os dados, depois o preprint, depois a revisão por pares.

| Passo | Onde | O que vai | Situação |
|---|---|---|---|
| 1 | [Zenodo](https://zenodo.org), pela integração com o GitHub | O repositório inteiro (simulação, análises, resultados e manuscrito), com DOI | `.zenodo.json` e `CITATION.cff` prontos. Falta ligar o repositório no Zenodo e criar uma versão (release) no GitHub. O DOI entra depois na seção de disponibilidade dos dados do artigo. |
| 2 | [arXiv](https://arxiv.org), categoria `astro-ph.IM`, com cruzamento em `astro-ph.EP` | Versão em inglês (`en/`: `.tex`, `.bbl`, `.cls` e figuras) | Compila com **pdfLaTeX**, o motor do arXiv (ver "pdfLaTeX e o arXiv" abaixo). Falta o **endosso** de alguém que já publica na categoria, exigido no primeiro envio sem e-mail de instituição de pesquisa, e conferir o PDF que o próprio arXiv gerar antes de anunciar. |
| 3 | [Open Journal of Astrophysics](https://astro.theoj.org) (opcional, para revisão por pares) | O mesmo artigo do arXiv | Acesso aberto e sem taxa. A submissão é feita a partir do artigo já postado no arXiv, e o manuscrito já usa a classe do periódico. |

Se o endosso do arXiv travar:

- **SciELO Preprints:** aceita a versão em português (`pt/starmind-artigo-pt.pdf`, em ABNT) e não exige endosso.
- **ESS Open Archive (AGU) ou OSF Preprints:** preprints em inglês, sem endosso.
- **RNAAS (Research Notes of the AAS):** só para uma nota curta (cerca de 1.000 palavras) com o resultado principal, não para o artigo inteiro.

O README e os metadados do Zenodo já declaram o uso de IA sob a responsabilidade do autor. Na hora de enviar, conferir a política atual do arXiv e do periódico sobre isso.

## Versão em português (`pt/`)

| Arquivo | Conteúdo |
|---|---|
| `starmind-artigo-pt.md`, `starmind-artigo-pt.html` | Exportações do documento do Claude Docs, em Markdown e em HTML |
| `figuras/imagem-<id>.jpg` | As 11 imagens do documento, pelo identificador que aparece no HTML (`<img src="blob/<id>">`) |
| `figuras/grafico-<id>.png` | Capturas dos 6 gráficos e diagramas do documento (`<figure data-embed="node/<id>">`) |
| `gerar_pdf_abnt.py` | Monta o PDF no formato da ABNT a partir do HTML e das figuras e imprime com o Microsoft Edge; as regras aplicadas estão no começo do roteiro |
| `starmind-artigo-pt.pdf` | Resultado da última execução |

Para atualizar depois de mexer no documento: exportar de novo o Markdown e o HTML, baixar as imagens trocadas, capturar de novo os gráficos alterados e rodar `python gerar_pdf_abnt.py`. O roteiro converte as fórmulas do LaTeX para MathML e para se encontrar um comando que não conhece, uma imagem sem arquivo ou um bloco fora do previsto. As imagens `imagem-4d97a570-347d.jpg` e `imagem-c9cdd357-2605.jpg` são as imagens oficiais da SpaceX da Figura 2 (licença CC BY-NC).

Limites conhecidos do PDF: sem hifenização; os símbolos de uma letra no texto corrido (S, E, n, i) ficam em redondo, e só os que têm índice (T_s, m_lim) saem em itálico; um quadro que passa de uma página repete o cabeçalho, sem as palavras "continua" e "conclusão".

## Versão em inglês (`en/`)

| Arquivo | Conteúdo |
|---|---|
| `starmind.tex` | Arquivo principal: título, resumo, agradecimentos (com a declaração de uso de IA), disponibilidade dos dados |
| `sec1_intro.tex` a `sec6_conclusions.tex` | Seções |
| `app_assumptions.tex`, `app_tables.tex` | Apêndices A (premissas) e B (tabelas completas) |
| `refs.bib` | 32 referências, com as listas completas de autores |
| `openjournal.cls` | Classe do periódico (licença LPPL), tirada do código-fonte de um artigo publicado por ele no arXiv |
| `figuras/` | 4 gráficos em PDF e 7 imagens em JPG, com os roteiros que os geram |
| `conferir.py`, `conferir_numeros.py` | Conferências que não dependem do LaTeX |
| `starmind.pdf` | Resultado da última compilação |

### Compilar

Com pdfLaTeX, o motor do arXiv. O MiKTeX está instalado em `C:\Users\Pedro\AppData\Local\Programs\MiKTeX\miktex\bin\x64` e baixa os pacotes que faltam na primeira vez. Compilar sempre numa cópia da pasta, para não deixar arquivos intermediários aqui.

O MiKTeX não tem o `revtex4-1`, que a classe pede e que o arXiv tem. Sem ele, a classe usa o `revtex4` antigo, que ignora o `letterpaper` e sai em A4, com outra paginação. Para ter a mesma diagramação do arXiv, copiar para a cópia da pasta os quatro arquivos do `revtex4-1` que o Tectonic guarda no cache dele (são do TeX Live): `revtex4-1.cls`, `aps4-1.rtx`, `aps10pt4-1.rtx` e `revsymb4-1.sty`, em `C:\Users\Pedro\AppData\Local\TectonicProject\Tectonic\cache\bundles\data\<código>\`. O log tem de mostrar `Document Class: revtex4-1`. O `starmind.pdf` desta pasta saiu desse caminho: pdfLaTeX com o `revtex4-1`, papel Carta.

```
pdflatex starmind
pdflatex starmind
pdflatex starmind
```

Assim o `starmind.bbl` que já está na pasta é usado como está, como o arXiv faz. Só depois de mexer em `refs.bib` ou nas citações é preciso rodar `bibtex starmind` entre o primeiro e o segundo `pdflatex` e guardar o novo `starmind.bbl`.

Também compila com o Tectonic, instalado em `C:\Users\Pedro\AppData\Local\Programs\tectonic` (motor XeTeX; ele roda o BibTeX sozinho), e no Overleaf (enviar a pasta `en/` inteira e definir `starmind.tex` como arquivo principal):

```
cd artigo/en
C:\Users\Pedro\AppData\Local\Programs\tectonic\tectonic.exe starmind.tex
```

#### pdfLaTeX e o arXiv: nada de pacote `array` nem de `>{...}` nas colunas

Até 09/12/2026 o artigo só tinha sido compilado com o Tectonic. No primeiro teste com pdfLaTeX (MiKTeX 25.12, pdfTeX 4.23, pacote `array` v2.6n) a compilação parou em `! Extra \or.` na primeira tabela.

- **Causa:** o `openjournal.cls` carrega o REVTeX, que troca o código de tabelas do LaTeX por uma versão própria, escrita para o pacote `array` antigo. Com o LaTeX atual, o REVTeX avisa "Unrecognized array package", e qualquer `tabular`, até uma só com colunas `p{...}`, quebra enquanto `\usepackage{array}` estiver carregado. Voltar o `array` para as versões 2.5 ou 2.4 (`\usepackage{array}[=v2.5]`) e carregá-lo antes da classe não resolveu. O Tectonic não acusava o erro porque usa um LaTeX anterior a essas mudanças.
- **Correção:** o `array` saiu do preâmbulo. As colunas de texto são `p{...}` simples, e cada célula delas começa com `\RaggedR`, que alinha à esquerda e recua as linhas seguintes da célula, como antes. O `\RaggedR` ganhou `\let\\\tabularnewline`, que é o que o `\arraybackslash` do pacote `array` fazia. Em tabela nova, seguir o mesmo padrão.
- **Resultado:** compila com pdfLaTeX e com o Tectonic, em 21 páginas e sem citação ou referência indefinida. As tabelas foram comparadas com o PDF anterior e mantêm o mesmo alinhamento. `conferir.py` e `conferir_numeros.py` passam sem erros.
- **Versão do REVTeX:** a classe pede o `revtex4-1` e, se não o encontra, usa o `revtex4`. O artigo compila com pdfLaTeX nos três: `revtex4-1` (o do arXiv, copiado do cache do Tectonic), `revtex4` e `revtex4-2`. Ainda assim, convém conferir o PDF que o próprio arXiv gerar.

#### Papel e títulos isolados no pé da coluna

- **Papel:** o MiKTeX usa A4 por padrão, e o TeX Live e o Tectonic usam Carta. O `letterpaper` no `\documentclass` fixa o tamanho Carta, que é o que o arXiv usa.
- **Títulos:** depois de cada título de seção, a classe põe `\penalty\ApjSectionpenalty`, com valor 0. Isso permite quebrar a coluna logo depois do título. Na primeira compilação em A4, três títulos ficaram sozinhos no pé da coluna: 2.1, 4.2 e REFERENCES. O preâmbulo do `starmind.tex` passou a definir `\ApjSectionpenalty` como 10000, o que proíbe essa quebra em todos os títulos (`\section`, `\subsection` e os com asterisco, REFERENCES inclusive). Testado com `revtex4-1` em Carta e com `revtex4` em A4: nenhum título isolado.

A classe do periódico puxa o bloco do autor para cima do título quando o título ocupa duas linhas (o código-fonte de um artigo já publicado mostra a mesma sobreposição). O preâmbulo de `starmind.tex` corrige o espaçamento.

### Conferir sem compilar

```
python conferir.py            chaves, ambientes, colunas das tabelas, rótulos, citações e figuras
python conferir_numeros.py    cada número do texto em inglês tem de existir na versão em português
```

### Refazer as figuras

```
cd artigo/en/figuras
python gerar_graficos.py      gráficos (matplotlib), a partir de Starmind/analise/resultados
python gerar_imagens.py       imagens do céu, pela própria simulação (Edge sem interface, como os roteiros de análise)
```

`fig_model.jpg` (modelo do AI1) vem da cena da teleobjetiva e ainda não tem roteiro nesta pasta.

Depois de compilar com `--keep-intermediates`, guardar o `starmind.bbl` (o arXiv precisa dele) e apagar os outros arquivos intermediários.

## O que mudou da versão em português para a em inglês

O texto em inglês é mais curto que o original. Nenhum número foi alterado: `conferir_numeros.py` compara cada número do inglês com o português.

| Parte da versão em português | Na versão em inglês |
|---|---|
| Figura 1 (etapas do cálculo) | retirada; o primeiro parágrafo dos Métodos descreve as etapas |
| Figura 2 (imagens oficiais da SpaceX) | retirada: a licença das imagens (CC BY-NC) não é compatível com a licença CC BY do periódico; o texto descreve o satélite e cita a página |
| Seção 2.3 e Figura 4 (sombra da Terra) | dois parágrafos, sem a figura |
| Seção 2.5 (superfície e relevo) | uma frase na seção do observador |
| Seção 2.8 (uso de IA e código) | Agradecimentos e Disponibilidade dos dados, como o periódico pede |
| Figuras 9 e 10 (meia-noite e amanhecer) | retiradas; os números ficaram no texto |
| Tabelas 5 e 6 (grade de latitudes) | Apêndice B; as Figuras 11 e 12 ficaram no texto |
| Tabelas 12 a 15 (sensibilidade) | uma tabela-resumo no texto; a tabela da constelação e os casos restantes no Apêndice B |
| Seção 5.3 (limitações, nove alíneas) | quatro parágrafos |
| Quadro 2 (premissas) | Apêndice A, sem a linha do tamanho dos pontos na imagem |
| Referências com "et al." | listas completas de autores, conferidas no Crossref e no arXiv |
