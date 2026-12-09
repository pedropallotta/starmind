# Análises do Starmind

Versão em inglês: [README.md](README.md).

Roteiros que produzem os números do artigo "Um milhão de satélites no céu noturno" a partir do `Starmind.html`, e os resultados da última execução. Servem para refazer as tabelas depois de qualquer mudança no modelo.

O `Starmind.html` não é alterado. Cada roteiro abre a simulação no Edge sem interface, pede as contagens e grava o resultado em `results/`.

## Requisitos

- Windows com Microsoft Edge e placa de vídeo com WebGL2.
- Python 3 com os pacotes `websockets` e `numpy` (`pip install websockets numpy`).

## Uso

Abra um terminal nesta pasta e rode o roteiro desejado, um por vez:

```
python reference.py
```

Dois roteiros ao mesmo tempo não funcionam: todos usam a mesma porta de depuração do Edge (9333).

## O que cada roteiro produz

| Roteiro | No artigo | Resultado | Tempo |
|---|---|---|---|
| `reference.py` | Tabela 3 (cenas), Tabela 8 (fundo do céu), Figura 8 (noite inteira), Seções 2.3 e 4.2 | `reference.json`, `night_2040.csv` | 2 min |
| `sky_off_zenith.py` | Seção 3.1 e três linhas da Tabela 15 (fundo do céu fora do zênite contra Koomen et al., 1952; contagem com o fundo 0,3, 0,6 e 0,8 magnitude mais claro abaixo de 30°) | `sky_off_zenith.json` | 5 min |
| `grid.py` | Tabela 5 e Figura 11 (quatro latitudes e três épocas do ano) | `grid.json`, `grid_latitudes.csv` | 3 min |
| `coverage.py` | Tabela 6, Figura 12 e Seção 4.4 (latitudes de 80° S a 80° N, longitudes, sorteios dos satélites, todos os planos às 18:00 ou às 06:00) | `coverage.json` | 8 min |
| `stars.py` | Tabela 9 (satélites e estrelas pelo mesmo critério) | `stars.json` | 30 s |
| `scenarios.py` | Tabela 10 (condições de Boley, Lawler e Rein) e Seção 5.2 (esfera e painel 20° fora do Sol) | `scenarios.json` | 4 min |
| `boley_difference.py` | Tabela 11 e Seção 4.7 (de onde vem a diferença para Boley, Lawler e Rein: extinção, camada 4 heliossíncrona, nós exatos, sombra cilíndrica) | `boley_difference.json` | 5 min |
| `planes.py` | Tabelas 4, 7 e 12, Figura 8 e Seções 4.1, 4.5 e 5.2.1 (três cenários de planos, camada 4, dispersão dos nós, contagem por camada, sorteio dos planos, corte fixo de magnitude) | `planes.json` | 15 min |
| `uncertainty.py` | Tabela 16 e Seção 5.2.5 (premissas variadas em conjunto: planos, camada 4 e três níveis de satélite e observador; corpo cúbico) | `uncertainty.json` | 9 min |
| `rear_side_and_shell4.py` | Seções 4.5, 5.2.1, 5.2.2 e 5.2.5; linhas de planos inteiros da Tabela 12, de painel translúcido da Tabela 13 e última coluna da Tabela 16 (luz que atravessa o painel; camada 4 em planos inteiros, de hora em hora; contagem por camada com o amanhecer de 2038) | `rear_side_and_shell4.json` | 12 min |
| `scattered_light.py` | Seção 3.3, Seção 5.1 e quatro linhas da Tabela 15 (teste do módulo da luz espalhada dos satélites: Lua cheia como fonte, contra o modelo completo da atmosfera e a fórmula de Krisciunas e Schaefer, 1991; a mesma fórmula aplicada ao mapa de luz direta dos satélites; satélite de Hainaut, 2026, com o Sol a −21°; contagens e estrelas com a luz espalhada multiplicada por 0,5, 1,5 e 2 e só com o espalhamento simples) | `scattered_light.json` | 25 min |
| `scattered_light_low.py` | Seção 3.3 (o mesmo teste com a Lua cheia a 20°, 15° e 12° de elevação e direções até 10°) | `scattered_light_low.json` | 2 min |
| `same_night.py` | Seção 4.1 (as populações de 2035, 2038 e 2040 contadas em 7 de agosto do seu ano, com a Lua apagada, no total e por camada) | `same_night.json` | 6 min |
| `sky_at_measurement_site.py` | Seção 3.1 (fundo do céu no zênite recalculado na altitude e na latitude de Paranal, sem poluição luminosa) | `sky_at_measurement_site.json` | 3 min |
| `scattering_convergence.py` | Seção 3.1 (zênite da Chapada com 64 a 2.304 direções na integral do espalhamento múltiplo) | `scattering_convergence.json` | 4 min |
| `hecht_limit.py` | Seção 5.2.4 e uma linha da Tabela 15 (Equação 6 com a constante do fundo do céu como Crumey, 2014, transcreve a fórmula de Hecht, 1947) | `hecht_limit.json` | 3 min |
| `crumey_limit.py` | Seção 5.2.4 e três linhas da Tabela 15 (limite do olho pelo modelo de Crumey, 2014, no lugar da Equação 6: curvas, cenas e estrelas) | `crumey_limit.json` | 5 min |
| `diffuse_brightness.py` | Seção 5.1 (luz direta dos satélites repartida pelo céu, a grandeza de Jangid et al., 2026, contra a luz espalhada na atmosfera, ao longo do anoitecer de 2040; AI1, esfera de 160 m² e satélite aproximado ao daqueles autores) | `diffuse_brightness.json` | 2 min |
| `sensitivity.py` | Tabelas 13, 14 e 15 (uma premissa alterada por vez) | `sensitivity.json` | 8 min |
| `shells.py` | Seção 4.4 (anoitecer e amanhecer, por camada orbital) | `shells.json` | 1 min |
| `starlink/validation.py` | Tabela 2 e Seção 3.2 (modelo de brilho contra fotometria do Starlink v1.5) | `starlink_validation.json` | 5 s |
| `starlink_materials.py` | Seção 5.2.2 e três linhas da Tabela 13 (AI1 com os albedos do Starlink v1.5) | `starlink_materials.json` | 2 min |
| `reflection_pointing.py` | Seções 5.2.2 e 5.2.3, duas linhas da Tabela 13 e seis da Tabela 14 (painel com a curva de laboratório; erro de apontamento por satélite) | `reflection_pointing.json` | 8 min |

