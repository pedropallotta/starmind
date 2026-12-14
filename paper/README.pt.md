# Artigo do Starmind

Versão em inglês: [README.md](README.md).

Duas versões do artigo "Um milhão de satélites no céu noturno".

| Pasta | Conteúdo | Situação |
|---|---|---|
| `pt/` | Versão consolidada em português, no formato ABNT: `starmind-paper-pt.pdf` (49 páginas, gerado por `make_pdf_abnt.py`), `starmind-paper-pt.md` e `starmind-paper-pt.html` (exportações do documento) e `figures/` | Consolidada em 28/11/2026 e revista em 29/11/2026 com os itens 1 a 12 da revisão por três avaliadores (luz que atravessa o painel, camada 4, teste da luz espalhada, comparações e descrição do modelo) e, no mesmo dia, com a correção do módulo da luz espalhada dos satélites, que passou a incluir o espalhamento múltiplo e a luz refletida pelo solo: todas as análises foram refeitas, e as tabelas, os gráficos, as imagens do céu e os números do texto, trocados. Revista em 30/11/2026 após a leitura do autor: saiu a vista de órbita (antiga Seção 2.7 e Figura 5, com renumeração das figuras e das seções seguintes), a introdução passou a dizer o que cada trabalho de 2026 inclui no modelo, a Seção 2.1 e as limitações passaram a dizer que as posições dos satélites são sorteadas, a Seção 2.8 cita este repositório, e os gráficos das Figuras 8 e 11 ganharam uma cor e um traço por série. No mesmo dia o PDF passou a ser gerado nesta pasta, no formato da ABNT e com as fórmulas desenhadas (a exportação em PDF do Claude Docs imprimia o código LaTeX). As correções de conteúdo entram primeiro nesta versão, no Claude Docs, e depois na versão em inglês. |
| `en/` | Cópia de trabalho em inglês, encurtada, em LaTeX, no estilo do Open Journal of Astrophysics | Revista em 29/11/2026 com os itens 1 a 17 da revisão por três avaliadores e com a correção do módulo da luz espalhada (tabelas, gráficos, imagens e números refeitos), e em 30/11/2026 com as mudanças da leitura do autor que se aplicam a ela (introdução, posições sorteadas e disponibilidade dos dados): compila sem erros (`starmind.pdf`, 21 páginas; `starmind.bbl` incluído para o arXiv). Lida pelo autor em 10/12/2026. |

A versão em português continua editável no Claude Docs; os arquivos `.md` e `.html` de `pt/` são a exportação do dia do fechamento e não são editados à mão.

## Onde depositar (plano de 09/12/2026)

Ordem: primeiro os dados, depois o preprint, depois a revisão por pares.

