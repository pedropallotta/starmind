# Um milhão de satélites no céu noturno: simulação física da visibilidade a olho nu da constelação Starmind

*One million satellites in the night sky: physical simulation of the naked-eye visibility of the Starmind constellation*

**Pedro Pallotta\***

Space Orbit

Versão provisória de 29 de novembro de 2026. Manuscrito não submetido a periódico e não revisado por pares. Elaborado com apoio de modelos de inteligência artificial (Seção 2.9). O trabalho não teve financiamento, e o autor declara não haver conflito de interesses.

\* Graduado em Gestão de Tecnologia da Informação e MBA em Gestão Empresarial pela Universidade Cruzeiro do Sul. Cursou as graduações em Geofísica e em Meteorologia na Universidade de São Paulo, sem concluí-las; vem desses estudos a base de física e matemática usada neste artigo. Vínculo: Space Orbit. E-mail: pallottapedro@gmail.com.

## Resumo

Estima-se quantos dos até 1.000.000 de satélites da constelação Starmind seriam visíveis a olho nu de um local tropical escuro, sem redução de brilho. Uma simulação calcula, para cada satélite, a posição, o brilho das superfícies (dimensões publicadas e refletâncias presumidas), a sombra da Terra e o fundo do céu, que define o limite do olho em cada direção. A constelação é repartida em proporção aos máximos por camada informados pela SpaceX, em três cenários para o horário local, não publicado, dos planos heliossíncronos. No zênite, o céu simulado difere menos de 0,3 magnitude de medições no crepúsculo; em 1.173 observações de satélites Starlink, a lei de reflexão prevê magnitudes 0,65 mais brilhantes, em média. Na Chapada dos Veadeiros, 56 minutos após o pôr do sol, são visíveis de 13 mil a 35 mil satélites com 1.000.000 em órbita, conforme a configuração dos planos (21 mil na referência, com apontamento perfeito), e de 1,0 mil a 2,2 mil com 100.000. Somadas combinações pessimista e otimista das demais premissas, a contagem vai de 6 mil a 75 mil; pesam mais a luz que atravessa o painel, a orientação do radiador, o brilho do corpo e a posição dos planos. Há satélites visíveis por 2 h 20 min em cada ponta da noite. Na referência, superam em 24 vezes as estrelas visíveis pelo mesmo critério, e sua luz espalhada na atmosfera esconde de 14% a 25% delas. A constelação poria no céu de milhares a dezenas de milhares de satélites visíveis.

**Palavras-chave:** megaconstelações de satélites; brilho do céu noturno; visibilidade a olho nu; poluição luminosa; simulação numérica.

## Abstract

This work estimates how many of the up to 1,000,000 satellites of the Starmind constellation would be visible to the naked eye from a dark tropical site, with no brightness mitigation. A simulation computes, for each satellite, its position, the brightness of its surfaces (published dimensions and assumed reflectances), the Earth's shadow, and the sky background, which sets the limiting magnitude in each direction. The constellation is divided in proportion to the per-shell maxima filed by SpaceX, in three scenarios for the unpublished local time of the Sun-synchronous planes. At the zenith, the simulated sky is within 0.3 magnitude of twilight measurements; applied to 1,173 observations of Starlink satellites, the reflection law predicts magnitudes 0.65 too bright on average. At Chapada dos Veadeiros, 56 minutes after sunset, 13 to 35 thousand satellites are visible with 1,000,000 in orbit, depending on the configuration of the planes (21 thousand in the reference scenario, which assumes perfect pointing), and 1.0 to 2.2 thousand with 100,000. Adding pessimistic and optimistic combinations of the other assumptions, the count goes from 6 to 75 thousand; the light transmitted through the solar array, the radiator orientation, the brightness of the bus and the position of the orbital planes matter most. Satellites are visible for 2 h 20 min at each end of the night. In the reference scenario they outnumber the stars visible by the same criterion 24 to 1, and the light they scatter in the atmosphere hides 14% to 25% of those stars. The full constellation would place thousands to tens of thousands of naked-eye satellites in the sky.

**Keywords:** satellite megaconstellations; night sky brightness; naked-eye visibility; light pollution; numerical simulation.

## 1 Introdução

Em 25 de novembro de 2026, a Comissão Federal de Comunicações dos Estados Unidos (FCC) autorizou, em parte e com condições, a constelação Starmind da SpaceX, de até 1.000.000 de satélites, centros de dados em órbita baixa, com prazos para 100.000 satélites em 2035, 500.000 em 2038 e 1.000.000 em 2040; as camadas acima de 600 km dependem da aprovação posterior do plano de descarte (FCC, 2026). Cada satélite AI1 tem 75 m de envergadura, 30 m de altura, um painel solar de 210 kW e um radiador de 160 m² (SpaceX, 2026).

Um satélite em órbita baixa é visível do solo quando reflete a luz do Sol para um observador que já está no escuro, o que acontece no começo e no fim da noite. Se ele é percebido a olho nu depende de três fatores: a luz que chega a ele, a luz que suas superfícies devolvem na direção do observador e o brilho do fundo do céu nessa direção. Com centenas de milhares de satélites, a luz deles espalhada pela atmosfera também passa a clarear o fundo do céu.

O efeito das grandes constelações sobre o céu é estudado desde o início da Starlink. McDowell (2020) e Hainaut e Williams (2020) estimaram quantos satélites ficam acima do horizonte e iluminados conforme a latitude, a estação e a hora da noite, e o efeito sobre observações astronômicas; Bassa, Hainaut e Galadí-Enríquez (2022) estenderam essa análise com simulações analíticas. Lawler, Boley e Rein (2022) previram a visibilidade de 65.000 satélites e concluíram que as latitudes próximas de 50° seriam as mais afetadas. Kocifaj *et al.* (2021) e Barentine *et al.* (2023) trataram o brilho difuso, a luz somada de objetos que não são vistos um a um. Fankhauser, Tyson e Askari (2023) modelaram o brilho dos satélites Starlink com curvas de reflexão medidas em laboratório e com a luz da Terra.

Em 2026, pelo menos três trabalhos trataram constelações de centros de dados em órbita, a classe da Starmind. Boley, Lawler e Rein (2026) simularam cerca de 1,2 milhão de satélites da SpaceX, cada um como uma esfera lambertiana com 160 m² de área vezes albedo, e obtiveram cerca de 100 mil satélites mais brilhantes que a magnitude 6 às 18 h, a 30° de latitude, no inverno, contra 1.700 estrelas, contadas com a mesma extinção. Jangid *et al.* (2026) usaram curvas de reflexão medidas, com o painel apontado 20° fora da direção do Sol, para avaliar o efeito de cerca de 1 milhão de satélites sobre o Observatório Vera C. Rubin, e encontraram um aumento do brilho do céu de mais de 1.000% perto do crepúsculo. Hainaut (2026) mostrou que, se esses satélites tivessem magnitude 5 a 550 km de distância, cerca de 2.000 seriam mais brilhantes que V = 7, limite que aquele trabalho toma para o olho nu, uma hora após o pôr do sol, e concluiu que, mesmo com satélites de magnitude 7, a população total deveria ficar abaixo de cerca de 100.000 para limitar as perdas nas observações.

A pergunta sobre quantos satélites seriam visíveis já tem, portanto, respostas publicadas, e elas diferem por um fator de cerca de 50, com modelos de brilho e cortes de magnitude diferentes. Os dois trabalhos que contam satélites visíveis decidem o que é visível por um corte fixo de magnitude; os três descrevem o satélite como uma esfera, como um objeto de magnitude padrão ou como um Starlink ampliado, com curvas de reflexão medidas.

Este trabalho faz uma estimativa independente, com três perguntas:

a) quantos satélites Starmind seriam visíveis a olho nu ao mesmo tempo, de um local de céu escuro, em cada marco da constelação;

b) como eles se distribuem no céu;

c) por quanto tempo da noite permanecem visíveis.

Em relação aos trabalhos citados, ele acrescenta quatro elementos:

a) o limite de visibilidade é calculado em cada direção a partir do brilho do fundo do céu, que inclui o crepúsculo e a luz dos próprios satélites espalhada pela atmosfera;

b) o satélite é descrito pelas superfícies do AI1, com as medidas publicadas e o painel plano apontado para o Sol;

c) a constelação segue os máximos por camada e os planos por subcamada informados pela SpaceX, em três cenários para o horário local dos planos, e a diferença para a estimativa publicada mais próxima é decomposta fator a fator;

d) o observador está num local tropical de céu escuro, no Brasil.

As respostas vêm de uma simulação numérica desenvolvida pelo Space Orbit. Cada etapa é calculada a partir de modelos físicos e de dados publicados; onde não há dado, adota-se uma premissa declarada (Apêndice A), e nenhuma contagem foi ajustada depois de calculada. O mesmo cálculo produz as imagens e as contagens, de modo que umas não podem divergir das outras. Nenhuma medida de redução de brilho dos satélites é considerada. O observador fica na Chapada dos Veadeiros, em Goiás, um dos céus mais escuros do Brasil, em noites de lua nova.

A Seção 2 descreve o modelo. A Seção 3 compara com medições o brilho do céu simulado e o modelo de brilho dos satélites e testa o cálculo da luz espalhada. A Seção 4 apresenta os resultados, a Seção 5 compara os resultados com a literatura e discute as incertezas e as limitações, e a Seção 6 conclui. O Apêndice A lista as premissas adotadas onde não há dado publicado.

## 2 Métodos

Para cada satélite, a cada instante, a simulação segue a luz do Sol até o olho do observador, nas etapas da Figura 1. A luz atravessa a atmosfera rasante antes de chegar ao satélite (Seção 2.3), é refletida pelas superfícies dele, junto com a luz que a Terra iluminada lhe envia (Seção 2.2), e atravessa de novo a atmosfera até o observador (Seção 2.4). O brilho que chega ao olho é então comparado com o limite de detecção, que depende do brilho do fundo do céu naquela direção (Seção 2.6).

**Figura 1** – Etapas do cálculo de visibilidade de um satélite

&#91;embedded content\]

Fonte: elaborada pelo autor.

Nota: A coluna da esquerda segue a luz do Sol até o olho; à direita estão as duas entradas laterais, a luz da Terra e o brilho do fundo do céu. T\_s e T\_v são as transmitâncias da Equação 5, e m\_lim é a magnitude limite da Equação 6.

### 2.1 Constelação e órbitas

Os satélites ocupam as seis camadas orbitais da ordem DA 26-1273 (FCC, 2026), listadas na Tabela 1. A ordem dá a altitude e a inclinação de cada camada e remete a uma carta da SpaceX à FCC (Tenge-Rietberg, 2026), de onde vem a tabela. Na carta, cada camada é um grupo de 10 a 25 subcamadas de altitudes próximas, e a tabela traz também o número de planos orbitais por subcamada e o máximo de satélites por camada. Neste trabalho, camada é cada uma das seis linhas da Tabela 1; subcamada, cada altitude nominal dentro de uma camada; e plano, cada plano orbital de uma subcamada.

**Tabela 1** – Camadas orbitais da constelação Starmind na ordem da FCC e na carta da SpaceX, e satélites por camada no modelo

| Camada | Altitude (km) | Inclinação (°) | Subcamadas | Planos por subcamada | Máximo de satélites | Satélites no modelo | Plano orbital em relação ao Sol |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 550–568 | 26–32 | 10 | 30 | 99.900 | 83.414 | nós em todas as longitudes |
| 2 | 565–585 | 97,7 | 10 | 2 | 99.980 | 83.414 | heliossíncrona: horário local fixo |
| 3 | 686–718 | 30 | 25 | 30 | 249.750 | 206.411 | nós em todas as longitudes |
| 4 | 707–744 | 97,2 | 22 | 2 | 244.860 | 206.411 | não heliossíncrona: o horário local atrasa cerca de 3,1 h por ano |
| 5 | 946–978 | 30 | 25 | 30 | 249.750 | 210.175 | nós em todas as longitudes |
| 6 | 967–1.002 | 99,4 | 22 | 2 | 253.880 | 210.175 | heliossíncrona: horário local fixo |

Fonte: elaborada pelo autor, com dados de FCC (2026) e Tenge-Rietberg (2026).

Nota: Altitude e inclinação constam da ordem e da carta; subcamadas, planos e máximos, só da carta. Os máximos somam 1.198.120, e o total autorizado é de 1.000.000. As duas últimas colunas são deste trabalho.

Os máximos da carta somam 1.198.120 satélites, para um total autorizado de 1.000.000, e a carta não diz como o total se reparte entre as camadas. Aqui ele é repartido na proporção dos máximos, por faixa de altitude: 16,7% abaixo de 600 km, 41,3% entre 686 e 744 km e 42,0% entre 946 e 1.002 km, com metade de cada faixa em cada inclinação. Nenhuma camada passa do seu máximo. A ordem de lançamento é de baixo para cima, e o ritmo é constante entre os marcos (Apêndice A).

As órbitas são circulares. O achatamento da Terra, representado pelo termo J2 do campo gravitacional, faz o plano de cada órbita girar em torno do eixo polar à taxa

```latex
\dot{\Omega} = -\frac{3}{2}\, J_2 \left(\frac{R_\oplus}{a}\right)^{2} n \cos i \qquad (1)
```

em que Ω é a longitude do nó ascendente, R⊕ o raio equatorial da Terra, a o raio da órbita, n o movimento médio e i a inclinação. Nas camadas heliossíncronas, essa rotação acompanha o movimento médio do Sol, de 360° por ano, e o plano mantém o horário solar médio. Em relação ao Sol verdadeiro, o plano se adianta ou se atrasa até 16 minutos ao longo do ano, pela equação do tempo, o que tem efeito sobre as contagens (Seção 4.5). A simulação usa a inclinação heliossíncrona exata para a altitude de cada satélite, a menos de 0,1° do valor nominal da camada.

A camada 4 é a exceção. Entre 707 e 744 km, a inclinação heliossíncrona vai de 98,2° a 98,4°; com os 97,2° da ordem e da carta, a Equação 1 dá 313° por ano, e o horário local dos planos atrasa cerca de 3,1 horas por ano. O valor de 97,2° só é heliossíncrono a 446 km, abaixo de todas as camadas, ao passo que os valores das camadas 2 e 6 são os do meio de cada faixa. É provável, portanto, que se trate de um erro de um dígito para 98,2°; os dois documentos, porém, trazem 97,2°, e a ordem descreve a constelação como de inclinações de 30° e heliossíncronas. As duas leituras são tratadas neste trabalho. Na de referência, que segue o valor escrito, os satélites dessa camada são lançados nos mesmos horários das camadas 2 e 6, e cada um deriva desde a própria data de lançamento; em 2040 os nós estão espalhados por quase todos os horários locais, o que equivale a planos criados ao longo de toda a implantação. Na outra leitura, a camada recebe a inclinação heliossíncrona de sua altitude. Um terceiro caso, em que a camada deriva em planos inteiros, todos na mesma posição em relação ao Sol, mostra quanto a contagem depende da época (Seção 5.2.1).

Nem a ordem nem a carta informam o horário local dos planos das camadas 2, 4 e 6, nem a tolerância do nó ascendente. A carta dá dois planos por subcamada, e a SpaceX (2026) cita energia solar contínua em órbita heliossíncrona, o que requer planos próximos do terminador. Numa mesma altitude há dois planos heliossíncronos sobre o terminador: um com o nó ascendente às 06:00 de hora local e outro às 18:00. Três cenários de constelação representam leituras possíveis e são apresentados lado a lado nos resultados:

a) nós em ±10°, o cenário de referência: dois planos por subcamada, com o nó ascendente às 06:00 e às 18:00 e um desvio próprio de cada plano, uniforme em ±10° (±40 minutos), a mesma dispersão que Boley, Lawler e Rein (2026) adotam;

b) nós exatos: os mesmos planos, com o nó ascendente exatamente às 06:00 e às 18:00;

c) todos às 18:00: um plano por satélite, com o nó ascendente às 18:00 e dispersão gaussiana de 45 minutos de desvio padrão. Esse cenário não tem os dois planos por subcamada da carta e é o mais favorável à visibilidade.

Nas camadas 1, 3 e 5, os nós se distribuem por todas as longitudes. A constelação é gerada por uma semente fixa. Cada satélite recebe altitude, inclinação, plano, posição inicial e data de lançamento próprios, e seus elementos são propagados até o instante de cada cena. As posições do Sol e da Lua vêm de efemérides para a data, a rotação da Terra segue o tempo sideral médio de Greenwich, e as estrelas recebem a precessão de J2000 até a data.

### 2.2 Geometria e fotometria do satélite

O brilho de cada satélite é a soma da luz que cada superfície do AI1 reflete na direção do observador. A SpaceX (2026) publica as seguintes medidas: envergadura de 75 m e altura de 30 m, com o satélite aberto; painel solar de 210 kW, com densidade de potência de 250 W/m²; radiador líquido desdobrável de 160 m²; e carga de computação de até 250 kW de pico e 175 kW médios, com 75 kW por tonelada. A área do painel não é publicada; aqui ela é obtida da potência dividida pela densidade de potência, 210 kW ÷ 250 W/m² = 840 m².

A Figura 2 reproduz as imagens oficiais. O satélite tem duas asas de painéis solares, um corpo central e o radiador, uma placa vertical perpendicular às asas.

**Figura 2** – Satélite AI1 em imagens oficiais: (a) visão geral; (b) radiador visto de frente

&#91;image: AI1, visão geral, imagem oficial da SpaceX\]

(a) Visão geral.

&#91;image: AI1, radiador líquido desdobrável, imagem oficial da SpaceX\]

(b) Radiador visto de frente, com o corpo no meio.

Fonte: SpaceX (2026). Imagens reproduzidas sob a licença Creative Commons Atribuição-NãoComercial (CC BY-NC), conforme os termos de uso da SpaceX.

