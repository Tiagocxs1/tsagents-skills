---
name: prompt-batch-output-standard
description: Padrão universal TS para estruturar prompts em lotes de imagens e campanhas, reconhecido pelo parser do TS Flow Bridge. Usar em todos os projetos e marcas.
---

# Prompt Batch Output Standard — TS Universal

## Objetivo e alcance

Este é o contrato universal de empacotamento para prompts de imagem em lote no ecossistema TS Digitais. Aplica-se a qualquer projeto, cliente, marca, agente ou IA que produza prompts para posts, campanhas, carrosséis, Stories e peças verticais destinadas ao TS Flow Bridge / Google Flow.

O padrão tem duas camadas que não devem ser confundidas:

1. **Envelope de saída obrigatório:** divisor, identificador, data, slug e declaração de formato. É invariável entre marcas, projetos, modelos e IAs.
2. **Conteúdo criativo do prompt:** conceito, direção de arte, copy, referências, anatomia, assets e parâmetros. Deve ser adaptado ao briefing e ao modelo de geração, sem alterar o envelope.

Antes de entregar qualquer lote de dois ou mais prompts de imagem, ler este arquivo e aplicar também o prompt copiável em [MASTER-PROMPT.md](./MASTER-PROMPT.md). Para um único prompt, usar a mesma estrutura, salvo quando o usuário pedir outro formato.


## Gate obrigatório de produção gráfica para qualquer lote

Antes de entregar prompts ou peças de um lote, aplicar `graphic-design-layout-systems/SKILL.md` em cada item que for uma arte diagramada. O contrato do lote organiza a saída; ele não substitui a criação e a revisão da arte.

1. **Leitura:** carregar o conteúdo completo das skills aplicáveis — direção criativa, layout gráfico, social-first, tipografia, composição, prompt em camadas, imagem/roteamento e revisão. Em referências, também executar a análise visual e o OCR quando disponível.
2. **Matriz de design:** classificar cada item por família visual e estrutura de layout; registrar ponto focal, mapa espacial, hierarquia, tipografia, foto/colagem/3D, assinatura e variação entre peças.
3. **Prompt executável:** cada prompt independente descreve a composição completa, posições relativas, escala, recortes, alinhamentos, copy literal, logo e acabamento. Não reutilizar instruções genéricas externas que desapareçam quando o item for copiado isoladamente.
4. **Produção adequada:** decidir nativo, híbrido ou editável. Não insistir na geração única se texto, logo, lettering ou geometria exigirem composição externa.
5. **Revisão individual:** verificar cada prompt; se a arte final foi gerada, abrir cada export e revisar em tamanho real e miniatura. Em lotes, comparar também a coleção lado a lado.
6. **Bloqueio de entrega:** nenhum item pode ser tratado como aprovado com falha crítica de hierarquia, tipografia, composição, marca, copy, proporção ou legibilidade. Corrigir e revalidar. Se o usuário pediu somente prompts, declarar isso e não simular QA do render final.

Não pular essas etapas por causa do tamanho do lote, da urgência, de uma boa descrição textual ou de um MASTER_PROMPT. Se o acesso às skills ou às ferramentas de inspeção não existir, declarar a limitação; nunca afirmar que o procedimento foi realizado.

## Direção de arte com múltiplos MASTER_PROMPTs

A direção visual de um lote não deve ser forçada a caber em um único master genérico. Antes de escrever os prompts, classifique as peças por **famílias visuais reais**: conceito, linguagem fotográfica/render, iluminação, paleta, atmosfera, materialidade, tratamento, tipografia e elementos fixos. Formatos iguais não significam necessariamente a mesma família visual; temas diferentes também podem compartilhar um master quando a linguagem de arte é realmente a mesma.

### Como decidir quantos masters usar

- Use **um MASTER_PROMPT por família visual coerente**, não automaticamente um por campanha inteira e nem obrigatoriamente um por peça.
- Um master pode orientar vários posts/carrosséis quando eles compartilham a mesma linguagem visual. Repita o bloco completo imediatamente acima de cada peça independente, para que cada trecho continue compreensível quando copiado sozinho.
- Crie outro master quando houver mudança real de linguagem: por exemplo, de fotografia arquitetônica editorial para still life de estúdio, de campanha tecnológica para conteúdo de saúde, ou de Natal acolhedor para retrospectiva institucional.
- Dentro de uma família, varie protagonista, cena, plano, enquadramento, ângulo, escala, composição e metáfora. O master trava a identidade visual; não transforma todas as peças em cópias do mesmo layout.
- Não crie masters redundantes só para trocar o assunto, o headline ou a cor de um objeto. Também não reutilize o mesmo master quando luz, fotografia/render, materialidade ou atmosfera forem incompatíveis.
- A ficha de marca continua soberana. O master não pode inventar serviços, produtos, pessoas, personagens, equipamentos, claims, números ou instalações.

