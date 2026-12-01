# Guardian — carrossel de oito slides com direção de arte única

**Substitui o rascunho anterior de oito estilos. Não usar o arquivo antigo de prompts multiestilo.**

## Objetivo

Produzir oito slides de 1080 × 1350 px a partir de quatro imagens-mestre horizontais geradas no Google Flow. Todas as peças devem parecer parte de **uma mesma campanha publicitária Guardian**. A variedade acontece na história, na cena, no enquadramento e na ação — não na troca de estilos.

## Auditoria de marca e skills aplicadas

Esta direção parte de:
- `brands/guardianseg/BRAND-PROFILE.md`: segurança eletrônica, monitoramento e soluções integradas; públicos de condomínios; atuação na Grande Florianópolis; paleta Guardian; proibição de verde como cor de marca; evitar medo, excesso de escudos, cadeados, sirenes e estética genérica de segurança.
- `brands/guardianseg/SOCIAL-CONTENT-GUIDELINES.md` e `SOCIAL-STRATEGY.md`: tom profissional, comercial, próximo e tecnicamente confiável; explicar o serviço sem alarmismo.
- `brands/guardianseg/characters/00-universo-e-direcao-visual/00-DIRECAO-VISUAL-MESTRE.md`: 85–90% realismo físico e até 10–15% de surrealismo poético discreto; personagens 3D CGI com materialidade PBR e anatomia natural.
- `human-forge/SKILL.md`: plausibilidade biológica, expressão neuromuscular, olhos, pele, assimetria, cabelo, mãos e contexto humano.
- `brands/guardianseg/characters/05-prompts-google-flow/humanos/COM-09-pedro-sindico-profissional.md`: personagem Pedro, síndico profissional fictício, 35–45 anos.
- `client-contextual-visual-assets/SKILL.md`: cenário de condomínio realista, serviços pertinentes, contexto da Grande Florianópolis, produto sem modelo inventado e protagonista em primeiro plano.
- `social-first-art-direction/SKILL.md`, `visual-design/SKILL.md`, `advertising-creative/SKILL.md`, `layered-image-prompting/SKILL.md` e `typography-master/SKILL.md`: capa de impacto, fotografia com propósito, hierarquia e sistema tipográfico.
- `visual-quality-review/SKILL.md`: revisão real da capa, de cada slide, das quatro emendas e da campanha completa.

A campanha não deve misturar blueprint, colagem, brutalismo, fotografia macro industrial, cartaz tipográfico e CGI em imagens diferentes. Isso foi uma decisão errada no rascunho anterior.

## Direção de arte única — Guardian Condomínio na Mão

**Conceito:** gestão condominial vista de dentro da rotina real. A tecnologia aparece integrada ao edifício e ao trabalho do síndico; a pessoa continua sendo o centro da história.

**Linguagem visual:** 3D CGI de realismo cinematográfico, indistinguível de uma fotografia publicitária cuidadosamente produzida. Arquitetura residencial contemporânea brasileira; materiais reais; luz natural com complemento de iluminação arquitetural; profundidade e enquadramento de campanha; contraste controlado; tratamento tonal consistente.

**Proporção de linguagem:** 88% realismo físico e 12% poesia visual muito discreta, apenas como reflexo arquitetônico natural no vidro da pasta de Pedro quando ela aparecer. Sem efeitos de ficção científica, neon, hologramas, HUD, linhas flutuantes ou glow.

**Contexto:** condomínio residencial plausível da Grande Florianópolis, sem inventar landmark, cliente, endereço ou instalação Guardian. Arquitetura, circulação, garagem, áreas comuns e equipamentos devem parecer pertencentes ao mesmo tipo de empreendimento residencial brasileiro.

**Protagonista humano:** Pedro (COM-09), homem brasileiro fictício de 35–45 anos, pele parda, cabelo preto curto, barba aparada, camisa azul-marinho sem gravata, calça cinza e pasta fina com divisórias sem texto. Personalidade analítica, organizada, diplomática e acessível. Usar a mesma imagem MASTER aprovada em todas as gerações em que aparecer. Não mudar rosto, idade aparente, corpo, cabelo, roupa, barba ou pasta.

