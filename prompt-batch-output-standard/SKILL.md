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
| Carrossel panorâmico de dois slides | CARROSSEL 001, CARROSSEL 002, ... |
| Parte/par de um carrossel maior | PAIR 01, PAIR 02, ... |
| Stories e peças estáticas verticais 9:16 para Stories/Reels | STORIES 001, STORIES 002, ... |

Usar CARROSSEL como padrão para uma peça panorâmica independente de dois slides. Usar PAIR somente quando o panorama é um par dentro de uma sequência maior, por exemplo, quatro pares que formam um carrossel de oito slides.

### Frases de formato obrigatórias no início do prompt

**Feed 4:5:**

"Create one finished premium advertising image as a single vertical 4:5 Instagram Feed post. Canvas: 1080 × 1350 pixels."

**Panorama de carrossel 2 slides:**

"Create one finished continuous 16:9 horizontal panorama advertising image for a 2-slide Instagram Carousel."

Depois dessa frase, declarar a resolução-fonte 16:9 usada na interface/modelo e as dimensões reais do crop/fatiador do projeto. Atenção geométrica: 2160 × 1350 não é 16:9; é uma área 8:5. Para o workflow Guardian v8, a origem de referência é 2400 × 1350 (16:9), o crop retido é 2160 × 1350 e cada metade vira um slide 1080 × 1350. Não rotular o crop 2160 × 1350 como se fosse a origem 16:9. Quando outro projeto tiver um fatiador diferente, consultar sua configuração real em vez de copiar dimensões da Guardian.

**Stories/Reels 9:16:**

"Create one finished vertical 9:16 Instagram Story image. Canvas: 1080 × 1920 pixels."

A palavra-chave STORIES é o identificador de parsing para a entrega estática vertical 9:16 de Stories e criativos verticais destinados a Reels. Não confundir capa estática com vídeo completo; adaptar o conteúdo ao tipo de mídia realmente solicitado.

## Datas e slugs

- Usar DATA no formato YYYY-MM-DD, sempre com uma data real planejada. Nunca deixar o placeholder literal YYYY-MM-DD em um lote final.
- Se o usuário fornecer calendário, preservar as datas e cadência. Se pedir planejamento sem datas, propor um cronograma coerente e deixar claro que são datas sugeridas. Se a data for indispensável e não houver base para planejá-la, perguntar apenas a informação necessária.
- O slug deve ser único, estável, em kebab-case, sem acentos, sem espaços e com prefixo do projeto/marca quando fizer sentido. Manter o mesmo slug nos prompts, assets, exports e registros de alt text.
- A numeração do cabeçalho deve ser sequencial dentro do lote, sem duplicatas. Não reiniciar numeração a cada arquivo quando o conjunto for contínuo, exceto quando o projeto tiver uma regra explícita.

## Regras de composição dos lotes

- Um bloco = uma unidade de geração. Um POST é uma imagem 4:5; um CARROSSEL/PAIR panorâmico é uma geração 16:9 que será fatiada em dois slides; um STORIES é uma imagem vertical 9:16.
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

Um carrossel longo é uma publicação editorial única composta por várias gerações PAIR. Cada bloco PAIR produz uma origem panorâmica contínua 16:9 que, depois do crop configurado no projeto, resulta em dois slides 4:5 adjacentes. Para um carrossel de 6, 8 ou 10 slides, use respectivamente 3, 4 ou 5 blocos PAIR, em sequência. Repita a mesma DATA e o mesmo SLUG em todos os pares e identifique em cada prompt a posição do par e os números dos slides gerados. Cada par tem continuidade visual interna; a sequência completa mantém linguagem de campanha e progressão narrativa entre pares. O primeiro crop esquerdo é a capa; o último crop direito é o encerramento. Siga a regra de logo, swipe e CTA definida pelo briefing/brand profile. Não gere uma única imagem contendo todos os slides nem mosaico/contact sheet.
