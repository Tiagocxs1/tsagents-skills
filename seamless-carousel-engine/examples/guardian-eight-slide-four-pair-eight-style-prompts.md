# Guardian — carrossel de oito slides / quatro pares / oito direções visuais

Este exemplo implementa o modo `style-per-slide`: quatro prompts no Google Flow geram quatro panoramas horizontais; cada panorama vira dois slides 4:5. Cada metade recebe uma direção visual diferente, totalizando oito linguagens visuais. A identidade Guardian permanece constante.

## Configuração para cada um dos quatro prompts

- Google Flow · caixa padrão de prompt
- Modelo: Nano Banana 2.1
- Modo: Image
- Proporção: **16:9 horizontal**
- Saídas: 1 por prompt
- Resolução: 2K quando disponível
- Não usar 9:16: ele gera uma imagem vertical e não comporta dois slides 4:5 lado a lado.

O master final de cada par será recortado ao centro para 8:5 e dividido ao meio. Cada metade será exportada como um slide de 1080 × 1350 px. A ferramenta calcula o corte a partir das dimensões reais do arquivo.

**Antes de colar os prompts:** substitua `[COPY SLIDE N]` pela copy aprovada correspondente, sem reescrever. Não deixe os placeholders no prompt enviado ao Flow.

---

## PROMPT 1 — slides 1 e 2
<text>Direções: Swiss editorial architecture + cinematic architectural photography</text>

```text
GOOGLE FLOW — NANO BANANA 2.1
GUARDIAN — TWO-SLIDE CONTINUOUS MASTER — PAIR 1 OF 4

GENERATE ONE SINGLE HORIZONTAL LANDSCAPE IMAGE.
Flow settings: Image mode, Nano Banana 2.1, 16:9 aspect ratio, one output, 2K if available.
This is NOT a 9:16 vertical image. Do not generate two separate files.

FINAL GEOMETRY:
The image will be center-cropped after generation to an exact 8:5 master, then divided at its exact vertical center into two equal portrait slides. Each final slide is 4:5 and 1080 × 1350 px. The left half is slide 1; the right half is slide 2.
Treat these as two invisible crop zones inside one continuous composition. Do not draw frames, cards, gutters, borders, divider lines, crop marks or slide numbers.
Keep critical text, people, product details and logos away from the outer crop edges and away from the central seam. No required text may cross the seam.

CAMPAIGN COPY:
Use the exact approved copy below. Preserve every word, accent, punctuation mark and capitalization. Do not translate, paraphrase, shorten, duplicate or invent text.
LEFT ZONE — SLIDE 1:
[COPY SLIDE 1]
RIGHT ZONE — SLIDE 2:
[COPY SLIDE 2]

EIGHT-STYLE SYSTEM:
LEFT SLIDE 1 STYLE — SWISS EDITORIAL ARCHITECTURE:
Create a sophisticated Swiss-inspired editorial poster using a disciplined modular grid, monumental typographic hierarchy, architectural linework, sharp geometry, purposeful negative space and precise visual rhythm. It must feel like a premium art-directed campaign, not a generic social template.

RIGHT SLIDE 2 STYLE — CINEMATIC ARCHITECTURAL PHOTOGRAPHY:
Transition into premium, photoreal architectural campaign photography: authentic contemporary condominium architecture, controlled cinematic lighting, natural material response, realistic depth and refined atmosphere. Avoid stock-photo clichés and fake luxury excess.

CONTINUOUS BRIDGE:
One single red/cyan-accented architectural route line crosses the center seam. Its path, silhouette, thickness, angle and position must match exactly on both sides. On the left it is a crisp editorial vector stroke; as it crosses the seam it gradually becomes a believable illuminated line/reflection in the photographic world. It must not restart, break, jump or duplicate.

GUARDIAN BRAND SYSTEM:
Use only deep navy #04344C, muted blue-gray #506A76, Guardian red #CB3033, white #FFFFFF and restrained cyan #00FFFF. Never use green. Maintain a confident, commercial, premium Brazilian brand tone. Use clean, highly legible typography. Keep the two visual styles distinct but connected by palette, contrast and the bridge motif.

TEXT AND LOGO:
Render the approved copy exactly and legibly. If exact typography cannot be rendered reliably, preserve a clean intentional text area rather than inventing glyphs. Leave a clean logo-safe area; do not invent or approximate the Guardian logo. The official logo can be inserted in post-production.

QUALITY:
High-end campaign art direction, intentional composition, realistic materials, strong focal hierarchy, premium finish. No watermarks, fake UI, fake statistics, invented product models, duplicated people, pseudo-text, accidental collage or visible panel separation.
```

---

## PROMPT 2 — slides 3 e 4
<text>Direções: technical blueprint illustration + premium 3D architectural miniature</text>