O modelo geométrico adotado segue essa disposição, e as proporções saem das medidas publicadas: duas asas de 32,5 × 12,9 m, que somam 840 m²; radiador em duas placas de 12,75 × 6,3 m, que somam 160 m², acima e abaixo do corpo; e um corpo cúbico de 4,5 m, ligado às asas por hastes. A Figura 3 mostra o modelo como ele aparece na simulação e, ao lado, o albedo de cada superfície. O brilho de uma superfície é o produto do albedo pela luz que ela recebe: os painéis são escuros, mas recebem o Sol de frente; o radiador é claro, mas fica de lado para o Sol e recebe apenas a luz da Terra, que sobre as faces dele, nessa cena, equivale a cerca de 0,1% da luz solar direta. Por isso o radiador, a superfície de maior albedo, é a mais escura da imagem. As medidas do corpo não são publicadas e constam como premissa no Apêndice A.

**Figura 3** – Modelo do AI1 na simulação: (a) brilho calculado; (b) albedo de cada superfície

&#91;image: Modelo do AI1 na simulação: brilho calculado e mapa de albedo\]

Fonte: elaborada pelo autor.

Nota: Satélite vizinho a 52 km, visto de outro AI1 em 26 de novembro de 2040, com campo de visão de 0,21°. Em (a), o brilho está em escala linear com correção de gama, normalizado pela superfície mais brilhante: o corpo (albedo 0,3, Sol direto) é cerca de 6 vezes mais brilhante que os painéis (albedo 0,05, Sol direto), e os painéis são 54 vezes mais brilhantes que o radiador (albedo 0,8, apenas luz da Terra). Em (b), as mesmas superfícies aparecem sob iluminação uniforme, que mostra apenas o albedo: radiador claro, corpo intermediário, painéis escuros.

As refletâncias não foram publicadas. O Quadro 1 lista os valores adotados, de materiais equivalentes, e a fonte de luz de cada superfície.

**Quadro 1** – Superfícies do AI1 consideradas no cálculo de brilho

| Superfície | Área (m²) | Reflexão | Fonte de luz |
| --- | --- | --- | --- |
| Painel solar, face das células | 840 | difusa, albedo 0,05 | Sol e luz da Terra |
| Painel solar, vidro | 840 | especular: Fresnel com F0 = 0,02 e distribuição de Beckmann com dispersão de 1,4° | Sol e Terra refletida |
| Painel solar, verso | 840 | difusa, albedo 0,2 | luz da Terra |
| Corpo | 30 (seção média) | esfera difusa, albedo 0,3 | Sol e luz da Terra |
| Radiador | 160, duas faces | difusa, albedo 0,8 | luz da Terra (fica de lado para o Sol) |

Fonte: elaborada pelo autor.

Nota: A área do radiador é a publicada por SpaceX (2026), e a do painel deriva da potência e da densidade de potência publicadas; as demais grandezas são premissas (Apêndice A).

O painel mantém a face das células voltada para o Sol. Nessa geometria, a intensidade refletida por cada superfície depende do ângulo de fase α, o ângulo entre o Sol e o observador vistos do satélite:

```latex
I_{painel} = \frac{\rho_p A_p}{\pi}\,\max(\cos\alpha,\,0) \qquad (2)
```

```latex
I_{vidro} = \frac{A_p\, F(\alpha)\, D(\alpha)}{4} \qquad (3)
```

```latex
I_{corpo} = \frac{\rho_c A_c}{\pi}\,\Phi_L(\alpha) \qquad (4)
```

Nas Equações 2 a 4, I é a intensidade refletida por unidade de irradiância incidente, em m² por esferorradiano, ρ é o albedo e A a área de cada superfície. No reflexo do vidro, F e D são calculados no semivetor entre as direções do Sol e do observador, que faz α/2 com a normal do painel: F = F0 + (1 − F0)(1 − cos(α/2))⁵ é o fator de Fresnel na aproximação de Schlick, com F0 = 0,02, e D = exp(−tan²(α/2)/m²)/(π m² cos⁴(α/2)) é a distribuição de Beckmann das inclinações do vidro, com inclinação quadrática média m = 0,025; não há termo de sombreamento entre facetas, e o disco do Sol não é convoluído. Na Equação 4, usa-se Φ\_L(α) = (2/3π)\[sen α + (π − α) cos α\] a função de fase de uma esfera lambertiana, que vale 2/3 em α = 0; A\_c é a seção transversal do corpo. A Equação 2 tem uma consequência importante para a Seção 4: o painel só contribui quando o observador o vê de frente (cos α > 0), ou seja, do lado oposto ao Sol. O reflexo do vidro (Equação 3) volta para o lado do próprio Sol e só aparece com ângulo de fase de poucos graus, isto é, em satélites a poucos graus do ponto oposto ao Sol. Para um observador no solo, quase toda essa região do céu está na sombra da Terra, e o reflexo alcança apenas os satélites junto à borda da sombra. A dispersão angular adotada para o reflexo, arctan m, é de 1,4°. Duas referências situam esse valor: o disco do Sol, de 0,53°, é o limite inferior da largura do reflexo, e a curva de reflexão do painel solar da Starlink medida em laboratório, com resolução de 1°, não resolve o pico especular, o que indica largura própria do vidro menor que 1° (Fankhauser; Tyson; Askari, 2023). A margem acima desses dois valores representa a planicidade da asa, que não é publicada.

A parte iluminada da Terra que o satélite enxerga também o ilumina. Essa luz da Terra é o fluxo vetorial M, a integral da radiância do solo multiplicada pela direção de chegada, sobre a parte iluminada da calota visível. A Terra é tratada como superfície difusa de albedo 0,30, sem atmosfera nem nuvens: a radiância de cada ponto do solo é 0,30/π vezes a irradiância solar e o cosseno do ângulo zenital do Sol nesse ponto. M é tabelado em função da altitude do satélite e da altura do Sol no ponto abaixo dele. Cada superfície plana responde com ρA/π vezes a componente de M na sua normal e o cosseno do ângulo de visão, e o corpo, com a Equação 4 aplicada ao módulo e à direção de M. A luz da Terra ilumina o corpo, a face das células, o verso do painel e o radiador, além de aparecer refletida no vidro. Para o radiador, que é uma placa vertical, usa-se o fator de forma entre uma esfera e uma placa. Ao anoitecer, os satélites visíveis estão perto do terminador, e o corpo deles recebe, como luz da Terra, de 1% a 5% do fluxo solar direto; as faces do radiador, voltadas para os lados, recebem menos (Figura 3).

A iluminância que chega ao observador reúne todos os termos:

```latex
E = E_\odot\, \frac{\left(T_s\, I_{sol} + I_{Terra}\right) T_v}{d^{2}} \qquad (5)
```

em que E⊙ é a irradiância solar, T\_s a fração da luz do Sol que chega ao satélite (Seção 2.3), I\_sol a soma das Equações 2 a 4, I\_Terra a intensidade devida à luz da Terra, T\_v a transmitância da atmosfera entre o satélite e o observador (Seção 2.4) e d a distância.

### 2.3 Sombra da Terra

Um satélite só reflete a luz do Sol enquanto está fora da sombra da Terra, e a borda dessa sombra não é nítida. Para cada ponto do disco solar, o raio que chega ao satélite atravessa a atmosfera a uma certa altura mínima, e a atmosfera age sobre ele de três modos:

a) desvia o raio na direção da Terra, por refração, em 1,03° para um raio rasante ao solo, 0,42° a 10 km de altura e 0,09° a 20 km (a refração é integrada ao longo de um raio reto; a integral completa dá cerca de 1,10° para o raio rasante, diferença sem efeito nas contagens);

b) enfraquece e avermelha o raio, pelos mesmos processos de extinção da Seção 2.4, de modo que a 20 km de altura passam 54% do vermelho, 18% do verde e 33% do azul;

c) dilui o feixe, porque raios vizinhos são desviados por ângulos diferentes, o que reduz o brilho a cerca de 10% nos raios rasantes ao solo.

A refratividade do ar segue Edlén (1966) e é proporcional à densidade.

A fração de luz que chega ao satélite, T\_s na Equação 5, é a integral desses três efeitos sobre o disco solar, com a área exata de cada faixa do disco e escurecimento de borda linear, de coeficiente 0,6.

A Figura 4 compara o resultado com o cone geométrico de sombra, sem atmosfera. No cone geométrico, a luz vai de 0% a 100% enquanto o centro do Sol sobe de 0,27° abaixo para 0,27° acima do limbo, o que corresponde a uma penumbra de 34 km de largura a 1.000 km de altitude. Com a atmosfera, a transição se estende por cerca de 120 km. No verde, metade da luz só chega com o centro do Sol 0,47° acima do limbo, porque a baixa atmosfera é quase opaca num percurso rasante; a sombra efetiva fica cerca de 30 km maior que a geométrica. No sentido oposto, a refração leva luz fraca e avermelhada até 1° para dentro da sombra geométrica: com o Sol 0,5° abaixo do limbo, ainda chegam 3,7% do vermelho, contra 0,4% do verde. É a mesma luz que avermelha a Lua nos eclipses.

**Figura 4** – Fração da luz do Sol que chega a um satélite a cerca de 1.000 km de altitude, em função da posição do Sol em relação ao limbo da Terra

&#91;embedded content\]

Fonte: elaborada pelo autor.

Nota: Fração T\_s, em %, em função da posição do centro do Sol em relação ao limbo da Terra visto do satélite, em graus. Curvas contínuas: modelo com atmosfera, em três faixas de cor. Curva tracejada: cone de sombra sem atmosfera.

O efeito sobre as contagens é pequeno. Na cena de 2040 ao anoitecer, cerca de 2.000 dos 93 mil satélites acima do horizonte estão na faixa de transição. A refração entra apenas na luz que ilumina os satélites; as posições aparentes do Sol e das estrelas não são corrigidas por ela.

### 2.4 Atmosfera e fundo do céu

O brilho do fundo do céu define o satélite mais fraco que o olho consegue perceber (Seção 2.6), e por isso é calculado com o mesmo nível de detalhe que o brilho dos satélites.

A atmosfera tem três componentes. As moléculas do ar espalham a luz segundo Rayleigh, com a profundidade óptica de Bodhaine *et al.* (1999) e a densidade da atmosfera padrão (NOAA; NASA; USAF, 1976), tabelada até 100 km. O aerossol espalha segundo Mie, com albedo de espalhamento de 0,91, dependência espectral λ^−1,3, escala de altura de 1,5 km e função de fase P(θ) = (3/8π)(1 − g²)(1 + cos²θ)/\[(2 + g²)(1 + g² − 2g cos θ)^1,5\], com fator de assimetria g = 0,80. O ozônio apenas absorve. Dois níveis de aerossol são considerados: ar típico, com profundidade óptica de 0,12 em 550 nm acima do observador, que é o padrão dos resultados; e ar limpo, com 0,04. Na altitude da Chapada, a extinção total no zênite fica em 0,25 e 0,17 magnitude por massa de ar, respectivamente.

O transporte da luz usa tabelas pré-calculadas de transmitância e de espalhamento (Bruneton; Neyret, 2008; Bruneton, 2017), com o espalhamento múltiplo de Hillaire (2020) integrado em 576 direções por ponto. O terminador considera a fração exata do disco solar acima do horizonte, e a Lua ilumina o céu com a fase da data. A mesma tabela de transmitância fornece T\_v na Equação 5, de modo que um satélite perto do horizonte fica mais fraco e mais vermelho. O cálculo é feito em três comprimentos de onda (680, 550 e 440 nm). A magnitude V de um satélite e o brilho do fundo do céu vêm da soma das três faixas com os pesos de luminância 0,2126, 0,7152 e 0,0722, referida à irradiância solar em 550 nm, com V = −26,74 para o Sol; para uma superfície cinza, essa normalização difere em 0,05 magnitude da soma ponderada do próprio espectro solar, diferença igual para os satélites e para o fundo.

Além da luz solar espalhada, o fundo do céu recebe as seguintes fontes: o airglow, nas linhas de 557,7 nm (camada a 95 km) e de 630 nm (a 250 km), com 180 S10 no zênite (a unidade S10 equivale a uma estrela de magnitude 10 por grau quadrado) e atenuado pelo ar abaixo das camadas; a luz zodiacal (Levasseur-Regourd; Dumont, 1980) e a luz estelar difusa (Benn; Ellison, 1998); a Via Láctea, por um modelo analítico em coordenadas galácticas, com brilho superficial de 22,3 mag/arcsec² nas bordas da faixa a 20,5 no bojo; as 9.096 estrelas do Yale Bright Star Catalogue (Hoffleit; Warren, 1991), com a cor dada pelo índice B−V; e a poluição luminosa, calculada a partir do mapa noturno Black Marble, da National Aeronautics and Space Administration (NASA), num raio de 400 km, que resulta em 23,3 mag/arcsec² no zênite da Chapada. Nesse cálculo, cada ponto iluminado do mapa contribui para o zênite com o seu brilho dividido pela distância elevada a 2,5, e a escala é fixada por um único ponto de referência, o céu de 17,5 mag/arcsec² adotado para o centro de São Paulo; o brilho artificial cresce do zênite para o horizonte por uma lei empírica. É um modelo simplificado, sem validação própria.

A última fonte é a luz dos próprios satélites espalhada pela atmosfera. A irradiância de todos os satélites, antes da extinção, é somada num mapa do céu de 32 × 32 células, de cerca de 5,6° de lado, e cada célula é tratada como uma fonte no seu centro. Para cada direção do céu, soma-se a luz de cada célula espalhada em direção ao observador, numa atmosfera plana com os mesmos perfis verticais de ar, de aerossol e de ozônio do modelo do céu. São três parcelas: o espalhamento simples pelo ar e o pelo aerossol, com as respectivas funções de fase, e o espalhamento múltiplo, que inclui a luz refletida pelo solo (albedo de 0,30, Quadro 2) e vem da mesma tabela de Hillaire (2020) usada para a luz do Sol e da Lua. As três são tabeladas em função do ângulo zenital da direção e do da fonte. O ângulo de espalhamento tem mínimo de 3°, porque o halo mais próximo de cada satélite pertence à imagem do próprio ponto. O teste do módulo está na Seção 3.3, e o efeito sobre o fundo do céu e sobre as estrelas, na Seção 4.6.

### 2.5 Superfície e relevo

No solo, o observador está sobre o relevo da Chapada dos Veadeiros, obtido do levantamento Shuttle Radar Topography Mission (SRTM), da NASA, com resolução de 30 m, em dois mapas que cobrem ±12 km e ±96 km em torno dele. Um satélite encoberto pelo relevo não é desenhado nem contado. Na vista de órbita (Seção 2.7), a Terra tem texturas de dia e de noite, nuvens e o reflexo do Sol no oceano, calculado pela distribuição de inclinações da superfície do mar de Cox e Munk (1954).

### 2.6 Modelo do observador e critério de visibilidade

No solo, a imagem representa o que uma pessoa de pé vê a olho nu, com o olho a 1,80 m do chão. A exposição é limitada à de um olho adaptado ao escuro: nunca passa do ponto em que uma estrela de magnitude 6 fica no limiar de visibilidade. A adaptação segue a média do céu inteiro acima do horizonte, ponderada pelo ângulo sólido, e não depende da direção do olhar. Há perda de cor em baixa luminância, como na visão noturna. Estrelas e satélites são desenhados como pontos de tamanho angular fixo, com desvio padrão de 4,3′.

Para decidir se um satélite é visível, calcula-se a magnitude limite a olho nu na direção dele, a partir do brilho do fundo do céu S, em mag/arcsec², pela relação derivada da Equação 2 de Schaefer (1990), no ramo de visão noturna, com o brilho do fundo convertido de nanolamberts para mag/arcsec²:

```latex
m_{lim} = 7{,}93 - 5 \log_{10}\!\left(10^{\,4{,}316 - S/5} + 1\right) \qquad (6)
```

O valor de S vem de uma sonda do céu inteiro, calculada sem as estrelas e sem os satélites como pontos, mas com a luz dos satélites espalhada pela atmosfera (Seção 2.4). Um satélite conta como visível quando a magnitude correspondente à iluminância da Equação 5 é menor que m\_lim. Num céu de 21,3 mag/arcsec², como o zênite da Chapada à meia-noite, a Equação 6 dá m\_lim ≈ 6,3. Essa relação descreve o limiar para uma fonte pontual parada; aplicá-la a fontes em movimento, num céu com milhares de fontes brilhantes, é uma aproximação, discutida na Seção 5.3. Crumey (2014) apresenta um modelo mais completo do limiar visual, com o qual a contagem foi repetida (Seção 5.2.4). A contagem é feita pelo mesmo programa que desenha os satélites, com a mesma sombra, a mesma extinção, a mesma luz da Terra e o mesmo relevo.

### 2.7 Vista de órbita

A simulação também mostra o céu a partir de um AI1 a 600 km de altitude, em órbita heliossíncrona com o nó às 18:00, como na Figura 5. Os vizinhos mais próximos são os das camadas de 550 a 585 km, de 15 a 50 km abaixo dele. Ao longo de uma órbita, em 26 de novembro de 2040, o mais próximo fica entre 17 e 53 km (mediana de 37 km). Em 78% do tempo, é um satélite da camada heliossíncrona de 565 a 585 km num plano vizinho ao do AI1, que se move a menos de 100 m/s em relação a ele; no restante, é um satélite de outro plano, que cruza a até 15 km/s. A 52 km, a distância do vizinho da Figura 3, os 75 m de envergadura ocupam cerca de 5′.

A essas distâncias, o satélite deixa de ser um ponto. A simulação troca o ponto pelo modelo geométrico da Figura 3 quando a envergadura ocupa de 3 a 6 vezes o tamanho do ponto, com transição gradual. Cada superfície do modelo recebe, por unidade de área, a mesma luz da Seção 2.2. Com o painel de frente para a câmera, a soma da imagem do modelo fica a menos de 5% do brilho do ponto. Com o painel quase de perfil, o corpo passa a dominar, e o modelo, de corpo cúbico, chega a ter metade do brilho do ponto, de corpo esférico. A vista de órbita não entra nas contagens da Seção 4.

**Figura 5** – Vista a partir de um AI1 a 600 km de altitude, com a constelação completa

&#91;image: Satélites vizinhos vistos do AI1 sobre o lado noturno da Terra\]

Fonte: elaborada pelo autor.

