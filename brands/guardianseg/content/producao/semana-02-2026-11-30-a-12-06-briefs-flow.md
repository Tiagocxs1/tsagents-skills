# Guardian Seg — briefings estruturados para Flow | Semana 02

**Período:** 30/11 a 06/12/2026.

**Correção de produção:** os carrosséis de cinco slides não são mais entregues como cinco imagens 4:5 independentes nem como panorama único 4:1. Cada dupla é uma geração 16:9 (slides 1–2 e 3–4); o quinto slide é uma única imagem 4:5 final do mesmo carrossel. Assim, cada prompt 16:9 gera exatamente dois slides e nenhum conteúdo é duplicado.

**Geometria Guardian:** origem 2400×1350 (16:9) → crop central 2160×1350 (x=120–2280) → dois slides 1080×1350. Colunas de texto, safe zones, corredor central, logo e botões estão detalhados em cada prompt.

**Assets:**

- Logo oficial: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset, preservar e aplicar o PNG original.
- Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8 — usar como referência de acabamento e identidade, não copiar composições.


**Direção de arte corrigida (07/12/2026):** todos os prompts desta entrega devem seguir o sistema publicitário em camadas da Guardian: painéis navy estruturais, fotografia em janela recortada assimétrica, diagonais/blocos vermelhos, headlines condensadas de alto impacto e CTA vermelho quando permitido. Não aceitar foto full bleed com texto simples sobreposto. Referências visuais anexadas pelo usuário: `Pedro_managing_condominium_acces…_f989d48c_2K.webp` e `guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp`. Guia permanente: https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md

