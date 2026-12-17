# Nano Banana 3 — realismo humano não plastificado

Fontes oficiais consultadas:
- Google Cloud, The ultimate Nano Banana 3 prompting guide (8 dez. 2026): https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- Google DeepMind, How to create effective image prompts with Nano Banana: https://deepmind.google/models/nano-banana/prompt-guide/

Este módulo adapta Human Forge e TS Photography Director ao Nano Banana 3. Não é uma fórmula mágica nem uma lista para colar integralmente em todo prompt. Selecionar os controles que resolvem o defeito observado.

## 1. Regra central

O objetivo é uma pessoa fotografada em um momento plausível, não uma face idealizada com “imperfeições” artificiais adicionadas por checklist.

Construir primeiro uma cena narrativa: pessoa específica + ação observável + contexto + relação com a câmera + composição + luz. Depois especificar a resposta física da pele, cabelo, olhos, roupa e ambiente à captura.

Não depender somente de expressões vagas como “ultra realistic”, “photorealistic”, “natural skin” ou “authentic human”. Descrever sinais visuais concretos e coerentes com o enquadramento.

## 2. Pele com variação real, sem efeito de máscara

Quando o rosto estiver grande o suficiente no quadro, selecionar detalhes plausíveis para aquela pessoa e condição de luz:
- poros com distribuição irregular e visibilidade variável por região;
- pequenas variações de pigmentação, rubor, sardas ou marcas discretas quando apropriadas;
- linhas finas que acompanham expressão e anatomia;
- textura natural sob os olhos e ao redor da boca;
- brilho sebáceo localizado, sem transformar a pele em superfície molhada;
- penugem facial sutil, sem aspecto de pelo grosso;
- transições reais entre áreas iluminadas e sombreadas.

Não adicionar todas as características a toda pessoa. Não inventar acne, cicatrizes, manchas, rugas profundas ou envelhecimento como sinônimo de realismo. Evitar textura uniforme, ruído repetido, poros exagerados, pele suja ou gritty sem motivo.

## 3. Pose, expressão e instante

Variar ângulo da cabeça, direção do olhar, posição do corpo e relação com a câmera. Evitar o padrão repetido de pessoa centralizada, ombros paralelos, sorriso perfeito e olhar direto para a lente.

Descrever uma ação concreta e o instante capturado: ouvindo alguém fora do quadro, virando-se, explicando algo, caminhando, apoiando uma mão, consultando documentos, abrindo uma porta ou reagindo a uma conversa. Explicar o que as mãos fazem e onde está o olhar.

Usar assimetria corporal natural, distribuição de peso crível, gestos não coreografados e expressões compatíveis com a ação. A espontaneidade não significa enquadramento ruim nem desleixo obrigatório.

## 4. Brief fotográfico com finalidade

Quando fizer diferença, especificar formato/câmera ou caráter de captura, distância e altura da câmera, ângulo, distância focal/abertura coerentes com o plano, fonte/direção/qualidade da luz, profundidade de campo, plano de foco, resposta de cor/filme ou sensor e grão sutil apenas se fizer sentido.

Não inventar especificações técnicas como decoração. Câmera e lente orientam perspectiva e aparência, mas não garantem por si só realismo.

## 5. Luz integrada à pessoa

Explicar de onde vem cada fonte luminosa relevante e como ela afeta pele, cabelo e olhos. A pele deve ter transições de sombra plausíveis, realces não cerosos e translucidez moderada. Catchlights precisam corresponder às fontes visíveis ou justificadas no ambiente. O cabelo deve separar-se do fundo sem halo artificial.

Se a pessoa parece recortada ou colada ao cenário, corrigir primeiro direção, cor e intensidade da luz, perspectiva, foco e sombras de contato — não apenas acrescentar textura.

## 6. Roupa, cabelo e ambiente vividos

Permitir vincos e tensão coerentes com a postura, costuras e trama visíveis quando a câmera estiver próxima, fios soltos, variações naturais no penteado e pequenos sinais de uso no ambiente. Esses detalhes devem surgir da ação e do local, não como sujeira ou desordem aleatória.

## 7. Linguagem de prompt recomendada

Preferir narrativa visual em vez de lista de palavras-chave. Estrutura sugerida:

Create a [photographic genre] image for [specific purpose].

PERSON / MOMENT: [specific adult individual, believable action, visible reaction, gaze target, body position and relationship with other people or objects.]

ENVIRONMENT: [real location and a few contextual details that make the scene lived-in.]

CAMERA / COMPOSITION: [camera position and distance, shot size, angle, subject placement, perspective, focus plane and depth of field.]

LIGHT: [actual source(s), direction, softness, contrast, color and how light interacts with face, hair, eyes, clothing and surroundings.]

HUMAN / MATERIAL DETAIL: [individual facial features, skin variation appropriate to age and framing, natural hair, fabric weave and folds, physical contact and reflections.]

COLOR / CAPTURE: [credible color response, sensor or film character and restrained grain only when relevant.]

AVOID: [only the specific failure modes relevant to this image: airbrushed skin, waxy highlights, excessive symmetry, CGI sheen, stock-photo posing, unmotivated blur or fake texture.]

A seção AVOID deve ser curta e direcionada. Priorizar instruções positivas e concretas; não usar uma parede de negativas.

## 8. Diagnóstico: pessoa plastificada ou colada

1. Verificar se a pessoa está descrita como um indivíduo em uma ação específica ou apenas como “beautiful professional”.
2. Variar ângulo da cabeça, pose e direção do olhar.
3. Descrever detalhes concretos e proporcionais de pele, sem exagerar.
4. Especificar como a luz rebate na pele, cabelo e olhos.
5. Corrigir brilho, redução de ruído, nitidez excessiva e aparência de retoque.
6. Se estiver colada ao fundo, corrigir luz, perspectiva, foco, sombra de contato e cor ambiente.
7. Alterar uma ou duas dimensões por iteração e preservar o que já funciona.

## 9. Continuidade e edição

Quando usar uma foto de referência, declarar o papel dela: identidade, pose, roupa, composição ou iluminação. Não permitir que uma referência de estilo substitua a identidade da pessoa.

Em edições, indicar precisamente o que deve mudar e preservar explicitamente o restante: identidade, proporções faciais, cabelo, roupa, ângulo da câmera e fundo, conforme o que estiver aprovado.

Trabalhar a partir da versão aprovada mais nítida. Evitar longas cadeias de edições que degradam detalhe; criar variantes em poucas etapas e fazer upscale no final quando necessário.

## 10. Critério de aprovação

Reprovar quando houver pele cerosa/plástica, face excessivamente simétrica, olhar artificial, sorriso genérico, pessoa recortada, iluminação incompatível, mãos/gestos sem função ou imperfeições exageradas e repetitivas.

A pergunta final não é “tem poros?”. É: “esta pessoa parece ter estado neste lugar, fazendo esta ação, quando uma câmera real registrou o momento?”