Nota: Cena de 26 de novembro de 2040. A câmera aponta para o lado oposto ao Sol, a 8° do ponto antissolar, 16° acima do horizonte da Terra, com campo de 58°. Cada ponto é um satélite iluminado pelo Sol. O grupo brilhante no centro, com cerca de 6° de raio, está em torno do ponto antissolar: são os satélites cujo painel, apontado exatamente para o Sol, devolve o reflexo do vidro na direção da câmera (Equação 3). A faixa azulada na base é a atmosfera no limbo da Terra.

### 2.8 Cenários simulados e implementação

O observador está em Alto Paraíso de Goiás, na Chapada dos Veadeiros (14,13° S, 47,51° O), com o terreno a 1.172 m de altitude. As cenas de solo usam a noite de lua nova de agosto ou setembro de cada ano e o instante em que o Sol está 14° abaixo do horizonte, cerca de 56 minutos após o pôr do sol. Nesse instante o céu já está escuro e a maior parte dos satélites acima do horizonte ainda recebe luz do Sol. A quantidade de satélites em órbita é a do marco de cada ano: 0 em 2026, 100.000 em 2035, 500.000 em 2038 e 1.000.000 em 2040. Para 2040 foram simulados ainda a meia-noite solar e o amanhecer, com o Sol 14° abaixo do horizonte antes de nascer.

A variação ao longo da noite foi obtida repetindo a contagem a cada 3 minutos, de 1 hora antes do pôr do sol a 1 hora depois do nascer, na noite de 7 para 8 de agosto de 2040: 289 instantes, das 17:03 às 07:27, hora local (Tempo Universal Coordenado menos 3 horas, UTC−3). Todos os resultados usam o ar típico, salvo indicação em contrário.

Para avaliar a dependência com a latitude e a época do ano, a contagem foi repetida em quatro latitudes (0°, 14° S, 30° S e 50° S), na longitude da Chapada, em três noites de lua nova próximas do solstício de junho, do equinócio de setembro e do solstício de dezembro (10 de junho e 6 de outubro de 2040 e 3 de janeiro de 2041). Cada noite é identificada pela data do amanhecer; o anoitecer correspondente cai na véspera. Em cada noite, a contagem é feita a cada 5 minutos ao longo de 24 horas, com a constelação completa. Nessa grade o observador está num local escuro ideal: sem poluição luminosa, com horizonte plano e com a mesma altitude e o mesmo ar da Chapada, de modo que só a geometria muda. Depois, a grade foi estendida a treze latitudes, de 80° S a 80° N, e a contagem foi repetida em quatro longitudes e com seis sorteios da constelação. Para explicar a diferença entre os picos do anoitecer e do amanhecer, a contagem foi separada por camada e repetida com os planos heliossíncronos presos ao Sol verdadeiro de cada noite, em vez do Sol médio.

Para a comparação com a literatura, contaram-se também os satélites mais brilhantes que as magnitudes 3, 4, 5 e 6, já com a extinção. As estrelas visíveis foram contadas no Yale Bright Star Catalogue pelo mesmo critério dos satélites (Equação 6, com o fundo do céu de cada direção), acima do horizonte matemático, com extinção de 0,25 magnitude por massa de ar e a massa de ar de Kasten e Young (1989).

A simulação é executada na placa de vídeo, em WebGL2, e recalcula a posição e o brilho de até 1.000.000 de satélites a cada quadro. Ela é determinística: a mesma data produz a mesma imagem e a mesma contagem. As imagens deste artigo têm 1920 × 1080 pixels. Nas imagens de solo foram sobrepostos o azimute, a elevação e o campo de visão da câmera, além de uma escala de azimute sobre o horizonte matemático, em graus, com os pontos cardeais.

### 2.9 Uso de inteligência artificial e disponibilidade do código

O código da simulação, os cálculos, as figuras e a redação deste artigo foram produzidos com modelos de inteligência artificial da Anthropic (Claude Opus 5.5 e Claude Fable 5.2, por meio do Claude Code), sob direção e revisão do autor, que responde integralmente pelo conteúdo. Modelos de inteligência artificial podem cometer erros de cálculo, de programação e de interpretação. Os resultados passaram pelas verificações descritas na Seção 3, mas não por revisão independente nem por revisão por pares, e devem ser lidos como estimativas condicionadas às premissas do Apêndice A.

A simulação é um arquivo HTML único, em WebGL2, que funciona sem conexão, com as texturas, o relevo e o catálogo de estrelas embutidos, e faz parte do repositório de animações do Space Orbit, que não é público; o código, os roteiros de análise e os resultados estão disponíveis mediante solicitação ao autor. Os resultados deste artigo são os da versão 41945ca do repositório, de 29 de novembro de 2026. As contagens do cenário de referência (Tabelas 3 e 4 e Figura 9) podem ser reproduzidas com a própria simulação, nas datas e condições da Seção 2.8. A validação com o Starlink (Tabela 2), a grade de latitudes, a separação por camada, a contagem de estrelas, as contagens por corte de magnitude e os testes de sensibilidade (Tabelas 5 a 16) foram obtidos com variantes da simulação e roteiros de análise que estão na pasta de análises do mesmo repositório, com os resultados da última execução.

## 3 Validação

A validação tem três partes. A Seção 3.1 compara com medições publicadas o brilho do fundo do céu, que define a magnitude limite. A Seção 3.2 aplica a lei de reflexão do modelo a observações de satélites Starlink. A Seção 3.3 testa o cálculo da luz dos satélites espalhada pela atmosfera.

### 3.1 Brilho do fundo do céu

Como o brilho do fundo do céu define a magnitude limite (Equação 6), ele foi comparado com medições publicadas antes de qualquer contagem. A Figura 6 mostra o brilho do céu no zênite, simulado na Chapada sem Lua e sem satélites, ao lado das medições, do crepúsculo civil à meia-noite. Cada valor simulado é a média de 3 × 3 pixels da sonda de céu inteiro, uma região de 1,4°.

**Figura 6** – Brilho do céu no zênite em função da altura do Sol: simulação e medições

&#91;embedded content\]

Fonte: elaborada pelo autor, com medições de Koomen *et al.* (1952), Krisciunas (1997), Krisciunas *et al.* (2007), Patat (2003, 2008) e Patat, Ugolnikov e Postylyakov (2006).

Nota: Brilho na banda V (visual), em mag/arcsec², em função da altura do Sol, em graus, sem Lua e sem satélites. Linhas: simulação na Chapada dos Veadeiros, com ar típico e com ar limpo. Quadrados: medições em Paranal. Barras: faixa das outras medições.

A referência principal são as medições de Paranal, a 2.635 m de altitude. Até −15°, usa-se o polinômio da Tabela 1 de Patat, Ugolnikov e Postylyakov (2006), que tem dispersão de 0,18 magnitude; em −16° e −18°, a mediana dos pontos da Figura 5 do mesmo trabalho; e, para a noite plena, os valores de Patat (2003, 2008). As outras medições são as de Koomen *et al.* (1952), em Maryland e em Sacramento Peak, convertidas de luminância, e as médias anuais de Mauna Kea e de Cerro Tololo (Krisciunas, 1997; Krisciunas *et al.*, 2007).

Na Figura 6, a simulação acompanha as medições de Paranal ao longo de 8 magnitudes, de 13,3 mag/arcsec² com o Sol a −6° até 21,5 com o Sol a −18°, onde a simulação dá 21,2. A maior diferença nesse intervalo é de 0,28 magnitude com ar típico e de 0,36 com ar limpo, sem nenhum fator de escala ajustado às medições (as duas correções feitas no modelo à vista desses dados são descritas adiante). À meia-noite, a simulação fica de 0,2 a 0,6 magnitude mais clara que Paranal. Essa diferença é esperada: em agosto, o zênite da Chapada tem a Via Láctea e a eclíptica altas, e a simulação inclui a poluição luminosa local, enquanto as medições de noite plena são de campos afastados da Via Láctea.

A comparação também serviu para corrigir o modelo. Numa versão anterior, o céu simulado estava cerca de 1 magnitude escuro demais entre −10° e −12°, por causa do número pequeno de direções (64) na integral do espalhamento múltiplo, e de 0,3 a 0,6 magnitude escuro demais na noite plena, pela falta da luz zodiacal e da luz estelar difusa. As duas correções foram físicas, sem fator de escala. A primeira é de convergência numérica: com as 576 direções atuais, o zênite no crepúsculo difere em no máximo 0,02 magnitude do calculado com 2.304. Ainda assim, como o modelo foi corrigido à vista desses mesmos dados, a concordância da Figura 6 não é um teste cego.

A maior parte dos satélites visíveis está fora do zênite: no pico, 93% ficam abaixo de 60° de elevação, e 53%, entre 10° e 30°. Fora do zênite, o fundo foi comparado com as medições de Koomen *et al.* (1952), que tabelam o brilho do céu no crepúsculo em seis elevações e seis azimutes contados a partir do Sol, em Sacramento Peak (2.800 m) e em Maryland (30 m). A comparação foi feita em relação ao zênite de cada tabela, pela diferença de magnitude entre cada direção e o zênite, para não depender da calibração absoluta das medições nem da definição da altura do Sol. Foram usadas as seis direções em que se concentram os satélites: 10° e 30° de elevação, a 90°, 135° e 180° do azimute do Sol.

Com o Sol entre −6° e −15°, a diferença média entre a simulação e as medições de Maryland fica entre −0,2 e +0,4 magnitude com ar típico e entre −0,2 e +0,2 com ar limpo. Em relação às de Sacramento Peak, fica entre +0,6 e +0,8 com ar típico e entre +0,4 e +0,6 com ar limpo. Valor positivo significa que, na simulação, o céu a baixa elevação é mais escuro em relação ao zênite do que na medição. As duas séries de medições diferem entre si em 0,3 a 0,8 magnitude, e a Chapada, a 1.172 m, tem altitude intermediária. A simulação reproduz, portanto, a distribuição do brilho pelo céu medida ao nível do mar e fica até 0,8 magnitude mais escura, a baixa elevação, que a medida em montanha. Retirar a Via Láctea do cálculo muda essas diferenças em no máximo 0,1 magnitude. O efeito dessa diferença nas contagens está na Seção 5.2.4.

Restam dois limites. As medições fora do zênite são de dois locais do hemisfério norte e vão até o Sol a −15°; com o Sol mais baixo, o fundo fora do zênite não foi comparado com medições. E a Figura 6 confronta um local a 1.172 m, com o aerossol do Quadro 2, com um observatório a 2.635 m. Para medir o efeito dessa diferença, o zênite foi recalculado na altitude e na latitude de Paranal, sem poluição luminosa. No crepúsculo, com o mesmo ar, os valores mudam menos de 0,1 magnitude em relação aos da Chapada, e a maior diferença para as medições fica em 0,29 magnitude com ar limpo e em 0,28 com ar típico. À meia-noite, a simulação dá 21,4 mag/arcsec² com ar limpo, 0,1 magnitude mais clara que a faixa medida (21,5 a 21,9), e 21,6 sem a Via Láctea, dentro dela. A concordância no zênite não depende, portanto, da diferença de altitude.

### 3.2 Brilho dos satélites

Nenhum AI1 está em órbita. A lei de reflexão do modelo foi testada, por isso, com satélites Starlink v1.5, que têm geometria, curvas de reflexão e fotometria publicadas por Fankhauser, Tyson e Askari (2023). Os dados que acompanham o artigo trazem 1.173 observações do Observatório Pomenis, no Monte Lemmon (Arizona), com a posição do satélite e a magnitude de cada uma. Nelas, o satélite está entre 472 e 1.317 km de distância, com ângulo de fase de 11° a 145° e magnitude de 0,7 a 13,1.

A lei de reflexão da Seção 2.2 foi aplicada a cada observação por um cálculo à parte, que copia as fórmulas da simulação, com a geometria que aqueles autores descrevem: chassi de 3,64 m² voltado para o nadir e painel solar de 22,68 m², vertical e voltado para o Sol. O painel recebeu os parâmetros do painel do AI1 (albedo de 0,05; vidro com F0 = 0,02 e dispersão de 1,4°). O chassi foi tratado como placa difusa com o albedo do corpo do AI1 (0,3). Nenhum parâmetro foi ajustado às observações. Antes, a implementação foi conferida: ela reproduz três resultados daqueles autores para os mesmos dados: a esfera difusa ajustada (produto de área por albedo de 0,65 m², contra 0,65) e o modelo com curvas de laboratório (correlação de 0,69, contra 0,69), publicados no artigo, e o modelo de Phong ajustado (erro quadrático médio de 0,75 magnitude, contra 0,76 nos cadernos de análise que acompanham o artigo; correlação de 0,69, contra 0,68 publicada). A Tabela 2 compara os modelos.

**Tabela 2** – Magnitudes calculadas e observadas de satélites Starlink v1.5, em 1.173 observações

| Modelo | Parâmetros ajustados às observações | Erro médio (mag) | Desvio padrão do erro (mag) | Correlação |
| --- | --- | --- | --- | --- |
| Esfera difusa | 1 | 0,00 | 1,17 | 0,47 |
| Curvas de reflexão de laboratório (Fankhauser; Tyson; Askari, 2023) | 0 | +0,84 | 0,81 | 0,69 |
| Curvas de Phong ajustadas (Fankhauser; Tyson; Askari, 2023) | 6 | −0,01 | 0,75 | 0,69 |
| Lei de reflexão deste trabalho, parâmetros do AI1 | 0 | −0,65 | 0,92 | 0,60 |
| Lei de reflexão deste trabalho, albedos do painel e do chassi ajustados | 2 | +0,03 | 0,90 | 0,58 |

Fonte: elaborada pelo autor, com dados de Fankhauser, Tyson e Askari (2023).

Nota: O erro é a magnitude calculada menos a observada; valor negativo indica modelo mais brilhante que o satélite. Os erros médios dos modelos sem ajuste usam a magnitude V do Sol (−26,74). As magnitudes do arquivo de observações são do sistema AB, e o filtro não é informado; com o ponto zero adotado por aqueles autores, 0,32 magnitude mais brilhante, esses erros médios seriam de +0,52 e −0,97.

Sem nenhum ajuste, o modelo deste trabalho prevê as magnitudes com erro médio de −0,65 magnitude, isto é, satélites mais brilhantes que os observados, e desvio padrão de 0,92 magnitude. A dispersão é menor que a da esfera difusa ajustada (1,17) e maior que a do modelo com curvas de laboratório (0,81). O erro depende do ângulo de fase: o modelo é cerca de 1 magnitude brilhante demais abaixo de 90° e 0,5 magnitude fraco demais acima de 120°, onde falta o espalhamento para a frente de superfícies que ele não descreve.

O sinal do erro médio tem explicação nos materiais. Os satélites observados têm superfícies escurecidas de propósito, com adesivo refletor no chassi e verso do painel pigmentado. Longe do reflexo de espelho, as curvas de laboratório equivalem a um albedo difuso de 0,009 para o painel e de 0,03 a 0,06 para o chassi, contra 0,05 e 0,3 adotados para o AI1. Com esses dois albedos ajustados às observações, a lei de reflexão dá erro médio quase nulo para 0,014 no painel e 0,18 no chassi (última linha da Tabela 2).

O teste é de consistência da lei de reflexão, e não uma validação do brilho do AI1. Ele confere as fórmulas de reflexão, a geometria e a escala de magnitude num satélite real, com erro da ordem de 1 magnitude; o código da simulação não é exercitado por ele. Ele não mede as superfícies do AI1: o corpo e o radiador não têm equivalente no Starlink (o chassi foi tratado como placa, e a Equação 4, da esfera, não entra no teste), e 85% do brilho previsto para o Starlink vem do chassi iluminado de raspão, e não do painel, que só mostra a face das células em 333 das 1.173 observações.

O efeito de superfícies tão escuras quanto as do Starlink v1.5 nas contagens está na Seção 5.2.2.

### 3.3 Luz dos satélites espalhada pela atmosfera

O módulo que calcula a luz dos satélites espalhada pela atmosfera (Seção 2.4) é mais simples que o modelo do céu: usa atmosfera plana, fontes agrupadas em células de 5,6° e o espalhamento múltiplo tabelado. Ele foi testado de três modos.

No primeiro, a Lua cheia tomou o lugar dos satélites, como fonte única, numa noite de agosto de 2040 na Chapada, com a Lua a 60°, 45°, 30° e 20° de elevação e o Sol mais de 20° abaixo do horizonte. O brilho que ela produz no céu foi calculado de três maneiras, em 61 direções entre 20° e 90° de elevação: pelo modelo completo da atmosfera; pelo módulo dos satélites; e pela fórmula empírica de Krisciunas e Schaefer (1991), ajustada a medições do céu enluarado em Mauna Kea, com a extinção de 0,25 magnitude por massa de ar da Chapada. A 25° ou mais da Lua, a razão entre o modelo completo e a fórmula empírica tem mediana de 1,01 e vai de 0,83 a 1,36, o que é um segundo teste do modelo do céu, independente das medições de crepúsculo da Seção 3.1. A razão entre o módulo dos satélites e o modelo completo tem mediana de 1,00 e vai de 0,84 a 1,10 nas 61 direções; a 60° ou mais da Lua, vai de 0,95 a 1,04. Repetido com a Lua a 20°, 15° e 12° de elevação e com direções até 10°, o teste dá razões de 0,80 a 1,14 em 64 direções (mediana de 1,00), e de 0,90 a 1,06 nas direções a 10° e a 15°. O desvio vem da posição da fonte, e não da direção de observação: a Lua a 15° e a 12° cai na mesma célula do mapa, com centro a 12,8°, e o módulo fica 10% abaixo do modelo completo no primeiro caso e 5% acima no segundo (medianas), porque perto do horizonte a extinção muda depressa com a elevação. Como os satélites se distribuem dentro de cada célula, esse erro em boa parte se compensa. Os dois cálculos usam a mesma tabela de espalhamento múltiplo, de modo que o teste confere o que o módulo tem de próprio: a atmosfera plana, o espalhamento simples e o agrupamento em células. O teste também serviu para corrigir o módulo. Numa versão anterior, que só tinha o espalhamento simples, a razão mediana era de 0,78 a menos de 35° da Lua, de 0,55 entre 35° e 60° e de 0,41 a 60° ou mais: o espalhamento múltiplo e a luz refletida pelo solo respondem por mais da metade do brilho longe da fonte. A correção foi física, sem fator de escala; ainda assim, a concordância com o modelo completo não é um teste cego.