```text
[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 01 — Monitoramento de alarme 24h | slides 01–02
DATA: 2026-11-30
SLUG: guardian-monitoramento-alarme-24h
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 01 OF 05
Visual description: Casa contemporânea ao entardecer, vista em três quartos, janela iluminada como ponto focal.
Headline (render exactly once in Brazilian Portuguese): “Alarme instalado não explica o monitoramento.”
Supporting copy (render exactly once): “Entenda o que acontece depois de um evento.”
This is the first slide of the full carousel. Include the official Guardian logo and one restrained, clearly legible navigation pill reading “ARRASTE PARA O LADO →”. Keep both wholly inside the left safe zone; no other decorative button.

RIGHT CROP — SLIDE 02 OF 05
Visual description: Detalhe de sensor genérico em ambiente residencial, sem marca/modelo e sem luzes fictícias.
Headline (render exactly once in Brazilian Portuguese): “O sistema registra um evento.”
Supporting copy (render exactly once): “A central recebe os sinais previstos no serviço contratado.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 02 — Monitoramento de alarme 24h | slides 03–04
DATA: 2026-11-30
SLUG: guardian-monitoramento-alarme-24h
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 03 OF 05
Visual description: Abstração fotográfica de pulsos de luz refletidos em vidro escuro, sem interface ou tela.
Headline (render exactly once in Brazilian Portuguese): “A central acompanha o que recebe.”
Supporting copy (render exactly once): “O tratamento segue o plano e os procedimentos definidos.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Visual description: Mãos revisando uma proposta fechada, luz lateral e páginas sem texto legível.
Headline (render exactly once in Brazilian Portuguese): “O contrato define o escopo.”
Supporting copy (render exactly once): “Confirme quais eventos, locais e recursos estão incluídos.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
POST 001 — Monitoramento de alarme 24h | slide 05 final do carrossel (não é post adicional)
DATA: 2026-11-30
SLUG: guardian-monitoramento-alarme-24h
Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel “Monitoramento de alarme 24h”. It is not an additional independent post.

VISUAL SCENE
Fachada de residência tranquila à noite, foco em luz interior e área negativa para CTA.
Use the same family visual direction as the preceding 16:9 pair prompts: Um alerta visual vermelho atravessa uma casa em silêncio; foto noturna elegante, sem perigo dramatizado. Keep Guardian's photographic quality, palette, materials and typography consistent with this campaign. Use the established brand palette #04344C, #CB3033, #506A76 and #FFFFFF with minimal #00FFFF accent; never green.

EXACT PORTUGUESE COPY
Headline: “Entenda antes de contratar.”
Supporting copy: “Converse com a Guardian Seg sobre monitoramento 24h.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting copy and CTA within the 8% lateral and 8% vertical safe margins; do not let them touch the edges. Keep the logo original and CTA fully visible, separated from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset and place it as a discreet signature. Do not redraw, retype, recolor, stylize or distort it. If necessary, reserve the logo area and apply the original PNG in post-production.

TYPOGRAPHY
Use the same premium condensed grotesk display family and clean sans-serif supporting family from the carousel's visual master. Preserve consistent hierarchy and readable mobile scale. Render every line exactly once; no extra words, pseudo-text, watermarks, invented interface, fake equipment or logos.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
STORIES 001 — Quiz | Monitoramento de alarme 24h
DATA: 2026-11-30
SLUG: guardian-monitoramento-alarme-24h-story
Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.
SCENE AND COMPOSITION
Sensor genérico discreto em residência realista, sem detalhes técnicos identificáveis.
BRAND AND TYPOGRAPHY
Use the same campaign visual master above, adapted to a native vertical Story composition. Guardian palette #04344C, #CB3033, #506A76 and white; tiny cyan accent only; never green. Use the same display and supporting font families, with readable size and clear contrast. Respect Story interface safe zones.
EXACT PORTUGUESE COPY
Headline: “Alarme instalado e monitoramento são a mesma coisa?”
Supporting copy: “O monitoramento envolve eventos recebidos pela central e o escopo contratado.”
NATIVE INSTAGRAM INTERACTION
Opções: “São diferentes” / “Eu achava que sim”.
Leave a clean and visually quiet area for the native Instagram sticker. Do not draw a fake poll, quiz, question box, button or UI element in the generated image.
LOGO
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact logo and add it discreetly in post-production only if it remains clear of Instagram interface zones; never redraw.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 03 — O evento chega à central | slides 01–02
DATA: 2026-12-01
SLUG: guardian-evento-chega-central
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 01 OF 05
Visual description: Fachada noturna com um único ponto vermelho refletido no vidro; suspense contido, sem medo.
Headline (render exactly once in Brazilian Portuguese): “Um evento de alarme chega. E depois?”
Supporting copy (render exactly once): “O que importa é o procedimento previsto no serviço.”
This is the first slide of the full carousel. Include the official Guardian logo and one restrained, clearly legible navigation pill reading “ARRASTE PARA O LADO →”. Keep both wholly inside the left safe zone; no other decorative button.

RIGHT CROP — SLIDE 02 OF 05
Visual description: Detalhe abstrato de luz refletida em superfície metálica, sem painel ou número.
Headline (render exactly once in Brazilian Portuguese): “O sinal é recebido pela central.”
Supporting copy (render exactly once): “O sistema comunica o evento conforme sua configuração.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 04 — O evento chega à central | slides 03–04
DATA: 2026-12-01
SLUG: guardian-evento-chega-central
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 03 OF 05
Visual description: Cena conceitual de corredor iluminado, com linhas de perspectiva que conduzem ao fundo.
Headline (render exactly once in Brazilian Portuguese): “A situação é tratada conforme o plano.”
Supporting copy (render exactly once): “Cada contrato estabelece recursos e procedimentos aplicáveis.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Visual description: Close de mãos apontando cláusula em papel desfocado, sem palavras legíveis.
Headline (render exactly once in Brazilian Portuguese): “Por isso, o escopo precisa ser claro.”
Supporting copy (render exactly once): “Saiba o que está incluído e quais são as responsabilidades.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
POST 002 — O evento chega à central | slide 05 final do carrossel (não é post adicional)
DATA: 2026-12-01
SLUG: guardian-evento-chega-central
Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel “O evento chega à central”. It is not an additional independent post.

VISUAL SCENE
Pessoa de costas diante de escritório fechado, luz externa de fim de tarde e headline ampla.
Use the same family visual direction as the preceding 16:9 pair prompts: Narrativa visual acompanha um sinal abstrato até um ambiente residencial, sem revelar fluxo operacional real. Keep Guardian's photographic quality, palette, materials and typography consistent with this campaign. Use the established brand palette #04344C, #CB3033, #506A76 and #FFFFFF with minimal #00FFFF accent; never green.

EXACT PORTUGUESE COPY
Headline: “Pergunte antes de contratar.”
Supporting copy: “Salve e leve essas dúvidas para uma avaliação técnica.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting copy and CTA within the 8% lateral and 8% vertical safe margins; do not let them touch the edges. Keep the logo original and CTA fully visible, separated from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset and place it as a discreet signature. Do not redraw, retype, recolor, stylize or distort it. If necessary, reserve the logo area and apply the original PNG in post-production.

TYPOGRAPHY
Use the same premium condensed grotesk display family and clean sans-serif supporting family from the carousel's visual master. Preserve consistent hierarchy and readable mobile scale. Render every line exactly once; no extra words, pseudo-text, watermarks, invented interface, fake equipment or logos.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
STORIES 002 — Caixa | O evento chega à central
DATA: 2026-12-01
SLUG: guardian-evento-chega-central-story
Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.
SCENE AND COMPOSITION
Entrada de empresa ao anoitecer, arquitetura em perspectiva e espaço central para caixa.
BRAND AND TYPOGRAPHY
Use the same campaign visual master above, adapted to a native vertical Story composition. Guardian palette #04344C, #CB3033, #506A76 and white; tiny cyan accent only; never green. Use the same display and supporting font families, with readable size and clear contrast. Respect Story interface safe zones.
EXACT PORTUGUESE COPY
Headline: “Você sabe o que está previsto no seu monitoramento?”
Supporting copy: “Envie uma dúvida geral sobre o serviço, sem informar rotinas ou dados do imóvel.”
NATIVE INSTAGRAM INTERACTION
Caixa nativa: “Minha dúvida é...”
Leave a clean and visually quiet area for the native Instagram sticker. Do not draw a fake poll, quiz, question box, button or UI element in the generated image.
LOGO
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact logo and add it discreetly in post-production only if it remains clear of Instagram interface zones; never redraw.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 05 — Monitoramento de imagem e alarme | slides 01–02
DATA: 2026-12-02
SLUG: guardian-monitoramento-imagem-alarme
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 01 OF 05
Visual description: Fachada de vidro à noite com reflexo vermelho sutil e interior iluminado.
Headline (render exactly once in Brazilian Portuguese): “Alarme e imagem podem trabalhar juntos.”
Supporting copy (render exactly once): “Entenda a lógica do monitoramento de imagem 24h.”
This is the first slide of the full carousel. Include the official Guardian logo and one restrained, clearly legible navigation pill reading “ARRASTE PARA O LADO →”. Keep both wholly inside the left safe zone; no other decorative button.

RIGHT CROP — SLIDE 02 OF 05
Visual description: Close de detalhe arquitetônico em vidro com pequeno reflexo vermelho.
Headline (render exactly once in Brazilian Portuguese): “O alarme sinaliza um evento.”
Supporting copy (render exactly once): “É o ponto de atenção dentro da configuração contratada.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 06 — Monitoramento de imagem e alarme | slides 03–04
DATA: 2026-12-02
SLUG: guardian-monitoramento-imagem-alarme
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 03 OF 05
Visual description: Vista distante de corredor e entrada, sem câmera em close e sem pessoas identificáveis.
Headline (render exactly once in Brazilian Portuguese): “As câmeras fornecem contexto visual.”
Supporting copy (render exactly once): “As imagens podem ser analisadas pela central.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Visual description: Reflexos de duas fontes de luz se encontram em uma superfície de vidro, metáfora simples.
Headline (render exactly once in Brazilian Portuguese): “Integração não é um detalhe decorativo.”
Supporting copy (render exactly once): “Ela precisa fazer sentido no projeto e no escopo.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
POST 003 — Monitoramento de imagem e alarme | slide 05 final do carrossel (não é post adicional)
DATA: 2026-12-02
SLUG: guardian-monitoramento-imagem-alarme
Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel “Monitoramento de imagem e alarme”. It is not an additional independent post.

VISUAL SCENE
Edifício contemporâneo em twilight, quadro amplo com headline em área azul-marinho.
Use the same family visual direction as the preceding 16:9 pair prompts: Um único recorte de arquitetura mostra o diálogo entre evento e imagem, sem telas nem dashboards. Keep Guardian's photographic quality, palette, materials and typography consistent with this campaign. Use the established brand palette #04344C, #CB3033, #506A76 and #FFFFFF with minimal #00FFFF accent; never green.

EXACT PORTUGUESE COPY
Headline: “Conheça a solução completa.”
Supporting copy: “Converse com a Guardian Seg sobre monitoramento de imagem.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting copy and CTA within the 8% lateral and 8% vertical safe margins; do not let them touch the edges. Keep the logo original and CTA fully visible, separated from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset and place it as a discreet signature. Do not redraw, retype, recolor, stylize or distort it. If necessary, reserve the logo area and apply the original PNG in post-production.

TYPOGRAPHY
Use the same premium condensed grotesk display family and clean sans-serif supporting family from the carousel's visual master. Preserve consistent hierarchy and readable mobile scale. Render every line exactly once; no extra words, pseudo-text, watermarks, invented interface, fake equipment or logos.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
STORIES 003 — Enquete | Monitoramento de imagem e alarme
DATA: 2026-12-02
SLUG: guardian-monitoramento-imagem-alarme-story
Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.
SCENE AND COMPOSITION
Fachada com vidro refletivo e luz interna, mantendo espaço livre para sticker.
BRAND AND TYPOGRAPHY
Use the same campaign visual master above, adapted to a native vertical Story composition. Guardian palette #04344C, #CB3033, #506A76 and white; tiny cyan accent only; never green. Use the same display and supporting font families, with readable size and clear contrast. Respect Story interface safe zones.
EXACT PORTUGUESE COPY
Headline: “Você já conhecia o monitoramento de imagem 24h?”
Supporting copy: “Ele relaciona eventos de alarme às imagens das câmeras.”
NATIVE INSTAGRAM INTERACTION
Opções: “Sim” / “Quero saber mais”.
Leave a clean and visually quiet area for the native Instagram sticker. Do not draw a fake poll, quiz, question box, button or UI element in the generated image.
LOGO
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact logo and add it discreetly in post-production only if it remains clear of Instagram interface zones; never redraw.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 07 — Posicionamento de câmeras | slides 01–02
DATA: 2026-12-03
SLUG: guardian-posicionamento-cameras
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 01 OF 05
Visual description: Close de corredor longo com ponto de fuga, área de sombra e porta de vidro.
Headline (render exactly once in Brazilian Portuguese): “Câmera boa no lugar errado não resolve a dúvida.”
Supporting copy (render exactly once): “O posicionamento precisa de avaliação técnica.”
This is the first slide of the full carousel. Include the official Guardian logo and one restrained, clearly legible navigation pill reading “ARRASTE PARA O LADO →”. Keep both wholly inside the left safe zone; no other decorative button.

RIGHT CROP — SLIDE 02 OF 05
Visual description: Composição com coluna arquitetônica atravessando o quadro e área ao fundo.
Headline (render exactly once in Brazilian Portuguese): “Cada ambiente tem uma geometria.”
Supporting copy (render exactly once): “Distância, luz e obstáculos mudam a imagem.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 08 — Posicionamento de câmeras | slides 03–04
DATA: 2026-12-03
SLUG: guardian-posicionamento-cameras
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 03 OF 05
Visual description: Vista ampla de ambiente comum, linhas de arquitetura claramente visíveis.
Headline (render exactly once in Brazilian Portuguese): “A finalidade orienta o enquadramento.”
Supporting copy (render exactly once): “O projeto deve considerar o que precisa ser observado.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Visual description: Janela com persiana e reflexos, composição cuidadosa sem pessoas identificáveis.
Headline (render exactly once in Brazilian Portuguese): “Privacidade também entra na análise.”
Supporting copy (render exactly once): “Ângulo e finalidade precisam ser considerados com responsabilidade.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
POST 004 — Posicionamento de câmeras | slide 05 final do carrossel (não é post adicional)
DATA: 2026-12-03
SLUG: guardian-posicionamento-cameras
Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel “Posicionamento de câmeras”. It is not an additional independent post.

VISUAL SCENE
Técnico apenas de costas observando ambiente genérico, sem uniforme ou ferramentas inventadas.
Use the same family visual direction as the preceding 16:9 pair prompts: Perspectiva arquitetônica com linhas de visão e obstáculos físicos como protagonistas, sem mapa real. Keep Guardian's photographic quality, palette, materials and typography consistent with this campaign. Use the established brand palette #04344C, #CB3033, #506A76 and #FFFFFF with minimal #00FFFF accent; never green.

EXACT PORTUGUESE COPY
Headline: “Não escolha posição no improviso.”
Supporting copy: “Peça uma avaliação profissional do local.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting copy and CTA within the 8% lateral and 8% vertical safe margins; do not let them touch the edges. Keep the logo original and CTA fully visible, separated from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset and place it as a discreet signature. Do not redraw, retype, recolor, stylize or distort it. If necessary, reserve the logo area and apply the original PNG in post-production.

TYPOGRAPHY
Use the same premium condensed grotesk display family and clean sans-serif supporting family from the carousel's visual master. Preserve consistent hierarchy and readable mobile scale. Render every line exactly once; no extra words, pseudo-text, watermarks, invented interface, fake equipment or logos.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
STORIES 004 — Dica | Posicionamento de câmeras
DATA: 2026-12-03
SLUG: guardian-posicionamento-cameras-story
Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.
SCENE AND COMPOSITION
Corredor com forte linha de fuga e janela lateral, sem câmeras em close.
BRAND AND TYPOGRAPHY
Use the same campaign visual master above, adapted to a native vertical Story composition. Guardian palette #04344C, #CB3033, #506A76 and white; tiny cyan accent only; never green. Use the same display and supporting font families, with readable size and clear contrast. Respect Story interface safe zones.
EXACT PORTUGUESE COPY
Headline: “Cada ambiente pede uma análise própria.”
Supporting copy: “Luz, distância, obstáculos e privacidade influenciam o projeto.”
NATIVE INSTAGRAM INTERACTION
Enquete: “Já avaliamos?” / “Precisamos avaliar”.
Leave a clean and visually quiet area for the native Instagram sticker. Do not draw a fake poll, quiz, question box, button or UI element in the generated image.
LOGO
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact logo and add it discreetly in post-production only if it remains clear of Instagram interface zones; never redraw.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 09 — Câmera não substitui monitoramento | slides 01–02
DATA: 2026-12-04
SLUG: guardian-camera-nao-substitui-monitoramento
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 01 OF 05
Visual description: Câmera genérica distante em fachada, sem marca; protagonista é o espaço observado.
Headline (render exactly once in Brazilian Portuguese): “Ter câmeras não é o mesmo que ter monitoramento.”
Supporting copy (render exactly once): “São funções diferentes dentro de uma solução.”
This is the first slide of the full carousel. Include the official Guardian logo and one restrained, clearly legible navigation pill reading “ARRASTE PARA O LADO →”. Keep both wholly inside the left safe zone; no other decorative button.

RIGHT CROP — SLIDE 02 OF 05
Visual description: Reflexo de luz passando por vidro de segurança, enquadramento minimalista.
Headline (render exactly once in Brazilian Portuguese): “A câmera capta imagens.”
Supporting copy (render exactly once): “O uso depende do sistema e da configuração do imóvel.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 10 — Câmera não substitui monitoramento | slides 03–04
DATA: 2026-12-04
SLUG: guardian-camera-nao-substitui-monitoramento
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 03 OF 05
Visual description: Central sugerida por luz e arquitetura fora de quadro; jamais mostrar telas.
Headline (render exactly once in Brazilian Portuguese): “O monitoramento tem outro papel.”
Supporting copy (render exactly once): “O serviço acompanha os eventos previstos no contrato.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Visual description: Composição de três planos: entrada, corredor e fachada, unidos por linha gráfica vermelha.
Headline (render exactly once in Brazilian Portuguese): “O projeto pode integrar recursos.”
Supporting copy (render exactly once): “Entenda o que grava, o que sinaliza e o que é acompanhado.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
POST 005 — Câmera não substitui monitoramento | slide 05 final do carrossel (não é post adicional)
DATA: 2026-12-04
SLUG: guardian-camera-nao-substitui-monitoramento
Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel “Câmera não substitui monitoramento”. It is not an additional independent post.

VISUAL SCENE
Close de lente genérica ao canto, fachada desfocada e grande headline tipográfica.
Use the same family visual direction as the preceding 16:9 pair prompts: Contraste entre imagem gravada e acompanhamento de evento, sem telas ou mockups. Keep Guardian's photographic quality, palette, materials and typography consistent with this campaign. Use the established brand palette #04344C, #CB3033, #506A76 and #FFFFFF with minimal #00FFFF accent; never green.

EXACT PORTUGUESE COPY
Headline: “Compare funções, não só equipamentos.”
Supporting copy: “Salve este lembrete antes de pedir orçamento.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting copy and CTA within the 8% lateral and 8% vertical safe margins; do not let them touch the edges. Keep the logo original and CTA fully visible, separated from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset and place it as a discreet signature. Do not redraw, retype, recolor, stylize or distort it. If necessary, reserve the logo area and apply the original PNG in post-production.

TYPOGRAPHY
Use the same premium condensed grotesk display family and clean sans-serif supporting family from the carousel's visual master. Preserve consistent hierarchy and readable mobile scale. Render every line exactly once; no extra words, pseudo-text, watermarks, invented interface, fake equipment or logos.
============================================================

[MASTER_PROMPT: Campanha Guardian de monitoramento e tratamento de eventos, fotografia publicitária cinematográfica e realista em arquitetura residencial/condominial contemporânea. Identidade constante: navy profundo #04344C, vermelho Guardian #CB3033 em linhas ou reflexos controlados (nunca sirene/alarme exagerado), cinza-azulado #506A76, branco #FFFFFF e ciano #00FFFF em mínimo acento; nunca verde. Luz noturna/blue-hour refinada, contraste controlado, iluminação arquitetural quente como key light e sombras navy; materiais reais de vidro, metal e alvenaria. Composição com perspectiva, foreground/midground/background e um protagonista visual claro. Tipografia display grotesca condensada branca, apoio sans-serif legível, hierarquia e escala consistentes entre slides; variar enquadramento, protagonista e disposição, não a família tipográfica. Sem telas, dashboards, dados, interfaces, procedimentos operacionais, equipamentos/modelos não confirmados ou risco dramatizado. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original; aplicar manualmente somente no slide 1 e no último slide do carrossel, sem redesenhar. Referência visual: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
STORIES 005 — Quiz | Câmera não substitui monitoramento
DATA: 2026-12-04
SLUG: guardian-camera-nao-substitui-monitoramento-story
Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.
SCENE AND COMPOSITION
Fachada contemporânea com reflexo em vidro; fundo limpo para sticker de quiz.
BRAND AND TYPOGRAPHY
Use the same campaign visual master above, adapted to a native vertical Story composition. Guardian palette #04344C, #CB3033, #506A76 and white; tiny cyan accent only; never green. Use the same display and supporting font families, with readable size and clear contrast. Respect Story interface safe zones.
EXACT PORTUGUESE COPY
Headline: “Gravar imagens é igual a acompanhar eventos?”
Supporting copy: “São funções diferentes; o escopo do serviço precisa ser consultado.”
NATIVE INSTAGRAM INTERACTION
Opções: “Não” / “Sim”.
Leave a clean and visually quiet area for the native Instagram sticker. Do not draw a fake poll, quiz, question box, button or UI element in the generated image.
LOGO
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact logo and add it discreetly in post-production only if it remains clear of Instagram interface zones; never redraw.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 11 — Integração de alarme e câmeras | slides 01–02
DATA: 2026-12-05
SLUG: guardian-integracao-alarme-cameras
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 01 OF 05
Visual description: Dois feixes luminosos discretos convergem sobre a entrada de um edifício.
Headline (render exactly once in Brazilian Portuguese): “Alarme + câmeras: por que integrar?”
Supporting copy (render exactly once): “Porque evento e contexto visual cumprem papéis diferentes.”
This is the first slide of the full carousel. Include the official Guardian logo and one restrained, clearly legible navigation pill reading “ARRASTE PARA O LADO →”. Keep both wholly inside the left safe zone; no other decorative button.

RIGHT CROP — SLIDE 02 OF 05
Visual description: Plano detalhe de sensor genérico em parede neutra, sem logotipo ou modelo.
Headline (render exactly once in Brazilian Portuguese): “O alarme chama atenção para um evento.”
Supporting copy (render exactly once): “O sinal depende da configuração do sistema.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 12 — Integração de alarme e câmeras | slides 03–04
DATA: 2026-12-05
SLUG: guardian-integracao-alarme-cameras
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 03 OF 05
Visual description: Vista ampla de entrada e circulação, arquitetura em foco, sem pessoas identificáveis.
Headline (render exactly once in Brazilian Portuguese): “A imagem acrescenta contexto.”
Supporting copy (render exactly once): “As câmeras oferecem material visual para análise.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Visual description: Peças metálicas e vidro em still life técnico abstrato, sem sugerir modelo real.
Headline (render exactly once in Brazilian Portuguese): “A compatibilidade precisa ser verificada.”
Supporting copy (render exactly once): “Equipamentos e escopo devem ser avaliados em conjunto.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
POST 006 — Integração de alarme e câmeras | slide 05 final do carrossel (não é post adicional)
DATA: 2026-12-05
SLUG: guardian-integracao-alarme-cameras
Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel “Integração de alarme e câmeras”. It is not an additional independent post.

VISUAL SCENE
Fachada em perspectiva no início da noite, vermelho sutil como elemento condutor.
Use the same family visual direction as the preceding 16:9 pair prompts: Fotografia de dois feixes de luz convergindo numa entrada; integração visual, sem desenho de software. Keep Guardian's photographic quality, palette, materials and typography consistent with this campaign. Use the established brand palette #04344C, #CB3033, #506A76 and #FFFFFF with minimal #00FFFF accent; never green.

EXACT PORTUGUESE COPY
Headline: “Integração começa no planejamento.”
Supporting copy: “Salve e converse com um especialista antes de ampliar o sistema.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting copy and CTA within the 8% lateral and 8% vertical safe margins; do not let them touch the edges. Keep the logo original and CTA fully visible, separated from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset and place it as a discreet signature. Do not redraw, retype, recolor, stylize or distort it. If necessary, reserve the logo area and apply the original PNG in post-production.

TYPOGRAPHY
Use the same premium condensed grotesk display family and clean sans-serif supporting family from the carousel's visual master. Preserve consistent hierarchy and readable mobile scale. Render every line exactly once; no extra words, pseudo-text, watermarks, invented interface, fake equipment or logos.
============================================================

[MASTER_PROMPT: Campanha Guardian com direção fotográfica de arquitetura e percepção espacial, visual premium, realista e comercial. Usar arquitetura condominial atual, planos de vidro, metal escovado, concreto e superfícies minerais; linhas de perspectiva, profundidade, reflexos discretos e trajetórias de luz para sugerir posicionamento, campo de visão e integração dos sistemas. Paleta Guardian #04344C, #CB3033, #506A76, #FFFFFF e ciano #00FFFF somente em acentos mínimos; nunca verde. Iluminação lateral controlada, luz arquitetural quente equilibrada por sombras navy. Tipografia display grotesca condensada branca e apoio sans-serif limpo, tamanho e hierarquia consistentes; composições variam sem repetir layout. Não mostrar mapas reais, ângulos de vulnerabilidade, interfaces, equipamentos ou modelos não confirmados, nem instalações reais de clientes. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar como asset original e aplicar manualmente somente na capa e no último slide geral; não recriar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
STORIES 006 — Enquete | Integração de alarme e câmeras
DATA: 2026-12-05
SLUG: guardian-integracao-alarme-cameras-story
Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.
SCENE AND COMPOSITION
Detalhes de vidro e metal em composição técnica abstrata; espaço central para enquete.
BRAND AND TYPOGRAPHY
Use the same campaign visual master above, adapted to a native vertical Story composition. Guardian palette #04344C, #CB3033, #506A76 and white; tiny cyan accent only; never green. Use the same display and supporting font families, with readable size and clear contrast. Respect Story interface safe zones.
EXACT PORTUGUESE COPY
Headline: “Seus sistemas de alarme e câmeras foram avaliados em conjunto?”
Supporting copy: “A compatibilidade deve ser analisada antes de ampliar a solução.”
NATIVE INSTAGRAM INTERACTION
Opções: “Sim” / “Ainda não”.
Leave a clean and visually quiet area for the native Instagram sticker. Do not draw a fake poll, quiz, question box, button or UI element in the generated image.
LOGO
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact logo and add it discreetly in post-production only if it remains clear of Instagram interface zones; never redraw.
============================================================

[MASTER_PROMPT: Campanha Guardian sobre projeto residencial, fotografia publicitária premium e acolhedora, com a casa e sua arquitetura como protagonistas. Interiores e acessos contemporâneos plausíveis da Grande Florianópolis, materiais naturais, vidro, madeira, pedra e metal; luz de fim de tarde ou blue hour com interior quente e exterior navy, acentos vermelhos discretos. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca usar verde. Atmosfera confiável, privada e tranquila, sem clima de perigo ou vigilância invasiva. Composição editorial com profundidade e perspectiva, espaço claro para copy e tipografia display condensada mais apoio sans-serif. Não mostrar endereço, número da casa, telas, rotinas ou pontos vulneráveis. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente apenas no primeiro e último slide do carrossel; não redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 13 — Projeto de monitoramento residencial | slides 01–02
DATA: 2026-12-06
SLUG: guardian-monitoramento-residencial-projeto
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 01 OF 05
Visual description: Residência contemporânea ao amanhecer, enquadramento amplo com paisagismo discreto.
Headline (render exactly once in Brazilian Portuguese): “Sua casa precisa de um projeto, não de uma lista de aparelhos.”
Supporting copy (render exactly once): “Comece pela rotina e pelas necessidades do imóvel.”
This is the first slide of the full carousel. Include the official Guardian logo and one restrained, clearly legible navigation pill reading “ARRASTE PARA O LADO →”. Keep both wholly inside the left safe zone; no other decorative button.

RIGHT CROP — SLIDE 02 OF 05
Visual description: Vista diagonal do acesso de uma casa, profundidade e luz natural.
Headline (render exactly once in Brazilian Portuguese): “Quais áreas precisam de atenção?”
Supporting copy (render exactly once): “Entradas, circulação e características do imóvel orientam a análise.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian sobre projeto residencial, fotografia publicitária premium e acolhedora, com a casa e sua arquitetura como protagonistas. Interiores e acessos contemporâneos plausíveis da Grande Florianópolis, materiais naturais, vidro, madeira, pedra e metal; luz de fim de tarde ou blue hour com interior quente e exterior navy, acentos vermelhos discretos. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca usar verde. Atmosfera confiável, privada e tranquila, sem clima de perigo ou vigilância invasiva. Composição editorial com profundidade e perspectiva, espaço claro para copy e tipografia display condensada mais apoio sans-serif. Não mostrar endereço, número da casa, telas, rotinas ou pontos vulneráveis. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente apenas no primeiro e último slide do carrossel; não redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
PAIR 14 — Projeto de monitoramento residencial | slides 03–04
DATA: 2026-12-06
SLUG: guardian-monitoramento-residencial-projeto
Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel.
SOURCE AND SLICING GEOMETRY
Generate one continuous 16:9 source image, reference canvas 2400 × 1350 px. The slicer must take the central 2160 × 1350 crop (source x=120–2280; discard only the 120 px outer bleed on each side) and split it at x=1200 into two final 1080 × 1350 px slides. The center seam is x=1200. Do not describe the retained 2160 × 1350 crop as the 16:9 source.

GUARDIAN SAFE AREAS — INVISIBLE GUIDES, NEVER DRAW THEM
- Left-slide safe zone: source x=230–1120, y=50–1300.
- Right-slide safe zone: source x=1280–2170, y=50–1300.
- Maximum text column: left x=324–1026; right x=1374–2076 (702 px maximum width).
- Central no-copy corridor: x=1120–1280 (80 px on each side of the seam).
- No headline, supporting copy, logo, CTA pill, swipe pill or essential detail may cross the seam, enter the central corridor, or fall into the outer discarded bleed.
- Equivalent percentages for a different 16:9 raster: crop x=5%–95%; left text x=13.5%–42.75%; right text x=57.25%–86.5%; center exclusion x=46.6667%–53.3333%; safe vertical range y=3.7037%–96.2963%. Scale proportionally to the actual output size.
- The photograph, architecture, light, textures and background graphics continue naturally across the seam. No divider, border, gutter, frame, blank strip, crop mark or panel.
- Each half must read as a complete 4:5 slide when separated. Keep all type, logo and pills within their assigned half's safe zone.
- Post-generation slicer: --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validate against the actual raster dimensions; never stretch.

CAMPAIGN VISUAL CONTINUITY
Create one coherent photographic scene with a single camera viewpoint, shared architecture, consistent perspective, light direction, palette, realistic materials and color grade. The left and right crops are two sequential moments/areas within the same environment, not separate cards, split-screen panels or unrelated images. Allow the background to continue through the center while keeping each text column independent.

LEFT CROP — SLIDE 03 OF 05
Visual description: Still life de sensor genérico e lente desfocada sem marca/modelo, sem tela.
Headline (render exactly once in Brazilian Portuguese): “Alarme e câmeras têm funções diferentes.”
Supporting copy (render exactly once): “A solução deve combinar recursos de forma coerente.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

RIGHT CROP — SLIDE 04 OF 05
Visual description: Interior doméstico visto através de vidro translúcido, sem pessoas ou objetos íntimos.
Headline (render exactly once in Brazilian Portuguese): “Privacidade faz parte do projeto.”
Supporting copy (render exactly once): “Finalidade, ângulo e acesso às imagens precisam ser considerados.”
This is an intermediate slide. Do not include any logo, swipe button, CTA pill, or closing signature.

TYPOGRAPHY AND BRAND
Use one consistent premium condensed grotesk display family and one clean sans-serif for supporting copy. Maintain consistent hierarchy, relative scale, weight, line spacing and white text contrast. Manually set line breaks so every complete phrase fits the maximum safe text column. Do not let a word, letter, logo or pill touch a crop boundary. Use Guardian navy #04344C, red #CB3033, blue-grey #506A76, white #FFFFFF and only tiny cyan #00FFFF accents. Absolutely no green. Use original brand assets only; never invent interfaces, equipment models, service claims or operational details.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset. Use the original file only; do not redraw, retype, recolor, stylize, distort or approximate it. If the generator cannot preserve it exactly, leave the reserved logo area and add the PNG in post-production. Do not place a logo on the intermediate slide.

DO NOT RENDER GUIDES
All coordinates are invisible composition constraints. Never draw rectangles, grid lines, arrows marking crop positions, borders, frames, gutters, labels or slide numbers. Keep one uninterrupted image.
============================================================

[MASTER_PROMPT: Campanha Guardian sobre projeto residencial, fotografia publicitária premium e acolhedora, com a casa e sua arquitetura como protagonistas. Interiores e acessos contemporâneos plausíveis da Grande Florianópolis, materiais naturais, vidro, madeira, pedra e metal; luz de fim de tarde ou blue hour com interior quente e exterior navy, acentos vermelhos discretos. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca usar verde. Atmosfera confiável, privada e tranquila, sem clima de perigo ou vigilância invasiva. Composição editorial com profundidade e perspectiva, espaço claro para copy e tipografia display condensada mais apoio sans-serif. Não mostrar endereço, número da casa, telas, rotinas ou pontos vulneráveis. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente apenas no primeiro e último slide do carrossel; não redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
POST 007 — Projeto de monitoramento residencial | slide 05 final do carrossel (não é post adicional)
DATA: 2026-12-06
SLUG: guardian-monitoramento-residencial-projeto
Create one finished premium advertising image as a single vertical 4:5 Instagram Feed slide. Canvas: 1080 × 1350 pixels.
This image is SLIDE 05 OF 05 — the final panel of the existing carousel “Projeto de monitoramento residencial”. It is not an additional independent post.

VISUAL SCENE
Porta de entrada acolhedora com luz interna quente, composição de fechamento.
Use the same family visual direction as the preceding 16:9 pair prompts: Casa como protagonista: rotina, acessos e ambientes vistos com respeito à privacidade. Keep Guardian's photographic quality, palette, materials and typography consistent with this campaign. Use the established brand palette #04344C, #CB3033, #506A76 and #FFFFFF with minimal #00FFFF accent; never green.

EXACT PORTUGUESE COPY
Headline: “Comece por uma avaliação.”
Supporting copy: “Converse com a Guardian Seg sobre sua residência.”
Add a separate, clearly legible commercial CTA pill reading “FALE COM A GUARDIAN”. Keep headline, supporting copy and CTA within the 8% lateral and 8% vertical safe margins; do not let them touch the edges. Keep the logo original and CTA fully visible, separated from the supporting sentence.

LOGO ASSET
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach this exact PNG as the official logo asset and place it as a discreet signature. Do not redraw, retype, recolor, stylize or distort it. If necessary, reserve the logo area and apply the original PNG in post-production.

TYPOGRAPHY
Use the same premium condensed grotesk display family and clean sans-serif supporting family from the carousel's visual master. Preserve consistent hierarchy and readable mobile scale. Render every line exactly once; no extra words, pseudo-text, watermarks, invented interface, fake equipment or logos.
============================================================

[MASTER_PROMPT: Campanha Guardian sobre projeto residencial, fotografia publicitária premium e acolhedora, com a casa e sua arquitetura como protagonistas. Interiores e acessos contemporâneos plausíveis da Grande Florianópolis, materiais naturais, vidro, madeira, pedra e metal; luz de fim de tarde ou blue hour com interior quente e exterior navy, acentos vermelhos discretos. Paleta Guardian #04344C, #CB3033, #506A76, branco e ciano mínimo; nunca usar verde. Atmosfera confiável, privada e tranquila, sem clima de perigo ou vigilância invasiva. Composição editorial com profundidade e perspectiva, espaço claro para copy e tipografia display condensada mais apoio sans-serif. Não mostrar endereço, número da casa, telas, rotinas ou pontos vulneráveis. Logo: guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar e aplicar manualmente apenas no primeiro e último slide do carrossel; não redesenhar. Referência: Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8. GUARDIAN GRAPHIC-AD LOCK (mandatory; see https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). Create a finished advertising DESIGN, never a plain photograph with text overlaid. Use the two user-supplied references as composition/style controls only: Pedro_managing_condominium_acces…_f989d48c_2K.webp (vertical 4:5) and guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp (horizontal 16:9); attach both files when available. For a 16:9 pair, use a continuous central architectural photo window crossing the crop seam, with large navy (#04344C) copy panels at the far left and far right. Frame the photo edges with bold angular Guardian-red (#CB3033) diagonal masks/bands; never place a divider at the center seam. Keep each slide's copy in its outer navy field. For standalone 4:5/9:16, use a navy layered canvas, an asymmetric photographic cutout, structural red edge/slanted parallelogram, huge condensed uppercase white display headline, one highlighted phrase on a red angular slab, small kicker, clean support text and a red horizontal CTA only when allowed by carousel position. White #FFFFFF is primary text, slate #506A76 is secondary material, cyan #00FFFF is a tiny accent; never green. Photography is a masked layer inside the ad, not a full-bleed background. Use asymmetry, layered planes, architectural masks and intentional scale contrast; vary layouts while preserving the family. Do not copy the reference subjects, uniforms, exact wording or exact compositions. Provisional display-font direction only; no font is declared official.]
============================================================
STORIES 007 — Caixa | Projeto de monitoramento residencial
DATA: 2026-12-06
SLUG: guardian-monitoramento-residencial-projeto-story
Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels.
SCENE AND COMPOSITION
Fachada residencial com luz acolhedora e enquadramento amplo; espaço para sticker.
BRAND AND TYPOGRAPHY
Use the same campaign visual master above, adapted to a native vertical Story composition. Guardian palette #04344C, #CB3033, #506A76 and white; tiny cyan accent only; never green. Use the same display and supporting font families, with readable size and clear contrast. Respect Story interface safe zones.
EXACT PORTUGUESE COPY
Headline: “Qual ambiente da sua casa merece uma avaliação?”
Supporting copy: “Responda de forma geral, sem informar endereço, horários ou pontos vulneráveis.”
NATIVE INSTAGRAM INTERACTION
Caixa nativa: “Quero entender...”
Leave a clean and visually quiet area for the native Instagram sticker. Do not draw a fake poll, quiz, question box, button or UI element in the generated image.
LOGO
guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png
Attach the exact logo and add it discreetly in post-production only if it remains clear of Instagram interface zones; never redraw.
============================================================

```

## Controle de corte e publicação

- Cada PAIR produz uma única imagem 16:9 e dois slides finais 4:5. Fatiar o crop central conforme a geometria declarada em cada prompt.
- Em cada carrossel, somente o slide 1 recebe logo + swipe; somente o slide 5 recebe logo + CTA. O par 2 não reinicia a navegação.
- O POST final 4:5 é o slide 5 do carrossel, não uma publicação extra.
- Stories são imagens 9:16 próprias; stickers são aplicados nativamente no Instagram.
- As imagens ainda precisam ser geradas, inspecionadas e aprovadas; não foram publicadas.