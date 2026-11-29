# Artigo do Starmind

Duas versões do artigo "Um milhão de satélites no céu noturno".

| Pasta | Conteúdo | Situação |
|---|---|---|
| `pt/` | Versão consolidada em português, no formato ABNT: `starmind-artigo-pt.pdf` (61 páginas) e `starmind-artigo-pt.md` | Consolidada em 28/11/2026 e revista em 29/11/2026 com os itens 1 a 12 da revisão por três avaliadores (luz que atravessa o painel, camada 4, teste da luz espalhada, comparações e descrição do modelo) e, no mesmo dia, com a correção do módulo da luz espalhada dos satélites, que passou a incluir o espalhamento múltiplo e a luz refletida pelo solo: todas as análises foram refeitas, e as tabelas, os gráficos, as imagens do céu e os números do texto, trocados. As correções de conteúdo entram primeiro nesta versão, no Claude Docs, e depois na versão em inglês. |
| `en/` | Cópia de trabalho em inglês, encurtada, em LaTeX, no estilo do Open Journal of Astrophysics | Revista em 29/11/2026 com os itens 1 a 17 da revisão por três avaliadores e com a correção do módulo da luz espalhada (tabelas, gráficos, imagens e números refeitos): compila sem erros (`starmind.pdf`, 21 páginas; `starmind.bbl` incluído para o arXiv). Ainda não revisada pelo autor. |

A versão em português continua editável no Claude Docs; os arquivos de `pt/` são a exportação do dia do fechamento.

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

Com o Tectonic, instalado em `C:\Users\Pedro\AppData\Local\Programs\tectonic` (ele baixa os pacotes LaTeX na primeira vez e roda o BibTeX sozinho):

```
cd Starmind/artigo/en
C:\Users\Pedro\AppData\Local\Programs\tectonic\tectonic.exe starmind.tex
```

Com MiKTeX ou TeX Live: `pdflatex starmind`, `bibtex starmind` e `pdflatex starmind` duas vezes. Também funciona no Overleaf: enviar a pasta `en/` inteira e definir `starmind.tex` como arquivo principal.

O arXiv compila com pdfLaTeX, e o Tectonic usa outro motor (XeTeX); a compilação com pdfLaTeX ainda não foi testada.

A classe do periódico puxa o bloco do autor para cima do título quando o título ocupa duas linhas (o código-fonte de um artigo já publicado mostra a mesma sobreposição). O preâmbulo de `starmind.tex` corrige o espaçamento.

### Conferir sem compilar

```
python conferir.py            chaves, ambientes, colunas das tabelas, rótulos, citações e figuras
python conferir_numeros.py    cada número do texto em inglês tem de existir na versão em português
```

### Refazer as figuras

```
cd Starmind/artigo/en/figuras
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
| Seção 2.7 e Figura 5 (vista de órbita) | retiradas: a vista de órbita não entra nas contagens |
| Seção 2.9 (uso de IA e código) | Agradecimentos e Disponibilidade dos dados, como o periódico pede |
| Figuras 10 e 11 (meia-noite e amanhecer) | retiradas; os números ficaram no texto |
| Tabelas 5 e 6 (grade de latitudes) | Apêndice B; as Figuras 12 e 13 ficaram no texto |
| Tabelas 12 a 15 (sensibilidade) | uma tabela-resumo no texto; a tabela da constelação e os casos restantes no Apêndice B |
| Seção 5.3 (limitações, nove alíneas) | quatro parágrafos |
| Quadro 2 (premissas) | Apêndice A, sem a linha do tamanho dos pontos na imagem |
| Referências com "et al." | listas completas de autores, conferidas no Crossref e no arXiv |