No segundo, a fórmula de Krisciunas e Schaefer (1991) foi aplicada ao mesmo mapa de luz direta dos satélites que alimenta o módulo, o que reproduz o método de Hainaut (2026). Na cena de 2040 ao anoitecer, o módulo dá 178 S10 no zênite, contra 147 pela fórmula (razão de 1,21); a 30° de elevação, a razão vai de 1,12, no azimute do Sol, a 1,76, no azimute oposto, onde os satélites se concentram. Com o Sol a −21°, a razão é de 1,43 no zênite e vai de 1,15 a 1,70 nas outras direções. O módulo fica, portanto, de 12% a 76% acima da fórmula. Sem o espalhamento múltiplo e a luz refletida pelo solo, ficava abaixo dela (razão de 0,82 no zênite, na versão anterior): a fórmula cai entre os dois cálculos. O teste com a Lua mostra diferença de mesmo sinal perto da fonte: a menos de 35° da Lua, o modelo completo e o módulo ficam acima da fórmula (razões medianas de 1,36 e de 1,23), que, segundo os próprios autores, subestima o espalhamento pelo aerossol perto da fonte. Com os satélites espalhados por grande parte do céu, toda direção tem fontes próximas.

No terceiro, o satélite do modelo foi trocado pelo de Hainaut (2026), com magnitude 5 a 550 km e sem dependência do ângulo de fase, com o Sol a −21°, a condição daquele trabalho. A luz espalhada no zênite equivale a 1,1% de um céu de 22 mag/arcsec², contra 0,68% lá; pela fórmula de Krisciunas e Schaefer (1991) aplicada ao mapa deste modelo, seria de 0,9%. A 30° de elevação, no azimute do Sol, equivale a 3,1%, contra 0,94%; nessa direção, a constelação deste trabalho também põe mais luz direta (21% do mesmo céu, contra 9,5%). A razão entre a luz espalhada e a direta é de 0,22 no zênite e de 0,15 a 30°, contra 0,18 e 0,10 naquele trabalho. São mais brilhantes que magnitude 7 de 2,7 mil satélites, com a extinção, a 5,0 mil, sem ela, contra cerca de 2.000 lá, com outra constelação. Pelo critério de visibilidade deste trabalho, apenas 0,5 mil desses satélites seriam vistos a olho nu.

O primeiro teste indica que o módulo reproduz o modelo completo do céu a menos de 16% para uma fonte única a 20° ou mais de elevação, e a cerca de 20% para uma fonte entre 12° e 20°, em direções até 10°; fontes abaixo de 12° não foram testadas. O segundo e o terceiro indicam que ele fica acima da fórmula empírica quando as fontes ocupam grande parte do céu. O efeito de uma luz espalhada menor ou maior nas contagens e nas estrelas está na Seção 5.2.4.

## 4 Resultados

Os resultados são apresentados na seguinte ordem: o crescimento da constelação nos três cenários de planos (Seção 4.1), a distribuição dos satélites no céu (Seção 4.2), a variação ao longo da noite (Seção 4.3), a dependência com a latitude e a época do ano (Seção 4.4), a contribuição de cada camada (Seção 4.5), o fundo do céu e as estrelas (Seção 4.6) e a comparação com Boley, Lawler e Rein (2026) na mesma base (Seção 4.7). Salvo indicação em contrário, os números são do cenário de referência, com ar típico.

### 4.1 Crescimento da constelação

A Tabela 3 reúne as contagens de cada cena no cenário de referência. São visíveis a olho nu 1,8 mil satélites com 100.000 em órbita, 7,0 mil com 500.000 e 20,8 mil com 1.000.000, isto é, de 1,4% a 2,1% dos satélites em órbita. A fração muda de um marco para o outro porque a composição por camadas muda (Seção 4.5) e, em menor grau, porque as cenas são de noites diferentes: 1º de setembro de 2035, 29 de agosto de 2038 e 7 de agosto de 2040, as noites de lua nova de cada ano. Com as três populações contadas em 7 de agosto do seu ano, com a Lua apagada, as contagens de 2035 e de 2038 passam a 1,96 mil e 7,26 mil (11% e 4% maiores), e as frações, a 2,0%, 1,5% e 2,1%: a data responde por parte da diferença de 2035, e a composição por camadas, com a posição dos planos da camada 4 em 2038 (Seção 4.5), pelo restante.

**Tabela 3** – Satélites acima do horizonte, iluminados e visíveis a olho nu no instante de cada cena, no céu inteiro da Chapada dos Veadeiros, no cenário de referência

| Cena | Data e hora | Em órbita | Acima do horizonte | Iluminados | Visíveis, ar típico | Visíveis, ar limpo | Mais brilhante (mag) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2035, anoitecer | 01/09/2035, 19:00 | 100.000 | 9.078 | 8.204 | 1.773 | 1.911 | 0,1 |
| 2038, anoitecer | 29/08/2038, 18:59 | 500.000 | 29.234 | 25.036 | 6.970 | 7.390 | 0,0 |
| 2040, anoitecer | 07/08/2040, 18:59 | 1.000.000 | 93.075 | 82.589 | 20.751 | 22.235 | 0,1 |
| 2040, meia-noite | 08/08/2040, 00:16 | 1.000.000 | 51.261 | 0 | 0 | 0 | .. |
| 2040, amanhecer | 08/08/2040, 05:32 | 1.000.000 | 93.615 | 83.826 | 22.543 | 24.194 | 0,1 |

Fonte: elaborada pelo autor.

Nota: Horas locais (UTC−3). “Iluminados” são os satélites acima do horizonte que recebem pelo menos 1% da luz do Sol. Sinal convencional: .. (não se aplica dado numérico).

Na cena de 2040 ao anoitecer, 93 mil satélites estão acima do horizonte, 83 mil deles iluminados pelo Sol, e um quarto dos iluminados (20,8 mil) é visível a olho nu. O satélite mais brilhante tem magnitude 0,1, comparável à de Vega. Com ar limpo, as contagens são de 6% a 8% maiores. O instante das cenas, com o Sol a −14°, fica a menos de 3 minutos do máximo da noite (Seção 4.3).

A Tabela 4 mostra as mesmas cenas nos três cenários de planos. A contagem de 2040 ao anoitecer vai de 15,9 mil, com os nós exatos, a 25,2 mil, com todos os planos às 18:00; a de 2035, de 1,0 mil a 2,2 mil. Ao amanhecer, a diferença entre os dois cenários de dois planos quase desaparece.

**Tabela 4** – Satélites visíveis a olho nu nas cenas de referência, nos três cenários de planos das camadas 2, 4 e 6

| Cenário de planos | 2035, anoitecer | 2038, anoitecer | 2040, anoitecer | 2040, amanhecer |
| --- | --- | --- | --- | --- |
| Dois planos por subcamada, nós em ±10° (referência) | 1.773 | 6.970 | 20.751 | 22.543 |
| Dois planos por subcamada, nós exatos | 977 | 5.711 | 15.920 | 22.345 |
| Todos os planos às 18:00 ± 45 min | 2.175 | 7.829 | 25.237 | 27.095 |

Fonte: elaborada pelo autor.

Nota: Chapada dos Veadeiros, ar típico, camada 4 com os 97,2° da ordem. Os cenários estão definidos na Seção 2.1.

A Figura 7 mostra o mesmo campo do céu, com a mesma posição do Sol, nos quatro anos, no cenário de referência. Em 2026 (Figura 7a) veem-se apenas as estrelas e a Via Láctea. Em 2035 (Figura 7b) os satélites já superam as estrelas nesse campo, e em 2040 (Figura 7d) ocupam o campo inteiro.

**Figura 7** – Céu a olho nu na Chapada dos Veadeiros nos quatro marcos da constelação, com o Sol 14° abaixo do horizonte, no cenário de referência

&#91;image: Céu em 2026, sem satélites Starmind\]

(a) 12 de agosto de 2026, 18:59: nenhum satélite Starmind em órbita.

&#91;image: Céu em 2035, com 100.000 satélites\]

(b) 1º de setembro de 2035, 19:00: 100.000 satélites em órbita, 1.773 visíveis.

&#91;image: Céu em 2038, com 500.000 satélites\]

(c) 29 de agosto de 2038, 18:59: 500.000 satélites em órbita, 6.970 visíveis.

&#91;image: Céu em 2040, com 1.000.000 de satélites\]

(d) 7 de agosto de 2040, 18:59: 1.000.000 de satélites em órbita, 20.751 visíveis.

Fonte: elaborada pelo autor.

Nota: Noites de lua nova, após o pôr do sol, com ar típico. Em todas as imagens a câmera tem azimute de 70° (lés-nordeste), elevação de 26° e campo de visão de 80°. A escala na base marca o azimute sobre o horizonte, em graus, e os pontos cardeais. Os números de satélites visíveis referem-se ao céu inteiro, não só ao campo da imagem. Os pontos têm tamanho fixo e não representam o brilho em escala.

### 4.2 Distribuição no céu

A Figura 8 mostra o céu inteiro no instante da cena de 2040 ao anoitecer. Os satélites visíveis não se distribuem por igual: concentram-se na metade leste do céu, oposta ao Sol, que se pôs a oeste-noroeste. Dois efeitos do modelo contribuem para essa assimetria. Pela Equação 2, o painel só é visto de frente por quem olha para o lado oposto ao Sol; do lado do Sol, o observador vê o verso do painel, que recebe apenas a luz da Terra. E o fundo do céu é mais claro a oeste, onde ainda há crepúsculo, o que reduz a magnitude limite nessa direção. A contagem não separa os dois efeitos.

Em elevação, 93% dos satélites visíveis ficam abaixo de 60°, e 53%, entre 10° e 30°. Junto ao horizonte, de leste a sudeste, há uma faixa sem satélites. É a sombra da Terra, que se ergue a partir do ponto oposto ao Sol e encobre primeiro os satélites mais baixos nessa direção. Os satélites das camadas 2 e 6 aparecem alinhados em arcos de norte a sul, um por plano orbital; os da camada 4, cujos nós estão espalhados, não formam arcos.

**Figura 8** – Céu inteiro em 7 de agosto de 2040, às 18:59, com 1.000.000 de satélites em órbita, no cenário de referência

&#91;image: Céu inteiro em 2040, 56 minutos após o pôr do sol\]

Fonte: elaborada pelo autor.

Nota: Há 20,8 mil satélites visíveis a olho nu. Projeção de 180°, com o zênite no centro, o horizonte na borda do círculo e o norte no alto; o leste fica à esquerda, como num mapa do céu. As marcas na borda indicam o azimute a cada 5° e os pontos cardeais.

### 4.3 Variação ao longo da noite

A Figura 9 mostra o número de satélites visíveis ao longo da noite de 7 para 8 de agosto de 2040, nos três cenários. As curvas têm dois picos, um no anoitecer e outro no amanhecer, separados por um intervalo de quase sete horas sem nenhum satélite visível.

**Figura 9** – Satélites visíveis a olho nu ao longo da noite de 7 para 8 de agosto de 2040, na Chapada dos Veadeiros, nos três cenários de planos

&#91;embedded content\]

Fonte: elaborada pelo autor.

Nota: Número de satélites visíveis ao mesmo tempo, em milhares, em função da hora local (UTC−3), com 1.000.000 de satélites em órbita e ar típico. Contagem a cada 3 minutos, de 1 hora antes do pôr do sol a 1 hora depois do nascer.

No cenário de referência, os primeiros satélites tornam-se visíveis às 18:27, cerca de 25 minutos após o pôr do sol (18:03). A contagem sobe à medida que o céu escurece, e o maior valor amostrado é de 20,6 mil, às 18:57, com o Sol 13,5° abaixo do horizonte, antes do fim do crepúsculo astronômico (19:16); a amostragem, de 3 em 3 minutos, não inclui o máximo: com passo de 1 minuto, ele é de 20,9 mil, às 18:58, e às 18:59, instante da cena, a contagem é de 20,8 mil. A partir daí a sombra da Terra sobe no céu e apaga os satélites. Os últimos são vistos às 20:48, 2 h 45 min após o pôr do sol. Nos outros dois cenários, os horários são os mesmos a menos de 3 minutos, e os máximos são de 15,7 mil e de 25,0 mil.

Das 20:48 às 03:45 nenhum satélite é visível. Em parte desse intervalo ainda há satélites iluminados acima do horizonte, mas baixos, do lado do Sol, e abaixo do limite de detecção. À meia-noite solar (00:16), na Chapada, em agosto, o Sol está 88° abaixo do horizonte, e a sombra da Terra cobre todas as camadas, até 1.002 km, no céu inteiro. A Figura 10 mostra esse instante: há 51 mil satélites acima do horizonte, todos na sombra.

**Figura 10** – Céu a olho nu em 8 de agosto de 2040, às 00:16 (meia-noite solar), com 1.000.000 de satélites em órbita

&#91;image: Céu em 2040 à meia-noite, com todos os satélites na sombra da Terra\]

Fonte: elaborada pelo autor.

Nota: Nenhum satélite é visível: os 51 mil que estão acima do horizonte estão na sombra da Terra. Mesmo enquadramento da Figura 7 (azimute de 70°, elevação de 26°, campo de 80°).

Na madrugada o ciclo se inverte. Os satélites voltam a ser visíveis às 03:45, o maior valor amostrado é de 22,6 mil, às 05:33, com o Sol 13,9° abaixo do horizonte, e os últimos são vistos às 06:06, cerca de 25 minutos antes do nascer do sol (06:29). A Figura 11 mostra o céu perto desse pico, com a câmera voltada para o sul.

**Figura 11** – Céu a olho nu em 8 de agosto de 2040, às 05:32, com o Sol 14° abaixo do horizonte antes de nascer, no cenário de referência

&#91;image: Céu em 2040 ao amanhecer\]

Fonte: elaborada pelo autor.

Nota: Há 1.000.000 de satélites em órbita e 22,5 mil visíveis no céu inteiro. Câmera com azimute de 170° (sul), elevação de 24° e campo de 80°.

Em cada ponta da noite há satélites visíveis por cerca de 2 h 20 min, nos três cenários. Nessa noite, o pico do amanhecer é 9% maior que o do anoitecer no cenário de referência, 42% maior com os nós exatos e 9% maior com todos os planos às 18:00; a diferença muda ao longo do ano (Seção 4.5).

### 4.4 Latitude e época do ano

A Figura 12 mostra a contagem ao longo de 24 horas em quatro latitudes, no inverno e no verão austrais, e a Tabela 5 resume as doze noites dessa grade, no cenário de referência. O padrão de dois picos repete-se em todas as latitudes.

**Figura 12** – Satélites visíveis a olho nu ao longo de 24 horas, em quatro latitudes, no cenário de referência: (a) 10 de junho de 2040, inverno austral; (b) 3 de janeiro de 2041, verão austral

&#91;embedded content\]

Fonte: elaborada pelo autor.

Nota: Número de satélites visíveis ao mesmo tempo, em milhares, em função da hora solar média local, para um local escuro ideal e 1.000.000 de satélites em órbita. Contagem a cada 5 minutos.

**Tabela 5** – Satélites visíveis a olho nu em quatro latitudes e três épocas do ano, para um local escuro ideal e 1.000.000 de satélites em órbita, no cenário de referência

| Latitude | Data | Pico ao anoitecer | Pico ao amanhecer | Duração da noite (h) | Horas com satélites visíveis | Horas sem nenhum |
| --- | --- | --- | --- | --- | --- | --- |
| 0° | 10/06/2040 | 15.306 (19:00) | 14.596 (05:00) | 11,9 | 5,2 | 6,7 |
| 14° S | 10/06/2040 | 25.236 (18:35) | 23.218 (05:25) | 12,8 | 5,0 | 7,8 |
| 30° S | 10/06/2040 | 28.103 (18:15) | 29.806 (05:45) | 13,8 | 5,6 | 8,2 |
| 50° S | 10/06/2040 | 22.652 (17:35) | 25.426 (06:25) | 15,9 | 7,5 | 8,4 |
| 0° | 06/10/2040 | 17.769 (18:45) | 13.573 (04:50) | 11,8 | 4,7 | 7,2 |
| 14° S | 06/10/2040 | 19.553 (18:50) | 16.570 (04:45) | 11,7 | 4,8 | 6,8 |
| 30° S | 06/10/2040 | 16.588 (19:05) | 13.350 (04:30) | 11,5 | 5,6 | 5,9 |
| 50° S | 06/10/2040 | 8.283 (19:45) | 4.618 (03:50) | 11,0 | 9,8 | 1,2 |
| 0° | 03/01/2041 | 14.281 (19:05) | 16.854 (05:05) | 11,9 | 5,2 | 6,7 |
| 14° S | 03/01/2041 | 15.685 (19:35) | 15.663 (04:30) | 11,1 | 5,9 | 5,2 |
| 30° S | 03/01/2041 | 15.182 (20:15) | 14.920 (04:00) | 10,0 | 7,5 | 2,5 |
| 50° S | 03/01/2041 | 4.417 (22:25) | 2.208 (02:10) | 7,8 | 6,3 | 1,4 |

Fonte: elaborada pelo autor.

Nota: Horas em hora solar média local. Os picos são os maiores valores antes e depois da meia-noite solar. As duas últimas colunas contam apenas o período com o Sol abaixo do horizonte.

Três resultados se destacam. Primeiro, os maiores picos ocorrem no inverno: 29,8 mil a 30° S e 25,2 mil a 14° S, em junho, contra 15,2 mil e 15,7 mil em janeiro. Boley, Lawler e Rein (2026) também encontram os maiores efeitos no inverno. Segundo, o pico não cresce de forma monótona com a latitude: no inverno é máximo a 30° S e menor tanto no equador quanto a 50° S. Terceiro, o intervalo sem satélites no meio da noite depende da latitude e da estação. De 0° a 30° S, no inverno, o intervalo contínuo em torno da meia-noite dura de 5,9 a 7,3 horas (a coluna "Horas sem nenhum" da Tabela 5 dá de 6,7 a 8,2 horas, porque soma também o crepúsculo claro, em que ainda não se vê nenhum satélite). A 50° S, o intervalo desaparece na primavera e no verão: há satélites visíveis durante toda a parte escura da noite, e o período sem nenhum (1,2 e 1,4 hora) corresponde ao crepúsculo claro, logo depois do pôr e antes do nascer do sol.

