# Guardian Seg — pacote especial de campanhas | Dezembro de 2026

**Status:** copies, conceitos, legendas, prompts em inglês e alt texts provisórios preparados. **As imagens ainda precisam ser geradas, inspecionadas e aprovadas; nada foi agendado ou publicado.**

**Briefings estruturados para o Flow (múltiplos MASTER_PROMPTs por família visual):** https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/content/producao/campanha-especial-2026-12-briefs-flow.md

**Direção visual corrigida em 07/12/2026:** usar o sistema de composição publicitária Guardian em https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md. Os briefings executáveis já receberam a correção nos 43 MASTER_PROMPTs: navy estrutural, janela fotográfica assimétrica, máscaras diagonais vermelhas, headlines condensadas de alto impacto e CTA contextual. Não executar como fotografia full bleed com texto sobreposto.

## Escopo

| Entrega | Quantidade | Data sugerida |
|---|---:|---|
| Carrossel sobre segurança de roteadores e câmeras IoT | 1 carrossel de 5 slides | 09/12/2026 |
| Stories de prevenção ao HIV e ISTs | 10 Stories individuais | 08–17/12/2026 |
| Feliz Natal | 5 posts + 5 Stories | 25/12/2026 |
| Retrospectiva e agradecimentos | 5 posts + 5 Stories | 31/12/2026 |
| Feliz Ano Novo | 5 posts + 5 Stories | 31/12/2026 |

**Total:** 1 carrossel, 15 alternativas de post estático e 25 Stories individuais. As cinco opções por data/formato são alternativas para seleção, não uma sequência que precisa ser publicada integralmente.

## Brand lock e assets

- **Marca:** Guardian Seg. Atuação divulgada em Florianópolis e Grande Florianópolis.
- **Paleta:** azul-marinho `#04344C`, vermelho `#CB3033`, cinza-azulado `#506A76`, ciano `#00FFFF` apenas como pequeno acento e branco `#FFFFFF`.
- **Proibição:** não usar verde.
- **Tom:** profissional, claro, próximo e tecnicamente confiável. Evitar alarmismo, medo, promessas absolutas e imagens clichês de segurança.
- **Logo oficial:** [guardian-logo-original.png — arquivo original no repositório Guardian](https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png). Anexar esse PNG como referência de marca no Flow. Para máxima fidelidade, inserir o arquivo original numa camada separada depois da geração; nunca aceitar logo redesenhado, reescrito, recolorido ou deformado.
- **Estilo de referência:** [Sistema de Direção de Arte Publicitária Guardian](https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md) e [Guardian Carousel v8 — guia, prompts e revisão](https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8). Usar campos navy, fotografia em janela recortada, diagonais/blocos vermelhos, headline condensada e hierarquia editorial publicitária; não aceitar foto full bleed com texto simples por cima.
- **Regra do carrossel:** logo + “ARRASTE PARA O LADO →” somente na capa; logo + CTA somente no último slide; nenhum logo, swipe ou CTA final nos slides intermediários.
- **Peças estáticas individuais:** aplicar o logo oficial pequeno e subordinado à mensagem, sempre dentro da safe area.
- **Stories:** gerar apenas a arte-base. Enquetes, quizzes, caixas e stickers de link devem ser adicionados nativamente no Instagram; não pedir ao gerador que desenhe controles falsos.

### Como executar no Google Flow

1. Abrir a caixa de prompt padrão, selecionar manualmente **Imagem** e **Nano Banana 2.1**. Não deixar o Agent escolher outro modelo.
2. Para o carrossel IoT, gerar duas origens 16:9 (slides 1–2 e 3–4) e uma imagem 4:5 isolada para o slide final 5. Usar 4:5 para posts estáticos e 9:16 para cada Story.
3. Gerar uma imagem por bloco. Não pedir mosaicos, contact sheets ou várias peças dentro da mesma imagem.
4. Para cada par do carrossel, gerar uma imagem contínua 16:9 (2400 × 1350 como referência), fazer crop central 2160 × 1350 e dividir em dois slides 1080 × 1350. Respeitar as safe zones e o corredor central descritos nos prompts. O slide 5 final é gerado isoladamente em 4:5. Não deformar nem esticar.
5. Aplicar o PNG original do logo em pós-produção e revisar a arte renderizada em tamanho real, no celular e na sequência completa.
6. Corrigir qualquer erro de texto, corte, margem, logo, anatomia, perspectiva, material, luz ou contraste antes da aprovação.

## 1. Carrossel — segurança de roteadores e câmeras IoT

**Objetivo:** conscientização e autoridade, conectando o risco de dispositivos conectados à importância de configuração, atualização e manutenção responsável. CTA adaptado à atuação real da Guardian: conversa sobre manutenção dos sistemas de câmeras e segurança eletrônica — não venda de curso de Cyber Security nem promessa de auditoria de rede.