| Passo | Onde | O que vai | Situação |
|---|---|---|---|
| 1 | [Zenodo](https://zenodo.org), pela integração com o GitHub | O repositório inteiro (simulação, análises, resultados e manuscrito), com DOI | Feito em 10/12/2026: versão 1.0.0 arquivada, DOI 10.5281/zenodo.25068211 (todas as versões). O DOI está na seção de disponibilidade dos dados das duas versões do artigo. |
| 2 | [arXiv](https://arxiv.org), categoria `astro-ph.IM` | Versão em inglês (`en/`: `.tex`, `.bbl`, `.cls` e figuras) | Compila com **pdfLaTeX**, o motor do arXiv (ver "pdfLaTeX e o arXiv" abaixo); o pacote e os campos do formulário estão em "Pacote do arXiv" abaixo. Feito: endossado por Olivier Hainaut (ESO), enviado em 11/12/2026 e anunciado em 14/12/2026 como [arXiv:2612.18584](https://arxiv.org/abs/2612.18584), categoria principal `astro-ph.IM`, com listagem cruzada em `physics.soc-ph` acrescentada pelos moderadores; licença CC BY 4.0. |
| 3 | [Open Journal of Astrophysics](https://astro.theoj.org) (opcional, para revisão por pares) | O mesmo artigo do arXiv | Acesso aberto e sem taxa. A submissão é feita a partir do artigo já postado no arXiv, e o manuscrito já usa a classe do periódico. |

Se o endosso do arXiv travar:

- **SciELO Preprints:** aceita a versão em português (`pt/starmind-paper-pt.pdf`, em ABNT) e não exige endosso.
- **ESS Open Archive (AGU) ou OSF Preprints:** preprints em inglês, sem endosso.
- **RNAAS (Research Notes of the AAS):** só para uma nota curta (cerca de 1.000 palavras) com o resultado principal, não para o artigo inteiro.

O README, os metadados do Zenodo e os agradecimentos do artigo declaram o uso de IA sob a responsabilidade do autor, como o arXiv pede (conferido em 10/12/2026). Conferir a política do periódico antes de enviar a ele.

## Versão em português (`pt/`)

| Arquivo | Conteúdo |
|---|---|
| `starmind-paper-pt.md`, `starmind-paper-pt.html` | Exportações do documento do Claude Docs, em Markdown e em HTML |
| `figures/image-<id>.jpg` | As 11 imagens do documento, pelo identificador que aparece no HTML (`<img src="blob/<id>">`) |
| `figures/chart-<id>.png` | Capturas dos 6 gráficos e diagramas do documento (`<figure data-embed="node/<id>">`) |
| `make_pdf_abnt.py` | Monta o PDF no formato da ABNT a partir do HTML e das figuras e imprime com o Microsoft Edge; as regras aplicadas estão no começo do roteiro |
| `starmind-paper-pt.pdf` | Resultado da última execução |

Para atualizar depois de mexer no documento: exportar de novo o Markdown e o HTML, baixar as imagens trocadas, capturar de novo os gráficos alterados e rodar `python make_pdf_abnt.py`. O roteiro converte as fórmulas do LaTeX para MathML e para se encontrar um comando que não conhece, uma imagem sem arquivo ou um bloco fora do previsto. As imagens `image-4d97a570-347d.jpg` e `image-c9cdd357-2605.jpg` são as imagens oficiais da SpaceX da Figura 2 (licença CC BY-NC).

Limites conhecidos do PDF: sem hifenização; os símbolos de uma letra no texto corrido (S, E, n, i) ficam em redondo, e só os que têm índice (T_s, m_lim) saem em itálico; um quadro que passa de uma página repete o cabeçalho, sem as palavras "continua" e "conclusão".

## Versão em inglês (`en/`)

| Arquivo | Conteúdo |
|---|---|
| `starmind.tex` | Arquivo principal: título, resumo, agradecimentos (com a declaração de uso de IA), disponibilidade dos dados |
| `sec1_intro.tex` a `sec6_conclusions.tex` | Seções |
| `app_assumptions.tex`, `app_tables.tex` | Apêndices A (premissas) e B (tabelas completas) |
| `refs.bib` | 32 referências, com as listas completas de autores |
| `openjournal.cls` | Classe do periódico (licença LPPL), tirada do código-fonte de um artigo publicado por ele no arXiv |
| `figures/` | 4 gráficos em PDF e 7 imagens em JPG, com os roteiros que os geram |
| `check.py`, `check_numbers.py` | Conferências que não dependem do LaTeX |
| `starmind.pdf` | Resultado da última compilação |

### Compilar

Com pdfLaTeX, o motor do arXiv, de uma distribuição TeX Live ou MiKTeX. Compilar sempre numa cópia da pasta, para não deixar arquivos intermediários aqui.

A classe pede o `revtex4-1`, que o TeX Live (e o arXiv) tem e o MiKTeX não tem. Sem ele, a classe usa o `revtex4` antigo, que ignora o `letterpaper` e sai em A4, com outra paginação. No MiKTeX, para ter a mesma diagramação do arXiv, copiar para a cópia da pasta os quatro arquivos do `revtex4-1` do TeX Live: `revtex4-1.cls`, `aps4-1.rtx`, `aps10pt4-1.rtx` e `revsymb4-1.sty` (o Tectonic, que usa os arquivos do TeX Live, guarda esses arquivos no cache dele, em `TectonicProject\Tectonic\cache\bundles\data\` dentro da pasta de dados locais do usuário). O log tem de mostrar `Document Class: revtex4-1`. O `starmind.pdf` desta pasta saiu desse caminho: pdfLaTeX com o `revtex4-1`, papel Carta.

```
pdflatex starmind
pdflatex starmind
pdflatex starmind
```

Assim o `starmind.bbl` que já está na pasta é usado como está, como o arXiv faz. Só depois de mexer em `refs.bib` ou nas citações é preciso rodar `bibtex starmind` entre o primeiro e o segundo `pdflatex` e guardar o novo `starmind.bbl`.

Também compila com o Tectonic (motor XeTeX; ele roda o BibTeX sozinho) e no Overleaf (enviar a pasta `en/` inteira e definir `starmind.tex` como arquivo principal):

```
cd paper/en
tectonic starmind.tex
```

#### pdfLaTeX e o arXiv: nada de pacote `array` nem de `>{...}` nas colunas

Até 09/12/2026 o artigo só tinha sido compilado com o Tectonic. No primeiro teste com pdfLaTeX (MiKTeX 25.12, pdfTeX 4.23, pacote `array` v2.6n) a compilação parou em `! Extra \or.` na primeira tabela.

- **Causa:** o `openjournal.cls` carrega o REVTeX, que troca o código de tabelas do LaTeX por uma versão própria, escrita para o pacote `array` antigo. Com o LaTeX atual, o REVTeX avisa "Unrecognized array package", e qualquer `tabular`, até uma só com colunas `p{...}`, quebra enquanto `\usepackage{array}` estiver carregado. Voltar o `array` para as versões 2.5 ou 2.4 (`\usepackage{array}[=v2.5]`) e carregá-lo antes da classe não resolveu. O Tectonic não acusava o erro porque usa um LaTeX anterior a essas mudanças.
- **Correção:** o `array` saiu do preâmbulo. As colunas de texto são `p{...}` simples, e cada célula delas começa com `\RaggedR`, que alinha à esquerda e recua as linhas seguintes da célula, como antes. O `\RaggedR` ganhou `\let\\\tabularnewline`, que é o que o `\arraybackslash` do pacote `array` fazia. Em tabela nova, seguir o mesmo padrão.
- **Resultado:** compila com pdfLaTeX e com o Tectonic, em 21 páginas e sem citação ou referência indefinida. As tabelas foram comparadas com o PDF anterior e mantêm o mesmo alinhamento. `check.py` e `check_numbers.py` passam sem erros.
- **Versão do REVTeX:** a classe pede o `revtex4-1` e, se não o encontra, usa o `revtex4`. O artigo compila com pdfLaTeX nos três: `revtex4-1` (o do arXiv, copiado do cache do Tectonic), `revtex4` e `revtex4-2`. Ainda assim, convém conferir o PDF que o próprio arXiv gerar.

#### Papel e títulos isolados no pé da coluna

- **Papel:** o MiKTeX usa A4 por padrão, e o TeX Live e o Tectonic usam Carta. O `letterpaper` no `\documentclass` fixa o tamanho Carta, que é o que o arXiv usa.
- **Títulos:** depois de cada título de seção, a classe põe `\penalty\ApjSectionpenalty`, com valor 0. Isso permite quebrar a coluna logo depois do título. Na primeira compilação em A4, três títulos ficaram sozinhos no pé da coluna: 2.1, 4.2 e REFERENCES. O preâmbulo do `starmind.tex` passou a definir `\ApjSectionpenalty` como 10000, o que proíbe essa quebra em todos os títulos (`\section`, `\subsection` e os com asterisco, REFERENCES inclusive). Testado com `revtex4-1` em Carta e com `revtex4` em A4: nenhum título isolado.

A classe do periódico puxa o bloco do autor para cima do título quando o título ocupa duas linhas (o código-fonte de um artigo já publicado mostra a mesma sobreposição). O preâmbulo de `starmind.tex` corrige o espaçamento.

### Conferir sem compilar

```
python check.py            chaves, ambientes, colunas das tabelas, rótulos, citações e figuras
python check_numbers.py    cada número do texto em inglês tem de existir na versão em português
```

### Pacote do arXiv

```
python make_arxiv.py
```

Grava `dist/starmind-arxiv.tar.gz` (fora do controle de versão), o arquivo a enviar ao arXiv. Ele contém `starmind.tex`, os arquivos das seções e dos apêndices, `starmind.bbl` (o arXiv não roda o BibTeX; o nome tem de ser o mesmo do `.tex`), `openjournal.cls` (não está no TeX Live, por isso vai junto) e as 11 figuras em `figures/`. Roteiros, `refs.bib` e o PDF ficam de fora. Depois o roteiro abre o pacote numa pasta vazia e compila como o arXiv: pdfLaTeX três vezes, sem BibTeX. Ele para em qualquer erro, referência indefinida ou figura ausente, e guarda o resultado em `dist/starmind-arxiv-test.pdf`, para comparar com o PDF que o arXiv gerar. O MiKTeX não tem o `revtex4-1`: para o teste, aponte `REVTEX41_DIR` para uma pasta com `revtex4-1.cls`, `aps4-1.rtx`, `aps10pt4-1.rtx` e `revsymb4-1.sty` (o Tectonic os tem no cache). Esses arquivos não entram no pacote, porque o TeX Live do arXiv já os tem. `\pdfoutput=1` na primeira linha do `starmind.tex` faz o arXiv usar o pdfLaTeX.

Formulário de envio (regras conferidas em 10/12/2026 em info.arxiv.org):

| Campo | Valor |
|---|---|
| Categoria | `astro-ph.IM` (Instrumentation and Methods for Astrophysics). Sem cruzamento: `astro-ph.EP` trata de ciência planetária e do Sistema Solar, não de satélites artificiais nem do brilho do céu, e os moderadores retiram cruzamentos que julgam inadequados |
| Licença | CC BY 4.0, a mesma do manuscrito neste repositório. A escolha não pode ser mudada depois |
| Título | One million satellites in the night sky: a physical simulation of the naked-eye visibility of the Starmind constellation |
| Autor | Pedro Pallotta (Space Orbit, Brazil) |
| Resumo | o texto de `\begin{abstract}` do `starmind.tex`, como está (1.670 caracteres, sem LaTeX; o limite é 1.920) |
| Comentários | 21 pages, 8 figures, 12 tables. Simulation, code and data: https://doi.org/10.5281/zenodo.25068211 |
| DOI, referência de periódico | vazios: o DOI do Zenodo é dos dados, não do artigo |

- **Endosso:** o primeiro envio a uma categoria exige um. Comece o envio e escolha `astro-ph.IM`; o arXiv manda um e-mail com o link do pedido de endosso. Envie esse link a alguém que tenha publicado na categoria entre três meses e cinco anos atrás (o link "Which authors of this paper are endorsers?" nas páginas de resumo de artigos próximos mostra quem pode endossar). Escreva a uma pessoa por vez, não a várias ao mesmo tempo.
- **IA:** o arXiv pede que o autor informe o uso significativo de ferramentas de IA generativa, não as aceita como autoras e põe o autor como responsável por todo o conteúdo. A seção de agradecimentos do artigo faz isso. O arXiv também pode recusar envios "que precisem de revisão significativa"; a versão em inglês foi lida pelo autor em 10/12/2026.
- **Limites:** até dois envios novos por mês.
- Antes do anúncio, ler o PDF que o arXiv gerar (deve ser igual a `dist/starmind-arxiv-test.pdf`).

### Refazer as figuras

```
cd paper/en/figures
python make_charts.py      gráficos (matplotlib), a partir de Starmind/analysis/results
python make_images.py       imagens do céu, pela própria simulação (Edge sem interface, como os roteiros de análise)
python make_model.py        modelo do AI1 (fig_model.jpg), pela própria simulação
```

Os roteiros que usam a simulação precisam do que `analysis/common.py` pede (Microsoft Edge e o pacote `websockets`), de `numpy` e do Pillow 10 ou mais novo. Com o Pillow 9.5 no Python 3.12, as letras dos painéis saem como quadrados ou o Python trava.

`make_model.py` usa a cena "Órbita 2040, teleobjetiva" do vídeo (vizinho a 52 km, campo de 0,21°) e lê a luminância linear da forma 3D antes da composição do vídeo (`model_ai1.js`). O painel (a) é o brilho calculado, normalizado pelo pixel mais brilhante (o corpo), com gama 2,2. O painel (b) roda numa variante em que cada superfície emite o próprio albedo, normalizado pelo do radiador (0,8). Para acelerar, o roteiro deixa só essa cena na sequência do vídeo durante o preparo. O roteiro também imprime as razões citadas na legenda da figura: na geração de 09/12/2026, corpo/painel = 5,9 e painel/radiador = 52. A legenda diz "about 6" e "52" (até 09/12/2026 dizia 54, valor da figura anterior, feita sem roteiro).

Depois de compilar com `--keep-intermediates`, guardar o `starmind.bbl` (o arXiv precisa dele) e apagar os outros arquivos intermediários.

## O que mudou da versão em português para a em inglês

O texto em inglês é mais curto que o original. Nenhum número foi alterado: `check_numbers.py` compara cada número do inglês com o português.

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