A grade foi depois estendida a treze latitudes, de 80° S a 80° N, incluindo os dois círculos polares, nas mesmas três noites (Tabela 6 e Figura 13).

**Tabela 6** – Máximo de satélites visíveis a olho nu ao mesmo tempo e horas do dia com algum satélite visível, por latitude e época do ano, para um local escuro ideal e 1.000.000 de satélites em órbita, no cenário de referência

| Latitude | 10/06/2040: máximo | 10/06/2040: horas | 06/10/2040: máximo | 06/10/2040: horas | 03/01/2041: máximo | 03/01/2041: horas |
| --- | --- | --- | --- | --- | --- | --- |
| 80° N | 0 | 0,0 | 23.112 | 11,4 | 25.857 | 24,0 |
| 66,6° N | 0 | 0,0 | 19.797 | 11,7 | 27.402 | 13,4 |
| 60° N | 140 | 2,1 | 18.170 | 11,7 | 26.525 | 10,2 |
| 50° N | 4.852 | 6,1 | 17.211 | 6,8 | 24.789 | 7,7 |
| 30° N | 15.088 | 7,6 | 19.970 | 5,4 | 29.739 | 5,7 |
| 14° N | 15.502 | 5,8 | 21.327 | 4,8 | 25.741 | 5,1 |
| 0° | 15.306 | 5,2 | 17.769 | 4,7 | 16.854 | 5,2 |
| 14° S | 25.236 | 5,0 | 19.553 | 4,8 | 15.685 | 5,9 |
| 30° S | 29.806 | 5,6 | 16.588 | 5,6 | 15.182 | 7,5 |
| 50° S | 25.426 | 7,5 | 8.283 | 9,8 | 4.417 | 6,3 |
| 60° S | 26.427 | 10,0 | 5.693 | 9,1 | 118 | 2,0 |
| 66,6° S | 26.704 | 13,4 | 5.448 | 8,2 | 0 | 0,0 |
| 80° S | 25.219 | 24,0 | 0 | 0,0 | 0 | 0,0 |

Fonte: elaborada pelo autor.

Nota: As horas contam as 24 horas do dia, em passos de 5 minutos. O modelo não inclui a aurora.

**Figura 13** – Máximo de satélites visíveis a olho nu ao mesmo tempo, por latitude, em três épocas do ano, no cenário de referência

&#91;embedded content\]

Fonte: elaborada pelo autor.

Nota: Maior contagem em 24 horas, para um local escuro ideal e 1.000.000 de satélites em órbita; valores da Tabela 6. As linhas tracejadas marcam os círculos polares.

No inverno de cada hemisfério, o máximo fica entre 24,8 mil e 29,8 mil de 14° a 80° de latitude, com o maior valor a 30° (29,8 mil no sul e 29,7 mil no norte). No verão, acima de 60° de latitude o céu não escurece o bastante: a contagem é nula a partir do círculo polar e pouco passa de cem a 60°. A 80° de latitude, na noite polar, o Sol passa o dia inteiro entre 13° e 33° abaixo do horizonte, e há satélites visíveis durante as 24 horas, com mais de 10.000 visíveis durante mais de 12 horas. Boley, Lawler e Rein (2026) também relatam visibilidade durante o dia inteiro nas regiões polares.

No cenário de referência, os dois hemisférios são quase simétricos, porque metade dos planos tem o nó ascendente às 06:00 e metade às 18:00. Com todos os planos às 18:00, o inverno boreal dá mais que o austral nas latitudes altas: 32,2 mil a 80° N em janeiro, contra 19,1 mil a 80° S em junho. Com todos às 06:00, a assimetria se inverte (20,8 mil e 32,9 mil). Nesse caso, o ponto mais ao norte de cada órbita fica sobre o meridiano do meio-dia ou sobre o da meia-noite, conforme o horário do nó, e os satélites passam perto de um dos polos do lado do Sol e perto do outro mais fundo na sombra da Terra.

A longitude e o sorteio da constelação pesam pouco. Em quatro longitudes (47,5° O, 30° L, 120° L e 120° O), na mesma noite de junho, os picos a 14° S e a 50° N diferem em no máximo 2% ao anoitecer e 4% ao amanhecer. Com seis sorteios diferentes dos satélites, a contagem de 2040 ao anoitecer na Chapada fica entre 20,4 mil e 20,8 mil; a de 2035, com dez vezes menos satélites, entre 1,77 mil e 1,87 mil. O sorteio do desvio do nó de cada plano pesa mais, porque os planos são poucos (108 nas camadas 2, 4 e 6): com seis sorteios, a contagem de 2040 fica entre 19,7 mil e 21,5 mil ao anoitecer e entre 22,0 mil e 25,0 mil ao amanhecer, e a de 2035, entre 1,4 mil e 1,8 mil. O relevo e a poluição luminosa da Chapada reduzem a contagem em cerca de 2% em relação ao local escuro ideal (20,9 mil contra 21,2 mil no pico do anoitecer da noite de referência, com passo de 1 minuto).

### 4.5 Contribuição de cada camada

A Tabela 7 separa a contagem de 2040 por camada, nos três cenários. As camadas 1, 3 e 5, de cerca de 30° de inclinação, dão cerca de 13,3 mil satélites visíveis nas duas pontas da noite e nos três cenários. A camada 4, cujos planos derivam, dá cerca de 2,4 mil em todos os casos. Toda a diferença entre os cenários vem das camadas 2 e 6.

**Tabela 7** – Satélites visíveis por camada nas cenas de 2040, nos três cenários de planos

| Cenário de planos | Cena | Camadas 1, 3 e 5 | Camada 2 | Camada 4 | Camada 6 |
| --- | --- | --- | --- | --- | --- |
| Nós em ±10° (referência) | anoitecer | 13.373 | 1.447 | 2.485 | 3.446 |
| Nós em ±10° (referência) | amanhecer | 13.220 | 1.050 | 2.337 | 5.936 |
| Nós exatos | anoitecer | 13.421 | 0 | 2.499 | 0 |
| Nós exatos | amanhecer | 13.275 | 599 | 2.416 | 6.055 |
| Todos às 18:00 ± 45 min | anoitecer | 13.193 | 2.050 | 2.375 | 7.619 |
| Todos às 18:00 ± 45 min | amanhecer | 13.054 | 2.435 | 2.214 | 9.392 |

Fonte: elaborada pelo autor.

Nota: Chapada dos Veadeiros, 7 e 8 de agosto de 2040, com o Sol a −14°.

Com os nós exatos, nenhum satélite das camadas 2 e 6 é visível ao anoitecer dessa noite. Um satélite num plano sobre o terminador é visto pelo observador com ângulo de fase maior que 90°: o painel aparece pelo verso (Equação 2), e resta o corpo, que a essa distância e nessa fase fica abaixo do limite de detecção. Os satélites das camadas 2 e 6 só entram na contagem quando o plano está deslocado para o lado da noite, o que acontece de três modos: pelo desvio do nó de cada plano (cenários de nós em ±10° e de todos às 18:00); pela equação do tempo, que desloca os planos em até 16 minutos em relação ao Sol verdadeiro ao longo do ano (Seção 2.1); e pela estação, que muda a posição do terminador em relação aos planos.

Por isso a contribuição das camadas 2 e 6 varia muito ao longo do ano, enquanto a das camadas de 30° quase não muda. A 14° S, no local escuro ideal e no cenário de referência, as camadas 2 e 6 somam 9,8 mil satélites visíveis no pico do anoitecer de junho, 5,2 mil em agosto, 3,3 mil em outubro e nenhum em janeiro; no pico do amanhecer, 7,7 mil, 7,2 mil, nenhum e nenhum. As camadas de 30° dão de 13,1 mil a 14,1 mil em todas as datas. A variação sazonal da Tabela 5 a 14° S vem, portanto, quase toda das camadas 2 e 6.

A equação do tempo foi isolada com um teste: os planos das camadas 2 e 6 foram presos ao Sol verdadeiro de cada noite, em vez do Sol médio. Em agosto, quando o Sol verdadeiro está 5,7 minutos atrasado, a contagem dessas camadas passa de 5,2 mil para 7,2 mil ao anoitecer e de 7,2 mil para 4,8 mil ao amanhecer, e a ordem dos dois picos se inverte. Em outubro, com o Sol 12 minutos adiantado, passa de 3,3 mil para 1,0 mil ao anoitecer. Poucos minutos no horário local dos planos mudam, assim, a contagem dessas camadas em dezenas por cento.

A contribuição da camada 4 depende da época, porque seus planos derivam. Em 2038, quando os nós dessa camada cobrem só parte dos horários locais, ela não tem nenhum satélite visível ao anoitecer e tem 2,2 mil ao amanhecer da mesma noite; a contagem total é então de 8,6 mil ao amanhecer, contra 7,0 mil ao anoitecer. O efeito da posição dos planos dessa camada é medido na Seção 5.2.1.

### 4.6 Fundo do céu e estrelas

A luz dos satélites espalhada pela atmosfera clareia o fundo do céu. A Tabela 8 mostra o efeito na cena de 2040 ao anoitecer: com ar típico, o fundo fica 0,30 magnitude mais claro no zênite e 0,64 magnitude mais claro a 30° de elevação, a leste. A luz direta dos satélites fracos demais para o olho, que não entra no fundo, o clarearia em no máximo 0,05 magnitude; o efeito vem dos brilhantes. Do aumento no zênite, um terço vem do espalhamento múltiplo e da luz refletida pelo solo; a Seção 5.2.4 mede o efeito de uma luz espalhada da metade ao dobro da calculada.

**Tabela 8** – Brilho do fundo do céu na cena de 2040 ao anoitecer, sem e com a luz dos satélites espalhada pela atmosfera, em unidades S10, no cenário de referência

| Direção | Ar típico, sem satélites | Ar típico, com satélites | Ar limpo, sem satélites | Ar limpo, com satélites |
| --- | --- | --- | --- | --- |
| Zênite | 560 | 738 (0,30) | 597 | 705 (0,18) |
| 30° de elevação, a leste | 693 | 1.248 (0,64) | 794 | 1.094 (0,35) |
| 15° de elevação, a leste | 688 | 1.263 (0,66) | 896 | 1.278 (0,39) |

Fonte: elaborada pelo autor.

Nota: 220 S10 equivalem a 21,9 mag/arcsec². Entre parênteses, o aumento em magnitude.

A Tabela 9 compara, na noite de referência, o número de satélites visíveis com o de estrelas visíveis pelo mesmo critério, e mostra o efeito desse clareamento sobre as estrelas.

**Tabela 9** – Satélites e estrelas visíveis a olho nu na Chapada dos Veadeiros, na noite de 7 para 8 de agosto de 2040, com 1.000.000 de satélites em órbita, no cenário de referência

| Hora local | Altura do Sol | Satélites visíveis | Estrelas visíveis, com a luz dos satélites | Estrelas visíveis, sem a luz dos satélites |
| --- | --- | --- | --- | --- |
| 18:59 | −14,0° | 20,8 mil | 848 | 1.136 |
| 19:30 | −21,4° | 10,8 mil | 1.211 | 1.483 |
| 20:00 | −28,5° | 4,5 mil | 1.427 | 1.485 |
| 00:16 | −88,2° | 0 | 1.443 | 1.443 |
| 05:32 | −14,0° | 22,5 mil | 862 | 1.158 |

Fonte: elaborada pelo autor.

Nota: As estrelas são contadas com o fundo do céu calculado com e sem a luz dos satélites.

No pico do anoitecer, os satélites visíveis são 24 vezes mais numerosos que as estrelas visíveis no mesmo instante, e 14 vezes mais que as 1.443 estrelas visíveis à meia-noite, quando o céu está livre deles. A luz que os satélites espalham na atmosfera reduz o número de estrelas visíveis em 25% no pico, de 1.136 para 848, e em 18% meia hora depois. Às 20:00, com 4,5 mil satélites visíveis, a perda cai para 4%. A perda depende do modelo do limiar visual: com o de Crumey (2014), ela é de 14% a 15% no pico (Seção 5.2.4).

O limite de visibilidade calculado direção a direção dá um número próximo, mas não igual, ao de um corte fixo de magnitude. Na cena de 2040 ao anoitecer, 23,4 mil satélites são mais brilhantes que V = 6, já com a extinção, contra 20,8 mil visíveis pelo critério deste trabalho; ao amanhecer, 25,5 mil contra 22,5 mil.

### 4.7 Comparação com Boley, Lawler e Rein (2026) na mesma base

Para comparar com Boley, Lawler e Rein (2026), o modelo foi rodado nas condições da Tabela 2 daquele trabalho: 30° de latitude, inverno, 18 h de hora solar, com o Sol 11,4° abaixo do horizonte. Lá a tabela é de 30° N, no solstício de dezembro; aqui foram usados 30° S e o anoitecer de 9 de junho de 2040. A Tabela 10 mostra as contagens por corte de magnitude.

**Tabela 10** – Satélites e estrelas mais brilhantes que cada magnitude, a 30° de latitude, no inverno, às 18 h

| Contagem | V < 3 | V < 4 | V < 5 | V < 6 |
| --- | --- | --- | --- | --- |
| Satélites, Boley, Lawler e Rein (2026), 1,2 milhão em órbita | 59 a 66 mil | 78 a 85 mil | 93 a 98 mil | 100 a 110 mil |
| Satélites, este trabalho, modelo do AI1, 1,0 milhão em órbita | 16.048 | 22.417 | 28.953 | 36.572 |
| Satélites, este trabalho, esfera de 160 m², 1,0 milhão em órbita | 31.296 | 42.984 | 53.138 | 60.802 |
| Estrelas, Boley, Lawler e Rein (2026) | 56 | 180 | 500 | 1.700 |
| Estrelas, este trabalho | 46 | 149 | 440 | 1.315 |

Fonte: elaborada pelo autor, com dados de Boley, Lawler e Rein (2026).

Nota: Os valores de Boley, Lawler e Rein (2026) são os da constelação da SpaceX, nas duas configurações que eles simulam, publicados com dois algarismos significativos. Este trabalho: cenário de referência.

Nas mesmas condições e com o mesmo corte fixo, o modelo do AI1 dá cerca de 40% da fração de Boley, Lawler e Rein (2026): 3,7% dos satélites em órbita aqui, contra 8% a 9% lá (37 mil de 1.000.000 aqui e 100 a 110 mil de 1.198.120 lá, mais brilhantes que V = 6). Uma das causas é o modelo de brilho. A esfera reflete em todas as direções; o painel plano deste trabalho só contribui para quem o vê de frente. A 90° de ângulo de fase, a esfera de 160 m² é cerca de 3 magnitudes mais brilhante que o AI1 deste modelo, que nessa geometria mostra apenas o corpo. Com a esfera lambertiana de 160 m² no lugar do AI1, o resultado sobe para 61 mil, ou 6,1% dos satélites em órbita, ainda abaixo dos 8% a 9% daquele trabalho.

O restante foi identificado aproximando o cálculo com a esfera do de Boley, Lawler e Rein (2026), uma diferença por vez, a partir do artigo e do código que eles publicam. Como a constelação de referência já é repartida em proporção aos máximos da carta e segue os dois planos por subcamada, restam três diferenças: a extinção atmosférica, de 0,15 magnitude por massa de ar lá e de cerca de 0,25 aqui; a camada 4, que lá recebe a inclinação heliossíncrona de sua altitude e fica presa ao terminador, e aqui deriva; e a sombra da Terra, que lá é um cilindro, sem atmosfera. A Tabela 11 mostra o efeito acumulado.

**Tabela 11** – Fração dos satélites em órbita mais brilhante que cada magnitude, com a esfera de 160 m², à medida que este modelo é aproximado do de Boley, Lawler e Rein (2026)

| Cálculo | V < 3 (%) | V < 4 (%) | V < 5 (%) | V < 6 (%) |
| --- | --- | --- | --- | --- |
| Este trabalho, esfera de 160 m², cenário de referência | 3,1 | 4,3 | 5,3 | 6,1 |
| Com a extinção de 0,15 magnitude por massa de ar | 3,5 | 4,8 | 5,8 | 6,6 |
| Com a camada 4 heliossíncrona | 4,8 | 6,5 | 7,7 | 8,6 |
| Boley, Lawler e Rein (2026), nós em ±10° | 4,9 | 6,5 | 7,8 | 8,3 |
| Com os nós exatos | 5,3 | 6,9 | 8,1 | 8,8 |
| Boley, Lawler e Rein (2026), nós exatos | 5,5 | 7,1 | 8,2 | 9,2 |

Fonte: elaborada pelo autor, com dados de Boley, Lawler e Rein (2026).

Nota: Mesmas condições da Tabela 10. Cada linha deste trabalho acumula as mudanças das linhas anteriores. As frações de Boley, Lawler e Rein (2026) são as contagens da Tabela 10 divididas por 1.198.120 satélites. Com a sombra da Terra cilíndrica, as frações mudam menos de 0,03 ponto percentual.

Com as duas mudanças, as frações deste modelo ficam entre 2% abaixo e 3% acima das de Boley, Lawler e Rein (2026) com os nós em ±10°, e entre 1% e 4% abaixo com os nós exatos. Este modelo fica abaixo em sete das oito comparações, e em cinco delas a diferença é maior que o arredondamento dos valores publicados, que têm dois algarismos significativos. Aplicadas uma por vez à esfera, a camada 4 heliossíncrona eleva a fração com V < 6 em 31%, e a extinção menor, em 8%. A diferença entre os dois trabalhos, descontado o modelo de brilho, vem, portanto, sobretudo do tratamento da camada 4 e da extinção adotada. Nessa latitude e nesse instante, com essas entradas igualadas, os dois cálculos de geometria, de sombra e de brilho concordam a menos de 4%. Ficaram sem igualar a magnitude do Sol (−26,74 aqui e −26,77 lá), a data (9 de junho, a 30° S, aqui; solstício de dezembro, a 30° N, lá), a altitude do observador e a distribuição das altitudes dentro de cada camada, que podem responder pelo resíduo.

