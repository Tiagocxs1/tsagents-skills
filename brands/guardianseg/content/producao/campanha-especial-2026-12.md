# Guardian Seg — pacote especial de campanhas | Dezembro de 2026

**Status:** copies, conceitos, legendas, prompts em inglês e alt texts provisórios preparados. **As imagens ainda precisam ser geradas, inspecionadas e aprovadas; nada foi agendado ou publicado.**

**Briefings estruturados para o Flow (múltiplos MASTER_PROMPTs por família visual):** https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/content/producao/campanha-especial-2026-12-briefs-flow.md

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
- **Estilo de referência:** [Guardian Carousel v8 — guia, prompts e revisão](https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8). Manter fotografia publicitária com protagonista claro, textura realista, luz controlada, headlines display de alto impacto, apoio legível e variedade deliberada de composição.
- **Regra do carrossel:** logo + “ARRASTE PARA O LADO →” somente na capa; logo + CTA somente no último slide; nenhum logo, swipe ou CTA final nos slides intermediários.
- **Peças estáticas individuais:** aplicar o logo oficial pequeno e subordinado à mensagem, sempre dentro da safe area.
- **Stories:** gerar apenas a arte-base. Enquetes, quizzes, caixas e stickers de link devem ser adicionados nativamente no Instagram; não pedir ao gerador que desenhe controles falsos.

### Como executar no Google Flow

1. Abrir a caixa de prompt padrão, selecionar manualmente **Imagem** e **Nano Banana 2.1**. Não deixar o Agent escolher outro modelo.
2. Usar 4:1 para o único panorama do carrossel, 4:5 para os posts e 9:16 para cada Story.
3. Gerar uma imagem por bloco. Não pedir mosaicos, contact sheets ou várias peças dentro da mesma imagem.
4. Para o carrossel, gerar o panorama 4:1 como uma cena contínua. Normalizar o master inteiro para 5.400 × 1.350 e só então dividir em cinco faixas de 20%, exportando cada slide em 1080 × 1350. Não deformar nem redimensionar cada faixa isoladamente.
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

### Prompt único — panorama 4:1

============================================================
CARROSSEL 001
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6

Create one finished continuous 4:1 horizontal panorama advertising image for an Instagram Carousel of exactly five 4:5 slides.
The single source image must be normalized to 5,400 × 1,350 pixels and divided into five equal vertical bands of 20% each, with final slides of 1080 × 1350 pixels. The cut coordinates are 20%, 40%, 60%, and 80%. Preserve at least 2.0% of each final slide's width as clear lateral breathing room on both sides. Do not stretch or separately resize the bands.

CAMPAIGN CONCEPT
Create a premium, high-impact photographic advertising campaign about connected-device security for Guardian Seg. The complete 4:1 canvas is ONE uninterrupted cinematic environment, not five panels, cards, frames, posters or separate scenes. Use a single believable contemporary condominium environment in Florianópolis / Greater Florianópolis: a refined service corridor that opens visually toward a residential interior, with a realistic unbranded Wi-Fi router in the foreground and a discreet generic IP security camera integrated into the architecture farther back. Neither device may show a fake brand, model number, user interface or invented technical feature. The devices are illustrative, not a real Guardian installation or client case.

The same camera viewpoint, architectural perspective, surfaces, light direction, color grade, depth and photographic world must continue naturally through all five crop zones. The composition may reveal more details as the eye moves from left to right, but it must never look like five different backgrounds. Keep the environment and visual texture continuous through every cut line. Do not draw separators, gutters, borders, frames, crop marks, blank corridors or panel edges. No duplicated or mirrored objects.

VISUAL DIRECTION
Create commercial photography with a clear foreground / midground / background hierarchy, tactile wall and brushed-metal surfaces, realistic cable routing, restrained reflections and precise natural scale. Use a deliberate cinematic practical-light setup: cool deep-navy ambient fill, a controlled warm architectural key light and a few very small cyan reflections to guide the eye. Use red only as a precise Guardian accent, never as an alarm or emergency effect. The scene must feel sophisticated, credible and relevant to a condominium manager or property owner, not like a hacker movie.

BRAND LOCK
Use only Guardian colors: deep navy #04344C, Guardian red #CB3033, blue-grey #506A76, small cyan accents #00FFFF, and white #FFFFFF. Absolutely no green. Use one consistent display type family: a premium condensed grotesk with strong weight and compact but readable leading; pair it with a clean sans-serif for supporting copy. Build the typography into the composition as designed advertising, not as generic floating labels. Maintain readable contrast and manually controlled line breaks.

FIVE CROP ZONES — EXACT PORTUGUESE COPY
Zone 1 is the overall cover. Include the Guardian logo only here, plus one legible swipe pill reading “ARRASTE PARA O LADO →”. Render exactly:
Headline: “SEU ROTEADOR PODE SER A PORTA DE ENTRADA.”
Supporting copy: “Roteadores e câmeras concentraram 93,6% dos ataques direcionados a dispositivos IoT observados pela Zscaler.”
Keep every character, logo and pill fully inside zone 1, away from its crop edges.

Zone 2 is an intermediate slide. No logo, no swipe cue, no closing CTA. Render exactly:
Headline: “ROTEADORES: 69,7%. CÂMERAS: 23,9%.”
Supporting copy: “Participação nos ataques direcionados a dispositivos IoT analisados pela ThreatLabz.”
Make the percentages and their meaning visually clear without inventing any additional statistic.

Zone 3 is an intermediate slide. No logo, no swipe cue, no closing CTA. Render exactly:
Headline: “CONFIGURAÇÕES FRACAS ABREM CAMINHO.”
Supporting copy: “Senhas padrão, firmware desatualizado e interfaces expostas ampliam o risco.”

Zone 4 is an intermediate slide. No logo, no swipe cue, no closing CTA. Render exactly:
Headline: “UMA CÂMERA CONECTADA TAMBÉM FAZ PARTE DA REDE.”
Supporting copy: “Um dispositivo comprometido pode afetar a privacidade e a continuidade do monitoramento.”

Zone 5 is the overall closing slide. Include the Guardian logo only here and a clear commercial CTA pill reading “FALE COM A GUARDIAN”. Render exactly:
Headline: “SEGURANÇA COMEÇA NA CONFIGURAÇÃO CERTA.”
Supporting copy: “Revise credenciais, mantenha atualizações em dia e peça avaliação técnica. Fale com a Guardian.”
The closing CTA must remain distinct from the supporting sentence.

LOGO HANDLING
Use the attached original Guardian PNG only as a reference for brand identity. Do not redraw, typeset, stylize, recolor, distort or approximate the logo. Leave a clean, correctly proportioned signature area on zones 1 and 5; apply the exact original PNG as a separate post-production layer if the model cannot preserve it perfectly. No Guardian logo on zones 2–4.

TEXT AND SAFETY
Every Portuguese copy line above must appear exactly once, with its accents and punctuation. Do not add any other readable text, fake numbers, fake software UI, watermarks, fake security alerts, padlocks, hooded attackers, exaggerated danger effects or equipment labels. No fearmongering and no promise of total security. Keep all essential text, the router, camera, logo and CTA away from the four crop boundaries. The artwork must read clearly as a polished Instagram advertising carousel on a phone.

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