```text
GOOGLE FLOW — NANO BANANA 2.1
GUARDIAN — TWO-SLIDE CONTINUOUS MASTER — PAIR 2 OF 4

GENERATE ONE SINGLE HORIZONTAL LANDSCAPE IMAGE.
Flow settings: Image mode, Nano Banana 2.1, 16:9 aspect ratio, one output, 2K if available.

FINAL GEOMETRY:
After generation, the image will be center-cropped to exact 8:5 and split at x = 50% into two equal 4:5 portrait slides, each exported at 1080 × 1350 px. Left half = slide 3; right half = slide 4.
The halves are invisible crop zones inside one continuous scene. Do not draw a collage, two framed panels, grid, borders, gutters, separator, crop marks or slide numbers.
Keep essential copy and objects clear of the outer crop edges and central seam. Never split required text across the seam.

CAMPAIGN COPY — RENDER LITERALLY:
LEFT ZONE — SLIDE 3:
[COPY SLIDE 3]
RIGHT ZONE — SLIDE 4:
[COPY SLIDE 4]
Do not rewrite, translate, abbreviate, duplicate or add wording. Preserve Portuguese spelling, accents and punctuation exactly.

LEFT SLIDE 3 STYLE — TECHNICAL BLUEPRINT:
A refined technical illustration inspired by architectural drafting and engineering blueprints. Use precise fine lines, controlled diagrammatic layers, sectional geometry and measured visual rhythm. It may suggest monitoring infrastructure and building systems, but must not display fake measurements, fictional specifications, invented labels or unreadable technical data.

RIGHT SLIDE 4 STYLE — PREMIUM 3D ARCHITECTURAL MINIATURE:
Transform the composition into a sophisticated 3D architectural miniature / isometric model. Use realistic physical materials, crafted miniature details, elegant shadows, subtle depth and carefully controlled studio lighting. It should look like an expensive product-design visualization, not a toy render.

CONTINUOUS BRIDGE:
A single architectural signal path crosses the center at the same position and angle. On the left it is a precise cyan blueprint stroke; on the right the same path becomes a slim illuminated inlay embedded in the 3D architectural model. Preserve its exact silhouette, scale, direction and endpoints across the seam. No duplicated or restarted line.

GUARDIAN BRAND SYSTEM:
Deep navy #04344C, muted blue-gray #506A76, red #CB3033, white #FFFFFF, restrained cyan #00FFFF. No green. Commercial, confident, technically credible and premium. Keep typography highly legible and avoid overcrowding.

TEXT AND LOGO:
Copy must appear exactly once in its own half and remain readable. If reliable text rendering is not possible, keep a clear text area for post-production. Do not create a fake Guardian mark or fictional product interface. Leave space for the official logo.

QUALITY:
Excellent technical clarity, distinct visual languages, connected composition, believable perspective and materials, refined hierarchy. No frames, no pseudo-text, no fake specifications, no stock template look, no watermarks.
```

---

## PROMPT 3 — slides 5 e 6
<text>Direções: tactile cut-paper editorial collage + macro industrial/product photography</text>

```text
GOOGLE FLOW — NANO BANANA 2.1
GUARDIAN — TWO-SLIDE CONTINUOUS MASTER — PAIR 3 OF 4

GENERATE ONE SINGLE HORIZONTAL LANDSCAPE IMAGE.
Flow settings: Image mode, Nano Banana 2.1, 16:9 aspect ratio, one output, 2K if available.

FINAL GEOMETRY:
The source will be center-cropped to exact 8:5, then split exactly in half. Each half is one 4:5 Instagram slide at 1080 × 1350 px. Left half = slide 5; right half = slide 6.
Do not draw two posters, panels, a collage grid, borders, gutters, divider lines, crop marks or slide numbers. There is one continuous world with two invisible crop zones.
Keep all mandatory copy, key details and brand marks inside safe areas. No essential object or text should be cut by the crop or central seam.

APPROVED COPY — USE VERBATIM:
LEFT ZONE — SLIDE 5:
[COPY SLIDE 5]
RIGHT ZONE — SLIDE 6:
[COPY SLIDE 6]
Do not translate, rewrite, paraphrase, omit, duplicate or add copy. Preserve Portuguese accents and punctuation.

LEFT SLIDE 5 STYLE — TACTILE CUT-PAPER EDITORIAL COLLAGE:
A bold, tactile editorial construction made from layered cut paper, sculpted card, fine grain, precise shadows and deliberate overlaps. Use sophisticated dimensional layers and confident negative space. Avoid childish craft aesthetics; this is premium commercial art direction.

RIGHT SLIDE 6 STYLE — MACRO INDUSTRIAL / PRODUCT PHOTOGRAPHY:
A high-end macro photograph of a real-world building technology component or material detail, with controlled studio lighting, tactile surface detail, optical depth and an editorial product-campaign finish. Do not invent a recognizable device model, brand marking, technical specification or feature. Keep the object generic unless an approved product reference is provided.

CONTINUOUS BRIDGE:
One red ribbon-like architectural contour crosses the center seam. On the left it is a raised cut-paper strip; on the right the exact same contour becomes a real reflected highlight or controlled light trace on the photographed surface. Match its path, curvature, thickness and location exactly. Do not restart, duplicate or interrupt the contour.

GUARDIAN BRAND SYSTEM:
Use deep navy #04344C, muted blue-gray #506A76, Guardian red #CB3033, white #FFFFFF, and restrained cyan #00FFFF. Absolutely no green. Keep a premium, confident, commercial tone across both visual styles.

TEXT AND LOGO:
Render the exact approved copy once in each zone, with strong contrast and readable size. Preserve clean text areas if exact lettering is uncertain. Do not invent or approximate the Guardian logo; leave a logo-safe area for the official asset.

QUALITY:
Tactile realism, crisp art direction, premium macro photography, strong focal hierarchy, controlled color, sophisticated composition. No generic stock look, no fake app screen, no fictional product model, no watermark, no pseudo-text or visible seam frame.
```