A ordem da FCC lista 97,2° para a camada 4, valor que não é heliossíncrono entre 707 e 744 km; este trabalho segue a ordem no cenário de referência e trata a leitura heliossíncrona como alternativa (Seção 2.1). Boley, Lawler e Rein (2026), que citam a carta da SpaceX em que esse valor já aparece, usam de propósito a inclinação heliossíncrona de cada altitude, no lugar das inclinações nominais dos pedidos das operadoras. O efeito dessa escolha no modelo do AI1 está na Seção 5.2.1.

## 5 Discussão

Esta seção compara os resultados com a literatura (Seção 5.1), mede a sensibilidade da contagem às premissas e a incerteza conjunta (Seção 5.2) e lista as limitações do trabalho (Seção 5.3).

### 5.1 Comparação com a literatura

Há duas estimativas publicadas de satélites visíveis para constelações de cerca de 1 milhão. Hainaut (2026) obtém cerca de 2.000 satélites mais brilhantes que V = 7, uma hora após o pôr do sol segundo o texto (os mapas daquele trabalho são calculados com o Sol a −21°), sob a hipótese de que cada satélite tem magnitude 5 a 550 km. Boley, Lawler e Rein (2026) obtêm cerca de 100.000 satélites mais brilhantes que V = 6, com uma esfera lambertiana de 160 m² de área vezes albedo. As três contagens usam critérios, locais e instantes diferentes, e por isso não são diretamente comparáveis.

Em relação a Hainaut (2026), a hipótese de brilho é muito diferente: no modelo deste trabalho, um AI1 visto de frente a 1.000 km tem magnitude próxima de 0,3 (Equações 2, 4 e 5, sem extinção), contra a magnitude 5 a 550 km. A constelação também é outra: lá, os satélites heliossíncronos são espalhados num padrão de Walker. Com o satélite de Hainaut (2026) neste modelo, com o Sol a −21°, a condição daquele trabalho, de 2,7 mil a 5,0 mil satélites são mais brilhantes que magnitude 7, conforme se inclua ou não a extinção, contra cerca de 2.000 lá (Seção 3.3). As duas contagens diferem, portanto, sobretudo pela hipótese de brilho. Em relação a Boley, Lawler e Rein (2026), a comparação na mesma base está na Seção 4.7: com o mesmo corte e nas mesmas condições, o modelo do AI1 dá cerca de 40% da fração deles, e a diferença se explica pelo modelo de brilho, pelo tratamento da camada 4 e pela extinção. As duas conclusões qualitativas daquele trabalho se mantêm aqui: há mais satélites que estrelas em todos os cortes de magnitude, e o efeito é maior no inverno.

Quanto ao brilho do céu, Jangid *et al.* (2026) relatam um aumento de mais de 1.000% perto do crepúsculo, e a Tabela 8 deste trabalho, de 32% no zênite. As duas estimativas medem grandezas diferentes. A deste trabalho é a luz dos satélites espalhada pela atmosfera, que clareia o fundo do céu para quem vê cada satélite como um ponto. A de Jangid *et al.* (2026) é a luz direta de todos os satélites iluminados acima do horizonte, somada e repartida pelo céu, isto é, o fundo visto por um instrumento que não separa os satélites. Hainaut (2026) distingue as duas, como luz espalhada e luz difusa, e os valores da sua Tabela 1, com o Sol a −21°, dão para a primeira de um décimo a um quinto da segunda.

Para comparar na mesma base, a luz direta dos satélites foi somada neste modelo e repartida pelo céu inteiro, ao longo do anoitecer de 2040 na Chapada. No cenário de referência, ela equivale a 118% do fundo do céu sem os satélites no pico da contagem e chega a 148% com o Sol a −17°, 70 minutos após o pôr do sol; a luz espalhada, no zênite, é de 31% e de 39% nos mesmos instantes, e, entre 40 e 120 minutos após o pôr do sol, vale de um quinto a dois quintos da direta, as duas em S10 (a espalhada medida no zênite, e a direta, na média do céu inteiro). Duas horas após o pôr do sol, as duas ficam abaixo de 15%. Com um satélite aproximado ao de Jangid *et al.* (2026), com painel de 1.680 m², o dobro da área (cerca de 400 kW), apontado 20° fora do Sol e radiador com 5° de desalinhamento, a luz direta repartida chega a 576% do fundo do céu, e a espalhada, a 173%. O denominador da luz direta é a média do fundo do céu da Chapada sem os satélites, no mesmo instante; o da luz espalhada é o fundo no zênite. Esta série é calculada à parte da Tabela 8, e os dois valores do pico diferem em 1 ponto percentual (31% e 32%). Na mesma grandeza e com um satélite semelhante, este modelo dá um aumento de várias centenas por cento, pouco mais da metade do limite inferior relatado por aqueles autores (mais de 1.000%). A comparação é aproximada: as bandas, o local, o modelo do céu natural e a constelação, que lá não inclui as camadas abaixo de 600 km, são diferentes.

### 5.2 Sensibilidade e incerteza

As premissas foram variadas primeiro uma por vez, em quatro grupos (Seções 5.2.1 a 5.2.4), e depois em conjunto (Seção 5.2.5). Todas as contagens desta seção são da Chapada, com ar típico, salvo indicação em contrário, e as diferenças são em relação ao cenário de referência, com 20.751 satélites visíveis em 2040 ao anoitecer.

#### 5.2.1 Constelação

A Tabela 12 reúne as variações da constelação. Nas camadas 2 e 6, a dispersão dos nós é a premissa que mais pesa: com dois planos por subcamada, a contagem de 2040 ao anoitecer cresce de forma contínua de 15,9 mil, com os nós exatos, a 24,1 mil, com os nós em ±20°. Em 2035, quando só há satélites nas camadas 1 e 2, o efeito é maior: de 1,0 mil a 3,0 mil. O mecanismo está na Seção 4.5: um satélite das camadas 2 e 6 só é visível quando seu plano está deslocado para o lado da noite.

**Tabela 12** – Sensibilidade da contagem de satélites visíveis à constelação

| Constelação | 2035, anoitecer | 2038, anoitecer | 2040, anoitecer | 2040, amanhecer |
| --- | --- | --- | --- | --- |
| Cenário de referência (dois planos, nós em ±10°) | 1.773 | 6.970 | 20.751 | 22.543 |
| Dois planos, nós exatos | 977 | 5.711 | 15.920 | 22.345 |
| Dois planos, nós em ±2,5° | 977 | 5.711 | 16.634 | 20.774 |
| Dois planos, nós em ±5° | 1.127 | 5.964 | 18.531 | 20.604 |
| Dois planos, nós em ±15° | 2.456 | 8.120 | 22.743 | 24.352 |
| Dois planos, nós em ±20° | 3.006 | 8.956 | 24.052 | 25.438 |
| Todos às 18:00, desvio padrão de 15 min | 1.382 | 6.402 | 21.055 | 26.506 |
| Todos às 18:00, desvio padrão de 30 min | 1.958 | 7.467 | 24.115 | 27.132 |
| Todos às 18:00, desvio padrão de 45 min | 2.175 | 7.829 | 25.237 | 27.095 |
| Todos às 18:00, desvio padrão de 60 min | 2.134 | 7.944 | 25.238 | 26.227 |
| Referência, com a camada 4 heliossíncrona | 1.773 | 8.386 | 20.239 | 24.316 |
| Nós exatos, com a camada 4 heliossíncrona | 977 | 5.707 | 13.496 | 22.626 |
| Todos às 18:00 ± 45 min, com a camada 4 heliossíncrona | 2.175 | 12.484 | 28.612 | 31.623 |
| Referência, com a camada 4 em planos inteiros, nós às 06:00 e às 18:00 | 1.773 | 8.335 | 20.161 | 23.938 |
| Referência, com a camada 4 em planos inteiros, nós 1 h mais tarde | 1.773 | 21.420 | 34.536 | 20.427 |
| Referência, com a camada 4 em planos inteiros, nós 2 h mais tarde | 1.773 | 9.698 | 21.455 | 20.432 |
| Referência, com a camada 4 em planos inteiros, nós de 3 a 9 h mais tarde | 1.773 | 6.970 | 18.435 | 20.432 |
| Referência, com a camada 4 em planos inteiros, nós 10 h mais tarde | 1.773 | 6.970 | 18.435 | 22.214 |
| Referência, com a camada 4 em planos inteiros, nós 11 h mais tarde | 1.773 | 6.969 | 18.434 | 35.607 |
| Referência, com 1/6 dos satélites em cada camada | 1.773 | 7.814 | 18.946 | 19.305 |

Fonte: elaborada pelo autor.

Nota: A divisão de 1/6 por camada passa do máximo das camadas 1 e 2 na carta da SpaceX e é dada só para comparação.

Se a camada 4 for mantida no terminador, como supõem Boley, Lawler e Rein (2026), o efeito depende do cenário de planos: no de referência, a contagem de 2040 muda de −2% ao anoitecer a +8% ao amanhecer; com os nós exatos, cai 15% ao anoitecer, porque os 2,5 mil satélites dessa camada deixam de ser visíveis; com todos os planos às 18:00, sobe 13%. O sorteio do desvio de cada plano muda a contagem de 2040 em até 5% ao anoitecer e 11% ao amanhecer (Seção 4.4).

No cenário de referência, os nós da camada 4 estão espalhados, e ela dá cerca de 2,5 mil satélites visíveis. Se os 44 planos da camada derivarem juntos, como planos inteiros, a contribuição passa a depender de onde eles estão na data (linhas de planos inteiros da Tabela 12). Com os nós de 3 a 9 horas mais tarde que 06:00 e 18:00, nenhum satélite da camada é visível, e a contagem de 2040 ao anoitecer cai para 18,4 mil. Com os nós 1 hora mais tarde, os planos ficam 15° para o lado da noite: os satélites mostram a face do painel logo acima da sombra da Terra, 17,4 mil deles são visíveis, e a contagem sobe para 34,5 mil. Ao amanhecer, o mesmo ocorre com os nós 1 hora mais cedo (35,6 mil). Na média das doze posições, de hora em hora, a contagem é de 20,2 mil ao anoitecer e de 22,1 mil ao amanhecer, 3% e 2% abaixo da referência: o cenário de referência equivale à média sobre a posição dos planos, mas a distribuição é muito assimétrica. Como os planos atrasam 3,1 horas por ano, voltam à mesma posição em relação ao Sol a cada 3,8 anos, e a configuração de pico dura alguns meses de cada vez. A taxa varia de 2,95 a 3,33 horas por ano dentro da camada, conforme a altitude; planos criados na mesma data afastam-se até 0,4 hora por ano, e o pico se dilui com o tempo.

#### 5.2.2 Superfícies do satélite

A Tabela 13 reúne as variações das superfícies. A contagem quase não depende do albedo do painel: multiplicá-lo por oito, de 0,025 a 0,20, muda o número em 3% (com 0,20 a contagem é menor que com 0,10, porque o painel mais claro também aumenta a luz espalhada, que clareia o fundo do céu). A razão está na Equação 2. Um satélite que mostra a face do painel ao observador fica muito acima do limite de detecção com qualquer albedo plausível; um satélite que mostra o verso não recebe contribuição do painel, e sua visibilidade depende do corpo. Essa insensibilidade é uma propriedade do modelo de placa difusa com corte a 90° de fase, e não necessariamente de um satélite real.

**Tabela 13** – Sensibilidade da contagem de satélites visíveis às superfícies do satélite, na cena de 2040 ao anoitecer

| Premissa alterada | Satélites visíveis | Diferença |
| --- | --- | --- |
| Painel que deixa passar 2% da luz do Sol | 45.385 | +119% |
| Satélite tratado como esfera lambertiana de 160 m² (área vezes albedo) | 41.038 | +98% |
| Painel que deixa passar 1% da luz do Sol | 38.165 | +84% |
| Painel que deixa passar 0,5% da luz do Sol | 31.363 | +51% |
| Corpo 3 vezes mais refletivo (albedo 0,9) | 28.321 | +36% |
| Painel que deixa passar 0,2% da luz do Sol | 25.483 | +23% |
| Painel que deixa passar 0,1% da luz do Sol | 23.184 | +12% |
| Albedo do painel 0,10 (2 vezes maior) | 20.982 | +1% |
| Albedo do painel 0,20 (4 vezes maior) | 20.832 | +0,4% |
| Albedo do verso do painel 0,001 ou 0,4 | 20.751 | 0% |
| Dispersão do reflexo do vidro de 4° | 20.744 | 0% |
| Albedo do radiador 0,2 | 20.696 | −0,3% |
| Albedo do painel 0,025 (metade) | 20.214 | −3% |
| Painel com a curva de reflexão medida em laboratório no Starlink v1.5 | 18.674 | −10% |
| Todos os satélites 0,65 magnitude mais fracos | 17.147 | −17% |
| Painel e corpo com os albedos do Starlink v1.5 ajustados às observações (0,014 e 0,18) | 17.068 | −18% |
| Corpo como cubo de 4,5 m com uma face para o Sol | 15.924 | −23% |
| Sem o corpo (só painel e radiador) | 15.663 | −25% |
| Painel e corpo com os albedos do Starlink v1.5 medidos em laboratório (0,009 e 0,05) | 12.270 | −41% |
| Painel com a curva medida em laboratório e corpo com albedo 0,05 | 11.066 | −47% |

Fonte: elaborada pelo autor.

O corpo é a superfície que decide a visibilidade dos satélites vistos por trás, e suas medidas e materiais não são publicados. Sem ele, a contagem cai 25%; com albedo de 0,9, sobe 36%. A forma também pesa. O modelo trata o corpo como esfera, que equivale a um corpo de orientação qualquer e continua visível com ângulo de fase maior que 90°. Um cubo com uma face voltada para o Sol, como o do modelo geométrico da Figura 3, não mostra face iluminada a quem está do outro lado: com ele, a contagem cai 23% ao anoitecer, quase tanto quanto sem o corpo, e 30% ao amanhecer.

Tratar o satélite inteiro como uma esfera lambertiana de 160 m², como Boley, Lawler e Rein (2026), dobra a contagem, porque a esfera continua brilhante para quem vê o satélite por trás; o fundo do céu no zênite sobe de 738 para 1.246 S10. No sentido oposto, com a curva de reflexão medida em laboratório no painel do Starlink v1.5 (Fankhauser; Tyson; Askari, 2023), no lugar da placa difusa com reflexo de vidro, a contagem cai 10%. A curva medida tem um lóbulo largo em torno do reflexo: equivale a um albedo de 0,27 a 10° do reflexo, de 0,05 a 20° e de 0,008 a 60°, enquanto o modelo de referência usa 0,05 em todos os ângulos. Com os albedos do painel e do corpo trocados pelos do Starlink v1.5 (Seção 3.2), a contagem cai para 17,1 mil ou para 12,3 mil, conforme se usem os albedos ajustados às observações ou os de laboratório; com a curva medida no painel e albedo de 0,05 no corpo, para 11,1 mil. Os satélites Starlink v1.5 já resultam de medidas de redução de brilho.

A luz que atravessa o painel é a premissa de superfície que mais pesa e a menos conhecida. No modelo de referência o painel é opaco: quem vê o satélite por trás recebe dele apenas a luz da Terra refletida pelo verso. A carta da SpaceX descreve os painéis como feitos sobretudo de materiais fotovoltaicos de filme fino, leves e flexíveis, sobre substratos de suporte (Tenge-Rietberg, 2026), e painéis desse tipo podem deixar passar parte da luz. Se o painel deixar passar 0,1% da luz do Sol, espalhada de forma difusa pelo verso, a contagem de 2040 sobe 12%; com 1%, sobe 84%, pouco menos que com a esfera de 160 m²; com 2%, sobe 119%. Em 2035 o efeito é maior: de 1,8 mil para 4,3 mil satélites visíveis com 1%. A razão é a mesma do corpo: a maior parte dos satélites iluminados acima do horizonte mostra o verso do painel ao observador, e a área do painel é 28 vezes a seção do corpo. A transmitância do painel do AI1 não é publicada, e os valores testados são ilustrativos.

#### 5.2.3 Orientação do satélite

A Tabela 14 reúne as variações de orientação. O radiador é perpendicular aos painéis por projeto: com os painéis de frente para o Sol, as faces do radiador ficam de lado para ele. A premissa de referência, em que o radiador recebe apenas a luz da Terra (Figura 3), decorre dessa geometria. Ela deixa de valer se o apontamento do satélite tiver um erro em torno do eixo vertical, que expõe uma das faces ao Sol.

**Tabela 14** – Sensibilidade da contagem de satélites visíveis à orientação do satélite, na cena de 2040 ao anoitecer

| Premissa alterada | Satélites visíveis | Diferença |
| --- | --- | --- |
| Radiador 5° fora do alinhamento com o Sol | 31.672 | +53% |
| Radiador 3° fora do alinhamento com o Sol | 29.304 | +41% |
| Erro de apontamento por satélite, desvio padrão de 5° | 27.459 | +32% |
| Radiador 2° fora do alinhamento com o Sol | 27.275 | +31% |
| Erro de apontamento por satélite, desvio padrão de 3° | 25.830 | +24% |
| Erro de apontamento por satélite, desvio padrão de 2° | 24.745 | +19% |
| Radiador 1° fora do alinhamento com o Sol | 24.297 | +17% |
| Erro de apontamento por satélite, desvio padrão de 1° | 23.089 | +11% |
| Painel com a normal 20° fora do Sol, para o nadir | 22.308 | +8% |
| Erro de apontamento por satélite, desvio padrão de 0,5° | 22.015 | +6% |
| Erro de apontamento de 3° só no painel, com o radiador alinhado | 20.609 | −0,7% |

Fonte: elaborada pelo autor.