### Conteúdo mínimo de cada MASTER_PROMPT

O campo deve ser autossuficiente e conciso, mas específico: estilo visual/fotográfico ou de render, conceito da família, atmosfera, esquema e qualidade da luz, paleta, materialidade/texturas, tratamento de cor, hierarquia tipográfica, elementos gráficos recorrentes, ritmo/composição e restrições importantes da marca. Descreva o que deve permanecer fixo e o que pode variar entre as peças. Não coloque nele a copy específica de um slide; a copy pertence ao item correspondente.

Quando citar assets ou referências para outra IA, escrever sempre o **nome exato** e a **URL completa por extenso**, além da finalidade e de como o arquivo deve ser usado. Não esconder a URL em hiperlink. Exemplo: `guardian-logo-original.png — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — inserir o PNG original em pós-produção; não redesenhar.`

### Estrutura criativa solicitada pelo Flow

Quando a saída for um briefing/ideação estruturada para uma IA geradora de conteúdo, usar o formato abaixo para **cada post ou carrossel**, com o MASTER_PROMPT imediatamente acima da respectiva peça:

```text
[MASTER_PROMPT: <direção visual completa e específica para esta família visual>]

CARROSSEL 001 — <NOME DO POST / TÍTULO DA CAMPANHA>
FEED 4:5

SLIDE 01: "<TEXTO EXATO>"
Descrição visual: <composição, protagonista, ambiente, luz, materiais e enquadramento específicos do slide>

SLIDE 02: "<TEXTO EXATO>"
Descrição visual: <composição e cena específicas do slide>

============================================================
```

Para post estático, usar `POST 001 — <TÍTULO>`, `FEED 4:5` e um único `SLIDE 01`. Para Stories, usar `STORIES 001 — <TÍTULO>`, `STORY 9:16` e um único `FRAME 01` com sua copy e descrição visual. Se o carrossel for gerado como panorama, declarar no campo de formato a proporção de publicação (por exemplo, FEED 4:5) e a origem contínua (por exemplo, panorama 4:1), sem confundir o canvas de geração com o formato de cada slide.

**Importante — briefing versus parser:** essa estrutura é a camada criativa legível pelo Flow e por agentes de conteúdo. Ela não substitui nem altera o envelope técnico do TS Flow Bridge definido abaixo. Quando a automação/parser for o destino, entregar também os blocos executáveis no contrato de parsing existente; inserir o texto `[MASTER_PROMPT: ...]` antes do cabeçalho técnico pode quebrar leitores que esperam POST/CARROSSEL/PAIR/STORIES imediatamente após o divisor. No prompt executável, incorporar a direção ativa como seção de direção visual depois de DATA e SLUG, mantendo a primeira frase em inglês como declaração de formato.

## Contrato de parsing

Cada bloco tem esta ordem exata:

1. Uma linha separadora contendo exatamente 60 sinais de igual.
2. Um cabeçalho com uma palavra-chave reservada e numeração sequencial.
3. A linha DATA em ISO 8601: YYYY-MM-DD.
4. A linha SLUG em kebab-case, sem acentos, estável e único.
5. Uma linha em branco.
6. O prompt de geração em inglês, começando pela declaração de formato correta.

Não acrescentar metadados entre DATA e SLUG. Não trocar a grafia das palavras-chave reservadas. Não usar separadores alternativos como hífens, asteriscos ou linhas de Markdown.

### Palavras-chave reservadas

| Uso | Cabeçalho obrigatório |
|---|---|
| Post individual de Feed 4:5 | POST 001, POST 002, ... |
| Carrossel panorâmico de dois slides (16:9) | CARROSSEL 001, CARROSSEL 002, ... |
| Carrossel panorâmico de cinco slides (4:1, uma única geração) | CARROSSEL 001, CARROSSEL 002, ... |
| Carrossel panorâmico de dez slides (8:1, uma única geração) | CARROSSEL 001, CARROSSEL 002, ... |
| Parte/par de um carrossel maior (fallback em pares 16:9) | PAIR 01, PAIR 02, ... |
| Stories e peças estáticas verticais 9:16 para Stories/Reels | STORIES 001, STORIES 002, ... |