---

## PROMPT 4 — slides 7 e 8
<text>Direções: brutalist typographic poster + surreal monumental architectural sculpture</text>

```text
GOOGLE FLOW — NANO BANANA 2.1
GUARDIAN — TWO-SLIDE CONTINUOUS MASTER — PAIR 4 OF 4

GENERATE ONE SINGLE HORIZONTAL LANDSCAPE IMAGE.
Flow settings: Image mode, Nano Banana 2.1, 16:9 aspect ratio, one output, 2K if available.

FINAL GEOMETRY:
The image will be center-cropped mathematically to an exact 8:5 master and divided at the exact vertical midpoint. The left half becomes slide 7; the right half becomes slide 8. Each final slide is 4:5 and 1080 × 1350 px.
The two halves are invisible crop zones in one connected scene. Do not create a diptych, framed posters, grid, gutter, divider, border, crop mark or slide number.
No required text, face, logo or critical object may cross the center seam. A decorative architectural motif must bridge it.

CAMPAIGN COPY — EXACT TEXT ONLY:
LEFT ZONE — SLIDE 7:
[COPY SLIDE 7]
RIGHT ZONE — SLIDE 8:
[COPY SLIDE 8]
Keep every word, accent and punctuation mark exactly as provided. No paraphrasing, translation, extra slogans or duplicated text.

LEFT SLIDE 7 STYLE — CONTEMPORARY BRUTALIST TYPOGRAPHIC POSTER:
A striking contemporary brutalist poster with oversized typographic hierarchy, sculptural blocks, sharp graphic geometry, monumental scale and deliberate asymmetry. It should feel like an art-directed cultural poster adapted for premium commercial communication, never like an ordinary template.

RIGHT SLIDE 8 STYLE — SURREAL MONUMENTAL ARCHITECTURAL SCULPTURE:
A distinctive surreal architectural sculpture inspired by monumental forms, impossible-but-believable spatial composition, refined translucent and matte materials, cinematic depth and carefully controlled atmosphere. It must remain credible, sophisticated and connected to condominium architecture, not fantasy-game artwork.

CONTINUOUS BRIDGE:
One single sculptural architectural beam/contour crosses the center seam. On the left it is a flat brutalist red graphic plane; through the seam it transforms into the same three-dimensional sculptural form on the right. Preserve its silhouette, centerline, scale, angle and exact connection. The transformation of material is intentional; its geometry must not jump or restart.

GUARDIAN BRAND SYSTEM:
Use only deep navy #04344C, muted blue-gray #506A76, Guardian red #CB3033, white #FFFFFF and restrained cyan #00FFFF. Never use green. Preserve brand confidence, commercial clarity and a consistent visual temperature even while the two art directions are different.

TEXT AND LOGO:
Render the approved copy once per zone with strong readability. If the model cannot render it accurately, preserve a clean area for exact post-production typography. Do not fabricate the Guardian logo or use a substitute mark.

QUALITY:
Exceptional art direction, strong memorable silhouette, controlled materials and lighting, clear visual hierarchy, precise geometry at the seam. No panels, no generic stock imagery, no pseudo-text, no watermarks, no invented performance claims.
```

---

## Processamento das quatro imagens

Mantenha as quatro imagens originais em um repositório privado ou em um ambiente de trabalho autorizado. No workflow **Google Flow — Four Pair / Eight Slide Carousel**, informe os quatro caminhos e execute o processamento.

Equivalente via CLI, uma vez por par:

```bash
python vector-studio/slice_panorama.py --input pair-01.png --slides 2 --slide-width 1080 --slide-height 1350 --prefix pair-01 --fit cover --out-dir output/pair-01
python vector-studio/slice_panorama.py --input pair-02.png --slides 2 --slide-width 1080 --slide-height 1350 --prefix pair-02 --fit cover --out-dir output/pair-02
python vector-studio/slice_panorama.py --input pair-03.png --slides 2 --slide-width 1080 --slide-height 1350 --prefix pair-03 --fit cover --out-dir output/pair-03
python vector-studio/slice_panorama.py --input pair-04.png --slides 2 --slide-width 1080 --slide-height 1350 --prefix pair-04 --fit cover --out-dir output/pair-04
```

O teste matemático confirma o tamanho dos recortes e a reconstrução pixel a pixel. A revisão humana ainda precisa aprovar as quatro emendas, a legibilidade de cada slide, a qualidade dos textos e a coerência das oito direções visuais.