## Validação com o Starlink v1.5

`starlink/validation.py` não usa o navegador: é um cálculo em Python (só `numpy`) que aplica a lei de reflexão do `Starmind.html` (função `satPhot`) a 1.173 observações publicadas de satélites Starlink v1.5.

- **Dados:** pasta `starlink/data/`, copiados do repositório público de Fankhauser, Tyson e Askari (2023), [satellite-optical-brightness](https://github.com/Forrest-Fankhauser/satellite-optical-brightness), sob licença MIT (arquivo `LICENSE-satellite-optical-brightness.txt`). O artigo deles é o do The Astronomical Journal, 166, 59.
- **Conferência da implementação:** o roteiro reproduz os três resultados que os autores publicam para os mesmos dados (esfera ajustada, modelo com curvas de laboratório e modelo de Phong ajustado). Se um desses números mudar, o erro está neste roteiro.
- **Se a lei de reflexão do `Starmind.html` mudar** (`satPhot`), as funções `placa_lambert`, `vidro` e `modelo_starmind` de `starlink/validation.py` têm de ser atualizadas à mão: elas são uma cópia das fórmulas, não uma leitura do HTML.

## Como as variantes são feitas

As variantes do modelo (outro albedo, outro apontamento, contagem por magnitude ou por camada) estão em `variants.py`. Cada uma troca um trecho de texto do `Starmind.html`, grava o resultado em `Starmind/_analysis_tmp.html`, roda e apaga o arquivo.

O trecho a trocar tem de existir exatamente uma vez. Se o `Starmind.html` mudar e o trecho deixar de existir, o roteiro para com a mensagem "Âncora encontrada 0 vezes" e mostra o trecho procurado. Nesse caso, atualize a variante em `variants.py`.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `common.py` | Abre o Edge, espera a simulação ficar pronta, avalia o roteiro JavaScript e fecha o Edge |
| `variants.py` | Variantes do modelo por troca de texto |
| `ks91.py` | Fórmula empírica de Krisciunas e Schaefer (1991), usada pelos dois roteiros da luz espalhada |
| `js/count.js` | Contagens das cenas de solo do roteiro do vídeo |
| `js/sky_background.js` | Fundo do céu em S10, com e sem a luz dos satélites |
| `js/night.js` | Contagem a cada 3 minutos na noite de referência |
| `js/grid.js` | Contagem a cada 5 minutos, por 24 horas, numa lista de latitudes e em três épocas do ano |
| `js/boley.js` | Contagem a 30° S, em junho, entre 17:30 e 19:00 de hora solar |
| `js/stars.js` | Estrelas visíveis pelo mesmo critério dos satélites |
| `js/site.js` | Picos do anoitecer e do amanhecer com e sem poluição luminosa e relevo |
| `js/shells.js` | Visíveis por camada orbital; opção de prender os planos ao Sol verdadeiro |
| `js/transition.js` | Satélites na faixa de transição da sombra da Terra |
| `js/direct_light.js` | Luz direta somada dos satélites por faixa de elevação |
| `js/scattered_moon.js` | Lua cheia como fonte única: brilho do céu pelo modelo completo da atmosfera e pelo módulo da luz espalhada dos satélites |
| `js/scattered_map.js` | Mapa da luz direta dos satélites por célula do céu, luz espalhada pelo módulo, céu natural e contagem por magnitude, com o Sol a −14° e a −21° |
| `js/sky_zenith_site.js` | Brilho do céu no zênite ao longo do crepúsculo e à meia-noite, sem satélites, num local qualquer |
| `js/direct_light_night.js` | Luz direta somada e luz espalhada dos satélites ao longo do anoitecer de 2040, com o céu natural |
| `sky_off_zenith.py`, `js/sky_off_zenith.js` | Brilho do céu em várias direções, comparado com as medições de crepúsculo |
| `data/koomen_1952.py` | Tabelas I e II de Koomen et al. (1952), transcritas à mão do artigo |
| `starlink/validation.py` | Lei de reflexão aplicada às observações do Starlink v1.5 |
| `starlink/data/` | Observações e curvas de reflexão de laboratório publicadas (licença MIT) |
| `starlink_materials.py` | Contagem do AI1 com os albedos do Starlink v1.5 |
| `reflection_pointing.py` | Contagem do AI1 com a curva de reflexão de laboratório no painel e com erro de apontamento por satélite |
| `results/` | Saída da última execução de cada roteiro |

## Cuidados ao comparar com o artigo

- **As contagens oscilam cerca de 1% de um minuto para o outro.** Um roteiro que conta num instante alguns segundos diferente dá um valor ligeiramente diferente. Exemplo: a cena "2040, amanhecer" dá 22.543 em `reference.py` e 22.557 em `stars.py`, que conta 7 segundos depois.
- **As cenas vêm do roteiro do vídeo.** `count.js` usa o instante central de cada cena. Se a duração ou a ordem das cenas mudar no `Starmind.html`, o instante muda e a contagem também, dentro dessa oscilação.
- **A constelação é fixa.** A semente é a mesma em todas as execuções; refazer um roteiro sem mudar o `Starmind.html` dá exatamente os mesmos números.

## O que não está aqui

- Os roteiros que geraram as imagens do artigo (Figuras 3, 5, 7, 8, 10, 11 e 13).
- Os pontos de medições digitalizados da literatura usados na Figura 5 (validação do fundo do céu).
