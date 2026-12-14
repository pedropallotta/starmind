# Starmind

Versão em inglês: [README.md](README.md).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25068211.svg)](https://doi.org/10.5281/zenodo.25068211)
[![arXiv](https://img.shields.io/badge/arXiv-2612.18584-b31b1b.svg)](https://arxiv.org/abs/2612.18584)

Artigo (preprint, ainda sem revisão por pares): [arXiv:2612.18584](https://arxiv.org/abs/2612.18584).

Arquivado no Zenodo: [doi:10.5281/zenodo.25068211](https://doi.org/10.5281/zenodo.25068211) (todas as versões; cada release também tem o próprio DOI nessa página). Dados para citação em [`CITATION.cff`](CITATION.cff).

Simulação física, em WebGL, da constelação Starmind da SpaceX: a Terra vista do satélite **AI1** e o céu visto do solo, a olho nu, de 2026 a 2040, conforme as metas da FCC (até 1.000.000 de satélites). Saída em vídeo 4K ou Full HD a 60 fps, com legendas no estilo dos cards do Gerador de Lowers.

![Céu em 2040, Chapada dos Veadeiros, a olho nu](images/sky-2040.jpg)

<sub>2040, constelação completa. Chapada dos Veadeiros (GO), noite de lua nova de agosto, Sol 14° abaixo do horizonte, a olho nu: 20.751 satélites visíveis no cenário de referência (de 16 mil a 25 mil, conforme o horário local dos planos). Estrelas do catálogo Yale e relevo real (SRTM).</sub>

## Galeria

### Vista do satélite AI1 (600 km, órbita heliossíncrona)

<table>
<tr>
<td><img src="images/orbit-ai1.jpg" alt="Patagônia ao entardecer vista do AI1"></td>
<td><img src="images/orbit-andes.jpg" alt="Andes e Argentina vistos de 600 km"></td>
</tr>
<tr>
<td><sub>Costa da Patagônia sobre o terminador, LTAN 18:00</sub></td>
<td><sub>Andes e planície argentina, LTAN 10:30</sub></td>
</tr>
<tr>
<td><img src="images/orbit-glint.jpg" alt="Reflexo especular do Sol no Atlântico Sul"></td>
<td><img src="images/orbit-night.jpg" alt="Luzes urbanas do Sudeste brasileiro à noite"></td>
</tr>
<tr>
<td><sub>Reflexo especular do Sol no Atlântico Sul, vento de 7 m/s</sub></td>
<td><sub>Rio de Janeiro e São Paulo à noite, airglow no limbo</sub></td>
</tr>
</table>

![Camadas da constelação acima do limbo, lado noturno](images/orbit-constellation.jpg)

<sub>Lado noturno a partir do AI1: as camadas da constelação acima do limbo.</sub>

<sub>As cinco imagens desta seção e as duas de "Céu e relevo" são de uma versão anterior da simulação (estrelas sorteadas, atmosfera de escala única).</sub>

### Céu a olho nu, ano a ano

Mesma noite de lua nova de agosto ou setembro, mesma posição do Sol (14° abaixo do horizonte, 55 min após o pôr do sol), mesmo enquadramento (para leste-nordeste, 80° de campo).

<table>
<tr>
<td><img src="images/sky-2026.jpg" alt="2026"></td>
<td><img src="images/sky-2035.jpg" alt="2035"></td>
</tr>
<tr>
<td><sub><b>2026.</b> Nenhum satélite Starmind em órbita</sub></td>
<td><sub><b>2035.</b> 100.000 satélites (meta de 10%). Visíveis: 1.773</sub></td>
</tr>
<tr>
<td><img src="images/sky-2038.jpg" alt="2038"></td>
<td><img src="images/sky-2040.jpg" alt="2040"></td>
</tr>
<tr>
<td><sub><b>2038.</b> 500.000 satélites (meta de 50%). Visíveis: 6.970</sub></td>
<td><sub><b>2040.</b> 1.000.000 de satélites. Visíveis: 20.751</sub></td>
</tr>
</table>

### 2040: crepúsculo e meia-noite

<table>
<tr>
<td><img src="images/sky-2040.jpg" alt="2040, 56 min após o pôr do sol"></td>
<td><img src="images/sky-2040-midnight.jpg" alt="2040, meia-noite"></td>
</tr>
<tr>
<td><sub>56 min após o pôr do sol: 82.589 satélites iluminados acima do horizonte, 20.751 visíveis a olho nu</sub></td>
<td><sub>Meia-noite da mesma noite: os 53.543 satélites acima do horizonte estão na sombra da Terra. Visíveis: 0</sub></td>
</tr>
</table>

Na Chapada, em agosto, o Sol passa a 88° abaixo do horizonte à meia-noite, e a sombra da Terra cobre todas as camadas (até 1.002 km) no céu inteiro. Os satélites aparecem nas primeiras e nas últimas horas da noite.

### 2040 com e sem redução de brilho

<table>
<tr>
<td><img src="images/sky-2040.jpg" alt="2040 sem mitigação"></td>
<td><img src="images/sky-2040-mitigated.jpg" alt="2040 com mitigação padrão Starlink"></td>
</tr>
<tr>
<td><sub>Sem mitigação. Visíveis a olho nu: 20.751</sub></td>
<td><sub>Redução de brilho no padrão Starlink (12 vezes). Visíveis a olho nu: 7.968</sub></td>
</tr>
</table>

| Cena | Satélites em órbita | Iluminados acima do horizonte | Visíveis, ar típico | Visíveis, ar limpo | Com redução Starlink, ar típico | Com redução Starlink, ar limpo |
|---|---|---|---|---|---|---|
| 2026 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2035 | 100.000 | 8.204 | 1.773 | 1.911 | 518 | 552 |
| 2038 | 500.000 | 25.036 | 6.970 | 7.390 | 2.613 | 2.787 |
| 2040 | 1.000.000 | 82.589 | 20.751 | 22.235 | 7.968 | 8.604 |
| 2040, meia-noite | 1.000.000 | 0 | 0 | 0 | 0 | 0 |

Os números valem para o instante do meio de cada cena e dependem das premissas listadas adiante, principalmente da refletância do painel solar. "Iluminados" são os satélites que recebem pelo menos 1% da luz do Sol. As imagens e o vídeo usam o ar típico, que é o padrão.

### Céu e relevo

<table>
<tr>
<td><img src="images/milky-way.jpg" alt="Via Láctea em céu inteiro"></td>
<td><img src="images/andes-alpenglow.jpg" alt="Alpenglow nos Andes"></td>
</tr>
<tr>
<td><sub>Céu inteiro (180°), Cerro Pachón, junho: centro galáctico no zênite, airglow no horizonte</sub></td>
<td><sub>Cerro Pachón ao pôr do sol: alpenglow nos picos nevados da cordilheira</sub></td>
</tr>
</table>

## Camadas autorizadas pela FCC

![Camadas orbitais da ordem DA 26-1273](images/fcc-shells.svg)

| Camada | Altitude (km) | Largura (km) | Inclinação | Subcamadas × planos | Máximo na carta | Satélites no modelo | Situação | Plano em relação ao Sol |
|---|---|---|---|---|---|---|---|---|
| 1 | 550–568 | 18 | 26–32° | 10 × 30 | 99.900 | 83.414 | liberada | nós em todas as longitudes |
| 2 | 565–585 | 20 | 97,7° | 10 × 2 | 99.980 | 83.414 | liberada | heliossíncrona: horário local fixo |
| 3 | 686–718 | 32 | 30° | 25 × 30 | 249.750 | 206.411 | pendente de plano de descarte | nós em todas as longitudes |
| 4 | 707–744 | 37 | 97,2° | 22 × 2 | 244.860 | 206.411 | pendente de plano de descarte | **não** heliossíncrona: o horário atrasa ~3,1 h por ano |
| 5 | 946–978 | 32 | 30° | 25 × 30 | 249.750 | 210.175 | pendente de plano de descarte | nós em todas as longitudes |
| 6 | 967–1.002 | 35 | 99,4° | 22 × 2 | 253.880 | 210.175 | pendente de plano de descarte | heliossíncrona: horário local fixo |

Fonte: ordem DA 26-1273 da FCC, 25/11/2026, e carta da SpaceX à FCC de 29/05/2026, de onde a ordem tira a tabela. Nenhuma das duas informa o horário local dos planos (LTAN) nem a tolerância do nó.

**Satélites por camada e planos.** Os máximos da carta somam 1.198.120 para um total autorizado de 1.000.000; a simulação reparte o total na proporção dos máximos, por faixa de altitude (16,7% abaixo de 600 km, 41,3% entre 686 e 744 km e 42,0% entre 946 e 1.002 km), com metade de cada faixa em cada inclinação. Nas camadas 2, 4 e 6, a carta dá dois planos por subcamada. O padrão da simulação põe um plano com o nó ascendente às 06:00 e outro às 18:00, com um desvio próprio de cada plano, uniforme em ±10° (±40 min). O seletor "Planos polares" troca para os mesmos planos com nós exatos ou para todos os satélites às 18:00 ± 45 min (um plano por satélite). Em 2040 ao anoitecer, os três casos dão 20.751, 15.920 e 25.237 satélites visíveis. Com os nós exatos, nenhum satélite das camadas 2 e 6 é visível ao anoitecer: num plano sobre o terminador, o observador vê o verso dos painéis. Os roteiros estão em `analysis/planes.py` e `analysis/uncertainty.py`.

**Camada 4.** A inclinação heliossíncrona entre 707 e 744 km é de 98,3°, não 97,2°. Com 97,2°, o nó precessiona 313° por ano em vez de 360°, e o horário local do plano atrasa cerca de 3,1 h por ano. A simulação lança esses satélites no plano das 18:00 e deixa o plano derivar desde a data de lançamento de cada um. Em 2040 os planos dessa camada estão espalhados em torno das 11:00. As camadas 2 e 6 têm as inclinações heliossíncronas das suas altitudes (97,7° e 99,4°) e mantêm o horário.

**Anoitecer e amanhecer não são iguais.** Os planos heliossíncronos mantêm o horário em relação ao Sol médio, e o Sol verdadeiro se adianta ou se atrasa até 16 minutos ao longo do ano (equação do tempo). Com o Sol adiantado (12 minutos no começo de outubro), os planos das 18:00 ficam mais para dentro da noite ao anoitecer e mais para dentro do dia ao amanhecer, e a contagem do anoitecer é maior; com o Sol atrasado (6 minutos no começo de agosto), a do amanhecer é maior. Por isso, na cena de 2040, o amanhecer tem cerca de 4% mais satélites visíveis que o anoitecer. A camada 4, que derivou para longe das 18:00, só aparece ao anoitecer.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `Starmind.html` | Simulação, sequência do vídeo e API de renderização |
| `css/style.css`, `js/interface.js` | Painel e linha do tempo, do motor de animações |
| `js/render/video.js`, `js/render/sar-h264.js` | Gravação do vídeo pela interface (WebCodecs), do motor de animações |
| `js/vendor/` | mp4-muxer e webm-muxer, com as licenças |
| `js/fonts.js` | Rajdhani e Inter embutidas (OFL, `js/LICENSE-fonts-OFL.txt`) |
| `js/data/stars.js` | 9.096 estrelas do Yale Bright Star Catalogue |
| `textures/*.jpg`, `textures/textures.js` | Texturas da Terra (dia, noite, nuvens, máscara de água) e a versão embutida em base64 |
| `textures/terrain.js` | Relevo real da Chapada dos Veadeiros (NASA SRTM) |
| `tools/` | Scripts que geram `stars.js` e `terrain.js` a partir dos dados originais |
| `textures/make-textures.py` | Gera `textures/textures.js` a partir dos JPG |
| `render/` | Renderização em lote pela linha de comando (ffmpeg) |
| `analysis/` | Roteiros que refazem as contagens e tabelas do artigo, com os resultados da última execução (ver `analysis/README.pt.md`) |
| `images/` | Imagens deste documento |

## Abertura

Duplo clique em `Starmind.html`, no Chrome ou no Edge. Funciona sem servidor e sem internet.

Na primeira abertura num computador, o navegador compila os shaders e a página pode demorar alguns minutos para aparecer. Nas aberturas seguintes, leva poucos segundos.

### Simulação

"Observador" escolhe entre a simulação livre e a sequência do vídeo:

| Opção | Conteúdo |
|---|---|
| Órbita do AI1 | Vista a partir do satélite a 600 km: nadir, horizonte à frente, à ré, lado do Sol, lado noturno, livre e satélite mais próximo (a câmera o acompanha) |
| Solo | Céu visto de um local, em perspectiva ou céu inteiro (180°), com a contagem de satélites visíveis a olho nu |
| Sequência do vídeo | Roteiro do vídeo com as legendas, na linha do tempo |

"Brilho dos satélites" (sem redução ou redução padrão Starlink) e "Ar" (típico ou limpo) valem para a simulação livre, para a sequência do vídeo e para a gravação.

Na simulação livre, arrastar altera a direção da câmera, a rolagem altera o campo de visão e a barra de espaço pausa o tempo. `H` esconde ou mostra a interface e `P` abre ou fecha o painel.

**Data e hora** (simulação livre):

- **Tempo**: pausado, tempo real ou acelerado (até 1200×).
- **Data e hora**: no solo, na hora local do lugar escolhido, com o fuso e o horário de verão de cada país; na órbita, em UTC. Ao abrir, vale a data e a hora do computador.
  - Digitar `dd/mm/aaaa hh:mm` (ou só `dd/mm/aaaa`, mantendo a hora) e teclar Enter. A data só é aplicada no Enter ou ao sair do campo; texto inválido fica com borda vermelha e Esc desfaz.
  - ↑/↓ no campo: ±1 hora; Shift+↑/↓: ±1 dia. O botão 📅 abre o calendário do navegador.
- **Após o pôr do sol** (solo): de 3 h antes a 12 h depois do pôr do sol daquela noite.
- **Botões**: Agora, Pôr do sol, Sol a −18° (fim do crepúsculo astronômico) e Meia-noite (solar).
- **Satélites**: "Conforme a data" usa o número já lançado na data escolhida (marcos FCC: 100 mil em julho de 2035, 500 mil em julho de 2038, 1 milhão em julho de 2040, com lançamentos distribuídos entre eles).
- **Linha dos marcos**: abaixo dos botões, os marcos da constelação (2 protótipos AI1 em julho de 2027; 100 mil, 500 mil e 1 milhão em julho de 2035, 2038 e 2040) com um cursor na data atual. Clicar num marco leva ao anoitecer daquele dia (Sol a −14°) e põe a quantidade em "Conforme a data". Abaixo da linha: quantos satélites estão em órbita na data e o próximo marco.
- **Ir para**: os marcos e as noites das cenas do vídeo (lua nova de agosto ou setembro, Sol a −14°, e a meia-noite de 2040). As noites do vídeo usam a mesma quantidade da cena: o número exato do marco.
- O HUD mostra "Em órbita na data" e "Próximo marco".

**Bússola** (solo, simulação livre): os pontos cardeais e colaterais (N, NE, L, SE, S, SO, O, NO) aparecem sobre o horizonte da vista, e uma rosa dos ventos no canto inferior esquerdo mostra para onde se olha, em graus e com a elevação. No céu inteiro (180°) a imagem é o céu visto de baixo, com o leste à esquerda, e a rosa segue a mesma orientação. A opção "Bússola" no painel desliga os dois (a escolha fica guardada no navegador; também `?bussola=0`). A bússola só aparece na tela: não entra no vídeo nem no PNG.

**Resolução de exibição** (simulação livre):

| Opção | Imagem calculada |
|---|---|
| 50% e 75% da janela | fração do tamanho da janela, ampliada na tela (mais rápida) |
| 100% da janela (padrão) | o tamanho da janela, em pixels reais da tela |
| 4K | pelo menos 3840 × 2160, reduzida para caber na janela |
| Máxima | 4K com o mesmo cálculo da gravação: 2 subquadros da cena e 4 dos satélites (desfoque de movimento) |

A escolha fica guardada no navegador. Abaixo da opção, o painel mostra a placa de vídeo que o navegador está usando, e o HUD mostra a resolução e os quadros por segundo. Se aparecer "desenho por software (CPU)", a aceleração de hardware do navegador está desligada.

### Sequência do vídeo

Ao entrar na sequência, a página mede a exposição de cada cena e conta os satélites visíveis (alguns segundos). Depois, cada quadro é função só do tempo do vídeo: o mesmo instante gera sempre a mesma imagem.

- **Linha do tempo**, no rodapé: reproduzir, pausar, cena anterior e próxima, quadro exato e velocidade. Atalhos: espaço, ←/→ (um quadro), Shift+←/→ (1 s), Home.
- **Formato de saída**: 4K (padrão) ou Full HD, sempre a 60 fps.
- **Pré-visualização**: 25%, 50% ou 100% do formato de saída, ou "Máxima": 100% com os subquadros da gravação, igual ao quadro gravado. A gravação sai sempre no formato inteiro.
- **Legendas** e **Repetir**.
- **Duração das cenas**: editável, com mínimo de 6 s por cena. Duração 0 tira a cena da sequência (ela fica riscada no painel e volta com qualquer duração maior que zero); pelo menos uma cena precisa ficar. A legenda de abertura do local vai para a primeira cena de solo da sequência, e os créditos, para os últimos segundos da última cena.

### Parâmetros de URL

| Parâmetro | Valores |
|---|---|
| `t` | instante UTC da simulação livre, ex.: `t=2040-08-07T21:58:00Z` |
| `exib` | resolução de exibição da simulação livre: `0.5`, `0.75`, `1`, `4k` ou `max` |
| `bussola` | `bussola=0`: sem bússola; `bussola=1`: com bússola |
| `mode` | `orbit`, `ground`, `video` |
| `loc` | latitude, longitude, altitude (km), estilo do relevo (0 suave, 1 cordilheira, 2 chapada procedural, 3 relevo real da Chapada) e, opcionalmente, o fuso horário (ex.: `America/Sao_Paulo`; sem ele, a hora local segue o meridiano), ex.: `loc=-14.13,-47.51,1.1738,3`. A altitude é a do olho; o relevo fica 1,80 m abaixo dele |
| `proj` | `persp` ou `sky` |
| `gaz`, `gel`, `fov` | azimute, elevação e campo de visão, em graus (campo de 0,1° a 120°) |
| `view` | vista de órbita: `nadir`, `fwd`, `aft`, `sun`, `anti`, `free` ou `near` (segue o satélite mais próximo) |
| `forma` | `forma=0`: satélites próximos só como pontos, sem a forma 3D |
| `layers` | `0` nenhuma camada, `600` camadas liberadas, `2000` todas |
| `qty` | `0.1`, `0.5`, `1` (fração de 1.000.000, na ordem de lançamento) ou `data` (os já lançados na data) |
| `ssoltan` | planos das camadas 2, 4 e 6: `p10` dois planos por subcamada (06:00 e 18:00) com nós em ±10° (padrão), `ex` os mesmos planos com nós exatos, `dd` todos às 18:00 ± 45 min, `all` distribuídos de 0 a 24 h |
| `mitig` | `mitig=1`: redução de brilho no padrão Starlink |
| `ar` | `tipico` (padrão) ou `limpo`: quantidade de aerossol no ar |
| `speed` | `0` pausado, `1` tempo real, até `1200` |
| `ev` | compensação de exposição, em EV |
| `res` | formato do vídeo: `4k` (padrão) ou `fullhd`. Qualquer outro valor vira 4K |
| `vt`, `autoplay` | com `mode=video`: instante inicial do vídeo, em segundos, e `autoplay=1` |
| `legendas` | `legendas=0`: vídeo sem legendas |
| `ui` | `ui=0`: sem painel (`H` mostra de novo) |
| `clean` | sem interface e sem cursor (captura de imagens) |

## Gravação do vídeo

O vídeo sai só em **4K (3840 × 2160)** ou **Full HD (1920 × 1080)**, sempre a **60 fps**.

### Pela interface

No painel, em "Exportar vídeo · 60 fps":

1. **Formato**: MP4 (H.265 10 bits → H.265 8 bits → H.264) ou WebM (AV1 → VP9, arquivos menores).
2. **Codificador**: placa de vídeo (GPU) ou processador (CPU). A gravação segue exatamente o formato, os 60 fps e o codificador escolhidos, ou para com uma mensagem: nada é trocado por conta própria. No Windows, o Chrome e o Edge só oferecem a GPU até Full HD a 60 fps; em 4K a 60 fps a GPU é recusada, e as opções são o codificador "CPU" ou o renderizador em lote, que usa a GPU (NVENC, H.265 10 bits) pelo ffmpeg.
3. **Qualidade**: YouTube (40 Mbps em 4K, 12 Mbps em Full HD), Alta (1,5×) ou Leve (0,6×).
4. **Gravar só um trecho**, opcional, em segundos.
5. **Gravar vídeo…**: escolher onde salvar. A barra mostra o progresso, e **Cancelar** interrompe.

**Salvar PNG deste quadro** grava o quadro atual da sequência, no formato de saída.

A gravação usa o formato de saída, o brilho dos satélites e o ar escolhidos no painel. Formato do arquivo, codificador e qualidade ficam salvos no navegador. O formato de saída abre sempre em 4K.

### Em lote, pela linha de comando (opção avançada)

Para H.265 10 bits garantido pelo ffmpeg (NVENC, AMF, VideoToolbox ou libx265). Requisitos: Node.js 18+, Edge ou Chrome e ffmpeg no PATH. No macOS, o WebGL usa Metal e o codificador padrão é o da Apple (`--codificador apple`, `hevc_videotoolbox`); referência num Apple M5 Pro: 0,21 a 0,26 s por quadro em 4K.

O jeito simples é o menu `render/Render video.bat`. Pela linha de comando:

```
cd Starmind/render
npm install
node render.mjs --video ..\starmind_4k.mp4 --codificador gpu
node render.mjs --res fullhd --video ..\starmind_fullhd.mp4 --codificador cpu
node render.mjs --mitig --video ..\starmind_mitigado_4k.mp4 --codificador amd
node render.mjs --video ../starmind_4k.mp4 --codificador apple        (macOS)
node render.mjs --res 4k-vertical --sem-textos --paralelo 4 --video ../starmind_vertical_4k.mp4
```

- **Vertical (9:16):** `--res 4k-vertical` (2160×3840) ou `fullhd-vertical` (1080×1920), sempre 60 fps. Enquadramentos próprios nas cenas de solo: horizonte e relevo nos ~20% de baixo e o céu até ~55°, apontando para 105° (direção oposta ao Sol posto), com a cúpula limpa da sombra da Terra e o céu tomado no mesmo quadro; a cena do céu inteiro vira uma vista do horizonte até além do zênite (116°).
- **Paralelo:** `--paralelo N` abre N navegadores, cada um com um trecho do vídeo, e junta os trechos sem recodificar. Cada quadro depende só do tempo, então o resultado é idêntico ao de um navegador só. Num Apple M5 Pro, com 4 navegadores: ~10 quadros/s em 4K (162 s de vídeo em 16 min), contra ~6 com um.
- **macOS:** o script usa o Chromium headless do Playwright (sem janela). O Chrome instalado perdia o contexto WebGL no meio do preparo. Instalação única: `node node_modules/playwright-core/cli.js install --only-shell chromium`. Se o contexto WebGL cair mesmo assim, o script reabre a página e refaz o quadro; nenhum quadro de um contexto perdido vai para o vídeo.

Opções: `--res 4k|fullhd`, `--formato mp4|webm`, `--codificador gpu|amd|apple|cpu`, `--qualidade youtube|alta|leve`, `--de s` e `--ate s` (trecho), `--sem-textos` (sem legendas), `--mitig`, `--ar tipico|limpo`, `--render cpu` (sem placa de vídeo). O painel monta o comando em "Renderização em lote".

O script também grava `<vídeo>_contagens.json` com as contagens de cada cena.

## Roteiro do vídeo

| Cena | Duração | Conteúdo | Indicação na legenda |
|---|---|---|---|
| Órbita 2040, vizinhos | 14 s | A partir do AI1 (600 km), satélites vizinhos iluminados acima do lado noturno | tempo real; reflexo do Sol nos painéis no centro |
| Órbita 2040, teleobjetiva | 12 s | Satélite vizinho a 52 km, em escala real (75 m de envergadura), seguido pela câmera | campo de 0,21°, ampliação de 340× |
| Órbita 2040, acelerada | 10 s | Passagem sobre o terminador com a constelação completa | tempo acelerado 60× |
| 2026 | 10 s | Chapada dos Veadeiros (GO), noite de lua nova, Sol 14° abaixo do horizonte, sem satélites | tempo real, a olho nu |
| 2027 | 8 s | Dois protótipos AI1 | tempo real, a olho nu |
| 2035 | 10 s | 100.000 satélites (meta FCC de 10%) | tempo real, a olho nu |
| 2038 | 10 s | 500.000 satélites (meta FCC de 50%) | tempo real, a olho nu |
| 2040 | 14 s | 1.000.000 de satélites (constelação completa) | tempo real, a olho nu |
| 2040, céu inteiro | 12 s | O mesmo instante em projeção de 180° | tempo real, a olho nu |
| 2040, noite acelerada | 14 s | Do Sol a 8° ao Sol a 32° abaixo do horizonte: os satélites entram na sombra da Terra | tempo acelerado (fator calculado, ~434×) |
| 2040, a faixa | 12 s | Sol 26° abaixo do horizonte, olhando para o sul: as camadas de 30° já estão na sombra da Terra; resta iluminada a faixa das órbitas heliossíncronas, de norte a sul, com céu vazio dos dois lados | tempo real, a olho nu |
| 2040, meia-noite | 10 s | A mesma noite e o mesmo enquadramento, com o Sol 88° abaixo do horizonte | tempo real, a olho nu |
| 2026, amanhecer | 8 s | Sol 14° abaixo do horizonte antes do nascer, claridade a leste, sem satélites | tempo real, a olho nu |
| 2040, amanhecer | 14 s | A câmera passa do leste (claridade) ao oeste | tempo real, a olho nu |
| 2040, a noite inteira | 16 s | Do fim do crepúsculo ao começo do seguinte (Sol a −6°), olhando para o sul: os satélites somem na sombra da Terra, a madrugada fica vazia e eles voltam antes do Sol | tempo acelerado (fator calculado, ~2.500×) |
| 2040, o anel | 16 s | A Terra vista a ~40.000 km, de lado em relação ao Sol: as 6 camadas como véus em volta do globo, as heliossíncronas em arcos nos polos | Terra escurecida 2^20 (~1.000.000) de vezes; satélites e estrelas com brilho real |

Total: 190 s. A introdução anterior (AI1 sozinho, 2026) continua no painel com duração 0. Cada cena de solo usa a noite de lua nova de agosto ou setembro do respectivo ano, com o Sol na mesma posição. Toda cena que não corresponde ao olho em tempo real informa na legenda o fator de ampliação, de aceleração ou de escurecimento.

**O anel e o escurecimento da Terra.** A 40.000 km, cada satélite (75 m) tem magnitude ~9; a Terra iluminada tem brilho de superfície ~20 EV acima do anel. Numa única exposição real, ou a Terra aparece e os satélites somem, ou os satélites aparecem e a Terra fica toda branca. A cena escurece só a Terra e a atmosfera por 2^20 (parâmetro `ringdim`), como um coronógrafo; os satélites, as estrelas e a Via Láctea mantêm o brilho real, e a exposição é medida na Terra escurecida. O ofuscamento da lente pelo Sol (a 65° do eixo) fica desligado nessa cena, como numa lente com para-sol.

**Reflexo do Sol nos painéis.** Com a face das células apontada para o Sol, o vidro devolve a luz para o Sol: perto do ponto antissolar os satélites ficam mais claros. A dispersão adotada para o reflexo é de ~1,4° (`SPEC_M = 0,025`). O limite inferior vem de medição: na curva de reflexão do painel da Starlink medida em laboratório, com resolução de 1°, o pico especular não chega a ser resolvido (Fankhauser, Tyson e Askari, 2023), e o disco do Sol tem 0,53°. Os ~1,4° deixam margem para a planicidade da asa. A deformação térmica e o erro de apontamento de uma asa de 32,5 m não são publicados. Como caso de sensibilidade, com ~4° (`SPEC_M = 0,07`) o reflexo fica mais largo e mais fraco (até ~3 mag no centro, caindo até ~16°), a contagem a olho nu de 2040 muda menos de 0,1% (20.744 em vez de 20.751). Nas duas cenas de órbita com a constelação (vizinhos e acelerada), a câmera olha para o lado oposto ao Sol, e o reflexo aparece como um grupo brilhante no centro do quadro, com cerca de 6° de raio; na noite acelerada, é uma mancha pequena a leste, visível só no começo da cena. As três informam na legenda. O grupo aparece concentrado porque todos os satélites do modelo têm exatamente a mesma orientação; erros de apontamento diferentes de um satélite para outro o espalhariam. Virar a câmera não resolve: fora do lado oposto ao Sol os painéis ficam de perfil, os satélites perdem brilho e a Terra iluminada entra no quadro.

## Modelo físico

- **Órbitas.**
  - Órbitas circulares com precessão nodal por J2, propagadas na GPU para 1.000.000 de satélites.
  - Constelação fixa e determinística: cada satélite tem altitude, inclinação, data de lançamento e plano definidos pela semente, e os elementos são levados até a data de cada cena.
  - Efemérides do Sol e da Lua. Rotação da Terra por GMST.
- **Atmosfera.**
  - Espalhamento Rayleigh, aerossol (Mie) e absorção por ozônio.
  - Aerossol em dois níveis, medidos acima do observador: ar limpo (profundidade óptica de 0,04 em 550 nm) e ar típico (0,12). A extinção total no zênite da Chapada fica em 0,17 e 0,25 magnitude por massa de ar.
  - Densidade do ar pela atmosfera padrão (USSA 1976), tabelada até 100 km.
  - Espalhamento múltiplo (Hillaire, 2020), com 576 direções por ponto.
  - Terminador com a área exata do disco solar acima do horizonte. Iluminação pelo Sol e pela Lua, com a fase real.
- **Céu noturno.**
  - Airglow em 557,7 nm e 630 nm, com a extinção da atmosfera abaixo da camada.
  - Luz zodiacal e luz estelar difusa (Benn & Ellison, 1998).
  - Via Láctea em coordenadas galácticas.
  - Estrelas do Yale Bright Star Catalogue (9.096 estrelas até V ≈ 6,5 a 8), com cor pelo índice B−V e precessão de J2000 para a data.
  - Poluição luminosa calculada a partir do mapa noturno da NASA (Black Marble) num raio de 400 km.
  - Luz dos próprios satélites espalhada pela atmosfera, somada ao fundo do céu. Detalhes em "A luz dos satélites no fundo do céu".
- **Superfície vista de órbita.**
  - Texturas de dia e de noite, reflexo especular do oceano (Cox e Munk), nuvens com sombra, luzes urbanas.
- **Superfície vista do solo.**
  - Chapada dos Veadeiros: relevo real do SRTM da NASA (30 m), em dois mapas, ±12 km e ±96 km em volta do observador.
  - Outros locais: relevo procedural.
  - Sombra própria, neve por estação e perspectiva aérea.
- **Satélites.**
  - Sombra da Terra em cone, com o Sol como disco (área exata de cada faixa do disco e escurecimento de borda) e com a atmosfera no caminho da luz: refração, extinção e avermelhamento. Detalhes em "A sombra da Terra".
  - Extinção atmosférica, entre o satélite e o observador, pela mesma tabela de transmitância do céu.
  - Painel solar de 840 m² (210 kW a 250 W/m², valores da SpaceX) apontado para o Sol: reflexão difusa da face das células e reflexo especular do vidro.
  - Corpo do satélite como esfera difusa.
  - Radiador de 160 m², de lado para o Sol e para a Terra: sem Sol direto, iluminados só pela luz da Terra.
  - Na vista de órbita, os satélites próximos aparecem com a forma do AI1. Detalhes em "A forma dos satélites próximos".
  - Luz da Terra (earthshine): a Terra iluminada, com albedo 0,30, integrada sobre a calota que o satélite vê. Ilumina o corpo, a face das células e o verso do painel, e aparece refletida no vidro.
  - Ocultação pelo relevo.
- **Olho nu.** Tudo no solo é visto como pelo olho de uma pessoa de 1,80 m de altura. Detalhes em "A perspectiva do olho".
  - Exposição limitada à do olho adaptado ao escuro. Perda de cor em baixa luminância.
  - Contagem feita na GPU pelo mesmo shader que desenha os satélites: mesma sombra, mesma extinção, mesma luz da Terra, mesmo relevo.
  - Magnitude limite calculada para cada satélite, com o brilho do céu na direção dele (sonda de céu inteiro, sem estrelas nem satélites).

### A perspectiva do olho

No solo, a imagem representa o que uma pessoa de 1,80 m de altura vê a olho nu.

- **Altura do olho**: 1,80 m acima do chão. Na Chapada, o chão fica a 1.172 m (SRTM) e o olho, a 1.173,8 m.
- **Estrelas e satélites com tamanho angular fixo** (desvio padrão de 4,3′; só no solo, ver "A forma dos satélites próximos" para a vista de órbita). Com zoom, os pontos crescem na tela, como numa foto ampliada, e o brilho do céu não muda. No enquadramento de 80° das cenas do vídeo, um ponto tem 0,8 pixel numa tela 1080p. O mínimo é 0,7 pixel; abaixo disso, o ponto fica maior que 4,3′. Isso só acontece com campos muito abertos em telas pequenas.
- **Adaptação ao céu inteiro**: a exposição automática mede a média do céu acima do horizonte inteiro, com o peso do ângulo sólido de cada direção. Não depende da direção do olhar nem do zoom. A Lua entra pela luz que chega ao olho (fase e extinção), sem depender do tamanho do disco na sonda.
- **Limite do olho**: a exposição nunca passa do ponto em que uma estrela de magnitude 6 fica no limiar de visibilidade. Esse limite é fixo, então à noite o zoom não muda a exposição.
- **Céu inteiro (180°)**: é um mapa do céu, não a vista do olho. Os pontos têm 0,8 pixel de um mapa de 1080 pixels de altura, e o limite do olho segue esse tamanho.

Com zoom, a imagem não mostra estrelas mais fracas que o olho veria: ela amplia o que o olho vê, sem fazer o papel de um binóculo.

### A forma dos satélites próximos

Na vista de órbita, um vizinho pode passar a poucas dezenas de quilômetros do AI1. Os mais próximos são os das camadas de 550 a 585 km, de 15 a 50 km abaixo dele. Ao longo de uma órbita, em 26 de novembro de 2040, o mais próximo fica entre 17 e 53 km (mediana de 37 km). Em 78% do tempo é um satélite da camada heliossíncrona de 565 a 585 km num plano vizinho ao do AI1, que se move a menos de 100 m/s em relação a ele; no restante, é um satélite de outro plano, que cruza a até 15 km/s. A 52 km, os 75 m de envergadura ocupam 4,9′, e com zoom a forma do satélite aparece. A cena da teleobjetiva segue o mais próximo entre os que continuam à mesma distância até o fim da cena (variação menor que 5%).

- **Forma**: as medidas da página oficial do AI1 (https://www.spacex.com/spacexsi/starmind): 75 m de envergadura, 30 m de altura, painel de 210 kW a 250 W/m² e radiador de 160 m². A disposição das peças segue as imagens oficiais, e a largura de cada peça sai das áreas:
  - painel de 840 m² (210 kW ÷ 250 W/m²) em duas asas de 32,5 × 12,9 m, com a face das células voltada para o Sol;
  - corpo cúbico de 4,5 m, com a mesma seção média da esfera de 30 m² do cálculo do ponto (as medidas do corpo não são publicadas);
  - radiador de 160 m² em duas placas de 12,75 × 6,3 m, acima e abaixo do corpo, perpendicular às asas, de lado para o Sol e para a Terra;
  - hastes ligando o corpo às asas.
- **Luz**: cada superfície recebe a mesma luz do cálculo do ponto, por unidade de área: Sol direto com a sombra da Terra, reflexo do vidro, luz da Terra e a Terra refletida no vidro. Com o painel de frente para a câmera, a soma da imagem da forma fica a menos de 5% do brilho do ponto. Com o painel quase de perfil, o corpo passa a pesar, e a forma (corpo cúbico) chega a ficar com metade do brilho do ponto (corpo esférico).
- **De ponto a forma**: o satélite passa de ponto a forma quando a envergadura ocupa de 3 a 6 vezes o desvio padrão do ponto (no mínimo de 4 a 8 pixels). Na faixa de transição um vai sumindo e o outro aparece. A forma é desenhada com profundidade e 4 amostras por pixel, passa pelo mesmo desfoque dos pontos e cobre o que está atrás dela.
- **Zoom como lente**: na órbita, o ponto ocupa a mesma fração da imagem em qualquer campo de visão: no campo padrão de 70°, os mesmos 4,3′ de antes (0,93 pixel de 1080p). Com zoom, os pontos não crescem e os detalhes aparecem, como numa câmera com teleobjetiva. A imagem é a mesma em 4K e em Full HD. No solo continua a regra do olho, com tamanho fixo de 4,3′.
- **Vista "Satélite mais próximo"**: aponta a câmera para o satélite mais próximo e o acompanha enquanto ele estiver a menos de 150 km. Ao escolher um satélite, o zoom enquadra a envergadura em cerca de 40% da altura da imagem. A roda do mouse ainda muda o zoom, até 0,1°. O HUD mostra a distância e a velocidade relativa.
- A forma não tem sombras de uma peça sobre a outra nem textura das células. Painéis fora do apontamento e clarões não são simulados.
- `?forma=0` desliga a forma e deixa só os pontos.

### O que a luz da Terra e o reflexo especular mudam

- **Luz da Terra.** Para quem está no solo ao anoitecer, os satélites visíveis voam perto do terminador, onde veem pouca Terra iluminada. O fluxo que chega a eles é de 1% a 5% do fluxo solar direto, e o efeito na contagem a olho nu é pequeno. Pesa mais na vista de órbita, sobre o lado do dia (25% do fluxo solar no ponto subsolar).
- **Reflexo especular.** Com o painel apontado para o Sol, o vidro devolve a luz do Sol na direção do próprio Sol. O reflexo só é visto com ângulo de fase de poucos graus, isto é, em satélites a poucos graus do ponto oposto ao Sol. Do solo, quase toda essa região está na sombra da Terra: o reflexo alcança só os satélites junto à borda da sombra, no começo da noite. Ele aparece mais na vista de órbita. A simulação não inclui clarões causados por painéis fora do apontamento.

### A luz dos satélites no fundo do céu

Com 1 milhão de satélites, a luz somada deles passa a pesar no brilho do céu. Na cena de 2040, entre 20° e 60° de elevação, a luz de todos os satélites (de 1.100 a 1.250 unidades S10) é maior que a do fundo do céu (de 990 a 1.200).

A atmosfera espalha parte dessa luz, que vira um brilho difuso e entra no fundo do céu usado para calcular o limite do olho. Um mapa do céu com a luz dos satélites (32 × 32 células) é a fonte. Para cada direção, a conta soma o espalhamento simples (funções de fase do ar e do aerossol, integradas na vertical com os perfis do ar, do aerossol e do ozônio) e o espalhamento múltiplo com a luz refletida pelo solo, pela mesma tabela que o modelo do céu usa para o luar. Com a Lua cheia no lugar dos satélites, o resultado fica a uma razão mediana de 1,00 do modelo completo do céu (de 0,84 a 1,10). Com a Lua mais baixa, entre 12° e 20° de elevação, a razão vai de 0,80 a 1,14: a fonte é posta no centro de uma célula de 5,6°, e perto do horizonte a extinção muda depressa com a elevação. Até novembro de 2026 a conta tinha só o espalhamento simples e dava cerca de 40% desse valor longe da fonte.

| Direção, cena de 2040 | Céu natural, ar típico | Com a luz dos satélites | Céu natural, ar limpo | Com a luz dos satélites |
|---|---|---|---|---|
| Zênite | 560 | 738 (+0,30 mag) | 597 | 705 (+0,18 mag) |
| 30° de elevação, a leste | 693 | 1.248 (+0,64 mag) | 794 | 1.094 (+0,35 mag) |
| 15° de elevação, a leste | 688 | 1.263 (+0,66 mag) | 896 | 1.278 (+0,39 mag) |

Valores em S10 (220 S10 equivalem a 21,9 mag/arcsec²). Com a redução de brilho no padrão Starlink, o aumento cai para 0,02 a 0,07 magnitude.

- Os satélites fracos demais para o olho, somados, clareiam o fundo em no máximo 0,05 magnitude. Quem pesa são os brilhantes.
- A menos de 3° de cada satélite, o halo fica com o próprio ponto e não entra no fundo.
- O efeito sobre a adaptação do olho ao escuro não está no modelo.

### A sombra da Terra

A sombra não é um cilindro nem um cone de borda seca. Para cada ponto do disco solar, o raio que chega ao satélite atravessa a atmosfera a uma certa altura, e a atmosfera faz três coisas com ele:

1. **Desvia** o raio para o lado da Terra (refração). O desvio total é de 1,03° para um raio rasante ao solo, 0,42° a 10 km de altura e 0,09° a 20 km.
2. **Enfraquece e avermelha** (Rayleigh, aerossol e ozônio, os mesmos do céu). A 20 km de altura passam 54% do vermelho, 18% do verde e 33% do azul.
3. **Espalha** a luz por refração diferencial: raios vizinhos são desviados por ângulos diferentes, e o brilho cai para cerca de 10% nos raios rasantes ao solo.

A fração de luz que chega é a integral desses efeitos sobre o disco solar. Para um satélite a cerca de 1.000 km:

| Centro do Sol em relação ao limbo geométrico da Terra | Vermelho | Verde | Azul | Cone sem atmosfera |
|---|---|---|---|---|
| 0,9° abaixo (57 km dentro da sombra geométrica) | 0,5% | 0,02% | 0% | 0% |
| 0,5° abaixo | 3,7% | 0,4% | 0,02% | 0% |
| no limbo | 14% | 3,9% | 3,9% | 50% |
| 0,27° acima (fim da penumbra geométrica) | 36% | 17% | 29% | 100% |
| 0,6° acima | 85% | 76% | 83% | 100% |
| 1,0° acima | 99,7% | 99,6% | 99,3% | 100% |

- **Sem atmosfera**, a penumbra do cone tem 34 km de largura a 1.000 km de altitude (±17 km em torno do cilindro).
- **Com atmosfera**, a transição tem cerca de 120 km. No verde, a metade da luz só chega com o Sol 0,47° acima do limbo: a sombra efetiva é uns 30 km maior que a geométrica, porque a baixa atmosfera é quase opaca num percurso rasante.
- **A refração** deixa passar luz vermelha e fraca até 1° dentro da sombra geométrica. É a mesma luz que avermelha a Lua nos eclipses.
- **Na contagem**, o efeito é pequeno: na cena de 2040, cerca de 2.000 dos 93 mil satélites acima do horizonte estão na faixa de transição. À meia-noite de agosto, o satélite mais próximo da luz está 28° dentro da sombra.

A refração entra só na luz que ilumina os satélites. As posições das estrelas e do Sol no céu não são refratadas.

## Validação do brilho do céu

O brilho do céu define a magnitude limite do olho, então foi comparado com medições. Valores em V, em mag/arcsec², no zênite, sem Lua.

| Sol | Simulado, ar típico | Simulado, ar limpo | Medido em Paranal (2.635 m) | Outras medições |
|---|---|---|---|---|
| −6° | 13,32 | 13,41 | 13,30 | 13,06 a 14,15 |
| −9° | 17,06 | 17,15 | 17,00 | 17,06 a 17,82 |
| −10° | 18,23 | 18,28 | 18,01 | |
| −12° | 19,94 | 19,91 | 19,67 | 19,81 a 20,30 |
| −13° | 20,37 | 20,32 | 20,34 | |
| −14° | 20,91 | 20,84 | 20,89 | |
| −15° | 21,07 | 20,99 | 21,32 | 21,00 a 21,75 |
| −16° | 21,19 | 21,11 | 21,41 | |
| −18° | 21,23 | 21,15 | 21,51 | |
| Meia-noite | 21,30 | 21,22 | 21,5 a 21,9 | 21,3 a 22,1 (médias anuais) |

Simulado na Chapada (olho a 1.174 m: terreno a 1.172 m e 1,80 m de altura), céu natural, sem satélites. Cada valor é a média de 3 × 3 pixels da sonda de céu inteiro (1,4°).

- **Paranal**: Patat, Ugolnikov & Postylyakov (2006). Até −15°, o polinômio da Tabela 1 (dispersão de 0,18 mag). Em −16° e −18°, a mediana dos pontos da Fig. 5. Noite: Patat (2003, 2008).
- **Outras medições**: Koomen et al. (1952), em Maryland (30 m) e Sacramento Peak (2.800 m), convertidas de luminância; médias anuais de Mauna Kea e Cerro Tololo (Krisciunas 1997, 2007).
- **Diferença na noite plena**: o zênite da Chapada em agosto tem a Via Láctea e a eclíptica altas, e a simulação inclui a poluição luminosa do local (23,3 mag/arcsec² no zênite). As medições de noite plena são de campos longe da Via Láctea.
- A concordância veio sem fator de ajuste. Antes desta revisão, a simulação estava cerca de 1 magnitude escura demais entre −10° e −14° (tabela de espalhamento múltiplo com poucas direções) e 0,3 a 0,6 magnitude escura demais na noite plena (sem luz zodiacal nem luz estelar difusa).

Para repetir a medição: abrir a página e rodar `STARMIND.validarCeu()` no console do navegador.

## Premissas

| Item | Valor adotado | Motivo |
|---|---|---|
| Satélites por camada | na proporção dos máximos da carta da SpaceX, por faixa de altitude | a carta dá máximos que somam 1.198.120 para um total de 1.000.000 |
| Ordem de lançamento | camadas abaixo de 600 km, depois 686–744 km, depois 946–1.002 km | as camadas acima de 600 km dependem de plano de descarte |
| Ritmo de lançamento | constante entre os marcos: 2 em 2027, 100.000 em 2035, 500.000 em 2038, 1.000.000 em 2040 (em 1º de julho de cada ano) | a ordem só fixa os marcos |
| Quantidade nas cenas do vídeo | o número exato do marco (2, 100.000, 500.000, 1.000.000), embora as noites das cenas caiam um ou dois meses depois de 1º de julho | a legenda fala do marco; pelo ritmo de lançamento seriam, por exemplo, 122.962 em 1º/09/2035 |
| Altitude dentro da camada | distribuição uniforme na faixa | distribuição real não publicada |
| Horário local no lançamento (camadas 2, 4 e 6) | dois planos por subcamada, às 06:00 e às 18:00, com nós em ±10° | a carta dá dois planos por subcamada, sem o horário; o pedido da SpaceX cita iluminação solar quase constante |
| Inclinação das camadas 2 e 6 | heliossíncrona exata para a altitude de cada satélite (a menos de 0,05° do valor nominal) | é o que mantém o horário local, como faz quem opera a órbita |
| Posição na órbita | sorteada, sem planos organizados | número de planos não publicado |
| Refletância difusa do painel solar | 0,05 | refletância do AI1 não publicada; célula HJT com vidro antirreflexo |
| Reflexão especular do vidro | Fresnel com F0 = 0,02; dispersão de ~1,4° | vidro com camada antirreflexo. Limite inferior medido: pico especular não resolvido a 1° na BRDF do painel da Starlink (Fankhauser et al., 2023) e disco do Sol de 0,53°; a margem acima disso, para a planicidade da asa, é estimada |
| Verso do painel | difuso, 0,2 | material não publicado |
| Corpo do satélite | 30 m², albedo 0,3 (na forma 3D, cubo de 4,5 m) | mantas térmicas e estrutura |
| Painel solar | 840 m² | 210 kW ÷ 250 W/m², valores da página oficial; a área não é publicada |
| Radiador | 160 m² em dupla face, pintura branca difusa (refletância 0,8), de lado para o Sol e para a Terra; luz da Terra numa placa vertical pelo fator de forma da esfera | área publicada; orientação pelas imagens oficiais; revestimento não publicado. Soma cerca de 0,3% à contagem a olho nu |
| Forma do AI1 | asas de 32,5 × 12,9 m, corpo de 4,5 m, radiador em duas placas de 12,75 × 6,3 m acima e abaixo do corpo; 75 m de envergadura, 30 m de altura | envergadura, altura e áreas publicadas; largura das peças deduzida das áreas |
| Albedo da Terra (luz da Terra) | 0,30, superfície difusa uniforme | albedo médio do planeta |
| Apontamento do painel solar | face das células voltada exatamente para o Sol o tempo todo, em todas as camadas | natural nas camadas heliossíncronas das 18:00, onde o Sol fica quase perpendicular à órbita; nas camadas de 30° e na camada 4 exige que o painel gire uma vez por órbita |
| Aerossol | profundidade óptica de 0,12 (ar típico) ou 0,04 (ar limpo) em 550 nm acima do observador; escala de altura de 1,5 km; dependência espectral λ^−1,3; albedo de espalhamento 0,91 | valores usuais de ar continental limpo e de noite muito transparente; sem fumaça de queimada |
| Refração na sombra da Terra | refratividade do ar ao nível do mar de 2,76 a 2,81 × 10⁻⁴ (680 a 440 nm), proporcional à densidade | fórmula de Edlén e atmosfera padrão |
| Escurecimento de borda do Sol | linear, coeficiente 0,6 | valor típico no visível |
| Redução de brilho padrão Starlink | 12 vezes | medição do Starlink V2 Mini (Mallama et al., 2023) |
| Airglow | 180 S10 no zênite; camadas de 557,7 nm a 95 km (espessura de 4 km) e de 630 nm a 250 km (25 km) | entre o mínimo (145) e o máximo solar (275), Benn & Ellison (1998) |
| Altura do olho | 1,80 m acima do chão | altura de referência de um adulto em pé |
| Tamanho dos pontos (estrelas e satélites) | no solo, desvio padrão de 4,3′, fixo no céu; na órbita, a mesma fração da imagem em qualquer campo (4,3′ com 70°; zoom como lente) | referência de 0,8 pixel numa tela 1080p com 80° de campo; o olho resolve cerca de 1′, mas pontos menores ficariam abaixo de um pixel |
| Adaptação do olho | média do céu inteiro acima do horizonte, ponderada pelo ângulo sólido | o olho se adapta ao campo de visão, não ao que está no centro dele |

## Trechos de código

Precessão nodal por J2 (vertex shader):

```glsl
float n = sqrt(MU / (a * a * a));
float rdot = -1.5 * J2 * (REQ / aJ) * (REQ / aJ) * sqrt(MU / (aJ * aJ * aJ)) * cos(inc);
float u = aOrb.w + n * uT;          // argumento de latitude
float O = aOrb.z + rdot * uT;       // RAAN
```

Brilho de um satélite (Sol direto e luz da Terra), no mesmo shader usado pela imagem e pela contagem:

```glsl
float nv = dot(uSun, v);                                    // cosseno do ângulo de fase
float Idif = RHO_ARR * A_ARR * max(nv, 0.0) / PI;           // face das células, difusa
float Ispec = nv > 0.0 ? A_ARR * Fs * D * 0.25 : 0.0;       // vidro: Fresnel × distribuição de Beckmann
float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);    // corpo
vec3 E = uEsun * (Ts * Isun + Ies) * Tv * uMitig / (dm * dm);   // sombra, luz da Terra, extinção, distância
```

Magnitude limite a olho nu pelo brilho do céu na direção do satélite:

```glsl
float sb = -2.5 * log10f(skyLum * 2.35e-11 / 1.8504) - 26.74;            // mag/arcsec²
float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.316 - sb / 5.0) + 1.0);
```

Essa é a relação de Schaefer (1990). Com o limiar de Crumey (2014) no lugar dela e fator de campo de 1,4 a 2,4, a contagem de 2040 muda de −7% a +9% (−2% com o valor típico, 2), e a fração de estrelas escondida pela luz dos satélites no pico cai de 24% para 13% a 14% (`analysis/crumey_limit.py`).

## Referências

- FCC, ordem DA 26-1273 (Starmind): https://docs.fcc.gov/public/attachments/DA-26-1273A1.txt
- SpaceX, carta à FCC de 29/05/2026 (tabela orbital com máximos por camada e planos): https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/52755717cf894b1068ecb8a42f851ce9
- Starmind (satélite): https://en.wikipedia.org/wiki/Starmind_(satellite)
- Página oficial do AI1 (envergadura, altura, painel solar e radiador): https://www.spacex.com/spacexsi/starmind
- Outras descrições do AI1: https://www.notebookcheck.net/SpaceX-lists-AI1-satellite-cooling-specs-for-Starmind-data-center-in-space.1340218.0.html e https://optimusk.blog/blog/starmind-satellite-specs/
- Autorização da FCC: https://siliconangle.com/2026/11/25/fcc-clears-spacex-to-put-up-to-1-million-starmind-data-centers-in-space/
- Reflexão medida das superfícies da Starlink (BRDF de laboratório): Fankhauser, Tyson e Askari (2023), *Satellite Optical Brightness*, https://arxiv.org/abs/2305.11123
- Fotometria do Starlink V2 Mini (Mallama et al.): https://arxiv.org/pdf/2306.06657 e https://www.arxiv.org/pdf/2309.14152
- Redução de brilho da Starlink: https://starlink.com/public-files/Gen2StarlinkSatellites.pdf
- Espalhamento atmosférico: Bruneton (2017); Hillaire (2020), *A Scalable and Production Ready Sky and Atmosphere Rendering Technique*
- Profundidade óptica de Rayleigh: Bodhaine et al. (1999), *On Rayleigh Optical Depth Calculations*
- Densidade do ar: *U.S. Standard Atmosphere, 1976*
- Refratividade do ar: Edlén (1966), *The Refractive Index of Air*
- Brilho do céu no crepúsculo: Patat, Ugolnikov & Postylyakov (2006), *UBVRI twilight sky brightness at ESO-Paranal*, https://arxiv.org/abs/astro-ph/0604128; Koomen et al. (1952), https://doi.org/10.1364/JOSA.42.000353
- Brilho do céu noturno e seus componentes: Benn & Ellison (1998), https://arxiv.org/abs/astro-ph/9909153; Patat (2003), https://arxiv.org/abs/astro-ph/0301115; Patat (2008), https://arxiv.org/abs/0801.2270; Krisciunas (1997), https://arxiv.org/abs/astro-ph/9706111; Krisciunas et al. (2007), https://arxiv.org/abs/0705.1153
- Luz zodiacal: Levasseur-Regourd & Dumont (1980)
- Estrelas: Hoffleit & Warren (1991), *Yale Bright Star Catalogue*, 5ª edição (CDS V/50)
- Relevo: NASA SRTM (SRTMGL1), cópia pública em https://registry.opendata.aws/terrain-tiles/
- Rugosidade da superfície do mar: Cox e Munk (1954)

## Licenças de terceiros

- Texturas em `textures/`: Solar System Scope, CC BY 4.0, a partir de NASA Blue Marble e Black Marble. O crédito aparece na interface e no fim do vídeo.
- Relevo em `textures/terrain.js`: NASA SRTM, domínio público.
- Estrelas em `js/data/stars.js`: Yale Bright Star Catalogue, distribuído pelo CDS.
- Fontes tipográficas em `js/fonts.js`: Rajdhani (Indian Type Foundry) e Inter (Rasmus Andersson), SIL Open Font License 1.1 (`js/LICENSE-fonts-OFL.txt`).
- mp4-muxer e webm-muxer (Vanilagy), licença MIT (`js/vendor/`).

## Limitações

- Relevo real só na Chapada dos Veadeiros; nos outros locais o relevo é procedural.
- O ar não inclui fumaça de queimadas, comum no Cerrado em agosto e setembro, que reduziria as contagens.
- A luz dos satélites espalhada pela atmosfera é calculada numa atmosfera plana, com a luz agrupada em células de 5,6°. Perto do horizonte a aproximação é mais grosseira.
- Sem planetas. A refração entra só na sombra da Terra sobre os satélites: o Sol e as estrelas perto do horizonte não são elevados por ela. As estrelas não têm movimento próprio.
- A sombra da Terra usa uma atmosfera limpa e sem nuvens. Nuvens altas no terminador deixariam a borda da sombra mais escura.
- Luz zodiacal a menos de 90° do Sol por aproximação analítica, com incerteza de dezenas de por cento.
- As contagens a olho nu dependem da refletância do painel, valor estimado: o brilho é proporcional a ela.
- A forma 3D dos satélites próximos tem as proporções deduzidas das medidas publicadas e o corpo como cubo, sem sombras de uma peça sobre a outra.
- A contagem considera cada satélite como um ponto parado. Não modela a facilidade maior de perceber pontos em movimento nem a dificuldade de separar pontos muito próximos.