Usar CARROSSEL para uma publicação panorâmica gerada em uma única operação: pode ser um panorama 16:9 de dois slides, 4:1 de cinco slides ou 8:1 de dez slides. No caso 4:1, um único bloco CARROSSEL gera uma única imagem contínua, posteriormente dividida em cinco faixas de 20%; no caso 8:1, divide-se em dez faixas de 10%. Usar PAIR somente quando a quantidade de slides, as proporções realmente oferecidas ou a direção visual exigirem múltiplas gerações panorâmicas independentes, como fallback.

### Frases de formato obrigatórias no início do prompt

**Feed 4:5:**

"Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels."

**Panorama de carrossel 2 slides:**

"Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel."

Depois dessa frase, declarar a resolução-fonte 16:9 usada na interface/modelo e as dimensões reais do crop/fatiador do projeto. Atenção geométrica: 2160 × 1350 não é 16:9; é uma área 8:5. Para o workflow Guardian v8, a origem de referência é 2400 × 1350 (16:9), o crop retido é 2160 × 1350 e cada metade vira um slide 1080 × 1350. Não rotular o crop 2160 × 1350 como se fosse a origem 16:9. Quando outro projeto tiver um fatiador diferente, consultar sua configuração real em vez de copiar dimensões da Guardian.

**Panorama de carrossel 5 slides:**

\"Create one finished continuous 4:1 horizontal panorama advertising image for an Instagram Carousel of exactly five 4:5 slides.\"

Declarar cinco faixas verticais iguais de 20%, limites em 20%, 40%, 60% e 80%, e dimensão final 1080 × 1350 por slide. O master normalizado é 5.400 × 1.350. Manter pelo menos 2,0% da largura de cada slide livre em cada lateral. As cinco zonas são áreas de recorte/copy em uma única cena contínua, nunca cinco fundos, cartões ou layouts separados. Narrativa-base: slide 1 capa/abertura; slide 2 problema/contexto; slide 3 solução/método; slide 4 benefícios/resultado; slide 5 CTA/fechamento. Logo + swipe somente no slide 1; logo + CTA somente no slide 5. Normalizar o panorama inteiro proporcionalmente para 5.400 × 1.350 antes de cortar cinco faixas inteiras.

**Panorama de carrossel 10 slides:**

"Create one finished continuous 8:1 horizontal panorama advertising image for an Instagram Carousel of exactly ten 4:5 slides."

Declarar dez faixas de largura idêntica (10% cada), linhas de corte em 10%, 20%, 30%, 40%, 50%, 60%, 70%, 80% e 90%, e a dimensão final 1080 × 1350 por slide. Os dez slides são derivados de uma única imagem-fonte contínua. Informar a resolução selecionada no Flow separadamente; em 8:1, preferir 4K para master final. Normalizar o panorama inteiro proporcionalmente para 10.800 × 1.350 antes de cortar em dez partes inteiras; não dividir diretamente uma largura 4K que não seja divisível por dez e nunca esticar.

**Stories/Reels 9:16:**

"Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels."

A palavra-chave STORIES é o identificador de parsing para a entrega estática vertical 9:16 de Stories e criativos verticais destinados a Reels. Não confundir capa estática com vídeo completo; adaptar o conteúdo ao tipo de mídia realmente solicitado.

## Fluxo padrão TS de carrossel por pares 16:9

Como padrão, cada prompt 16:9 deve conter exatamente dois slides 4:5, lado a lado em uma única imagem contínua. A unidade de geração é PAIR 01, PAIR 02 etc., não dois prompts individuais de slide. Não transformar um carrossel panorâmico em uma lista de imagens 4:5 independentes.