**Público:** síndicos profissionais, síndicos moradores e administradoras. O personagem deve parecer um profissional confiável em uma situação reconhecível, nunca um modelo de banco de imagens posando num cenário genérico.

**Paleta:** azul-marinho #04344C, cinza-azulado #506A76, vermelho Guardian #CB3033, branco #FFFFFF e ciano #00FFFF em acentos raros. Não usar verde em grafismos ou identidade. Vegetação real pode manter sua cor natural.

**Fotografia:** perspectiva natural; retratos ambientais com plano médio/americano e planos gerais arquitetônicos; distância focal natural aproximada entre 35 e 50 mm para ambientes e 50–85 mm para retrato; foco no personagem/objeto relevante; profundidade de campo moderada, sem desfocar a ponto de perder o contexto. Luz natural suave, sombras coerentes, reflexos plausíveis e balanço de branco consistente. Não mudar abruptamente para lente macro, grande angular extrema, flash duro ou tratamento analógico em outro slide.

**Foreground:** pessoa, dispositivo ou objeto de uso real, sempre com escala suficiente para ser reconhecido. **Midground:** acesso, hall, circulação, garagem ou área comum. **Background:** arquitetura que contextualiza a rotina. Não usar uma placa de metal abstrata como protagonista.

**Proibido:** estética de metalúrgica, placas metálicas, peças industriais isoladas, engrenagens gigantes, faíscas, solda, blueprint, desenho técnico, brutalismo como estilo de cartaz, colagem de papel, split-screen, tela de dashboard inventada, UI falsa de aplicativo, equipamentos de outra marca, logos fictícios, texto, letreiros, numeração e slogans gerados.

## Tipografia e marca — fora do gerador de imagem

O Google Flow deve gerar **somente a imagem**. Não pedir para escrever headline, apoio, CTA, logo, etiquetas ou qualquer outro texto.

O Brand Profile da Guardian não confirma uma fonte oficial. A rodada de teste de novembro cita Oswald + Manrope como seleção provisória, não como identidade oficial. Para esta campanha, a direção provisória é **Manrope como única família**, em pesos 400, 500, 700 e 800. Não alternar para Oswald, stencil, serif, display condensada ou fontes decorativas. Não aplicar contorno metálico, bevel, extrusão ou efeitos de lettering.

Após o recorte, aplicar a copy aprovada em SVG/Figma/Canva como camada editável. Preservar a mesma família, escala modular, margens, cor, alinhamento, espaçamento, tratamento do CTA e espaço para o logo em todos os oito slides. O logo oficial é inserido depois a partir do arquivo original.

## Fluxo de geração com referências

1. Verificar se existe uma imagem MASTER aprovada de Pedro. Se não existir, produzir primeiro o MASTER do arquivo COM-09 usando Human Forge e aprovar anatomia, rosto, olhos, pele, cabelo, mãos, roupa e pasta. Não começar as cenas sem essa referência.
2. Gerar a primeira dupla (slides 1–2) como piloto de direção de arte. Não gerar os outros seis slides antes de aprovar a capa e o acabamento da primeira dupla.
3. Depois da aprovação, salvar a imagem piloto como **Campaign Visual Master** no projeto Flow.
4. Em cada prompt seguinte, anexar sempre duas referências quando aplicável: (a) a imagem MASTER de Pedro para identidade; (b) o Campaign Visual Master para controlar apenas linguagem visual, luz, cor, materialidade e tratamento. Não copiar a composição, personagens extras ou objetos exclusivos da referência visual.
5. Usar a mesma Campaign Visual Master nas duplas 2, 3 e 4. Não substituir pela última variação gerada.
6. Se uma dupla não respeitar a referência, corrigir antes de seguir.