**Fonte e precisão do dado:** o artigo da Zscaler ThreatLabz, publicado em 30/11/2026, informa que roteadores representaram 69,7% e câmeras 23,9% dos ataques direcionados a dispositivos IoT observados no relatório. A soma é 93,6%. O texto deve deixar claro que se trata do recorte observado pela ThreatLabz, não de todos os ataques cibernéticos do mundo. Fonte: [Zscaler ThreatLabz 2026 — Routers, Cameras, and Decade-Old Bugs](https://www.zscaler.com/blogs/security-research/threatlabz-2026-report-routers-cameras-and-decade-old-bugs-inside-2026-iot).

### Copy por slide

| Slide | Headline | Apoio |
|---|---|---|
| 1 | SEU ROTEADOR PODE SER A PORTA DE ENTRADA. | Roteadores e câmeras concentraram 93,6% dos ataques direcionados a dispositivos IoT observados pela Zscaler. |
| 2 | ROTEADORES: 69,7%. CÂMERAS: 23,9%. | Participação nos ataques direcionados a dispositivos IoT analisados pela ThreatLabz. |
| 3 | CONFIGURAÇÕES FRACAS ABREM CAMINHO. | Senhas padrão, firmware desatualizado e interfaces expostas ampliam o risco. |
| 4 | UMA CÂMERA CONECTADA TAMBÉM FAZ PARTE DA REDE. | Um dispositivo comprometido pode afetar a privacidade e a continuidade do monitoramento. |
| 5 | SEGURANÇA COMEÇA NA CONFIGURAÇÃO CERTA. | Revise credenciais, mantenha atualizações em dia e peça avaliação técnica. Fale com a Guardian. |

**Legenda pronta:** Segurança eletrônica conectada também exige atenção à configuração dos dispositivos. No relatório ThreatLabz 2026, a Zscaler identificou que roteadores (69,7%) e câmeras (23,9%) concentraram, juntos, 93,6% dos ataques direcionados a dispositivos IoT observados na pesquisa. Senhas padrão ou fracas, firmware desatualizado e interfaces de gerenciamento expostas podem ampliar a superfície de risco. Vale revisar credenciais, manter atualizações em dia e solicitar avaliação técnica quando necessário. A Guardian atua com monitoramento e manutenção de sistemas de segurança eletrônica em Florianópolis e na Grande Florianópolis. Não deixe o cuidado com os equipamentos para depois. Fale com nossa equipe para conversar sobre seus sistemas.

**Hashtags:** #SegurancaEletronica #SegurancaIoT #MonitoramentoDeCameras #GuardianSeg #Florianopolis

**Termos de Social SEO:** segurança eletrônica, segurança de roteadores, câmeras conectadas, segurança IoT, manutenção de câmeras, Florianópolis. Termos selecionados por aderência ao conteúdo; não representam volume de busca medido.

**Alt text provisório por slide:**
1. Roteador Wi-Fi em primeiro plano e câmera de segurança integrada à arquitetura de um condomínio. Texto alerta que o roteador pode ser uma porta de entrada e informa a concentração de ataques observada pela Zscaler.
2. Composição de dispositivos conectados com os números 69,7% para roteadores e 23,9% para câmeras, identificados como participação nos ataques a dispositivos IoT analisados pela ThreatLabz.
3. Detalhe de um roteador conectado em ambiente técnico contemporâneo. Texto destaca senhas padrão, firmware desatualizado e interfaces expostas como fatores de risco.
4. Câmera de segurança em um ambiente condominial conectado. Texto explica que o comprometimento de um dispositivo pode afetar a privacidade e a continuidade do monitoramento.
5. Ambiente de segurança eletrônica com mensagem sobre configuração e atualização. Texto orienta revisar credenciais e buscar avaliação técnica, com assinatura Guardian e CTA.

### Prompts em pares 16:9 — slides 1–4 em duas origens; slide 5 final 4:5

O carrossel tem cinco slides. Para obedecer ao fluxo de geração por duplas, serão usadas duas imagens 16:9, cada uma gerando exatamente dois slides 4:5, mais uma imagem 4:5 isolada para o slide final. Não gerar cada slide separadamente e não criar um sexto slide para fechar a dupla.

[MASTER_PROMPT: Premium connected-device security campaign for Guardian Seg, using cinematic commercial photography in a believable contemporary condominium environment in Florianópolis / Greater Florianópolis. Build coherent architectural depth with a realistic unbranded Wi-Fi router and a discreet generic IP camera integrated into the environment; no fake brand/model, screen, dashboard, user interface or invented technical feature. Deep navy #04344C ambient fill, Guardian red #CB3033 as a precise accent only, blue-grey #506A76, white #FFFFFF and tiny cyan #00FFFF reflections; never green. Tactile brushed metal, glass, mineral surfaces, realistic cable routing, natural scale and controlled warm architectural key light. Premium condensed grotesk display typography with clean sans-serif supporting copy, manually controlled line breaks and generous mobile readability. Visual tone: credible, sophisticated and calm, never hacker-movie or fear-based. Vary scene and framing between pairs while preserving the same campaign image language. Logo asset: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — attach exact original PNG; insert only on slide 1 and slide 5, preferably as a post-production layer, never redraw. Visual reference: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
============================================================
PAIR 01 — Segurança de roteadores e câmeras IoT | slides 01–02
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6

Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous horizontal 16:9 source image, reference canvas 2400 × 1350 px. The slicer must retain the central 2160 × 1350 crop (source x=120–2280; discard the outer 120 px on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The source is 16:9; the retained crop is 8:5. Do not confuse them.

GUARDIAN SAFE AREAS — INVISIBLE ONLY
- Left slide safe zone: source x=230–1120, y=50–1300.
- Right slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280, exactly 80 px on each side of the x=1200 seam.
- Keep all headlines, supporting lines, logo, navigation pills and essential graphic elements away from the seam and discarded outer bleed.
- For other output sizes, scale coordinates proportionally: crop x=5%–95%; left copy x=13.5%–42.75%; right copy x=57.25%–86.5%; seam exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%.
- The architecture, light, materials and background continue through the seam. Never draw a divider, frame, gutter, guide, crop mark, blank strip or two separate cards.
- Fatiador: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate actual raster dimensions; never stretch.

CAMPAIGN SCENE
Use a refined condominium service corridor opening toward a residential interior. Router in foreground, camera deeper in the architecture, realistic cable routing, brushed metal and glass, cool navy ambient light with a warm architectural key light and very small cyan reflections.
Use one shared camera viewpoint and one continuous architectural environment across both crop halves. The result must be one panoramic commercial photograph, never two cards, separate posters, a split screen or a collage.

LEFT CROP — SLIDE 01 OF 05
Headline (exact Brazilian Portuguese): “SEU ROTEADOR PODE SER A PORTA DE ENTRADA.”
Supporting copy (exact): “Roteadores e câmeras concentraram 93,6% dos ataques direcionados a dispositivos IoT observados pela Zscaler.”
Visual direction: Feature the realistic unbranded Wi-Fi router as the foreground hero, with the generic IP camera visible farther back in the same condominium environment. Strong opening composition, clear hierarchy and a clean place for the original logo.
This is the first slide of the full carousel. Include the original Guardian logo and one clear navigation pill reading “ARRASTE PARA O LADO →”, fully inside the left safe zone.

RIGHT CROP — SLIDE 02 OF 05
Headline (exact Brazilian Portuguese): “ROTEADORES: 69,7%. CÂMERAS: 23,9%.”
Supporting copy (exact): “Participação nos ataques direcionados a dispositivos IoT analisados pela ThreatLabz.”
Visual direction: Continue the same corridor and perspective, shifting visual attention toward the generic IP camera and its place in the connected environment.
This is an intermediate slide. No logo, swipe button, CTA pill or closing signature.

BRAND AND TYPOGRAPHY
Use only #04344C, #CB3033, #506A76, #FFFFFF and tiny #00FFFF accents. No green. Use the same premium condensed grotesk display and clean sans-serif across the campaign, with fixed hierarchy and readable line breaks. Render each copy line exactly once. Do not invent labels, model names, statistics, security alerts, software screens or technical features. No fearmongering.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG. Do not redraw, retype, recolor, stylize, distort or approximate it. If exact rendering is unreliable, reserve the correct area and place the original PNG in post-production.

[MASTER_PROMPT: Premium connected-device security campaign for Guardian Seg, using cinematic commercial photography in a believable contemporary condominium environment in Florianópolis / Greater Florianópolis. Build coherent architectural depth with a realistic unbranded Wi-Fi router and a discreet generic IP camera integrated into the environment; no fake brand/model, screen, dashboard, user interface or invented technical feature. Deep navy #04344C ambient fill, Guardian red #CB3033 as a precise accent only, blue-grey #506A76, white #FFFFFF and tiny cyan #00FFFF reflections; never green. Tactile brushed metal, glass, mineral surfaces, realistic cable routing, natural scale and controlled warm architectural key light. Premium condensed grotesk display typography with clean sans-serif supporting copy, manually controlled line breaks and generous mobile readability. Visual tone: credible, sophisticated and calm, never hacker-movie or fear-based. Vary scene and framing between pairs while preserving the same campaign image language. Logo asset: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — attach exact original PNG; insert only on slide 1 and slide 5, preferably as a post-production layer, never redraw. Visual reference: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
============================================================
PAIR 02 — Segurança de roteadores e câmeras IoT | slides 03–04
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6

Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous horizontal 16:9 source image, reference canvas 2400 × 1350 px. The slicer must retain the central 2160 × 1350 crop (source x=120–2280; discard the outer 120 px on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The source is 16:9; the retained crop is 8:5. Do not confuse them.

GUARDIAN SAFE AREAS — INVISIBLE ONLY
- Left slide safe zone: source x=230–1120, y=50–1300.
- Right slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280, exactly 80 px on each side of the x=1200 seam.
- Keep all headlines, supporting lines, logo, navigation pills and essential graphic elements away from the seam and discarded outer bleed.
- For other output sizes, scale coordinates proportionally: crop x=5%–95%; left copy x=13.5%–42.75%; right copy x=57.25%–86.5%; seam exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%.
- The architecture, light, materials and background continue through the seam. Never draw a divider, frame, gutter, guide, crop mark, blank strip or two separate cards.
- Fatiador: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate actual raster dimensions; never stretch.

CAMPAIGN SCENE
Use a continuous close architectural composition that links a carefully configured unbranded router and a generic IP camera in the same condominium environment. Keep realistic surfaces and cable details, controlled reflections and a subtle progression from device settings to camera privacy. No actual interface, no legible settings, no invented brand or model.
Use one shared camera viewpoint and one continuous architectural environment across both crop halves. The result must be one panoramic commercial photograph, never two cards, separate posters, a split screen or a collage.

LEFT CROP — SLIDE 03 OF 05
Headline (exact Brazilian Portuguese): “CONFIGURAÇÕES FRACAS ABREM CAMINHO.”
Supporting copy (exact): “Senhas padrão, firmware desatualizado e interfaces expostas ampliam o risco.”
Visual direction: Show the router and camera within the same network environment, emphasizing the relationship between devices without adding screens, interfaces or unsupported statistics.
This is an intermediate slide. No logo, swipe button, CTA pill or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Headline (exact Brazilian Portuguese): “UMA CÂMERA CONECTADA TAMBÉM FAZ PARTE DA REDE.”
Supporting copy (exact): “Um dispositivo comprometido pode afetar a privacidade e a continuidade do monitoramento.”
Visual direction: Continue the same local environment while emphasizing the camera as a connected device and the privacy/monitoring implications.
This is an intermediate slide. No logo, swipe button, CTA pill or closing signature.

BRAND AND TYPOGRAPHY
Use only #04344C, #CB3033, #506A76, #FFFFFF and tiny #00FFFF accents. No green. Use the same premium condensed grotesk display and clean sans-serif across the campaign, with fixed hierarchy and readable line breaks. Render each copy line exactly once. Do not invent labels, model names, statistics, security alerts, software screens or technical features. No fearmongering.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG. Do not redraw, retype, recolor, stylize, distort or approximate it. If exact rendering is unreliable, reserve the correct area and place the original PNG in post-production.

[MASTER_PROMPT: Premium connected-device security campaign for Guardian Seg, using cinematic commercial photography in a believable contemporary condominium environment in Florianópolis / Greater Florianópolis. Build coherent architectural depth with a realistic unbranded Wi-Fi router and a discreet generic IP camera integrated into the environment; no fake brand/model, screen, dashboard, user interface or invented technical feature. Deep navy #04344C ambient fill, Guardian red #CB3033 as a precise accent only, blue-grey #506A76, white #FFFFFF and tiny cyan #00FFFF reflections; never green. Tactile brushed metal, glass, mineral surfaces, realistic cable routing, natural scale and controlled warm architectural key light. Premium condensed grotesk display typography with clean sans-serif supporting copy, manually controlled line breaks and generous mobile readability. Visual tone: credible, sophisticated and calm, never hacker-movie or fear-based. Vary scene and framing between pairs while preserving the same campaign image language. Logo asset: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — attach exact original PNG; insert only on slide 1 and slide 5, preferably as a post-production layer, never redraw. Visual reference: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
============================================================
POST 001 — Segurança de roteadores e câmeras IoT | slide 05 final do carrossel (não é post adicional)
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel, not an additional independent publication.

VISUAL SCENE
Show a refined contemporary condominium environment in Florianópolis / Greater Florianópolis, with an unbranded router and generic IP security camera integrated naturally into the architecture. Use one strong protagonist, realistic materials, controlled warm architectural key light, deep navy shadow and restrained red accent. Leave generous space for the final message.

EXACT PORTUGUESE COPY
Headline: “SEGURANÇA COMEÇA NA CONFIGURAÇÃO CERTA.”
Supporting copy: “Revise credenciais, mantenha atualizações em dia e peça avaliação técnica. Fale com a Guardian.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting line, logo and CTA within 8% lateral and vertical safe margins. Keep CTA distinct from supporting copy.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact original PNG and place it as a discreet signature. Never redraw, retype, recolor, stylize, distort or approximate it; use post-production if necessary.

TYPOGRAPHY AND RESTRICTIONS
Use the same condensed grotesk display and clean sans-serif support as the two panorama pairs. Keep text readable on mobile. Do not add other statistics, brand/model numbers, interfaces, watermarks or claims. No green, no fearmongering, no hacker clichés.

## 2. Série de 10 Stories — prevenção ao HIV, AIDS e ISTs

**Cadência sugerida:** um Story por dia, de 08/12 a 17/12/2026. A série pode ser reordenada, mas a progressão proposta vai de informação básica para prevenção, acesso a serviços e enfrentamento do estigma.

**Cuidado editorial:** conteúdo informativo de saúde pública, não diagnóstico, prescrição ou orientação médica individual. Não associar HIV a aparência, comportamento, orientação sexual ou julgamento moral. Não usar medo, vergonha ou imagens que estigmatizem pessoas vivendo com HIV. A assinatura Guardian é institucional; a marca não deve parecer prestadora de serviço de saúde.

### Roteiro e interações nativas

| Data | Tema | Texto principal | Sticker sugerido (adicionar no Instagram) |
|---|---|---|---|
| 08/12 | Informação e prevenção | Informação também é prevenção. / Falar sobre HIV e ISTs é cuidar da saúde, sem julgamentos. | Enquete: “Você quer ver mais informações confiáveis sobre prevenção?” — “Quero” / “Sim, por favor” |
| 09/12 | HIV e AIDS | HIV e AIDS não são a mesma coisa. / Ter HIV não significa, necessariamente, desenvolver AIDS. Tratamento e acompanhamento fazem diferença. | Quiz: “HIV e AIDS significam a mesma coisa?” — “Sim” / “Não”. Correta: Não. |
| 10/12 | Mitos sobre transmissão | Abraço não transmite HIV. / O HIV não passa por beijo, aperto de mão, copos compartilhados ou piscina. | Quiz: “Abraço transmite HIV?” — “Sim” / “Não”. Correta: Não. |
| 11/12 | Preservativos | Preservativo também é cuidado. / O uso correto do preservativo externo ou interno ajuda a prevenir HIV e outras ISTs. | Enquete: “Você sabe que o SUS disponibiliza preservativos?” — “Sim” / “Não sabia” |
| 12/12 | Testagem | Nem toda IST apresenta sinais. / Testagem e orientação de saúde ajudam a identificar infecções e buscar cuidado. | Caixa: “Qual dúvida geral sobre testagem e prevenção você gostaria de ver respondida?” Não solicitar relatos pessoais. |
| 13/12 | PrEP | PrEP: prevenção antes da exposição. / É uma estratégia de prevenção ao HIV disponível gratuitamente no SUS, com avaliação e acompanhamento. | Quiz: “PrEP é usada antes ou depois de uma possível exposição?” — “Antes” / “Depois”. Correta: Antes. |
| 14/12 | PEP | PEP: o tempo importa. / Após uma exposição de risco, procure atendimento imediatamente. A PEP deve começar em até 72 horas. | Quiz: “A PEP deve ser iniciada em até quanto tempo?” — “72 horas” / “7 dias”. Correta: 72 horas. |
| 15/12 | Vacinação | Vacinação também faz parte da prevenção. / Converse com uma UBS sobre as vacinas contra HPV e hepatite B indicadas para você. | Enquete: “Você já conferiu sua situação vacinal?” — “Sim” / “Vou conferir” |
| 16/12 | I=I | Indetectável = intransmissível. / Com carga viral indetectável mantida, HIV não é transmitido por via sexual. | Enquete: “Você já conhecia a informação I=I?” — “Sim” / “Aprendi agora” |
| 17/12 | Cuidado sem estigma | Prevenção combina informação, cuidado e respeito. / Procure uma UBS ou CTA para conhecer testes e estratégias de prevenção disponíveis no SUS. | Sticker de link para a página oficial do Ministério da Saúde sobre prevenção de ISTs. |

**Fontes oficiais de saúde para conferência editorial:**
- [Ministério da Saúde — Prevenção de ISTs e prevenção combinada](https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/i/ist/prevencao)
- [Ministério da Saúde — HIV e AIDS: diferença, transmissão e mitos](https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/aids-hiv/aids-hiv)
- [Ministério da Saúde — PrEP](https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/aids-hiv/prep/prep)
- [Ministério da Saúde — PEP: início em até 72 horas](https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/aids-hiv/pep)
- [Ministério da Saúde — Tratamento como prevenção / I=I](https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/a/aids-hiv/tratamento-como-prevencao)
- [Ministério da Saúde — ampliação da vacinação contra HPV, notícia de 02/12/2026](https://www.gov.br/saude/pt-br/assuntos/noticias/2026/dezembro/ministerio-da-saude-amplia-vacinacao-contra-hpv-para-pessoas-acima-de-45-anos-que-vivem-com-hiv-ou-usam-prep)

**Alt texts provisórios:** cada Story terá uma composição editorial própria com fita vermelha, formas translúcidas ou objetos simbólicos de saúde, sempre sem pessoas identificáveis e sem simular diagnóstico. Descrever no alt text final exatamente o elemento visual que aparecer na arte renderizada, além do texto essencial de cada frame.

### Prompts individuais — 10 Stories de prevenção

============================================================
STORIES 001
DATA: 2026-12-08
SLUG: guardian-hiv-ist-story-01-informacao-prevencao

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A powerful vertical editorial composition of a single sculptural red awareness ribbon on a deep-navy matte surface. The ribbon catches controlled soft light and creates a strong diagonal leading line. No medical devices or people.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Informação também é prevenção.”
Supporting line: “Falar sobre HIV e ISTs é cuidar da saúde, sem julgamentos.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 002
DATA: 2026-12-09
SLUG: guardian-hiv-ist-story-02-hiv-nao-e-aids

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical conceptual still life using two distinct but connected translucent forms, one navy and one red, with a subtle line of white light between them. Make the visual read as distinction and connection, not disease imagery. No letters or medical labels.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “HIV e AIDS não são a mesma coisa.”
Supporting line: “Ter HIV não significa, necessariamente, desenvolver AIDS. Tratamento e acompanhamento fazem diferença.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 003
DATA: 2026-12-10
SLUG: guardian-hiv-ist-story-03-mitos-transmissao

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical close-up of two clear drinking glasses side by side on a softly lit tabletop, with a red ribbon reflected in the glass and a calm bright background. The image must feel inclusive and reassuring, not clinical.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Abraço não transmite HIV.”
Supporting line: “O HIV não passa por beijo, aperto de mão, copos compartilhados ou piscina.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 004
DATA: 2026-12-11
SLUG: guardian-hiv-ist-story-04-preservativo

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical, respectful health-awareness still life with an unbranded sealed protective package placed beside a folded white card and a red ribbon accent. No explicit body parts, no sexualized styling, no visible product brand and no readable packaging.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Preservativo também é cuidado.”
Supporting line: “O uso correto do preservativo externo ou interno ajuda a prevenir HIV e outras ISTs.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 005
DATA: 2026-12-12
SLUG: guardian-hiv-ist-story-05-testagem

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical editorial image of a clean, unbranded appointment card and a closed neutral folder on a bright navy-white desk, with one small red visual accent. No test result, personal data, diagnosis, medical screen or readable paperwork.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Nem toda IST apresenta sinais.”
Supporting line: “Testagem e orientação de saúde ajudam a identificar infecções e buscar cuidado.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 006
DATA: 2026-12-13
SLUG: guardian-hiv-ist-story-06-prep

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical conceptual image of a protective translucent glass layer in front of a calm illuminated red ribbon, with a precise beam of light passing around it. Sophisticated, accessible, non-threatening and not a depiction of medication dosing.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “PrEP: prevenção antes da exposição.”
Supporting line: “É uma estratégia de prevenção ao HIV disponível gratuitamente no SUS, com avaliação e acompanhamento.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 007
DATA: 2026-12-14
SLUG: guardian-hiv-ist-story-07-pep-72-horas

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical close-up of a simple analog clock casting a soft shadow beside a red awareness ribbon. Use calm, clear light rather than alarm-red flashing effects. Do not show an actual countdown, medical interface or invented data.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “PEP: o tempo importa.”
Supporting line: “Após uma exposição de risco, procure atendimento imediatamente. A PEP deve começar em até 72 horas.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 008
DATA: 2026-12-15
SLUG: guardian-hiv-ist-story-08-vacinacao

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical premium health still life of two unlabelled vaccine vials and a clean white card, softly lit against a navy and blue-grey background with a red ribbon accent. No syringes, no logos, no invented labels or dosing information.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Vacinação também faz parte da prevenção.”
Supporting line: “Converse com uma UBS sobre as vacinas contra HPV e hepatite B indicadas para você.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 009
DATA: 2026-12-16
SLUG: guardian-hiv-ist-story-09-indetectavel

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical visual metaphor of a continuous red ribbon passing through a clear glass prism and emerging as a single uninterrupted line, with quiet navy shadows and white highlights. The visual communicates continuity and trust, not invisibility as a superpower.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Indetectável = intransmissível.”
Supporting line: “Com carga viral indetectável mantida, HIV não é transmitido por via sexual.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 010
DATA: 2026-12-17
SLUG: guardian-hiv-ist-story-10-cuidado-sem-estigma

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical, optimistic composition of several translucent circular forms arranged in an open, connected group around a red awareness ribbon. The lighting is warm and inclusive; no people, diagnosis symbols or institutional logos.

HEALTH COMMUNICATION TONE
Present the information respectfully, inclusively and without stigma. Do not use shame, fear, moral judgment, or images that imply a diagnosis. Keep the visual accessible and calm. This is public-health information, not a diagnosis or personalized medical recommendation.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Never use green. Integrate a restrained red awareness-ribbon motif without turning the piece into a medical poster. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate it. Leave a small, discreet signature area for the exact original PNG to be applied manually after generation. This is an awareness message, not a Guardian healthcare service.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Prevenção combina informação, cuidado e respeito.”
Supporting line: “Procure uma UBS ou CTA para conhecer testes e estratégias de prevenção disponíveis no SUS.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

## 3. 25/12 — Feliz Natal

**Intenção:** institucional e afetiva. As cinco opções são caminhos visuais alternativos; não são cinco mensagens para publicar em sequência.

### Cinco opções de post Feed

| Opção | Headline | Apoio | Direção visual |
|---|---|---|---|
| 1 | O melhor do Natal é estar perto. | Que seu lar seja cheio de afeto, paz e bons momentos. | Mesa posta intimista, luz quente e detalhes branco/vermelho/prata. |
| 2 | Que a paz encontre espaço em cada lar. | Feliz Natal da Guardian Seg. | Fachada contemporânea de condomínio ao anoitecer, janelas acolhedoras e luzes festivas discretas. |
| 3 | Um Natal de encontros e boas memórias. | São os bons momentos que fazem a data especial. | Still life editorial de ornamentos brancos/prateados e fita vermelha. |
| 4 | Que a tranquilidade acompanhe seu Natal. | Nosso desejo de boas festas para você e sua família. | Porta contemporânea entreaberta com luz acolhedora vindo do interior. |
| 5 | Feliz Natal! | A Guardian Seg deseja um dia de união, carinho e esperança. | Presente branco com fita vermelha em console azul-marinho, com lobby iluminado ao fundo. |

**Legenda compartilhada para a opção escolhida:** Neste Natal, a Guardian Seg deseja que cada casa seja preenchida por afeto, tranquilidade e bons encontros. Em Florianópolis e na Grande Florianópolis, fazemos parte de rotinas que envolvem famílias, condomínios, empresas e pessoas — e é essa confiança que torna nosso trabalho significativo. Que a data seja um convite para estar perto, celebrar as pequenas alegrias e criar boas lembranças com quem importa. Aproveite cada conversa, cada abraço e cada instante com calma. Receba nosso carinho e nossos votos de um Natal acolhedor, com saúde, paz e momentos especiais. Feliz Natal!

**Hashtags:** #FelizNatal #GuardianSeg #Florianopolis

### Prompts de post Feed — 5 opções

============================================================
POST 001
DATA: 2026-12-25
SLUG: guardian-natal-post-01-mesa-afeto

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A cinematic, intimate still life of a beautifully set Christmas dinner table seen at a natural three-quarter angle. Folded white linen, restrained red and brushed-silver ornaments, warm candle glow and empty chairs suggest loved ones gathering without showing identifiable people. The table is the hero; a softly illuminated home interior falls into elegant depth behind it. No green foliage.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “O melhor do Natal é estar perto.”
Supporting line: “Que seu lar seja cheio de afeto, paz e bons momentos.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 002
DATA: 2026-12-25
SLUG: guardian-natal-post-02-luzes-no-lar

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
An elegant exterior view of a contemporary residential condominium at blue hour, with warm, welcoming light in a few windows and tiny tasteful festive lights around the entrance. The building feels lived-in and local without depicting a real, identifiable address or property. Use architecture, depth and window glow as the hero image. No green.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Que a paz encontre espaço em cada lar.”
Supporting line: “Feliz Natal da Guardian Seg.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 003
DATA: 2026-12-25
SLUG: guardian-natal-post-03-memorias-compartilhadas

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A premium editorial product-still-life composition: sculptural matte-white and brushed-silver ornaments, a rich Guardian-red ribbon and a single star-shaped paper ornament arranged on a deep-navy stone surface. Strong directional studio light creates tactile reflections and a refined festive shadow play. No green, no shopping-ad price tags.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Um Natal de encontros e boas memórias.”
Supporting line: “São os bons momentos que fazem a data especial.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 004
DATA: 2026-12-25
SLUG: guardian-natal-post-04-tranquilidade

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A close, cinematic view of a contemporary front door slightly open to reveal a softly lit, welcoming home interior. A simple red-and-silver wreath, warm light spilling over the threshold and subtle architectural texture create a quiet festive moment. No visible security equipment, no identifiable house number, no green foliage.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Que a tranquilidade acompanhe seu Natal.”
Supporting line: “Nosso desejo de boas festas para você e sua família.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 005
DATA: 2026-12-25
SLUG: guardian-natal-post-05-presente-de-estar-junto

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A single sculptural gift box wrapped in matte white paper with a Guardian-red ribbon, placed on a dark navy console. The ribbon travels into the composition as a graceful leading line toward a warm residential lobby in the background. Sophisticated commercial lighting, realistic paper fibers and brushed-metal detail. No green.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Feliz Natal!”
Supporting line: “A Guardian Seg deseja um dia de união, carinho e esperança.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

### Cinco opções de Story

| Opção | Texto | Direção visual |
|---|---|---|
| 1 | Feliz Natal! / Que seu lar seja cheio de afeto e bons encontros. | Mesa natalina acolhedora em close. |
| 2 | Que a tranquilidade esteja presente em cada momento. / Boas festas da Guardian Seg. | Entrada residencial iluminada ao entardecer. |
| 3 | Que hoje não faltem abraços, sorrisos e boas lembranças. / Feliz Natal! | Dois lugares à mesa, sem pessoas visíveis. |
| 4 | Nosso carinho a todos que caminharam com a Guardian este ano. / Um Natal de paz e união. | Presente com fita vermelha e bokeh quente. |
| 5 | Um Natal de paz, união e esperança. / Receba os votos da equipe Guardian Seg. | Porta de vidro com luz suave e estrela branca. |

### Prompts de Stories — 5 opções

============================================================
STORIES 011
DATA: 2026-12-25
SLUG: guardian-natal-story-01-feliz-natal

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical close-up of a warm, beautifully set holiday table, white linen, silver details and a single deep-red ornament. Keep the composition atmospheric, photographic and uncluttered.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Feliz Natal!”
Supporting line: “Que seu lar seja cheio de afeto e bons encontros.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 012
DATA: 2026-12-25
SLUG: guardian-natal-story-02-tranquilidade

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical composition of a contemporary home entrance glowing warmly at dusk, with a small red-and-silver festive detail and elegant navy shadows. No identifiable house or security device.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Que a tranquilidade esteja presente em cada momento.”
Supporting line: “Boas festas da Guardian Seg.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 013
DATA: 2026-12-25
SLUG: guardian-natal-story-03-boas-memorias

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical editorial still life of two elegant place settings facing one another, folded white napkins and softly reflected candlelight. Use the empty settings to suggest closeness without depicting people.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Que hoje não faltem abraços, sorrisos e boas lembranças.”
Supporting line: “Feliz Natal!”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 014
DATA: 2026-12-25
SLUG: guardian-natal-story-04-nosso-carinho

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical premium gift composition: a matte-white parcel with a sculptural Guardian-red ribbon, silver accent and warm bokeh from a residential interior. Keep the box and ribbon dominant.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Nosso carinho a todos que caminharam com a Guardian este ano.”
Supporting line: “Um Natal de paz e união.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 015
DATA: 2026-12-25
SLUG: guardian-natal-story-05-esperanca

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical view through a softly lit glass doorway toward a calm home interior, with a minimal white star ornament and a narrow red accent. Cinematic depth, no green.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Um Natal de paz, união e esperança.”
Supporting line: “Receba os votos da equipe Guardian Seg.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

## 4. 31/12 — Retrospectiva e agradecimentos

**Intenção:** agradecer clientes, parceiros e pessoas que fizeram parte da jornada. Como não há um balanço anual com indicadores, marcos e cases validados neste pacote, as opções não inventam números, recordes, instalações ou resultados.

### Cinco opções de post Feed

| Opção | Headline | Apoio | Direção visual |
|---|---|---|---|
| 1 | 2026 foi feito de confiança. | Obrigado por fazer parte da nossa história. | Lobby contemporâneo com perspectiva e luz de fim de tarde. |
| 2 | Um ano de parceria e conexões. | A cada cliente e parceiro, nosso muito obrigado. | Planos de vidro conectados por reflexos quentes e acento vermelho. |
| 3 | Cada projeto começa com pessoas. | Obrigado por confiar e caminhar com a Guardian. | Mesa de reunião vazia, caderno fechado e luz natural. |
| 4 | O que fica de 2026 é a confiança. | Obrigado por estar conosco. | Detalhe arquitetônico de textura azul-marinho e linha de luz. |
| 5 | Nossa história também foi construída por você. | Obrigado por fazer parte dessa jornada em 2026. | Entrada de vidro para espaço comunitário iluminado, sem identificação de imóvel. |

**Legenda compartilhada para a opção escolhida:** Ao olhar para 2026, a Guardian Seg reconhece aquilo que dá sentido ao trabalho: a confiança de clientes, parceiros e pessoas que caminharam conosco. Cada conversa, projeto e parceria faz parte de uma história construída em conjunto. Nosso agradecimento vai a quem escolheu contar com a equipe Guardian e a todos que contribuíram para mais um ano de colaboração. Seguimos valorizando a responsabilidade, a proximidade e o compromisso com soluções de segurança eletrônica para condomínios, empresas e residências em Florianópolis e na Grande Florianópolis. Obrigado por fazer parte da nossa trajetória. Que o próximo ano traga novas possibilidades e bons encontros.

**Hashtags:** #Retrospectiva2026 #Obrigado #GuardianSeg #Florianopolis

### Prompts de post Feed — 5 opções

============================================================
POST 006
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-01-confianca

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A premium photographic view down a contemporary condominium lobby at late afternoon, with warm architectural light, refined stone, glass and a clear path leading forward. The empty space symbolizes continuity and trust without pretending to show an actual Guardian client or installation. Use a strong vanishing point and generous negative space for display typography.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “2026 foi feito de confiança.”
Supporting line: “Obrigado por fazer parte da nossa história.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 007
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-02-parcerias

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A close editorial composition of two elegant architectural glass planes meeting, with warm reflections and a subtle red line of light connecting them. The image should communicate partnership through visual connection, not handshakes or fake testimonial photography. Dark navy foundation, blue-grey structure and restrained red highlight.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Um ano de parceria e conexões.”
Supporting line: “A cada cliente e parceiro, nosso muito obrigado.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 008
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-03-pessoas

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A carefully art-directed, empty meeting table in a refined condominium administration space: two open chairs, a closed notebook, a pen and natural window light. The scene implies collaboration without fabricating a client meeting, identifiable face, paperwork, real data or testimonial. Make the notebook and light the visual anchors.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Cada projeto começa com pessoas.”
Supporting line: “Obrigado por confiar e caminhar com a Guardian.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 009
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-04-o-que-fica

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A cinematic close-up of a strong architectural foundation detail: textured navy wall, a clean line of warm light and a precise red vertical accent. The image is minimal but physically rich, expressing reliability and continuity through materials rather than shield or lock clichés. Use dramatic side light and deliberate negative space.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “O que fica de 2026 é a confiança.”
Supporting line: “Obrigado por estar conosco.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 010
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-05-nossa-historia

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A premium wide-angle view through a modern glass entrance toward a softly glowing communal space, with subtle reflections suggesting multiple journeys converging. No people, no identifiable customer property, no signs or readable building labels. The composition should feel optimistic and human without a staged stock-photo look.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Nossa história também foi construída por você.”
Supporting line: “Obrigado por fazer parte dessa jornada em 2026.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

### Cinco opções de Story

| Opção | Texto | Direção visual |
|---|---|---|
| 1 | 2026: um ano de conexões. / Obrigado pela confiança. | Reflexos de vidro em lobby contemporâneo. |
| 2 | Cada parceria fez parte da nossa história. / Nosso muito obrigado por 2026. | Dois cadernos unidos por um feixe de luz. |
| 3 | Cada conversa fortalece nosso compromisso. / Obrigado por caminhar com a Guardian. | Sala de reunião vazia, duas cadeiras e luz natural. |
| 4 | Encerramos o ano com gratidão. / Que venham novos encontros e boas histórias. | Fita vermelha sobre superfície branca texturizada. |
| 5 | Obrigado por fazer parte da jornada Guardian. / Até logo, 2026. | Corredor arquitetônico abrindo para um horizonte iluminado. |

### Prompts de Stories — 5 opções

============================================================
STORIES 016
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-01-conexoes

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical photographic composition of layered glass reflections in a sophisticated condominium lobby, with warm practical light and a restrained red accent.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “2026: um ano de conexões.”
Supporting line: “Obrigado pela confiança.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 017
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-02-parceria

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical still life of two simple notebooks aligned across a navy table with one shared beam of warm light connecting them. No readable notes or fabricated documents.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Cada parceria fez parte da nossa história.”
Supporting line: “Nosso muito obrigado por 2026.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 018
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-03-compromisso

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical view of a welcoming, empty meeting space with two chairs and a glass wall, natural light and precise architectural geometry.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Cada conversa fortalece nosso compromisso.”
Supporting line: “Obrigado por caminhar com a Guardian.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 019
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-04-gratidao

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical editorial image of a subtle red ribbon resting on a textured white surface, with navy and blue-grey shadows and one warm highlight. Minimal but tactile.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Encerramos o ano com gratidão.”
Supporting line: “Que venham novos encontros e boas histórias.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 020
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-05-obrigado

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical architectural corridor opening toward a softly illuminated horizon, with realistic glass reflections and warm light. A restrained sense of forward movement.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Obrigado por fazer parte da jornada Guardian.”
Supporting line: “Até logo, 2026.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

## 5. 31/12 — Feliz Ano Novo

**Intenção:** boas-vindas a 2027, com mensagem de tranquilidade, esperança e parceria. Sugestão de sequência no dia: publicar a retrospectiva primeiro e a mensagem de Ano Novo mais tarde.

### Cinco opções de post Feed

| Opção | Headline | Apoio | Direção visual |
|---|---|---|---|
| 1 | Bem-vindo, 2027. | Que seja um ano de bons caminhos e novas possibilidades. | Caminho arquitetônico iluminado em blue hour. |
| 2 | Feliz 2027! | Saúde, paz e conquistas para você e sua família. | Still life branco/prata com fita vermelha sobre azul-marinho. |
| 3 | Novos planos. Novos começos. | Que a tranquilidade acompanhe sua jornada. | Escadaria contemporânea subindo para um patamar iluminado. |
| 4 | Que 2027 tenha espaço para o que importa. | Boas escolhas, bons encontros e novas realizações. | Interior residencial ao amanhecer, janela ampla e caderno branco. |
| 5 | Um novo ano para seguir em frente. | A Guardian Seg deseja um feliz 2027. | Entrada de condomínio ao primeiro sol, com perspectiva para o futuro. |

**Legenda compartilhada para a opção escolhida:** A Guardian Seg deseja um Feliz Ano Novo a clientes, parceiros e a toda a comunidade de Florianópolis e da Grande Florianópolis. Que 2027 chegue com saúde, tranquilidade, boas escolhas e novas oportunidades. Seguiremos valorizando relações de confiança e soluções de segurança eletrônica pensadas para as necessidades de condomínios, empresas e residências. Que cada novo começo traga motivos para celebrar, projetos para realizar e bons momentos ao lado de quem importa. Obrigado por fazer parte da nossa caminhada. Receba nossos melhores votos para um ano leve, positivo e cheio de realizações. Feliz 2027!

**Hashtags:** #Feliz2027 #AnoNovo #GuardianSeg #Florianopolis

### Prompts de post Feed — 5 opções

============================================================
POST 011
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-01-bem-vindo-2027

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A striking blue-hour architectural composition with a luminous pathway leading toward the horizon through a contemporary residential environment. A few refined points of warm light and a restrained red accent create forward motion. Do not depict a real landmark or a fireworks spectacle; make the future feel open and calm.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Bem-vindo, 2027.”
Supporting line: “Que seja um ano de bons caminhos e novas possibilidades.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 012
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-02-feliz-2027

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A refined New Year's still life with a sculptural white sphere, brushed-silver reflective forms and one Guardian-red ribbon, arranged on a deep-navy surface. Soft highlights evoke a fresh beginning without champagne, alcohol bottles, clocks or countdown graphics.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Feliz 2027!”
Supporting line: “Saúde, paz e conquistas para você e sua família.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 013
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-03-novos-comecos

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
An architectural staircase rising toward a naturally illuminated landing, photographed from a low but realistic angle. The stairs are the metaphor for a new beginning. Use tactile stone, brushed metal, subtle navy shadows and a precise red light accent; avoid abstract floating shapes.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Novos planos. Novos começos.”
Supporting line: “Que a tranquilidade acompanhe sua jornada.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 014
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-04-o-que-importa

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A calm, premium home interior with a large window at dawn, soft neutral light and an uncluttered table holding a simple white notebook and a single red detail. The composition suggests intention and possibility, with a beautifully controlled balance of open space and material texture.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Que 2027 tenha espaço para o que importa.”
Supporting line: “Boas escolhas, bons encontros e novas realizações.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
POST 015
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-05-juntos-em-2027

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels.

SCENE AND COMPOSITION
A contemporary condominium entrance at first light, photographed with a strong perspective toward the open space beyond. A subtle line of Guardian red leads the eye forward; warm light and blue-grey architecture keep the image grounded, optimistic and distinctly premium.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy and the logo signature within generous safe margins (at least 90 px from left/right and 120 px from top/bottom).

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Um novo ano para seguir em frente.”
Supporting line: “A Guardian Seg deseja um feliz 2027.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

### Cinco opções de Story

| Opção | Texto | Direção visual |
|---|---|---|
| 1 | Feliz 2027! / Que não faltem bons momentos. | Formas escultóricas brancas/prateadas com fita vermelha. |
| 2 | Que o novo ano traga saúde, paz e esperança. / São os votos da Guardian Seg. | Interior iluminado ao amanhecer. |
| 3 | Novos caminhos. Boas escolhas. / Feliz Ano Novo! | Caminho arquitetônico contemporâneo e luz quente. |
| 4 | Que a tranquilidade esteja com você em 2027. / Um excelente novo ano! | Janela residencial com luz suave e reflexos. |
| 5 | Um novo ano de boas parcerias. / Feliz 2027. Seguimos juntos. | Planos arquitetônicos conectados por luz e acento vermelho. |

### Prompts de Stories — 5 opções

============================================================
STORIES 021
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-01-feliz-2027

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical premium still life of silver and white sculptural ornaments with one Guardian-red ribbon against a rich navy background, clean and celebratory.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Feliz 2027!”
Supporting line: “Que não faltem bons momentos.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 022
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-02-saude-paz

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical dawn-lit home interior with a bright window, soft linen and a subtle red object on a console. Calm, welcoming and optimistic.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Que o novo ano traga saúde, paz e esperança.”
Supporting line: “São os votos da Guardian Seg.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 023
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-03-bons-caminhos

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical architectural walkway framed by elegant walls and warm light, leading toward an open space. Navy shadows and a thin red accent guide the composition.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Novos caminhos. Boas escolhas.”
Supporting line: “Feliz Ano Novo!”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 024
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-04-tranquilidade

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical quiet residential window scene at first light, with soft highlights, textured glass and a balanced navy-white composition. Avoid identifiable location.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Que a tranquilidade esteja com você em 2027.”
Supporting line: “Um excelente novo ano!”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

============================================================
STORIES 025
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-05-parcerias

Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.

SCENE AND COMPOSITION
A vertical close-up of two architectural planes meeting in a clean, modern entrance, connected by warm light and a single Guardian-red detail.

CAMPAIGN TONE
Keep the tone professional, warm and trustworthy. The seasonal message must be sincere and human, not an ad for a security service. Use variation in framing and visual metaphor rather than repeating a template.

BRAND AND ART DIRECTION
Create a bespoke, scroll-stopping commercial social artwork for Guardian Seg, not a generic Canva template, document, report or dashboard. The image must have one unmistakable visual protagonist and a clear, high-contrast hierarchy. Guardian navy #04344C, Guardian red #CB3033, blue-grey #506A76 and white #FFFFFF; cyan #00FFFF only as a tiny accent. Absolutely no green. Keep the festive silver/white highlights compatible with the established Guardian palette. Use a premium photographic advertising language consistent with Guardian's established feed: controlled lighting, realistic materials, a deliberate foreground/midground/background relationship, strong but tasteful display typography, and a clean supporting sans-serif. Manually compose the line breaks; do not auto-fit, stretch, distort or shrink the typography. Keep all essential copy inside the central safe area, at least 10% from the left/right edges and away from the top and bottom Instagram interface zones. Keep the logo signature discreet and above the lower interface area.

LOGO HANDLING
Use the attached original Guardian PNG only as a brand reference; do not recreate, redraw, recolor, typeset or approximate it. Leave a discreet signature area and apply the exact original PNG manually as a separate post-production layer.

TEXT CONTROL
Render exactly once, in Brazilian Portuguese, with correct accents and punctuation:
Headline: “Um novo ano de boas parcerias.”
Supporting line: “Feliz 2027. Seguimos juntos.”
The copy must appear exactly as written and only once. Do not add any extra wording, dates, numbers, watermarks, pseudo-letters, fictional logos, brand names or fake interface elements. No generated Instagram stickers, polls, buttons or UI. Add any interactive Story sticker natively in Instagram after the image is generated.

NEGATIVE CONSTRAINTS
No green, no generic security shields or padlock clichés, no hooded hackers, no siren lights, no fearmongering, no fake devices, no identifiable private home, no visible address, no client or employee likeness, no unapproved testimonial, no fake statistics, and no illegible microtext.

## 6. Alt texts provisórios — peças sazonais

Revisar cada descrição depois de gerar e inspecionar o arquivo final. Se a composição gerada diferir do conceito, corrigir o alt text para descrever o que realmente aparece.

### Feliz Natal — posts
- `guardian-natal-post-01-mesa-afeto`: Mesa de Natal com toalha branca, detalhes prateados e ornamento vermelho em um ambiente acolhedor. Texto deseja afeto, paz e bons momentos.
- `guardian-natal-post-02-luzes-no-lar`: Fachada contemporânea de condomínio ao entardecer, com janelas iluminadas e detalhes festivos discretos. Texto deseja paz em cada lar.
- `guardian-natal-post-03-memorias-compartilhadas`: Ornamentos brancos e prateados e uma fita vermelha sobre superfície azul-marinho. Texto fala de encontros e boas memórias.
- `guardian-natal-post-04-tranquilidade`: Porta de residência entreaberta com luz quente vindo do interior. Texto deseja tranquilidade no Natal.
- `guardian-natal-post-05-presente-de-estar-junto`: Presente branco com fita vermelha sobre console escuro. Texto traz votos de união, carinho e esperança.

### Feliz Natal — Stories
- `guardian-natal-story-01-feliz-natal`: A vertical close-up of a warm, beautifully set holiday table, white linen, silver details and a single deep-red ornament. Keep the composition atmospheric, photographic and uncluttered.
- `guardian-natal-story-02-tranquilidade`: A vertical composition of a contemporary home entrance glowing warmly at dusk, with a small red-and-silver festive detail and elegant navy shadows. No identifiable house or security device.
- `guardian-natal-story-03-boas-memorias`: A vertical editorial still life of two elegant place settings facing one another, folded white napkins and softly reflected candlelight. Use the empty settings to suggest closeness without depicting people.
- `guardian-natal-story-04-nosso-carinho`: A vertical premium gift composition: a matte-white parcel with a sculptural Guardian-red ribbon, silver accent and warm bokeh from a residential interior. Keep the box and ribbon dominant.
- `guardian-natal-story-05-esperanca`: A vertical view through a softly lit glass doorway toward a calm home interior, with a minimal white star ornament and a narrow red accent. Cinematic depth, no green.

### Retrospectiva — posts
- `guardian-retrospectiva-post-01-confianca`: Lobby de condomínio com perspectiva profunda e luz de fim de tarde. Texto agradece a confiança em 2026.
- `guardian-retrospectiva-post-02-parcerias`: Planos de vidro conectados por reflexos e luz quente. Texto agradece clientes e parceiros.
- `guardian-retrospectiva-post-03-pessoas`: Mesa de reunião vazia com cadeiras, caderno e luz natural. Texto destaca que cada projeto começa com pessoas.
- `guardian-retrospectiva-post-04-o-que-fica`: Parede azul-marinho texturizada com uma linha vertical de luz vermelha. Texto agradece a confiança.
- `guardian-retrospectiva-post-05-nossa-historia`: Entrada de vidro para um espaço comunitário iluminado. Texto agradece quem fez parte da jornada em 2026.

### Retrospectiva — Stories
- `guardian-retrospectiva-story-01-conexoes`: A vertical photographic composition of layered glass reflections in a sophisticated condominium lobby, with warm practical light and a restrained red accent.
- `guardian-retrospectiva-story-02-parceria`: A vertical still life of two simple notebooks aligned across a navy table with one shared beam of warm light connecting them. No readable notes or fabricated documents.
- `guardian-retrospectiva-story-03-compromisso`: A vertical view of a welcoming, empty meeting space with two chairs and a glass wall, natural light and precise architectural geometry.
- `guardian-retrospectiva-story-04-gratidao`: A vertical editorial image of a subtle red ribbon resting on a textured white surface, with navy and blue-grey shadows and one warm highlight. Minimal but tactile.
- `guardian-retrospectiva-story-05-obrigado`: A vertical architectural corridor opening toward a softly illuminated horizon, with realistic glass reflections and warm light. A restrained sense of forward movement.

### Ano Novo — posts
- `guardian-ano-novo-post-01-bem-vindo-2027`: Caminho arquitetônico iluminado em blue hour. Texto dá boas-vindas a 2027.
- `guardian-ano-novo-post-02-feliz-2027`: Composição com formas brancas e prateadas e fita vermelha sobre azul-marinho. Texto deseja saúde, paz e conquistas.
- `guardian-ano-novo-post-03-novos-comecos`: Escadaria contemporânea em direção a um patamar iluminado. Texto celebra novos começos.
- `guardian-ano-novo-post-04-o-que-importa`: Interior residencial ao amanhecer, janela ampla e caderno branco. Texto fala sobre espaço para o que importa.
- `guardian-ano-novo-post-05-juntos-em-2027`: Entrada de condomínio ao primeiro sol. Texto deseja um novo ano e boas parcerias.

### Ano Novo — Stories
- `guardian-ano-novo-story-01-feliz-2027`: A vertical premium still life of silver and white sculptural ornaments with one Guardian-red ribbon against a rich navy background, clean and celebratory.
- `guardian-ano-novo-story-02-saude-paz`: A vertical dawn-lit home interior with a bright window, soft linen and a subtle red object on a console. Calm, welcoming and optimistic.
- `guardian-ano-novo-story-03-bons-caminhos`: A vertical architectural walkway framed by elegant walls and warm light, leading toward an open space. Navy shadows and a thin red accent guide the composition.
- `guardian-ano-novo-story-04-tranquilidade`: A vertical quiet residential window scene at first light, with soft highlights, textured glass and a balanced navy-white composition. Avoid identifiable location.
- `guardian-ano-novo-story-05-parcerias`: A vertical close-up of two architectural planes meeting in a clean, modern entrance, connected by warm light and a single Guardian-red detail.

## 7. Sources and publication gates

**Cybersecurity source:** Zscaler ThreatLabz, article published 30/11/2026. The 69.7% router share plus the 23.9% camera share gives 93.6% of the device-targeted IoT attacks described in that report. Keep the sample/context qualification whenever the statistic appears.

**Health sources:** use the Ministry of Health pages linked in section 2. In particular: the HIV page explains what does and does not transmit HIV; the prevention page describes condoms and combined prevention; PrEP and PEP pages explain the respective strategies; the treatment page supports I=I. Do not invent dosing instructions or eligibility rules.

**Before publication:**
- Generate the selected pieces in Google Flow with Nano Banana 2.1 selected manually.
- Insert the exact Guardian logo PNG manually.
- Confirm all Portuguese text, accents, dates, safe margins, hierarchy, readability and contrast.
- For the IoT carousel, verify the 93.6% calculation, source qualification, five crop boundaries and cover/closing logo rule.
- For health Stories, verify all medical statements against the official sources, add native Instagram stickers, and keep the account's message non-stigmatizing.
- Inspect all final renders; the alt texts above are drafts until visual review.
- Obtain the brand owner's approval before scheduling or publishing.

**Not published or scheduled.**