- Um par gera uma única origem 16:9; o fatiador faz crop central para proporção 8:5 e divide em duas metades 4:5. Para Guardian, usar a geometria validada abaixo, escalada pelas dimensões reais do arquivo.
- Guardian, origem de referência: 2400 × 1350 px. Crop central retido: 2160 × 1350 px (descartar 120 px de cada lado). Dividir o crop em duas imagens 1080 × 1350 px; seam em x=1200 na origem.
- Safe zones Guardian: slide esquerdo x=230–1120, slide direito x=1280–2170, y=50–1300. Colunas máximas de copy: x=324–1026 (esquerda) e x=1374–2076 (direita). Corredor central sem texto: x=1120–1280 (80 px por lado da emenda). Logo e pills ficam dentro da safe zone do slide correspondente; headline/apoio/CTA ficam na coluna de copy. Nenhum item essencial pode cair nas sangrias externas, na emenda ou fora dos limites verticais.
- Percentuais sobre a origem: crop x=5%–95%; área interna y=3,7037%–96,2963%; copy esquerda x=13,5%–42,75%; copy direita x=57,25%–86,5%; corredor sem copy x=46,6667%–53,3333%. Para outra resolução 16:9, escalar essas coordenadas proporcionalmente.
- A imagem precisa continuar naturalmente através do centro; não desenhar divisores, gutters, molduras, guias ou áreas vazias. Cada lado precisa funcionar como slide independente, mas pertence à mesma cena.
- Aplicar navegação pela posição global: somente slide 1 do carrossel recebe logo + “ARRASTE PARA O LADO →”; somente o último slide global recebe logo + CTA comercial; slides intermediários, inclusive os primeiros de um novo par, não recebem elementos de capa ou encerramento.
- Quantidade ímpar: gerar pares completos até o penúltimo slide e gerar o último slide restante como uma imagem Feed 4:5 única, identificada como painel final do mesmo carrossel. Não inventar ou duplicar um slide para completar o par. Exemplo: carrossel de cinco slides = PAIR 01 (slides 1–2), PAIR 02 (slides 3–4), POST 001 (slide 5 final 4:5). O bloco POST deve indicar explicitamente que não é uma publicação adicional.
- Usar panoramas únicos 4:1 ou 8:1 somente quando o usuário pedir expressamente uma única imagem contínua de cinco/dez slides, em vez da rota por pares.

Para execução, declarar a origem 16:9 separadamente do crop 8:5 retido e aplicar o fatiador do projeto com duas saídas 1080 × 1350. Não fixar coordenadas absolutas quando a resolução real for diferente; calcular pelo raster efetivo. A geometria Guardian acima é específica desse projeto e não deve ser copiada para outra marca sem verificar o fatiador e suas safe zones.

## Datas e slugs

- Usar DATA no formato YYYY-MM-DD, sempre com uma data real planejada. Nunca deixar o placeholder literal YYYY-MM-DD em um lote final.
- Se o usuário fornecer calendário, preservar as datas e cadência. Se pedir planejamento sem datas, propor um cronograma coerente e deixar claro que são datas sugeridas. Se a data for indispensável e não houver base para planejá-la, perguntar apenas a informação necessária.
- O slug deve ser único, estável, em kebab-case, sem acentos, sem espaços e com prefixo do projeto/marca quando fizer sentido. Manter o mesmo slug nos prompts, assets, exports e registros de alt text.
- A numeração do cabeçalho deve ser sequencial dentro do lote, sem duplicatas. Não reiniciar numeração a cada arquivo quando o conjunto for contínuo, exceto quando o projeto tiver uma regra explícita.

## Regras de composição dos lotes

- Um bloco = uma unidade de geração. Um POST é uma imagem 4:5; um CARROSSEL pode ser uma geração 16:9 fatiada em dois slides, uma única geração 4:1 fatiada em cinco slides ou uma única geração 8:1 fatiada em dez slides; um PAIR é uma geração 16:9 dentro de um carrossel maior; um STORIES é uma imagem vertical 9:16.
- Para um carrossel panorâmico, incluir no mesmo prompt as instruções para a área esquerda e direita, suas copies e a continuidade visual. Não dividir o par em dois prompts independentes se o aplicativo espera uma única origem panorâmica.
- Em um lote com formatos misturados, cada peça recebe o cabeçalho correspondente e a proporção correta. Não deduzir a proporção somente pelo título.
- Separar cada bloco com o divisor exato de 60 sinais de igual. Colocar o divisor antes de cada bloco, inclusive o primeiro. Não inserir divisor dentro do prompt.
- Não colocar vários posts dentro do mesmo bloco. Não juntar vários prompts em uma única geração, mosaico, grid ou contact sheet, salvo pedido explícito.
- Manter o prompt executável em inglês, com a copy da arte preservada literalmente no idioma aprovado. Não traduzir, parafrasear ou inventar texto de campanha.
- Manter legenda, hashtags, roteiro, planejamento e instruções editoriais fora do prompt de imagem, exceto quando o usuário pedir expressamente que sejam integrados à arte.
- Não adicionar comentários, explicações ou Markdown entre os blocos que serão colados no aplicativo. Prefácios e observações ficam fora do pacote copiável.