O Google Flow permite adicionar referências visuais ao prompt; use o recurso de referência/ingredient da caixa de comando padrão. Consultar a interface atual antes da geração.

## Geometria

Para cada dupla:
- Google Flow: Imagem, Nano Banana 2.1, uma saída, 16:9 horizontal.
- Não usar 9:16.
- Depois de baixar, centralizar crop para 8:5 sem distorcer e dividir em duas metades iguais.
- Cada metade final: 1080 × 1350 px, 4:5.
- Emenda: exatamente 50% do master normalizado.
- Deixar a linha central passar por arquitetura, perspectiva, piso, vidro ou outro elemento contínuo. Nunca cortar rosto, mão, telefone, copy ou dispositivo essencial.
- Não desenhar separador, moldura, gutter, painel, marca de corte ou linha divisória.
- O crop real deve ser calculado a partir das dimensões do arquivo, não estimado por pixels fixos.

## Matriz narrativa visual

| Slides | Função | Cena e foco | Continuidade |
|---|---|---|---|
| 1–2 | Hook e tensão cotidiana | Pedro em primeiro plano no acesso de um condomínio. O hall e a circulação continuam para a metade direita; a capa deve ter um enquadramento de impacto e uma expressão natural, atenta, sem desespero. | Linhas arquitetônicas do piso, teto e vidro continuam pela emenda. |
| 3–4 | Dispositivos e sinais da operação | Garagem residencial e área de acesso vistas como parte de um condomínio real. Automatizador/portão aparece no contexto de uso, nunca como peça industrial isolada; a outra metade mostra a passagem para a área de infraestrutura comum, sem inventar painel ou marca. | Mesmo edifício, mesma luz e mesma perspectiva ambiental; continuidade de piso, parede e iluminação. |
| 5–6 | Apresentação da solução | Pedro em uma área comum, consultando o celular com tela virada para longe ou sem conteúdo legível. O aparelho é genérico, sem UI falsa. O ambiente do condomínio continua ao redor. | Reflexo natural no vidro e continuidade da arquitetura; sem linhas neon ou overlays. |
| 7–8 | Benefício e ação | Pedro conversa calmamente com uma pessoa adulta em área comum, demonstrando presença e foco na gestão. A última metade abre espaço visual limpo para a assinatura/CTA posterior. | Mesmo personagem, guarda-roupa, luz, gradação e materialidade; fechamento humano e confiante. |

## PROMPTS — copiar o bloco inteiro

Os campos de copy não entram nos prompts. Inserir as oito copys aprovadas na camada editável depois da geração.