A contagem é muito sensível a erros pequenos de alinhamento do radiador, a superfície de maior albedo do satélite (0,8) e, entre as que um desalinhamento pode expor ao Sol direto, a de maior produto de área por albedo: 128 m², contra 42 m² da face das células e 9 m² do corpo (o verso do painel tem 168 m², mas não recebe o Sol). Com 1° de desalinhamento, a contagem de 2040 sobe 17%; com 5°, 53%. O teste supõe que só uma das faces recebe o Sol e que metade dos observadores a vê. Com a luz do Sol a 3° do plano da face, uma superfície que absorve um quinto da luz solar absorve cerca de 14 W/m², pouco diante dos 550 a 780 W/m² que cada face precisa emitir para dissipar os 175 a 250 kW da carga de computação em 160 m² de duas faces. Um desalinhamento de poucos graus pesa pouco no resfriamento, mas aumenta em dezenas por cento o número de satélites visíveis. A precisão de apontamento do AI1 não é publicada. Nenhuma das perturbações de orientação testadas reduz a contagem em mais de 0,7% (Tabela 14): nesse eixo, o cenário de referência, com apontamento perfeito, é um mínimo, e não um caso central.

Para testar orientações diferentes de um satélite para outro, cada satélite recebeu um erro de apontamento próprio e fixo, com dois ângulos gaussianos de mesmo desvio padrão: a guinada, em torno do eixo vertical, e a arfagem, em torno do eixo das asas. O aumento da contagem vem todo do radiador: com 3° de dispersão só no painel e o radiador alinhado, a contagem cai 0,7%. A dispersão também leva o reflexo do vidro ao solo: a partir de 2° de desvio padrão, o satélite mais brilhante passa de magnitude 0,1 para −2,5, e com 3°, para −3,4.

A premissa de que o painel aponta exatamente para o Sol apoia-se na geração de energia: a potência cai com o cosseno do ângulo de incidência, e 20° fora do Sol custam 6% da potência. Jangid *et al.* (2026) adotam outra hipótese, com a normal do painel 20° fora do Sol, em direção ao nadir, como margem para o envelhecimento das células. Com ela, a contagem de 2040 sobe 8%. A mudança mais visível é outra, mostrada na Figura 14. O reflexo do vidro sai no dobro do ângulo de inclinação do painel. Com o painel apontado para o Sol, ele retorna na direção do Sol e só alcança satélites em torno do ponto antissolar, que para um observador no solo está quase todo na sombra da Terra. Com o painel 20° fora, o reflexo sai 40° fora da direção do Sol e alcança o solo: surge no céu um grupo de satélites muito brilhantes, com magnitudes de até −4,9, e o fundo do céu a 30° de elevação, a leste, passa de 1.248 para 1.652 S10.

**Figura 14** – Céu inteiro em 7 de agosto de 2040, às 18:59, com dois apontamentos do painel solar: (a) exatamente para o Sol; (b) 20° fora do Sol, em direção ao nadir

&#91;image: Céu inteiro com painéis apontados para o Sol e com painéis 20 graus fora do Sol\]

Fonte: elaborada pelo autor.

Nota: Há 1.000.000 de satélites em órbita, no cenário de referência. Em (b), o grupo de pontos muito brilhantes perto do centro são satélites cujo vidro reflete o Sol para o observador. Mesma projeção da Figura 8, sem as marcas de azimute. O reflexo aparece concentrado porque todos os satélites do modelo têm exatamente a mesma orientação; o mesmo vale para o grupo brilhante da Figura 5.

#### 5.2.4 Observador e céu

A Tabela 15 reúne as variações do critério de visibilidade e do fundo do céu. Meia magnitude no limite do olho muda a contagem em 13% a 19%.

**Tabela 15** – Sensibilidade da contagem de satélites visíveis ao observador e ao céu, na cena de 2040 ao anoitecer

| Premissa alterada | Satélites visíveis | Diferença |
| --- | --- | --- |
| Equação 6 com a constante do fundo do céu de Hecht (1947 apud Crumey, 2014) | 26.616 | +28% |
| Limite do olho pelo modelo de Crumey (2014), F = 1,4 | 25.422 | +23% |
| Limite do olho 0,5 magnitude mais fraco | 24.623 | +19% |
| Ar limpo | 22.235 | +7% |
| Limite do olho pelo modelo de Crumey (2014), F = 2 | 21.972 | +6% |
| Luz espalhada dos satélites multiplicada por 0,5 | 21.499 | +4% |
| Luz espalhada dos satélites só com o espalhamento simples | 21.310 | +3% |
| Limite do olho pelo modelo de Crumey (2014), F = 2,4 | 20.748 | 0% |
| Luz espalhada dos satélites multiplicada por 1,5 | 20.103 | −3% |
| Fundo do céu 0,3 magnitude mais claro abaixo de 30° de elevação | 19.629 | −5% |
| Luz espalhada dos satélites multiplicada por 2 | 19.555 | −6% |
| Fundo do céu 0,6 magnitude mais claro abaixo de 30° de elevação | 18.655 | −10% |
| Limite do olho 0,5 magnitude mais brilhante | 17.955 | −13% |
| Fundo do céu 0,8 magnitude mais claro abaixo de 30° de elevação | 17.881 | −14% |

Fonte: elaborada pelo autor.

Crumey (2014) mostra que a fórmula em que a Equação 6 se baseia tem, entre 16,3 e 22,6 mag/arcsec², curvatura contrária à de dados de laboratório, e ajusta a outro conjunto de medições de laboratório um novo limiar para fontes pontuais. Nele, um fator de campo F desloca a curva inteira e reúne as diferenças entre o laboratório e a observação real, incluídos o observador e a extinção no zênite; o autor indica F entre 1,4 e 2,4 e adota 2 como valor típico. Como aqui a magnitude do satélite já vem atenuada pela atmosfera, a extinção no zênite (0,25 magnitude) foi somada ao limite, para não ser contada duas vezes. O limiar de Crumey varia menos com o fundo do céu: de 22 para 19 mag/arcsec², a magnitude limite cai 1,1 magnitude, contra 1,9 na Equação 6. Com F = 2, as duas curvas coincidem em 21 mag/arcsec² (magnitude limite de 6,1); a 20 mag/arcsec², próximo do fundo do céu no pico, a de Crumey dá 5,76, contra 5,49.

A Equação 6 segue a Equação 2 de Schaefer (1990), que dá as constantes da fórmula de Hecht (1947 apud Schaefer, 1990) com o brilho do fundo em nanolamberts e o da fonte em foot-candles (log C = −9,80 e log K = −1,90, no ramo de visão noturna); delas saem os valores 7,93 e 4,316. Crumey (2014) transcreve a mesma fórmula com o fundo em cd/m², e nessa transcrição a constante K, que multiplica o brilho do fundo, é π vezes menor (1,26 × 10³ por cd/m², contra 3,96 × 10³ na Equação 6); a constante da fonte é a mesma. Com a constante de Crumey, o limite do olho fica de 0,5 a 1,0 magnitude mais fraco entre 22 e 18 mag/arcsec², e a contagem de 2040 ao anoitecer sobe 28%, para 26,6 mil (Tabela 15); as de 2035 e de 2038 sobem 43% e 29%. O artigo original de Hecht não foi consultado, e fica em aberto qual das duas conversões de unidade corresponde a ele. Este trabalho mantém a forma de Schaefer (1990), a mais restritiva das duas.

Com o limiar de Crumey, a contagem de 2040 ao anoitecer vai de 0% a +23%, conforme F, e as de 2035 e de 2038, de −5% a +32%. A contagem de estrelas muda mais: no pico, com F = 2, são 1.050 estrelas visíveis, e os satélites são 21 vezes mais numerosos que elas (de 16 a 25 vezes, para F de 1,4 a 2,4), contra 24 vezes com a Equação 6. A fração de estrelas escondida pela luz dos satélites cai de 25% para 14% a 15%, qualquer que seja F, porque esse limiar responde menos ao aumento do fundo do céu. Crumey (2014) restringe a aplicação astronômica do modelo a fundos mais escuros que 18,9 mag/arcsec² e a observadores adaptados ao escuro.

Fora do zênite, o fundo do céu simulado difere das medições em até 0,8 magnitude (Seção 3.1). Com o fundo usado no critério de visibilidade 0,3 magnitude mais claro abaixo de 30° de elevação, com transição linear até zero no zênite, a contagem cai 5%; com 0,6 magnitude, 10%; com 0,8 magnitude, 14%. Se o céu da Chapada se parecer com o de Sacramento Peak, as contagens deste trabalho estão superestimadas em 10% a 14% por esse motivo.

A luz espalhada dos satélites pesa pouco na contagem de satélites e mais na de estrelas. Com ela multiplicada por 0,5, 1,5 e 2 em todas as direções, a contagem de 2040 ao anoitecer muda em +4%, −3% e −6%, e o fundo do céu no zênite passa de 738 para 649, 827 e 916 S10; a fração de estrelas escondida no pico do anoitecer passa de 25% para 14%, 32% e 38%. Só com o espalhamento simples, sem o espalhamento múltiplo e sem a luz refletida pelo solo, a contagem é 3% maior, e a fração de estrelas escondida, de 19%. O fator 0,5 cobre a diferença para a fórmula de Krisciunas e Schaefer (1991), que dá de 57% a 89% do valor do módulo (Seção 3.3). A contagem de satélites é, portanto, pouco sensível a essa parcela; a fração de estrelas escondidas depende dela e do modelo do limiar visual.

#### 5.2.5 Incerteza conjunta

As variações uma por vez não dão a incerteza da contagem, porque as premissas se combinam. Para medir a faixa conjunta, três eixos foram variados juntos (Tabela 16): o cenário de planos; a camada 4, derivando ou heliossíncrona; e o conjunto de satélite e observador, em três níveis. O nível desfavorável à visibilidade reúne o painel com a curva de laboratório do Starlink v1.5, o corpo com albedo de 0,05, o radiador alinhado, o limite do olho 0,5 magnitude mais brilhante e o fundo do céu 0,6 magnitude mais claro abaixo de 30° de elevação. O nível favorável reúne o corpo com albedo de 0,9, o radiador 5° fora do alinhamento, o limite do olho 0,5 magnitude mais fraco e o ar limpo. A última coluna soma ao nível favorável um painel que deixa passar 1% da luz do Sol (Seção 5.2.2). Os dois níveis não reúnem os extremos de tudo o que foi testado: ficaram fora do favorável a esfera de 160 m² (+98%), a constante de Hecht segundo Crumey (+28%), o limite de Crumey com F = 1,4 (+23%), os nós em ±20° (+16%) e o painel 20° fora do Sol (+8%), e, do desfavorável, o corpo cúbico (−23%). O desalinhamento de 5° do radiador, que define o extremo superior, é um ponto de parada arbitrário.

**Tabela 16** – Satélites visíveis em 2040 ao anoitecer com as premissas variadas em conjunto

| Constelação | Desfavorável | Referência | Favorável | Favorável, com 1% de luz pelo painel |
| --- | --- | --- | --- | --- |
| Nós exatos, camada 4 derivando | 6.623 | 15.920 | 44.417 | 61.124 |
| Nós em ±10°, camada 4 derivando | 7.062 | 20.751 | 44.556 | 58.385 |
| Todos às 18:00 ± 45 min, camada 4 derivando | 9.716 | 25.237 | 46.943 | 56.700 |
| Nós exatos, camada 4 heliossíncrona | 5.602 | 13.496 | 51.522 | 75.282 |
| Nós em ±10°, camada 4 heliossíncrona | 6.094 | 20.239 | 53.336 | 71.651 |
| Todos às 18:00 ± 45 min, camada 4 heliossíncrona | 10.792 | 28.612 | 55.292 | 67.590 |

Fonte: elaborada pelo autor.

Nota: As colunas são os níveis do conjunto de satélite e observador descritos no texto. Os níveis extremos são combinações ilustrativas, uma pessimista e uma otimista, de casos testados um a um; não são limites nem uma distribuição de probabilidade.

A contagem de 2040 ao anoitecer fica entre 5,6 mil e 55 mil; ao amanhecer, entre 5,7 mil e 64 mil. A de 2035 fica entre 0,4 mil e 4,6 mil, e a de 2038, entre 2,3 mil e 25 mil. Com 1% de luz pelo painel, o extremo superior sobe para 75 mil ao anoitecer e 79 mil ao amanhecer de 2040, para 6,1 mil em 2035 e para 34 mil em 2038; como a transmitância do painel não é publicada, a faixa fica aberta desse lado. Só pela constelação, com o satélite e o observador na referência, a contagem de 2040 ao anoitecer fica entre 13,5 mil e 28,6 mil nas combinações da Tabela 16, e chega a 34,5 mil com a camada 4 em planos inteiros na posição mais favorável (Seção 5.2.1). O conjunto de satélite e observador pesa, portanto, mais que a constelação: do nível desfavorável ao favorável, a contagem muda por um fator de 5 a 9, e entre os cenários de constelação, por um fator de 1,2 a 2,6. A faixa não é um intervalo de confiança. Ela mostra que o número de 2040 é da ordem de 10⁴, e que só as medições das superfícies e da orientação do AI1 em órbita e a publicação da configuração dos planos podem estreitá-lo.

### 5.3 Limitações

As conclusões estão sujeitas às seguintes limitações:

a) configuração da constelação: a divisão dos satélites entre as camadas, o horário local dos planos e a tolerância do nó não são publicados; os três cenários representam leituras possíveis da carta da SpaceX, mas nenhum deles é a configuração real. A carta informa ainda, para a análise de detritos, área total de 800 m² por satélite, dos quais 100 m² de corpo e radiador, e massa de 3.000 kg; este trabalho usa os dados do AI1 publicados por SpaceX (2026): 160 m² de radiador e a potência de que se deduzem os 840 m² de painel;

b) superfícies do satélite: as refletâncias são presumidas; a face das células é tratada como célula de silício com vidro, embora a carta da SpaceX descreva painéis de filme fino flexível; o corpo é tratado como esfera, sem ocultação pelas asas e pelo radiador, e as hastes, as antenas e a luz transmitida pelo painel não entram no modelo de referência (a luz transmitida é testada na Seção 5.2.2); o radiador, de lado para o Sol, recebe na verdade metade do disco solar em incidência rasante, cerca de 0,1% da luz solar direta, valor comparável ao da luz da Terra que o modelo já inclui;

c) validação parcial do brilho: a lei de reflexão foi comparada com fotometria de satélites Starlink v1.5, com erro da ordem de 1 magnitude, num teste de consistência que não exercita o código da simulação (Seção 3.2); as superfícies do AI1 não foram medidas, o corpo e o radiador não têm equivalente nesse teste, e não há teste do critério de visibilidade de ponta a ponta;

d) definição de visível: a Equação 6 vale para uma fonte parada e um observador adaptado ao escuro; a contagem não considera que pontos em movimento são mais fáceis de notar, que pontos muito próximos são difíceis de separar, a adaptação incompleta do olho uma hora após o pôr do sol, nem a luz dos satélites espalhada dentro do próprio olho, que eleva o fundo percebido;

e) fundo do céu: a luz espalhada dos satélites é calculada numa atmosfera plana, com as fontes agrupadas em células de 5,6° e o solo com albedo uniforme de 0,30, não foi comparada com o modelo completo para fontes abaixo de 12° de elevação e fica de 12% a 76% acima da fórmula empírica de Krisciunas e Schaefer (1991) aplicada ao mesmo mapa (Seções 3.3 e 5.2.4); a poluição luminosa e a Via Láctea vêm de modelos simplificados, sem validação própria; a luz direta dos satélites fracos demais para o olho não entra no fundo; a banda V é aproximada por três comprimentos de onda; a profundidade óptica do aerossol é presumida, sem climatologia local;

f) cobertura: as cenas de referência são da Chapada dos Veadeiros, em agosto ou setembro, em noites de lua nova, uma noite por marco; a grade de latitudes usa um local escuro ideal, e nas latitudes altas o modelo não inclui a aurora nem foi comparado com medições;

g) condições do ar: não há nuvens nem fumaça de queimadas, comum no Cerrado em agosto e setembro; ambas reduziriam as contagens;

h) constelação idealizada: não há satélites em subida ou descida de órbita, falhas nem redução de brilho, e todos os satélites têm o apontamento nominal, salvo nos testes da Seção 5.2.3;

i) outros: planetas, movimento próprio das estrelas e refração nas posições aparentes do Sol e das estrelas não são incluídos; a luz zodiacal a menos de 90° do Sol vem de aproximação analítica, com incerteza de dezenas por cento.

## 6 Conclusão

Com as medidas publicadas do AI1, a constelação repartida pelos máximos da carta da SpaceX e as premissas do Apêndice A, a simulação indica que a constelação Starmind completa, sem redução de brilho, poria da ordem de 10⁴ satélites visíveis a olho nu no céu de um local tropical escuro, no começo e no fim da noite. As respostas às três perguntas da Introdução são as seguintes.

Quanto à primeira pergunta, o número de satélites visíveis: na Chapada dos Veadeiros, com o Sol 14° abaixo do horizonte e 1.000.000 de satélites em órbita, de 13 mil a 35 mil ao anoitecer, conforme a configuração dos planos das camadas 2, 4 e 6, que não é publicada (21 mil no cenário de referência); com 100.000 em órbita, de 1,0 mil a 2,2 mil nos três cenários de planos (até 3,0 mil com os nós em ±20°). Somadas a essas configurações combinações pessimista e otimista das superfícies, da orientação do satélite e do limite do olho, a contagem de 2040 vai de 6 mil a 55 mil, e chega a 75 mil se o painel deixar passar 1% da luz do Sol; essas combinações não são limites. O cenário de referência supõe apontamento perfeito, e nenhum erro de orientação testado a reduz de forma apreciável. As premissas que mais pesam são a luz que atravessa o painel, a orientação do radiador em relação ao Sol, o brilho e a forma do corpo e a posição dos planos. Na grade de latitudes, de 80° S a 80° N, o máximo vai de zero, no verão polar, a 30 mil, a 30° de latitude no inverno.