## Alt text e CSV de acessibilidade

- Associar cada descrição alternativa ao mesmo DATA e SLUG da peça correspondente.
- Quando o aplicativo exportar CSV de acessibilidade, manter uma linha por imagem final e colunas estáveis: DATA, SLUG, FORMATO, ALT_TEXT.
- O alt text precisa descrever a imagem efetivamente gerada e a informação textual essencial que aparece nela. Antes de existir o render, pode haver rascunho, mas deve ser identificado como provisório. Finalizar/revisar depois de inspecionar a arte.
- Não inserir o alt text dentro do prompt de imagem nem na legenda, salvo solicitação explícita.
- Não inventar que um CSV foi produzido ou anexado se a ferramenta não o entregou.

## Compatibilidade entre IAs e modelos

- ChatGPT, Claude, Gemini e outros agentes devem preservar exatamente o mesmo envelope de saída. A estrutura externa não muda por causa do modelo.
- Adaptar apenas o conteúdo interno às capacidades reais da plataforma/modelo de destino. Google Flow é a interface; Nano Banana 2.1 é uma opção de modelo dentro dela. Declarar controles externos (proporção, resolução, número de saídas, referências) quando não forem instruções textuais do prompt.
- Não presumir que outro modelo suporta referências, texto nativo, negative prompt, batch ou parâmetros iguais ao Nano Banana. Consultar a documentação atual do destino quando isso afetar a execução.
- Se o usuário pedir múltiplos destinos, repetir o envelope completo para cada variante de execução necessária, com SLUG/identificador que mantenha a associação à mesma peça e diferencie o destino apenas quando o fluxo de arquivos exigir.
- O padrão não determina a direção visual. Continuar aplicando Brand Profile, Human Forge quando houver pessoas, fichas MASTER de personagens/animais, Advertising Creative, Social First Art Direction, Layered Image Prompting e Visual Quality Review de acordo com o projeto.

## Checklist antes de entregar

- [ ] Cada bloco começa com uma linha de exatamente 60 sinais de igual.
- [ ] Cabeçalho começa com POST, CARROSSEL, PAIR ou STORIES e tem numeração.
- [ ] DATA está em YYYY-MM-DD e corresponde ao plano aprovado/proposto.
- [ ] SLUG está em kebab-case, é único e consistente.
- [ ] Prompt em inglês começa com a frase de proporção correspondente.
- [ ] A resolução-fonte e o crop panorâmico não estão confundidos.
- [ ] Um bloco representa exatamente uma unidade de geração.
- [ ] Legendas e alt text não foram misturados ao prompt.
- [ ] A cópia no bloco pode ser colada diretamente no TS Flow Bridge sem editar divisores ou metadados.


## Carrosséis com mais de dois slides

Por padrão, usar PAIR 16:9 para carrosséis com mais de dois slides: cada par cobre dois slides consecutivos. A rota de origem única 4:1/8:1 é exceção e só pode ser usada quando o usuário solicitar expressamente uma única imagem panorâmica contínua. Em ambas as rotas, proteger copy, rostos, produtos, logos e CTA das linhas de corte; permitir que cenário e grafismos atravessem as emendas e validar cada slide isoladamente e em sequência. Para outras quantidades de slides, calcular a proporção-alvo e usar origem compatível ou pares PAIR 16:9. Repetir DATA e SLUG em todos os pares; cada par declara posição e slides produzidos. O primeiro slide geral é a capa; o último é o encerramento. Nunca criar mosaico ou contact sheet.


## Campanhas sazonais e coleções globais

Quando um lote vier de Natal, Ano-Novo ou outra data recorrente/comemorativa, consultar `seasonal-campaign-library/SKILL.md` e a coleção correspondente antes de materializar prompts. Os catálogos contêm conceitos e copy reutilizáveis, não substituem a direção de arte nem a transcriação de cada marca. Ler o Brand Profile do projeto e adaptar paleta/voz/protagonistas. Atualizar ano, data, horários, prazos, ofertas e links. Human Forge somente para pessoas humanas; mascotes/animais usam MASTERs próprios. Stories precisam de composição 9:16 nativa e espaço para stickers adicionados na publicação, sem simular interatividade no bitmap.