```text
GOOGLE FLOW — NANO BANANA 2.1
GUARDIAN / CONDOMÍNIO NA MÃO — EIGHT SLIDES / FOUR PAIRS
CAMPAIGN VISUAL MASTER — SINGLE ART DIRECTION

GLOBAL SETTINGS FOR ALL FOUR PROMPTS:
Image mode. Nano Banana 2.1. One output per prompt. 16:9 horizontal landscape.
Every generated panorama will be center-cropped to 8:5 and split exactly into two portrait 4:5 crops, each exported at 1080 × 1350 px.
Do not select 9:16. Do not generate text, typography, logos or interface elements.

GLOBAL ART DIRECTION LOCK — REPEAT IDENTICALLY ACROSS ALL FOUR GENERATIONS:
Create premium, human-centered commercial campaign imagery for a Brazilian condominium monitoring and management brand. Use physically grounded, ultra-realistic 3D CGI that reads like a carefully photographed premium advertising campaign: 88% natural realism and only a restrained 12% poetic visual accent.
The world is a plausible contemporary residential condominium in Greater Florianópolis, Brazil. Show authentic residential architecture, real circulation spaces, an entrance lobby, common areas, a garage or utility access as required by the scene. Do not invent a recognizable landmark, client, address, Guardian installation or real customer.
Maintain one consistent photographic signature across all images: natural 35–50mm environmental perspective, believable geometry, moderate depth of field, precise but natural focus, soft daylight balanced with restrained architectural practical lighting, realistic shadow falloff, controlled highlights, neutral-to-slightly-warm color temperature and the same refined color grade. Do not switch to macro, blueprint, illustration, paper collage, brutalist poster, industrial product render, vintage film, hard flash or another visual genre.
Use one restrained brand palette in the environment and wardrobe accents: deep navy #04344C, muted blue-gray #506A76, Guardian red #CB3033, white #FFFFFF, and very limited cyan #00FFFF. Never add green graphic accents. Natural plants and landscape keep their believable natural color.
All materials must have realistic PBR response: skin, fabric, glass, painted walls, stone, wood, concrete, anodized aluminium and device housings. No plastic-looking skin, wax faces, toy-like proportions or exaggerated 3D effects.
The primary human character, when shown, is the same fictional condominium manager Pedro from the attached approved COM-09 MASTER reference: Brazilian man, 35–45, medium-brown skin, short black hair, neatly trimmed beard, navy-blue shirt without a tie, grey trousers and a slim folder with blank dividers. Preserve his exact face, age impression, anatomy, skin tone, hair, beard, body proportions, wardrobe and folder. Use the MASTER image as an identity reference, not inspiration. Never create a similar new person. Natural facial asymmetry, visible pores and fine skin texture, subtle eye moisture, natural gaze, authentic micro-expression and anatomically correct hands. Calm, attentive, capable and approachable; never panicked, exhausted, angry or theatrically overwhelmed.
If Pedro's folder is visible, allow only its established subtle architectural reflection as a natural optical detail. No other surreal effect.
Use a consistent visual hierarchy in every crop: one clear subject, one clear action, authentic condominium context, strong depth, and naturally composed negative space reserved for editable copy. Negative space must be part of the real environment, not a blank graphic rectangle.
The panorama is one continuous scene with two invisible equal crop zones. There are no separate framed panels. Keep essential faces, hands, phones, devices and other key objects completely inside one crop. Allow only architectural perspective, floor lines, glazing reflections or other scene details to cross the central seam naturally.
ABSOLUTE NEGATIVES: no typography, words, letters, numbers, signage, watermarks, logo, fake Guardian branding, fake Intelbras branding, fake app screen, dashboard, hologram, HUD, neon circuit, glowing route line, floating graphic, blueprint, technical drawing, metalworking workshop, steel-sheet abstraction, welding sparks, gears as hero objects, machinery catalogue, sci-fi, cyberpunk, split-screen, collage, frames, borders, gutters, crop marks, storyboards or two different styles in one image.

PROMPT 1 — PAIR 1 / SLIDES 1–2 — COVER PILOT:
Generate one continuous 16:9 landscape campaign image in the exact Global Art Direction Lock above. Use the approved Pedro MASTER as the character reference. This first pair is the visual pilot; it must establish the final campaign look and pass an independent cover review before the remaining six slides are generated.
VISUAL HOOK: Create a high-impact human-centred advertising photograph about the hidden pressure of condominium management. The cover must create curiosity immediately, not merely show a pleasant building or a decorative architectural background.
Scene: an impressive but believable contemporary condominium entrance lobby in Greater Florianópolis at a moment of real activity. Pedro is the dominant human focal point in the LEFT crop, shown in a close environmental medium shot from waist to head, three-quarter angle, camera slightly below eye level but with a natural 50mm perspective. Pedro is caught in a purposeful pause: folder secured in one hand, phone held low and screen turned away in the other, his gaze briefly shifting toward an access event happening deeper in the lobby. His expression is composed, alert and thoughtful, with subtle real facial tension rather than a staged smile or theatrical stress. His face, hands, folder and phone must be biologically and physically convincing.
Behind Pedro, show one believable secondary activity that suggests the many responsibilities of a condominium manager: a resident or delivery visitor waiting naturally near the access point, slightly out of focus and not competing with Pedro. Keep the access environment authentic, with real doors, glass, stone and lighting; no fictional control panel, no machine hero, no industrial hardware close-up.
Make Pedro occupy approximately one-third of the LEFT crop's visual area so the character reads immediately in a mobile thumbnail. Use a deliberate foreground/background relationship: Pedro sharply focused in the foreground; the access activity in the midground; the condominium lobby and its glass entrance providing depth in the background. Shape the image with a strong but believable diagonal of architectural perspective, controlled contrast between soft daylight entering the lobby and the deep navy-blue interior, rich but natural material response, and a confident campaign-grade finish. No split-screen, no graphic geometry, no poster-style metal lettering and no decorative abstract shapes.
The RIGHT crop reveals the natural continuation of that same moment and lobby: access circulation, glazed entrance and the visitor/resident context. It should communicate that several everyday flows coexist in the condominium, while Pedro remains the person whose role is management rather than operating the gate. The left and right halves must be one connected physical place with the same people, light, materials and camera perspective.
Composition: Pedro must remain entirely inside the left crop and away from the central cut. Leave naturally darker architectural negative space beside/above him for a later headline overlay, without placing a text box or empty graphic panel. In the right crop preserve enough calmer architecture for the next slide's copy.
Central seam: continue the actual floor perspective, ceiling line, glass reflections and spatial depth seamlessly. Do not place a face, hand, folder, phone or critical access detail on the cut. No separate style or scene on the right.
Use the Global Art Direction Lock exactly. No typography, logos, labels or interface.

PROMPT 2 — PAIR 2 / SLIDES 3–4 — BUILDING DEVICES IN CONTEXT:
Generate one continuous 16:9 landscape image in the exact same Global Art Direction Lock. Attach the approved Pedro MASTER for identity and the approved Campaign Visual Master from Pair 1 as the visual reference. The campaign reference controls only the render realism, color grade, lighting quality, contrast, material response and overall photographic signature; do not copy its framing or repeat the same lobby scene.
Scene: a realistic condominium garage and adjacent shared infrastructure access, photographed from a natural human viewpoint. The LEFT crop shows a residential automatic gate operating in its real architectural context, including a believable gate mechanism housing in the correct place and scale. Do not isolate the motor as an industrial product shot. The RIGHT crop continues naturally toward the building's shared utility access, with a clean, maintained service corridor and a glimpse of water-system infrastructure only if it can be represented plausibly. Do not invent gauges, sensors, model numbers, readable labels, wiring diagrams or monitoring displays.
Pedro may appear as a secondary figure in the left or right crop, in the same canonical wardrobe, observing the building environment naturally. Do not introduce a new protagonist.
Composition: wide environmental photography, architecture and functional device details work together. The gate and service infrastructure are understandable at a glance but do not dominate as abstract metal objects. Preserve realistic scale, installation logic and perspective.
Central seam: the garage flooring, wall geometry and lighting continue naturally into the shared utility access; no split composition and no change in visual technique.
Use the Global Art Direction Lock exactly. No typography, logos, labels or interface.

PROMPT 3 — PAIR 3 / SLIDES 5–6 — CONDOMÍNIO NA MÃO IN USE:
Generate one continuous 16:9 landscape image in the exact same Global Art Direction Lock. Attach the approved Pedro MASTER for identity and the approved Campaign Visual Master from Pair 1 as the visual reference. The campaign reference controls only visual treatment, not composition.
Scene: a bright, refined condominium common area with real residential context. Pedro is visible in a natural moment using his smartphone to review condominium information. His hand grip and fingers must be anatomically correct. The phone is a generic contemporary device; its screen faces away from camera, is off, or is naturally unreadable. Absolutely no invented app screen, notification, text, fake icon or UI.
The LEFT crop can show the phone and Pedro's hand in the foreground with his face and lobby softly visible behind. The RIGHT crop reveals Pedro in a relaxed environmental medium shot, the real building context continuing through glass and common-area architecture. It should communicate practical visibility and awareness without depicting an imaginary software interface.
Mood: controlled, confident, useful and human. The visual should show the service in the context of condominium management, not as a generic technology advertisement.
Central seam: preserve continuous glass reflection, desk/counter geometry and natural daylight. Both crops must have the same photographic realism and material treatment.
Use the Global Art Direction Lock exactly. No typography, logos, labels or interface.

PROMPT 4 — PAIR 4 / SLIDES 7–8 — MORE FOCUS ON MANAGEMENT:
Generate one continuous 16:9 landscape image in the exact same Global Art Direction Lock. Attach the approved Pedro MASTER for identity and the approved Campaign Visual Master from Pair 1 as the visual reference. The campaign reference controls only visual treatment, not composition.
Scene: a welcoming condominium common-area walkway or landscaped courtyard, plausible for a residential property in Greater Florianópolis. Pedro is in a natural, respectful conversation with one adult resident. Pedro's canonical wardrobe and identity remain unchanged. The resident is a fictional adult Brazilian person in ordinary contemporary everyday clothing, with natural individual facial features, skin texture, realistic hair and physically plausible posture; no regional caricature, costume, exaggerated beauty retouching or stock-photo grin. The resident is a supporting presence, not a second hero or a new recurring campaign character. Their gaze and small hand gesture should communicate a practical conversation about the building, not a posed handshake or staged celebration.
The LEFT crop captures the two people and the practical relationship between condominium management and residents. The RIGHT crop continues the same walkway and architecture into a calmer closing composition, leaving a naturally clean area for the final CTA and official logo to be added later.
Mood: reassurance, clarity and professional presence. The ending is confident and commercial, not sentimental, corporate stock photography or a generic "happy people" image.
Central seam: the same path, railing, glazing, wall lines and landscape continue with matching perspective, lighting and material response. Keep both people and their hands away from the cut.
Use the Global Art Direction Lock exactly. No typography, logos, labels or interface.
```