Quanto à segunda, a distribuição no céu: os satélites concentram-se na metade do céu oposta ao Sol e abaixo de 60° de elevação, e faltam junto ao horizonte no lado oposto ao Sol, onde a sombra da Terra os encobre.

Quanto à terceira, o tempo de visibilidade: na Chapada, em agosto, cerca de 2 h 20 min em cada ponta da noite, com quase sete horas sem nenhum entre elas. No inverno, o padrão se repete de 0° a 30° S; a 50° S, na primavera e no verão, há satélites visíveis durante toda a parte escura da noite; a 80° de latitude, na noite polar, durante as 24 horas do dia.

Três resultados de método podem servir a outros estudos. Um satélite de painel plano apontado para o Sol, num plano sobre o terminador, é visto pelo verso por quem está no lado da noite: as camadas heliossíncronas só contribuem quando os planos estão deslocados para a noite, e poucos minutos no horário local mudam a contagem em dezenas por cento. Com as mesmas entradas, este cálculo reproduz o de Boley, Lawler e Rein (2026) a menos de 4%, e a diferença entre os dois trabalhos fica identificada: o modelo de brilho, o tratamento da camada de 707 a 744 km e a extinção. E a luz dos satélites espalhada pela atmosfera, que esconde de 14% a 25% das estrelas no pico, conforme o modelo do limiar visual, é uma grandeza diferente da luz direta somada que outros trabalhos relatam, e vale de um quinto a dois quintos dela.

O trabalho tem quatro limites principais: a configuração da constelação, que a ordem da FCC e a carta da SpaceX não fecham; as superfícies e a orientação do AI1, que são presumidas (a lei de reflexão foi conferida apenas num satélite de outro tipo); o relevo e a poluição luminosa reais de um único local; e uma definição simplificada do que o olho percebe. Os próximos passos são: refazer os cenários quando a divisão dos satélites pelas camadas e o horário local dos planos forem publicados; estender a validação do brilho a satélites grandes e planos com fotometria publicada; e substituir as refletâncias presumidas por medições quando os primeiros AI1 estiverem em órbita.

## Referências

BARENTINE, J. C. *et al.* Aggregate effects of proliferating low-Earth-orbit objects and implications for astronomical data lost in the noise. *Nature Astronomy*, \[s. l.\], v. 7, n. 3, p. 252-258, 2023. DOI: 10.1038/s41550-023-01904-2. Disponível em: https://arxiv.org/abs/2302.00769. Acesso em: 27 nov. 2026.

BASSA, C. G.; HAINAUT, O. R.; GALADÍ-ENRÍQUEZ, D. Analytical simulations of the effect of satellite constellations on optical and near-infrared observations. *Astronomy & Astrophysics*, \[s. l.\], v. 657, A75, 2022. DOI: 10.1051/0004-6361/202142101. Disponível em: https://arxiv.org/abs/2108.12335. Acesso em: 27 nov. 2026.

BENN, C. R.; ELLISON, S. L. Brightness of the night sky over La Palma. *New Astronomy Reviews*, \[s. l.\], v. 42, n. 6-8, p. 503-507, 1998. DOI: 10.1016/S1387-6473(98)00062-1. Disponível em: https://arxiv.org/abs/astro-ph/9909153. Acesso em: 27 nov. 2026.

BODHAINE, B. A. *et al.* On Rayleigh optical depth calculations. *Journal of Atmospheric and Oceanic Technology*, \[s. l.\], v. 16, n. 11, p. 1854-1861, 1999. DOI: 10.1175/1520-0426(1999)016<1854:ORODC>2.0.CO;2. Disponível em: https://doi.org/10.1175/1520-0426(1999)016%3C1854:ORODC%3E2.0.CO;2. Acesso em: 27 nov. 2026.

BOLEY, A. C.; LAWLER, S. M.; REIN, H. *Rings in the sky*: orbital data centres and potential impacts to astronomy and the sky. \[S. l.\]: arXiv, 2026. Preprint, aceito para publicação em The Astronomical Journal. Disponível em: https://arxiv.org/abs/2608.02757. Acesso em: 27 nov. 2026.

BRUNETON, E. A qualitative and quantitative evaluation of 8 clear sky models. *IEEE Transactions on Visualization and Computer Graphics*, \[s. l.\], v. 23, n. 12, p. 2641-2655, 2017. DOI: 10.1109/TVCG.2016.2622272. Disponível em: https://doi.org/10.1109/TVCG.2016.2622272. Acesso em: 27 nov. 2026.

BRUNETON, E.; NEYRET, F. Precomputed atmospheric scattering. *Computer Graphics Forum*, \[s. l.\], v. 27, n. 4, p. 1079-1086, 2008. DOI: 10.1111/j.1467-8659.2008.01245.x. Disponível em: https://doi.org/10.1111/j.1467-8659.2008.01245.x. Acesso em: 28 nov. 2026.

COX, C.; MUNK, W. Measurement of the roughness of the sea surface from photographs of the sun's glitter. *Journal of the Optical Society of America*, \[s. l.\], v. 44, n. 11, p. 838-850, 1954. DOI: 10.1364/JOSA.44.000838. Disponível em: https://doi.org/10.1364/JOSA.44.000838. Acesso em: 27 nov. 2026.

CRUMEY, A. Human contrast threshold and astronomical visibility. *Monthly Notices of the Royal Astronomical Society*, \[s. l.\], v. 442, n. 3, p. 2600-2619, 2014. DOI: 10.1093/mnras/stu992. Disponível em: https://arxiv.org/abs/1405.4209. Acesso em: 27 nov. 2026.

EDLÉN, B. The refractive index of air. *Metrologia*, \[s. l.\], v. 2, n. 2, p. 71-80, 1966. DOI: 10.1088/0026-1394/2/2/002. Disponível em: https://doi.org/10.1088/0026-1394/2/2/002. Acesso em: 27 nov. 2026.

FANKHAUSER, F.; TYSON, J. A.; ASKARI, J. Satellite optical brightness. *The Astronomical Journal*, \[s. l.\], v. 166, n. 2, 59, 2023. DOI: 10.3847/1538-3881/ace047. Disponível em: https://arxiv.org/abs/2305.11123. Acesso em: 27 nov. 2026.

FCC. *Memorandum opinion and order and authorization DA 26-1273*: in the matter of Space Exploration Holdings LLC, application for launch and operating authority for the SpaceX orbital data center system. Washington, DC: FCC, 2026. Disponível em: https://docs.fcc.gov/public/attachments/DA-26-1273A1.txt. Acesso em: 27 nov. 2026.

HAINAUT, O. R. *Large or bright satellite constellations*: effects on observations, including on the background sky brightness. \[S. l.\]: arXiv, 2026. Preprint. Disponível em: https://arxiv.org/abs/2604.09427. Acesso em: 27 nov. 2026.

HAINAUT, O. R.; WILLIAMS, A. P. Impact of satellite constellations on astronomical observations with ESO telescopes in the visible and infrared domains. *Astronomy & Astrophysics*, \[s. l.\], v. 636, A121, 2020. DOI: 10.1051/0004-6361/202037501. Disponível em: https://arxiv.org/abs/2003.01992. Acesso em: 27 nov. 2026.

HILLAIRE, S. A scalable and production ready sky and atmosphere rendering technique. *Computer Graphics Forum*, \[s. l.\], v. 39, n. 4, p. 13-22, 2020. DOI: 10.1111/cgf.14050. Disponível em: https://doi.org/10.1111/cgf.14050. Acesso em: 27 nov. 2026.

HOFFLEIT, D.; WARREN, W. H. *The Bright Star Catalogue*. 5. ed. rev., versão preliminar. \[S. l.: s. n.\], 1991. Catálogo eletrônico V/50 do Centre de Données astronomiques de Strasbourg. Disponível em: https://heasarc.gsfc.nasa.gov/W3Browse/star-catalog/bsc5p.html. Acesso em: 27 nov. 2026.

JANGID, N. *et al.* *The impact of orbital data centers on the NSF-DOE Vera C. Rubin Observatory*. \[S. l.\]: arXiv, 2026. Preprint. Disponível em: https://arxiv.org/abs/2610.31772. Acesso em: 27 nov. 2026.

KASTEN, F.; YOUNG, A. T. Revised optical air mass tables and approximation formula. *Applied Optics*, \[s. l.\], v. 28, n. 22, p. 4735-4738, 1989. DOI: 10.1364/AO.28.004735. Disponível em: https://doi.org/10.1364/AO.28.004735. Acesso em: 27 nov. 2026.

KOCIFAJ, M. *et al.* The proliferation of space objects is a rapidly increasing source of artificial night sky brightness. *Monthly Notices of the Royal Astronomical Society: Letters*, \[s. l.\], v. 504, n. 1, p. L40-L44, 2021. DOI: 10.1093/mnrasl/slab030. Disponível em: https://arxiv.org/abs/2103.17125. Acesso em: 27 nov. 2026.

KOOMEN, M. J. *et al.* Measurements of the brightness of the twilight sky. *Journal of the Optical Society of America*, \[s. l.\], v. 42, n. 5, p. 353-356, 1952. DOI: 10.1364/JOSA.42.000353. Disponível em: https://doi.org/10.1364/JOSA.42.000353. Acesso em: 27 nov. 2026.

KRISCIUNAS, K. Optical night-sky brightness at Mauna Kea over the course of a complete sunspot cycle. *Publications of the Astronomical Society of the Pacific*, \[s. l.\], v. 109, p. 1181-1188, 1997. DOI: 10.1086/133993. Disponível em: https://arxiv.org/abs/astro-ph/9706111. Acesso em: 27 nov. 2026.

KRISCIUNAS, K. *et al.* Optical sky brightness at Cerro Tololo Inter-American Observatory from 1992 to 2006. *Publications of the Astronomical Society of the Pacific*, \[s. l.\], v. 119, n. 856, p. 687-696, 2007. DOI: 10.1086/519564. Disponível em: https://arxiv.org/abs/0705.1153. Acesso em: 27 nov. 2026.

KRISCIUNAS, K.; SCHAEFER, B. E. A model of the brightness of moonlight. *Publications of the Astronomical Society of the Pacific*, \[s. l.\], v. 103, p. 1033-1039, 1991. DOI: 10.1086/132921. Disponível em: https://doi.org/10.1086/132921. Acesso em: 29 nov. 2026.

LAWLER, S. M.; BOLEY, A. C.; REIN, H. Visibility predictions for near-future satellite megaconstellations: latitudes near 50° will experience the worst light pollution. *The Astronomical Journal*, \[s. l.\], v. 163, n. 1, 21, 2022. DOI: 10.3847/1538-3881/ac341b. Disponível em: https://arxiv.org/abs/2109.04328. Acesso em: 27 nov. 2026.

LEVASSEUR-REGOURD, A. C.; DUMONT, R. Absolute photometry of zodiacal light. *Astronomy & Astrophysics*, \[s. l.\], v. 84, p. 277-279, 1980.

MCDOWELL, J. C. The low Earth orbit satellite population and impacts of the SpaceX Starlink constellation. *The Astrophysical Journal Letters*, \[s. l.\], v. 892, n. 2, L36, 2020. DOI: 10.3847/2041-8213/ab8016. Disponível em: https://arxiv.org/abs/2003.07446. Acesso em: 27 nov. 2026.

NOAA; NASA; USAF. *U.S. Standard Atmosphere, 1976*. Washington, DC: U.S. Government Printing Office, 1976.

PATAT, F. UBVRI night sky brightness during sunspot maximum at ESO-Paranal. *Astronomy & Astrophysics*, \[s. l.\], v. 400, n. 3, p. 1183-1198, 2003. DOI: 10.1051/0004-6361:20030030. Disponível em: https://arxiv.org/abs/astro-ph/0301115. Acesso em: 27 nov. 2026.

PATAT, F. The dancing sky: 6 years of night-sky observations at Cerro Paranal. *Astronomy & Astrophysics*, \[s. l.\], v. 481, n. 2, p. 575-591, 2008. DOI: 10.1051/0004-6361:20079279. Disponível em: https://arxiv.org/abs/0801.2270. Acesso em: 27 nov. 2026.

PATAT, F.; UGOLNIKOV, O. S.; POSTYLYAKOV, O. V. UBVRI twilight sky brightness at ESO-Paranal. *Astronomy & Astrophysics*, \[s. l.\], v. 455, n. 1, p. 385-393, 2006. DOI: 10.1051/0004-6361:20064992. Disponível em: https://arxiv.org/abs/astro-ph/0604128. Acesso em: 27 nov. 2026.

SCHAEFER, B. E. Telescopic limiting magnitudes. *Publications of the Astronomical Society of the Pacific*, \[s. l.\], v. 102, p. 212-229, 1990. DOI: 10.1086/132629. Disponível em: https://doi.org/10.1086/132629. Acesso em: 27 nov. 2026.

SPACEX. *Starmind*: \[satélite AI1, especificações e imagens\]. \[S. l.\]: SpaceX, 2026. Disponível em: https://www.spacex.com/spacexsi/starmind. Acesso em: 27 nov. 2026.

TENGE-RIETBERG, C. \[Correspondência\]. Destinatário: Marlene H. Dortch, Federal Communications Commission. Hawthorne, 29 maio 2026. 1 carta. Processo ICFS SAT-LOA-20260108-00016. Disponível em: https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/52755717cf894b1068ecb8a42f851ce9. Acesso em: 28 nov. 2026.

## Apêndice A – Premissas da simulação

O Quadro 2 lista os valores adotados onde a FCC e a SpaceX não publicaram o dado, com o motivo de cada escolha.

**Quadro 2** – Premissas da simulação

| Item | Valor adotado | Motivo |
| --- | --- | --- |
| Satélites por camada | na proporção dos máximos da carta da SpaceX, por faixa de altitude, com metade de cada faixa em cada inclinação | a carta da SpaceX (Tenge-Rietberg, 2026) dá máximos por camada, que somam 1.198.120 para um total de 1.000.000 (Seção 2.1) |
| Ordem de lançamento | camadas abaixo de 600 km, depois 686–744 km, depois 946–1.002 km | as camadas altas dependem de plano de descarte |
| Ritmo de lançamento | constante entre os marcos (1º de julho de 2035, 2038 e 2040) | a ordem fixa os prazos dos marcos em 25 de novembro de cada ano; aqui eles são atingidos antes das cenas |
| Quantidade em cada cena | o número exato do marco do ano | as cenas representam os marcos |
| Altitude dentro da camada | uniforme na faixa | distribuição não publicada |
| Horário local das camadas 2, 4 e 6 no lançamento | dois planos por subcamada, às 06:00 e às 18:00, com nós em ±10° (referência); nós exatos e todos às 18:00 ± 45 min como cenários | a carta dá dois planos por subcamada, sem o horário local nem a tolerância do nó; a SpaceX (2026) cita energia solar contínua em órbita heliossíncrona (Seção 2.1) |
| Posição na órbita | sorteada dentro de cada plano; nas camadas 1, 3 e 5, nós sorteados em todas as longitudes | a carta dá 30 planos por subcamada nas camadas de 30°, sem o horário local, e não informa a posição dos satélites nos planos |
| Área do painel solar | 840 m² | 210 kW ÷ 250 W/m², valores publicados; a área não é publicada |
| Albedo da face das células | 0,05 | valor de referência, de célula de silício de heterojunção com vidro antirreflexo; a carta da SpaceX (Tenge-Rietberg, 2026) descreve painéis de filme fino flexível, cuja refletância não é publicada; de 0,025 a 0,20, a contagem muda 3% (Seção 5.2.2) |
| Reflexão do vidro | Fresnel com F0 = 0,02; dispersão de 1,4° | cobertura tratada como vidro antirreflexo, também por referência (a cobertura de um painel de filme fino não é publicada); largura própria menor que 1° (pico não resolvido na medição de laboratório, Fankhauser; Tyson; Askari, 2023; disco do Sol de 0,53°); a margem para a planicidade da asa é estimada; com dispersão de 4°, a contagem não muda (Seção 5.2.2) |
| Albedo do verso do painel | 0,2 | material não publicado; o painel é tratado como opaco, e a luz que o atravessa é testada na Seção 5.2.2 |
| Corpo | 30 m² de seção média, albedo 0,3; cubo de 4,5 m no modelo geométrico | mantas térmicas e estrutura; medidas não publicadas |
| Radiador | 160 m² (publicado), albedo 0,8, de lado para o Sol e para a Terra | perpendicular aos painéis, como nas imagens oficiais, para não expor as faces ao Sol; revestimento não publicado. Alinhado, contribui com cerca de 0,3% da contagem; a sensibilidade ao alinhamento está na Seção 5.2 |
| Proporções do AI1 | asas de 32,5 × 12,9 m; radiador em duas placas de 12,75 × 6,3 m | envergadura (75 m), altura (30 m) e áreas publicadas; larguras deduzidas das áreas |
| Apontamento do painel | face das células sempre voltada para o Sol | maximiza a geração de energia (Seção 5.2) |
| Albedo da Terra | 0,30, superfície difusa uniforme | média do planeta |
| Aerossol | profundidade óptica de 0,12 (típico) ou 0,04 (limpo) em 550 nm | ar continental sem fumaça |
| Refratividade do ar | 2,76 a 2,81 × 10⁻⁴ ao nível do mar (680 a 440 nm) | Edlén (1966) |
| Escurecimento de borda do Sol | linear, coeficiente 0,6 | valor típico no visível |
| Airglow | 180 S10 no zênite | entre o mínimo solar (145 S10) e o máximo (cerca de 230 S10, 0,5 magnitude a mais), Benn e Ellison (1998) |
| Altura do olho | 1,80 m | adulto em pé |
| Tamanho dos pontos no solo | desvio padrão de 4,3′ | 0,8 pixel numa imagem de 1080 linhas com 80° de campo |

Fonte: elaborada pelo autor.

## Agradecimentos

O autor agradece às instituições que mantêm os dados públicos usados na simulação. As texturas da Terra são de Solar System Scope (licença CC BY 4.0), feitas a partir dos mosaicos Blue Marble e Black Marble da NASA. O relevo é do levantamento SRTM, da NASA. O catálogo de estrelas é o Yale Bright Star Catalogue (Hoffleit; Warren, 1991).
