# Guardian Seg — briefings estruturados para Google Flow

**Pacote associado:** campanha especial de dezembro/2026.

**Correção de produção:** o carrossel IoT de cinco slides usa duas gerações 16:9 (slides 1–2 e 3–4) e uma imagem 4:5 isolada para o slide 5 final. Os outros 40 assets estáticos/Stories permanecem como unidades independentes. Total: 43 unidades de geração, contando os dois pares e o painel final do carrossel.

**Como usar:** copie cada item completo. O MASTER_PROMPT aparece imediatamente acima da unidade e é repetido para permitir cópia isolada. Nos pares 16:9, cada prompt gera exatamente dois slides 4:5 após crop central e fatiamento. O último slide ímpar é uma imagem vertical própria, mas continua sendo parte do mesmo carrossel.

**Assets da marca:**
- Logo oficial: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset e aplicar como arquivo original; não redesenhar.
- Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8 — usar para linguagem fotográfica e tratamento, sem copiar composições literalmente.

## Blocos copiáveis

```text
[MASTER_PROMPT: Premium connected-device security campaign for Guardian Seg, using cinematic commercial photography in a believable contemporary condominium environment in Florianópolis / Greater Florianópolis. Build coherent architectural depth with a realistic unbranded Wi-Fi router and a discreet generic IP camera integrated into the environment; no fake brand/model, screen, dashboard, user interface or invented technical feature. Deep navy #04344C ambient fill, Guardian red #CB3033 as a precise accent only, blue-grey #506A76, white #FFFFFF and tiny cyan #00FFFF reflections; never green. Tactile brushed metal, glass, mineral surfaces, realistic cable routing, natural scale and controlled warm architectural key light. Premium condensed grotesk display typography with clean sans-serif supporting copy, manually controlled line breaks and generous mobile readability. Visual tone: credible, sophisticated and calm, never hacker-movie or fear-based. Vary scene and framing between pairs while preserving the same campaign image language. Logo asset: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — attach exact original PNG; insert only on slide 1 and slide 5, preferably as a post-production layer, never redraw. Visual reference: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
============================================================
PAIR 01 — Segurança de roteadores e câmeras IoT | slides 1–2
FEED 4:5 — uma origem panorâmica 16:9 por par
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6

Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous horizontal 16:9 source image, reference canvas 2400 × 1350 px. Retain the central 2160 × 1350 crop (source x=120–2280; discard the outer 120 px on each side) and split it at x=1200 into two 1080 × 1350 px slides. The source is 16:9; the retained crop is 8:5.

GUARDIAN SAFE AREAS — INVISIBLE ONLY
- Left slide safe zone: source x=230–1120, y=50–1300.
- Right slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280, 80 px on each side of the x=1200 seam.
- No headline, supporting copy, logo, CTA pill or swipe pill may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- For other output sizes, scale proportionally: crop x=5%–95%; left copy x=13.5%–42.75%; right copy x=57.25%–86.5%; seam exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%.
- The photography, architecture, light and background graphics continue through the seam. Never draw a divider, frame, gutter, crop mark, blank strip or two separate cards.
- Fatiador: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
One refined condominium service corridor opens toward a residential interior. Router in foreground, camera deeper in the architecture, realistic cable routing, brushed metal and glass, cool navy ambient light with a warm architectural key light and very small cyan reflections.
Create one photographic world and one camera viewpoint. Both crop halves must belong to the same uninterrupted environment; never create a split-screen, separate card, collage or two unrelated scenes.

LEFT CROP — SLIDE 1 OF 05
Headline (exact Brazilian Portuguese): “SEU ROTEADOR PODE SER A PORTA DE ENTRADA.”
Supporting copy (exact): “Roteadores e câmeras concentraram 93,6% dos ataques direcionados a dispositivos IoT observados pela Zscaler.”
Visual: realistic unbranded Wi-Fi router is the foreground hero, while a discreet generic IP camera is integrated into the condominium architecture farther back. Strong opening composition, clear hierarchy and clean logo area.
This is the first slide of the entire carousel. Include the original Guardian logo and one navigation pill reading “ARRASTE PARA O LADO →”, wholly inside the left safe zone.

RIGHT CROP — SLIDE 2 OF 05
Headline (exact Brazilian Portuguese): “ROTEADORES: 69,7%. CÂMERAS: 23,9%.”
Supporting copy (exact): “Participação nos ataques direcionados a dispositivos IoT analisados pela ThreatLabz.”
Visual: continue the same corridor and perspective; shift attention toward the generic IP camera and its role within the connected environment.
This is an intermediate slide; no logo, swipe button, CTA pill or closing signature.

BRAND AND TYPOGRAPHY
Use #04344C, #CB3033, #506A76, #FFFFFF and tiny #00FFFF accents only. No green. Keep one consistent premium condensed grotesk display family and one clean sans-serif support family, with fixed hierarchy, readable mobile scale and manual line breaks. Render all copy exactly once. No extra statistics, device model names, interfaces, fake alerts or claims.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact original PNG; never redraw, retype, recolor, stylize, distort or approximate it. Add in post-production if exact fidelity is not maintained.

[MASTER_PROMPT: Premium connected-device security campaign for Guardian Seg, using cinematic commercial photography in a believable contemporary condominium environment in Florianópolis / Greater Florianópolis. Build coherent architectural depth with a realistic unbranded Wi-Fi router and a discreet generic IP camera integrated into the environment; no fake brand/model, screen, dashboard, user interface or invented technical feature. Deep navy #04344C ambient fill, Guardian red #CB3033 as a precise accent only, blue-grey #506A76, white #FFFFFF and tiny cyan #00FFFF reflections; never green. Tactile brushed metal, glass, mineral surfaces, realistic cable routing, natural scale and controlled warm architectural key light. Premium condensed grotesk display typography with clean sans-serif supporting copy, manually controlled line breaks and generous mobile readability. Visual tone: credible, sophisticated and calm, never hacker-movie or fear-based. Vary scene and framing between pairs while preserving the same campaign image language. Logo asset: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — attach exact original PNG; insert only on slide 1 and slide 5, preferably as a post-production layer, never redraw. Visual reference: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
============================================================
PAIR 02 — Segurança de roteadores e câmeras IoT | slides 3–4
FEED 4:5 — uma origem panorâmica 16:9 por par
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6

Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous horizontal 16:9 source image, reference canvas 2400 × 1350 px. Retain the central 2160 × 1350 crop (source x=120–2280; discard the outer 120 px on each side) and split it at x=1200 into two 1080 × 1350 px slides. The source is 16:9; the retained crop is 8:5.

GUARDIAN SAFE AREAS — INVISIBLE ONLY
- Left slide safe zone: source x=230–1120, y=50–1300.
- Right slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280, 80 px on each side of the x=1200 seam.
- No headline, supporting copy, logo, CTA pill or swipe pill may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- For other output sizes, scale proportionally: crop x=5%–95%; left copy x=13.5%–42.75%; right copy x=57.25%–86.5%; seam exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%.
- The photography, architecture, light and background graphics continue through the seam. Never draw a divider, frame, gutter, crop mark, blank strip or two separate cards.
- Fatiador: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
A connected-device environment in the same sophisticated condominium language, framed closer to the unbranded router and generic IP camera. Maintain realistic architecture, controlled reflections, natural scale and precise material details. Show configuration and privacy concepts without revealing passwords, interfaces, real network topology or sensitive operational details.
Create one photographic world and one camera viewpoint. Both crop halves must belong to the same uninterrupted environment; never create a split-screen, separate card, collage or two unrelated scenes.

LEFT CROP — SLIDE 3 OF 05
Headline (exact Brazilian Portuguese): “CONFIGURAÇÕES FRACAS ABREM CAMINHO.”
Supporting copy (exact): “Senhas padrão, firmware desatualizado e interfaces expostas ampliam o risco.”
Visual: emphasize the connected router and its environment, with realistic device details but no screen, interface, brand or unsupported feature.
This is an intermediate slide; no logo, swipe button, CTA pill or closing signature.

RIGHT CROP — SLIDE 4 OF 05
Headline (exact Brazilian Portuguese): “UMA CÂMERA CONECTADA TAMBÉM FAZ PARTE DA REDE.”
Supporting copy (exact): “Um dispositivo comprometido pode afetar a privacidade e a continuidade do monitoramento.”
Visual: continue the same architectural environment; make the camera and privacy/monitoring connection clear without implying a real installation.
This is an intermediate slide; no logo, swipe button, CTA pill or closing signature.

BRAND AND TYPOGRAPHY
Use #04344C, #CB3033, #506A76, #FFFFFF and tiny #00FFFF accents only. No green. Keep one consistent premium condensed grotesk display family and one clean sans-serif support family, with fixed hierarchy, readable mobile scale and manual line breaks. Render all copy exactly once. No extra statistics, device model names, interfaces, fake alerts or claims.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact original PNG; never redraw, retype, recolor, stylize, distort or approximate it. Add in post-production if exact fidelity is not maintained.

[MASTER_PROMPT: Premium connected-device security campaign for Guardian Seg, using cinematic commercial photography in a believable contemporary condominium environment in Florianópolis / Greater Florianópolis. Build coherent architectural depth with a realistic unbranded Wi-Fi router and a discreet generic IP camera integrated into the environment; no fake brand/model, screen, dashboard, user interface or invented technical feature. Deep navy #04344C ambient fill, Guardian red #CB3033 as a precise accent only, blue-grey #506A76, white #FFFFFF and tiny cyan #00FFFF reflections; never green. Tactile brushed metal, glass, mineral surfaces, realistic cable routing, natural scale and controlled warm architectural key light. Premium condensed grotesk display typography with clean sans-serif supporting copy, manually controlled line breaks and generous mobile readability. Visual tone: credible, sophisticated and calm, never hacker-movie or fear-based. Vary scene and framing between pairs while preserving the same campaign image language. Logo asset: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — attach exact original PNG; insert only on slide 1 and slide 5, preferably as a post-production layer, never redraw. Visual reference: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
============================================================
POST 016 — Segurança de roteadores e câmeras IoT | slide 05 final do carrossel (não é post adicional)
FEED 4:5
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6

Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This is SLIDE 05 OF 05, the closing panel of the existing carousel, not an additional publication.

VISUAL SCENE
A polished contemporary condominium environment with an unbranded router and generic IP camera integrated naturally into the architecture. One clear visual protagonist, realistic brushed metal and glass, controlled navy ambient light and warm architectural highlights. Reserve a clear area for closing copy and signature.

EXACT PORTUGUESE COPY
Headline: “SEGURANÇA COMEÇA NA CONFIGURAÇÃO CERTA.”
Supporting copy: “Revise credenciais, mantenha atualizações em dia e peça avaliação técnica. Fale com a Guardian.”
Add a separate commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, support, logo and CTA inside 8% lateral and vertical safe margins. CTA must remain distinct from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach and use this exact original PNG as a discreet signature. Do not redraw, retype, recolor, stylize, distort or approximate it. Apply in post-production if needed.

TYPOGRAPHY AND RESTRICTIONS
Use the same condensed grotesk display and clean sans-serif support families as the 16:9 pairs. Keep mobile readability. No fake screens, model labels, unapproved claims, watermarks, green, alarm theatrics or hacker clichés.

[MASTER_PROMPT: Direção de campanha publicitária premium sobre segurança de dispositivos conectados; fotografia cinematográfica realista de arquitetura condominial contemporânea da Grande Florianópolis, protagonista tecnológico integrado ao ambiente (roteador sem marca e câmera IP genérica), perspectiva contínua, foreground/midground/background bem definidos, materiais reais como vidro, metal escovado e superfícies minerais, luz ambiente azul-marinho profunda com key light arquitetural quente e reflexos ciano mínimos; vermelho Guardian somente como acento preciso, sem estética de alarme ou hacker. Paleta Guardian #04344C, #CB3033, #506A76, #00FFFF em pequenos acentos e #FFFFFF; nunca usar verde. Tipografia display grotesca condensada forte e apoio sans-serif limpo, alto contraste, sem microtexto. Manter a cena contínua entre os cinco cortes do panorama, sem painéis ou divisores. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset e aplicar o PNG original em pós-produção apenas na capa e no último slide; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
CARROSSEL 001 — Segurança de roteadores e câmeras IoT
FEED 4:5 | panorama contínuo 4:1 (cinco slides)
DATA: 2026-12-09
SLUG: guardian-seguranca-iot-roteador-camera-93-6
SLIDE 01: "SEU ROTEADOR PODE SER A PORTA DE ENTRADA."
Apoio: "Roteadores e câmeras concentraram 93,6% dos ataques direcionados a dispositivos IoT observados pela Zscaler."
Descrição visual: Roteador Wi-Fi realista e sem marca em primeiro plano, câmera IP genérica integrada à arquitetura condominial ao fundo; plano de abertura com profundidade, luz azul-marinho e foco visual no dispositivo conectado.
SLIDE 02: "ROTEADORES: 69,7%. CÂMERAS: 23,9%."
Apoio: "Participação nos ataques direcionados a dispositivos IoT analisados pela ThreatLabz."
Descrição visual: Aproximação visual dos dois dispositivos no mesmo ambiente; mostrar a relação entre roteador e câmera sem telas, interfaces, marcas ou números inventados.
SLIDE 03: "CONFIGURAÇÕES FRACAS ABREM CAMINHO."
Apoio: "Senhas padrão, firmware desatualizado e interfaces expostas ampliam o risco."
Descrição visual: Detalhe de superfície técnica, roteador e cabos organizados, com metáfora visual de configuração e atualização; não exibir senha, painel, interface ou dados.
SLIDE 04: "UMA CÂMERA CONECTADA TAMBÉM FAZ PARTE DA REDE."
Apoio: "Um dispositivo comprometido pode afetar a privacidade e a continuidade do monitoramento."
Descrição visual: Câmera IP genérica integrada discretamente à arquitetura e ao vidro, com foco em privacidade e continuidade visual do mesmo corredor; sem simular instalação real.
SLIDE 05: "SEGURANÇA COMEÇA NA CONFIGURAÇÃO CERTA."
Apoio: "Revise credenciais, mantenha atualizações em dia e peça avaliação técnica. Fale com a Guardian."
Descrição visual: Plano amplo do ambiente condominial contemporâneo, arquitetura conduzindo o olhar para uma área negativa limpa; fechamento com espaço reservado para CTA e logo original.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 001 — Prevenção ao HIV e ISTs — Informação e prevenção
STORY 9:16
DATA: 2026-12-08
SLUG: guardian-hiv-ist-story-01-informacao-prevencao
FRAME 01: "Informação também é prevenção."
Apoio: "Falar sobre HIV e ISTs é cuidar da saúde, sem julgamentos."
Descrição visual: A powerful vertical editorial composition of a single sculptural red awareness ribbon on a deep-navy matte surface. The ribbon catches controlled soft light and creates a strong diagonal leading line. No medical devices or people.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 002 — Prevenção ao HIV e ISTs — HIV não é AIDS
STORY 9:16
DATA: 2026-12-09
SLUG: guardian-hiv-ist-story-02-hiv-nao-e-aids
FRAME 01: "HIV e AIDS não são a mesma coisa."
Apoio: "Ter HIV não significa, necessariamente, desenvolver AIDS. Tratamento e acompanhamento fazem diferença."
Descrição visual: A vertical conceptual still life using two distinct but connected translucent forms, one navy and one red, with a subtle line of white light between them. Make the visual read as distinction and connection, not disease imagery. No letters or medical labels.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 003 — Prevenção ao HIV e ISTs — Mitos sobre transmissão
STORY 9:16
DATA: 2026-12-10
SLUG: guardian-hiv-ist-story-03-mitos-transmissao
FRAME 01: "Abraço não transmite HIV."
Apoio: "O HIV não passa por beijo, aperto de mão, copos compartilhados ou piscina."
Descrição visual: A vertical close-up of two clear drinking glasses side by side on a softly lit tabletop, with a red ribbon reflected in the glass and a calm bright background. The image must feel inclusive and reassuring, not clinical.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 004 — Prevenção ao HIV e ISTs — Preservativo e prevenção
STORY 9:16
DATA: 2026-12-11
SLUG: guardian-hiv-ist-story-04-preservativo
FRAME 01: "Preservativo também é cuidado."
Apoio: "O uso correto do preservativo externo ou interno ajuda a prevenir HIV e outras ISTs."
Descrição visual: A vertical, respectful health-awareness still life with an unbranded sealed protective package placed beside a folded white card and a red ribbon accent. No explicit body parts, no sexualized styling, no visible product brand and no readable packaging.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 005 — Prevenção ao HIV e ISTs — Testagem e cuidado
STORY 9:16
DATA: 2026-12-12
SLUG: guardian-hiv-ist-story-05-testagem
FRAME 01: "Nem toda IST apresenta sinais."
Apoio: "Testagem e orientação de saúde ajudam a identificar infecções e buscar cuidado."
Descrição visual: A vertical editorial image of a clean, unbranded appointment card and a closed neutral folder on a bright navy-white desk, with one small red visual accent. No test result, personal data, diagnosis, medical screen or readable paperwork.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 006 — Prevenção ao HIV e ISTs — PrEP
STORY 9:16
DATA: 2026-12-13
SLUG: guardian-hiv-ist-story-06-prep
FRAME 01: "PrEP: prevenção antes da exposição."
Apoio: "É uma estratégia de prevenção ao HIV disponível gratuitamente no SUS, com avaliação e acompanhamento."
Descrição visual: A vertical conceptual image of a protective translucent glass layer in front of a calm illuminated red ribbon, with a precise beam of light passing around it. Sophisticated, accessible, non-threatening and not a depiction of medication dosing.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 007 — Prevenção ao HIV e ISTs — PEP: janela de 72 horas
STORY 9:16
DATA: 2026-12-14
SLUG: guardian-hiv-ist-story-07-pep-72-horas
FRAME 01: "PEP: o tempo importa."
Apoio: "Após uma exposição de risco, procure atendimento imediatamente. A PEP deve começar em até 72 horas."
Descrição visual: A vertical close-up of a simple analog clock casting a soft shadow beside a red awareness ribbon. Use calm, clear light rather than alarm-red flashing effects. Do not show an actual countdown, medical interface or invented data.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 008 — Prevenção ao HIV e ISTs — Vacinação
STORY 9:16
DATA: 2026-12-15
SLUG: guardian-hiv-ist-story-08-vacinacao
FRAME 01: "Vacinação também faz parte da prevenção."
Apoio: "Converse com uma UBS sobre as vacinas contra HPV e hepatite B indicadas para você."
Descrição visual: A vertical premium health still life of two unlabelled vaccine vials and a clean white card, softly lit against a navy and blue-grey background with a red ribbon accent. No syringes, no logos, no invented labels or dosing information.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 009 — Prevenção ao HIV e ISTs — Indetectável = intransmissível
STORY 9:16
DATA: 2026-12-16
SLUG: guardian-hiv-ist-story-09-indetectavel
FRAME 01: "Indetectável = intransmissível."
Apoio: "Com carga viral indetectável mantida, HIV não é transmitido por via sexual."
Descrição visual: A vertical visual metaphor of a continuous red ribbon passing through a clear glass prism and emerging as a single uninterrupted line, with quiet navy shadows and white highlights. The visual communicates continuity and trust, not invisibility as a superpower.
============================================================

[MASTER_PROMPT: Família editorial de conscientização em saúde pública, com fotografia conceitual/still life premium, protagonista simbólico único por peça, superfícies foscas azul-marinho, branco e cinza-azulado, fita vermelha como motivo recorrente discreto, luz suave controlada e atmosfera calma, inclusiva e informativa. Evitar estética hospitalar alarmista, imagens de diagnóstico, estigma, julgamentos ou simulação de serviço de saúde da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano quase imperceptível; nunca usar verde. Tipografia display clara com apoio sans-serif confortável, copy central em safe area de Story 9:16. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar discretamente em pós-produção, sem sugerir que a Guardian presta serviços médicos; nunca redesenhar. Referência visual de marca: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 010 — Prevenção ao HIV e ISTs — Cuidado sem estigma
STORY 9:16
DATA: 2026-12-17
SLUG: guardian-hiv-ist-story-10-cuidado-sem-estigma
FRAME 01: "Prevenção combina informação, cuidado e respeito."
Apoio: "Procure uma UBS ou CTA para conhecer testes e estratégias de prevenção disponíveis no SUS."
Descrição visual: A vertical, optimistic composition of several translucent circular forms arranged in an open, connected group around a red awareness ribbon. The lighting is warm and inclusive; no people, diagnosis symbols or institutional logos.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 001 — Natal — Mesa de afeto
FEED 4:5
DATA: 2026-12-25
SLUG: guardian-natal-post-01-mesa-afeto
SLIDE 01: "O melhor do Natal é estar perto."
Apoio: "Que seu lar seja cheio de afeto, paz e bons momentos."
Descrição visual: A cinematic, intimate still life of a beautifully set Christmas dinner table seen at a natural three-quarter angle. Folded white linen, restrained red and brushed-silver ornaments, warm candle glow and empty chairs suggest loved ones gathering without showing identifiable people. The table is the hero; a softly illuminated home interior falls into elegant depth behind it. No green foliage.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 002 — Natal — Luzes no lar
FEED 4:5
DATA: 2026-12-25
SLUG: guardian-natal-post-02-luzes-no-lar
SLIDE 01: "Que a paz encontre espaço em cada lar."
Apoio: "Feliz Natal da Guardian Seg."
Descrição visual: An elegant exterior view of a contemporary residential condominium at blue hour, with warm, welcoming light in a few windows and tiny tasteful festive lights around the entrance. The building feels lived-in and local without depicting a real, identifiable address or property. Use architecture, depth and window glow as the hero image. No green.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 003 — Natal — Memórias compartilhadas
FEED 4:5
DATA: 2026-12-25
SLUG: guardian-natal-post-03-memorias-compartilhadas
SLIDE 01: "Um Natal de encontros e boas memórias."
Apoio: "São os bons momentos que fazem a data especial."
Descrição visual: A premium editorial product-still-life composition: sculptural matte-white and brushed-silver ornaments, a rich Guardian-red ribbon and a single star-shaped paper ornament arranged on a deep-navy stone surface. Strong directional studio light creates tactile reflections and a refined festive shadow play. No green, no shopping-ad price tags.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 004 — Natal — Tranquilidade
FEED 4:5
DATA: 2026-12-25
SLUG: guardian-natal-post-04-tranquilidade
SLIDE 01: "Que a tranquilidade acompanhe seu Natal."
Apoio: "Nosso desejo de boas festas para você e sua família."
Descrição visual: A close, cinematic view of a contemporary front door slightly open to reveal a softly lit, welcoming home interior. A simple red-and-silver wreath, warm light spilling over the threshold and subtle architectural texture create a quiet festive moment. No visible security equipment, no identifiable house number, no green foliage.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 005 — Natal — Presente de estar junto
FEED 4:5
DATA: 2026-12-25
SLUG: guardian-natal-post-05-presente-de-estar-junto
SLIDE 01: "Feliz Natal!"
Apoio: "A Guardian Seg deseja um dia de união, carinho e esperança."
Descrição visual: A single sculptural gift box wrapped in matte white paper with a Guardian-red ribbon, placed on a dark navy console. The ribbon travels into the composition as a graceful leading line toward a warm residential lobby in the background. Sophisticated commercial lighting, realistic paper fibers and brushed-metal detail. No green.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 011 — Natal — Feliz Natal
STORY 9:16
DATA: 2026-12-25
SLUG: guardian-natal-story-01-feliz-natal
FRAME 01: "Feliz Natal!"
Apoio: "Que seu lar seja cheio de afeto e bons encontros."
Descrição visual: A vertical close-up of a warm, beautifully set holiday table, white linen, silver details and a single deep-red ornament. Keep the composition atmospheric, photographic and uncluttered.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 012 — Natal — Tranquilidade
STORY 9:16
DATA: 2026-12-25
SLUG: guardian-natal-story-02-tranquilidade
FRAME 01: "Que a tranquilidade esteja presente em cada momento."
Apoio: "Boas festas da Guardian Seg."
Descrição visual: A vertical composition of a contemporary home entrance glowing warmly at dusk, with a small red-and-silver festive detail and elegant navy shadows. No identifiable house or security device.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 013 — Natal — Boas memórias
STORY 9:16
DATA: 2026-12-25
SLUG: guardian-natal-story-03-boas-memorias
FRAME 01: "Que hoje não faltem abraços, sorrisos e boas lembranças."
Apoio: "Feliz Natal!"
Descrição visual: A vertical editorial still life of two elegant place settings facing one another, folded white napkins and softly reflected candlelight. Use the empty settings to suggest closeness without depicting people.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 014 — Natal — Nosso carinho
STORY 9:16
DATA: 2026-12-25
SLUG: guardian-natal-story-04-nosso-carinho
FRAME 01: "Nosso carinho a todos que caminharam com a Guardian este ano."
Apoio: "Um Natal de paz e união."
Descrição visual: A vertical premium gift composition: a matte-white parcel with a sculptural Guardian-red ribbon, silver accent and warm bokeh from a residential interior. Keep the box and ribbon dominant.
============================================================

[MASTER_PROMPT: Família visual de Natal com fotografia editorial publicitária premium, calor humano sem pessoas identificáveis, objetos reais e táteis, interiores acolhedores, mesa posta, arquitetura residencial, vidro, linho, papel fosco e detalhes em prata; luz quente de velas/abajures contrastando com sombras azul-marinho, acentos vermelhos Guardian e reflexos brancos/prateados. Atmosfera serena, elegante e sincera, sem cara de template ou anúncio de produto. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde ou folhagem verde. Variar protagonista, plano e enquadramento entre as peças, mantendo o mesmo tratamento fotográfico. Tipografia display elegante e apoio sans-serif legível. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente em camada própria, sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 015 — Natal — Esperança
STORY 9:16
DATA: 2026-12-25
SLUG: guardian-natal-story-05-esperanca
FRAME 01: "Um Natal de paz, união e esperança."
Apoio: "Receba os votos da equipe Guardian Seg."
Descrição visual: A vertical view through a softly lit glass doorway toward a calm home interior, with a minimal white star ornament and a narrow red accent. Cinematic depth, no green.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 006 — Retrospectiva — Confiança
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-01-confianca
SLIDE 01: "2026 foi feito de confiança."
Apoio: "Obrigado por fazer parte da nossa história."
Descrição visual: A premium photographic view down a contemporary condominium lobby at late afternoon, with warm architectural light, refined stone, glass and a clear path leading forward. The empty space symbolizes continuity and trust without pretending to show an actual Guardian client or installation. Use a strong vanishing point and generous negative space for display typography.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 007 — Retrospectiva — Parcerias
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-02-parcerias
SLIDE 01: "Um ano de parceria e conexões."
Apoio: "A cada cliente e parceiro, nosso muito obrigado."
Descrição visual: A close editorial composition of two elegant architectural glass planes meeting, with warm reflections and a subtle red line of light connecting them. The image should communicate partnership through visual connection, not handshakes or fake testimonial photography. Dark navy foundation, blue-grey structure and restrained red highlight.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 008 — Retrospectiva — Pessoas
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-03-pessoas
SLIDE 01: "Cada projeto começa com pessoas."
Apoio: "Obrigado por confiar e caminhar com a Guardian."
Descrição visual: A carefully art-directed, empty meeting table in a refined condominium administration space: two open chairs, a closed notebook, a pen and natural window light. The scene implies collaboration without fabricating a client meeting, identifiable face, paperwork, real data or testimonial. Make the notebook and light the visual anchors.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 009 — Retrospectiva — O que fica
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-04-o-que-fica
SLIDE 01: "O que fica de 2026 é a confiança."
Apoio: "Obrigado por estar conosco."
Descrição visual: A cinematic close-up of a strong architectural foundation detail: textured navy wall, a clean line of warm light and a precise red vertical accent. The image is minimal but physically rich, expressing reliability and continuity through materials rather than shield or lock clichés. Use dramatic side light and deliberate negative space.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 010 — Retrospectiva — Nossa história
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-retrospectiva-post-05-nossa-historia
SLIDE 01: "Nossa história também foi construída por você."
Apoio: "Obrigado por fazer parte dessa jornada em 2026."
Descrição visual: A premium wide-angle view through a modern glass entrance toward a softly glowing communal space, with subtle reflections suggesting multiple journeys converging. No people, no identifiable customer property, no signs or readable building labels. The composition should feel optimistic and human without a staged stock-photo look.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 016 — Retrospectiva — Conexões
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-01-conexoes
FRAME 01: "2026: um ano de conexões."
Apoio: "Obrigado pela confiança."
Descrição visual: A vertical photographic composition of layered glass reflections in a sophisticated condominium lobby, with warm practical light and a restrained red accent.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 017 — Retrospectiva — Parceria
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-02-parceria
FRAME 01: "Cada parceria fez parte da nossa história."
Apoio: "Nosso muito obrigado por 2026."
Descrição visual: A vertical still life of two simple notebooks aligned across a navy table with one shared beam of warm light connecting them. No readable notes or fabricated documents.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 018 — Retrospectiva — Compromisso
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-03-compromisso
FRAME 01: "Cada conversa fortalece nosso compromisso."
Apoio: "Obrigado por caminhar com a Guardian."
Descrição visual: A vertical view of a welcoming, empty meeting space with two chairs and a glass wall, natural light and precise architectural geometry.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 019 — Retrospectiva — Gratidão
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-04-gratidao
FRAME 01: "Encerramos o ano com gratidão."
Apoio: "Que venham novos encontros e boas histórias."
Descrição visual: A vertical editorial image of a subtle red ribbon resting on a textured white surface, with navy and blue-grey shadows and one warm highlight. Minimal but tactile.
============================================================

[MASTER_PROMPT: Família visual de retrospectiva institucional em fotografia arquitetônica/editorial premium: lobbies, planos de vidro, salas de reunião vazias, corredores e materiais nobres como pedra, metal escovado e vidro; luz natural de fim de tarde e pontos de luz quente, sombras azul-marinho, cinza-azulado e um acento vermelho preciso. Atmosfera de confiança, parceria, continuidade e gratidão, sem fabricar clientes, reuniões reais, depoimentos, pessoas ou instalações da Guardian. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca verde. Composição com linhas de perspectiva, reflexos realistas, profundidade e espaço tipográfico generoso; variar as cenas sem repetir o layout. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar como arquivo original em pós-produção; nunca redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 020 — Retrospectiva — Obrigado
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-retrospectiva-story-05-obrigado
FRAME 01: "Obrigado por fazer parte da jornada Guardian."
Apoio: "Até logo, 2026."
Descrição visual: A vertical architectural corridor opening toward a softly illuminated horizon, with realistic glass reflections and warm light. A restrained sense of forward movement.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 011 — Ano Novo — Bem-vindo, 2027
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-01-bem-vindo-2027
SLIDE 01: "Bem-vindo, 2027."
Apoio: "Que seja um ano de bons caminhos e novas possibilidades."
Descrição visual: A striking blue-hour architectural composition with a luminous pathway leading toward the horizon through a contemporary residential environment. A few refined points of warm light and a restrained red accent create forward motion. Do not depict a real landmark or a fireworks spectacle; make the future feel open and calm.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 012 — Ano Novo — Feliz 2027
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-02-feliz-2027
SLIDE 01: "Feliz 2027!"
Apoio: "Saúde, paz e conquistas para você e sua família."
Descrição visual: A refined New Year's still life with a sculptural white sphere, brushed-silver reflective forms and one Guardian-red ribbon, arranged on a deep-navy surface. Soft highlights evoke a fresh beginning without champagne, alcohol bottles, clocks or countdown graphics.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 013 — Ano Novo — Novos começos
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-03-novos-comecos
SLIDE 01: "Novos planos. Novos começos."
Apoio: "Que a tranquilidade acompanhe sua jornada."
Descrição visual: An architectural staircase rising toward a naturally illuminated landing, photographed from a low but realistic angle. The stairs are the metaphor for a new beginning. Use tactile stone, brushed metal, subtle navy shadows and a precise red light accent; avoid abstract floating shapes.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 014 — Ano Novo — O que importa
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-04-o-que-importa
SLIDE 01: "Que 2027 tenha espaço para o que importa."
Apoio: "Boas escolhas, bons encontros e novas realizações."
Descrição visual: A calm, premium home interior with a large window at dawn, soft neutral light and an uncluttered table holding a simple white notebook and a single red detail. The composition suggests intention and possibility, with a beautifully controlled balance of open space and material texture.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
POST 015 — Ano Novo — Seguir juntos em 2027
FEED 4:5
DATA: 2026-12-31
SLUG: guardian-ano-novo-post-05-juntos-em-2027
SLIDE 01: "Um novo ano para seguir em frente."
Apoio: "A Guardian Seg deseja um feliz 2027."
Descrição visual: A contemporary condominium entrance at first light, photographed with a strong perspective toward the open space beyond. A subtle line of Guardian red leads the eye forward; warm light and blue-grey architecture keep the image grounded, optimistic and distinctly premium.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 021 — Ano Novo — Feliz 2027
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-01-feliz-2027
FRAME 01: "Feliz 2027!"
Apoio: "Que não faltem bons momentos."
Descrição visual: A vertical premium still life of silver and white sculptural ornaments with one Guardian-red ribbon against a rich navy background, clean and celebratory.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 022 — Ano Novo — Saúde, paz e esperança
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-02-saude-paz
FRAME 01: "Que o novo ano traga saúde, paz e esperança."
Apoio: "São os votos da Guardian Seg."
Descrição visual: A vertical dawn-lit home interior with a bright window, soft linen and a subtle red object on a console. Calm, welcoming and optimistic.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 023 — Ano Novo — Bons caminhos
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-03-bons-caminhos
FRAME 01: "Novos caminhos. Boas escolhas."
Apoio: "Feliz Ano Novo!"
Descrição visual: A vertical architectural walkway framed by elegant walls and warm light, leading toward an open space. Navy shadows and a thin red accent guide the composition.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 024 — Ano Novo — Tranquilidade
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-04-tranquilidade
FRAME 01: "Que a tranquilidade esteja com você em 2027."
Apoio: "Um excelente novo ano!"
Descrição visual: A vertical quiet residential window scene at first light, with soft highlights, textured glass and a balanced navy-white composition. Avoid identifiable location.
============================================================

[MASTER_PROMPT: Família visual de Ano Novo com fotografia publicitária premium, linguagem contemporânea, otimista e serena; arquitetura residencial moderna ao amanhecer/blue hour, caminhos, escadarias, interiores iluminados e still lifes escultóricos em branco/prata, com um único acento vermelho Guardian. Luz natural suave de horizonte, reflexos controlados, materiais táteis e perspectiva que sugira começo e continuidade; evitar fogos exagerados, bebida, contagem regressiva e clichês genéricos. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e prata; nunca usar verde. Tipografia display elegante e sans-serif legível, áreas negativas bem resolvidas e composição vertical nativa. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente sem redesenhar, distorcer ou recolorir. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8.]
STORIES 025 — Ano Novo — Parcerias
STORY 9:16
DATA: 2026-12-31
SLUG: guardian-ano-novo-story-05-parcerias
FRAME 01: "Um novo ano de boas parcerias."
Apoio: "Feliz 2027. Seguimos juntos."
Descrição visual: A vertical close-up of two architectural planes meeting in a clean, modern entrance, connected by warm light and a single Guardian-red detail.
============================================================

```

## Regras de preservação

- Copy de headline e apoio foi transcrita do pacote principal; não alterar acentos, pontuação ou números.
- Nos Stories de saúde, manter comunicação informativa, inclusiva e sem estigma; não representar diagnóstico nem sugerir serviço médico da Guardian.
- Nas peças sazonais, variar cena e composição sem quebrar o master da família.
- O logo é aplicado a partir do PNG original. Não aceitar logo redesenhado pelo gerador.
- Os briefings não significam que as imagens foram geradas, revisadas, aprovadas, agendadas ou publicadas.