## Pós-produção obrigatória

1. Gerar a dupla 1 e revisar antes de continuar. Se a capa não tiver presença, curiosidade, protagonista humano coerente, contexto de condomínio e acabamento realista, corrigir a direção da dupla 1. Não avançar por inércia.
2. Salvar a imagem aprovada como Campaign Visual Master e anexá-la às duplas 2, 3 e 4. Anexar também Pedro MASTER sempre que ele aparecer.
3. Processar cada panorama com `vector-studio/slice_panorama.py`, usando `--slides 2 --slide-width 1080 --slide-height 1350 --fit cover`.
4. Inserir as oito copys aprovadas, logo e CTA em camadas editáveis, sempre com Manrope provisória e a mesma regra visual. Não pedir ao gerador para reescrever as frases.
5. Verificar as quatro emendas ampliadas; verificar os oito slides individualmente; revisar todos juntos numa grade de campanha.
6. Rejeitar o lote se houver variação de fonte, render, cor, iluminação, protagonista, proporção, qualidade fotográfica ou contexto de serviço.

## Critérios de aprovação da capa

- O síndico e o ambiente condominial são reconhecíveis no primeiro olhar.
- Há um protagonista humano dominante e uma expressão/ação que desperta curiosidade.
- A capa parece uma campanha publicitária final, não um layout de estudo, uma ficha técnica, uma arte de metalúrgica ou um wallpaper com texto.
- O contexto e o serviço Guardian estão presentes sem depender de ícones, HUD ou máquinas abstratas.
- Há profundidade, luz, composição e contraste deliberados.
- A headline será inserida com Manrope na pós-produção, sem conflito com o protagonista.
- A imagem funciona em thumbnail e em 4:5 depois do crop.

**Aprovação não é automática.** A execução de crop pixel-perfect comprova apenas a divisão matemática. A direção visual, a representação humana, a relevância do serviço, a tipografia e a qualidade social precisam de aprovação independente.
