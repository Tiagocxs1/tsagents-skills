---
name: layered-image-prompting
description: Engenharia universal de prompts para fotografia, imagens de produto, ilustração e artes com ou sem copy. Define conceito, cinematografia, iluminação, materialidade, composição, tipografia, camadas e QA para qualquer fluxo de geração visual.
---

# Layered Image Prompting — TS Digitais

Skill universal e neutra de marca para transformar briefing, assunto e intenção visual em prompts prontos para modelos de imagem — com ou sem texto. Abrange fotografia, lifestyle, retrato, produto, arquitetura, ilustração, pôster, publicidade, conteúdo social e séries visuais. Combina conceito, direção cinematográfica, óptica, iluminação, materialidade, cor, planos espaciais, composição tipográfica, camadas gráficas e revisão de saída. Não é uma lista de efeitos obrigatórios: cada parâmetro deve ser escolhido por sua função no resultado.

## 1. Consultar as fontes corretas

Antes de escrever o prompt:

1. Ler o Brand Profile e os guias visuais da marca em brands/<slug>/.
2. Ler visual-design/SKILL.md, social-first-art-direction/SKILL.md e typography-master/SKILL.md quando a peça tiver texto.
3. Para peças gráficas completas, ler obrigatoriamente `graphic-design-layout-systems/SKILL.md` e `graphic-design-layout-systems/references/layout-archetypes.md`.
4. Ler image-brief-and-routing/SKILL.md.
5. Para redes sociais, ler o módulo upstream upstream/social-media-skills/skills/image-prompt/SKILL.md e a referência references/prompt-anatomy.md. Para carrossel, complementar com carousel-writer/references/image-prompt-pack.md.
6. Chamar o perfil agents/image-prompt-art-director.md quando houver composição complexa, texto dentro da imagem ou conjunto de peças.

O Brand Profile é a fonte de verdade para cores, serviços, provas, logo e restrições. Não inventar fonte oficial, produto, equipamento, instalação, pessoa ou claim.

## 2. Escolher como a copy será aplicada

Definir um modo por peça:

### A. Native typography — texto renderizado pelo modelo
Usar quando o pedido é gerar a arte pronta, com texto dentro da própria imagem, e o modelo escolhido oferece boa aderência tipográfica.

- Incluir a copy exata, entre aspas, no próprio prompt.
- Especificar cada bloco textual e sua função: kicker, headline, apoio, body e CTA.
- Determinar posição, alinhamento, hierarquia, escala relativa, peso, largura de linha, entrelinha e tracking.
- Informar que cada trecho deve aparecer exatamente uma vez, no idioma original, com acentos e pontuação.
- Proibir qualquer texto adicional, pseudo-letras, marcas d'água ou logos inventados.
- Não reescrever, resumir nem completar a copy aprovada.

### B. Editable typography — texto aplicado fora do gerador
Usar quando a prioridade é precisão literal, editabilidade, corpo extenso, informação legal, dados ou CTA que não pode conter erro.

- O prompt descreve a imagem e reserva regiões adequadas para os blocos de texto.
- O prompt registra a copy exata e o mapa tipográfico como instrução de layout, mas deixa explícito que os textos serão adicionados depois.
- Aplicar cada bloco como objeto editável em SVG, HTML, Figma, Canva ou Adobe.
- Não deixar o modelo inventar letras falsas como textura.

### C. Hybrid
Usar quando a headline faz parte do conceito visual, mas o apoio, detalhes, preço, telefone, CTA ou texto longo precisam ser editáveis. Dizer claramente ao modelo o que deve ser renderizado e o que deve permanecer como área reservada.

**Regra quando o usuário pede “prompt já com a copy”:** incluir sempre a copy integral no prompt. Não omitir o texto só porque a renderização final poderá ser feita em SVG. Indicar quais trechos o modelo deve desenhar e quais ficam como overlay editável.

## 3. Planejar profundidade da cena

Separar profundidade fotográfica de camadas gráficas. Não confundir planos de espaço com z-index de layout.

### Foreground — primeiro plano
Elementos próximos à câmera que podem emoldurar, conduzir o olhar ou criar escala. Especificar:
- objeto e posição no quadro;
- quanto ocupa da imagem;
- nitidez, desfoque, crop e relação com o assunto;
- se sobrepõe ou não ao sujeito principal.

Usar apenas quando acrescentar profundidade ou narrativa. Um foreground discreto é melhor do que folhas, objetos ou brilhos aleatórios. Nunca bloquear o rosto, o produto, o ponto focal ou a área de leitura.

### Midground — plano principal
É o plano de ação e foco. Definir:
- sujeito/objeto principal e ação;
- posição e escala relativa;
- orientação, pose, silhueta e interação com o ambiente;
- plano de foco e luz principal.

O midground deve carregar a informação visual que torna a imagem relevante para a mensagem.

### Background — plano de fundo
Estabelece local, contexto, clima e escala. Definir:
- ambiente e detalhes que identificam o contexto;
- distância, perspectiva e nível de detalhe;
- luz ambiente, cor e atmosfera;
- região de baixo ruído que sustentará a tipografia.

O fundo deve apoiar o assunto, com menor contraste/detalhe quando houver copy sobreposta. Não torná-lo tão desfocado que perca o contexto.

### Relação entre os planos
Descrever distâncias, escala, sobreposição, linhas de perspectiva, oclusão, profundidade de campo e continuidade de iluminação. Usar perspectiva atmosférica quando adequada. Não exigir os três planos em toda imagem: um fundo limpo ou um close tipográfico pode funcionar melhor sem foreground.

## 4. Composição e hierarquia

Antes do prompt final, decidir:

- Formato e proporção exatos do destino (feed 4:5, Stories 9:16, quadrado etc.).
- Ponto focal dominante e direção de leitura.
- Ângulo e altura de câmera; plano geral, médio, close ou detalhe.
- Distribuição de peso visual, assimetria, equilíbrio e espaço negativo.
- Área de texto e safe zones da plataforma; não colocar informação essencial nas bordas.
- Interação entre imagem e tipografia: texto pode ocupar espaço negativo, sobrepor parte da imagem ou entrar numa placa de contraste, desde que isso tenha intenção.
- Ritmo entre peças de uma série: manter paleta, contraste e tratamento coerentes, mas variar enquadramentos e composições.

Não criar uma grade de cards, molduras, badges, gradientes ou glassmorphism apenas para cumprir um checklist. Uma técnica só entra quando sustenta a mensagem.

### 4.1 Direção cinematográfica, óptica e fotografia

Para fotografias, cenas realistas, imagens de produto e publicidade, não parar em adjetivos como “cinematográfico”, “premium” ou “realista”. Traduzir a intenção em escolhas visuais observáveis, quando relevantes:

- **Ponto de vista:** altura e posição da câmera, ângulo, distância do assunto e relação do observador com a cena.
- **Enquadramento:** plano geral/médio/close/detalhe, orientação, perspectiva, linhas de fuga, regra ou quebra deliberada de eixo, espaço negativo, recorte e silhueta.
- **Lente e perspectiva:** distância focal aproximada apenas quando ajudar a controlar perspectiva, compressão, escala e distorção. Não despejar marcas e números de câmera sem finalidade.
- **Foco e profundidade:** sujeito que deve estar nítido, planos que podem desfocar, profundidade de campo coerente com a narrativa e leitura da imagem.
- **Movimento:** congelamento, rastro ou sensação de movimento quando a ação exigir; não adicionar motion blur automaticamente.
- **Luz:** declarar direção e qualidade da luz principal; considerar preenchimento, recorte/contra-luz, luz ambiente e fontes práticas da própria cena. Indicar contraste, dureza/difusão, temperatura e interação com superfícies. Usar Rembrandt, split, softbox, rim light ou outros esquemas só quando servirem ao assunto.
- **Materialidade:** descrever superfícies específicas — vidro, metal escovado, plástico, concreto, madeira, tecido, pele, água — com reflexos, rugosidade, translucidez, desgaste e microtextura plausíveis. Evitar “textura premium” sem dizer onde e como ela aparece.
- **Cor e finalização:** estabelecer relação entre sombras, meios-tons e highlights; cores quentes/frias; saturação; contraste; roll-off de altas luzes e atmosfera. Grain, halation, bloom, haze, flare, vinheta ou aberração cromática são opcionais e devem ter intensidade e função controladas.
- **Realismo físico:** manter proporções, anatomia, gravidade, perspectiva, contato e interação coerentes. Em produto, respeitar a referência disponível, dimensões e detalhes reais; não inventar marca, modelo, botões, sensores ou interfaces.
- **Direção de arte:** definir o elemento visual distintivo que dá personalidade à peça — ação, metáfora, escala, recorte, cor, silhueta ou contraste — em vez de acumular efeitos.

Não é obrigatório especificar todos os itens em toda imagem. Uma still life minimalista pode dispensar lente precisa; uma imagem vetorial não precisa de parâmetros de sensor; um fundo abstrato pode não ter assunto humano. A regra é escolher os controles que mudam materialmente o resultado e descrevê-los de modo concreto.

### 4.2 Referências visuais e variedade entre peças

Quando houver uma ou mais referências:
- Identificar o que cada referência controla: conceito, enquadramento, escala, iluminação, paleta, material, tipografia, ritmo ou acabamento.
- Extrair princípios específicos sem copiar automaticamente a peça inteira, seu texto, logo, personagens ou elementos protegidos.
- Não tratar várias referências diferentes como uma mistura indiscriminada; atribuir a cada uma uma função.
- Dizer explicitamente o que deve permanecer e o que deve mudar.

Em séries, campanhas e carrosséis, montar antes uma pequena matriz visual por peça/slide: papel narrativo, assunto focal, tipo de plano, ângulo, linguagem fotográfica, estrutura de composição, tratamento de luz/cor e papel da tipografia. Manter um sistema reconhecível de marca, mas variar enquadramento, escala, ponto focal, recorte e ritmo. Não repetir automaticamente “texto à esquerda + foto à direita”, nem reutilizar a mesma fachada/cena em todas as telas. A repetição só é válida quando intencional e funcional.

### 4.3 Composição gráfica integrada

Quando a imagem for uma peça publicitária completa, definir a relação entre fotografia e grafismos: linhas, molduras, contornos, faixas, placas, selos, divisores, máscaras, tipografia ou áreas de logo. Especificar posição, espessura, escala, contraste e função. Usar poucos elementos com propósito; não aplicar estética HUD, neon, glassmorphism, badges ou rodapés tecnológicos por padrão.

## 4.4 Peça gráfica completa — layout antes da imagem

Quando a saída for post, anúncio, flyer, cartaz, convite, capa ou outro layout diagramado, não converter automaticamente o briefing em uma cena ilustrada. Aplicar `graphic-design-layout-systems/SKILL.md` antes de finalizar o prompt.

O prompt deve traduzir uma arquitetura gráfica real:
- nomear a estrutura principal e descrever sua geometria;
- indicar a posição e a escala aproximada da headline, imagem/objeto, apoio, elementos decorativos e assinatura;
- definir grid, margens, alinhamentos, zonas seguras e relação entre os blocos;
- desenhar quebras de linha e relações tipográficas, não apenas pedir "fonte elegante";
- especificar como a fotografia, o 3D, o lettering e os grafismos se sobrepõem ou se integram;
- indicar crops intencionais, sangrias, clear space do logo e o que precisa permanecer inteiro;
- definir o caminho de produção quando o gerador não conseguir preservar texto, fonte ou geometria.

Para referências, aplicar deconstruction: observar a imagem, registrar composição e texto visível (OCR quando disponível), separar padrões reutilizáveis de escolhas isoladas e traduzir princípios em uma peça original. Nunca copiar o template inteiro.

**Gate:** uma descrição de objeto/cena + headline genérica + logo no rodapé não atende ao pedido de design gráfico profissional, salvo quando esse layout minimalista tiver sido escolhido deliberadamente e estiver bem executado.

## 5. Direção tipográfica

Para cada bloco, documentar:

| Papel | O que especificar |
|---|---|
| Kicker/eyebrow | Pequeno, função contextual, caixa e tracking |
| Headline | Família de display, peso, escala, largura, alinhamento, quebras de linha e leading |
| Subheadline | Relação de tamanho com a headline, largura e espaçamento |
| Body | Família de apoio, corpo, largura de coluna, leading, contraste e número de linhas |
| CTA | Peso, cor, contraste, formato e distância dos outros elementos |
| Logo/assinatura | Área reservada para inserir o arquivo oficial; não pedir ao modelo para redesenhar |

### Regras
- Usar no máximo duas famílias tipográficas por peça, salvo justificativa.
- Se a fonte oficial não estiver no Brand Profile, definir somente uma categoria tipográfica (ex.: grotesca condensada, sans geométrica, serif editorial) e marcar a escolha como direção provisória.
- Especificar peso e personalidade, não apenas “fonte bonita”.
- Desenhar quebras de linha intencionais; não permitir quebra automática arbitrária.
- Descrever contraste, tracking, leading e largura de bloco conforme o papel do texto.
- Não usar stretching horizontal/vertical de glifos.
- Não fazer o texto competir com a ação principal ou com o rosto/produto.
- Não aplicar gradiente em toda headline por padrão; contraste simples costuma ser mais legível.
- Não diminuir a tipografia para forçar conteúdo demais em um slide. Encurtar a copy somente com autorização ou dividir a informação em mais telas.

## 6. Camadas gráficas e ordem de composição

Quando a imagem precisar ser uma arte completa, explicitar a relação das camadas gráficas, além dos planos fotográficos:

1. Base de cor/ambiente.
2. Background da cena.
3. Midground — assunto principal.
4. Foreground — moldura/objeto próximo, se usado.
5. Tratamento atmosférico, luz, sombra e textura, apenas se justificável.
6. Máscara, placa de contraste ou área de suporte tipográfico, se necessária.
7. Kicker, headline, apoio, body e CTA, em ordem de leitura.
8. Área reservada para logo oficial inserido manualmente.

O modelo pode renderizar essas camadas como uma única imagem. Se o usuário precisar de edição independente, entregar também a especificação para reconstruir a tipografia e os elementos gráficos em SVG/Figma/Canva.

## 7. Anatomia do prompt final

Usar os campos abaixo como plano de construção. O prompt final pode ser escrito como prosa natural ou blocos curtos, conforme o gerador:

- Purpose & format: finalidade, canal, proporção e área segura.
- Visual concept: conceito visual em uma frase.
- Camera & framing: ângulo, distância, lente aproximada e enquadramento.
- Foreground: elemento próximo, posição, foco e função; ou “sem foreground deliberado”.
- Midground: sujeito principal, ação, posição, escala e foco.
- Background: ambiente, profundidade, luz ambiente e espaço negativo.
- Lighting & palette: direção da luz, contraste, cores oficiais e restrições.
- Typography: família/categoria, peso, hierarquia, escala, alinhamento, leading, tracking, quebras e posicionamento.
- Exact copy: cada bloco literal entre aspas, com instrução “render exactly, once”.
- Graphic layers: overlays, shapes, masks e logo placeholder.
- Target adapter: plataforma/interface, modelo/versão, modo de geração/edição e documentação consultada.
- External controls: proporção, resolução, batch, referências e campos dedicados que devem ser configurados fora do prompt.
- Constraints: itens proibidos, claims, assets e marca.

Usar inglês para descrever a cena se isso ajudar o modelo escolhido, mas preservar a copy em seu idioma original, literalmente e entre aspas. Não traduzir frases da arte.

## 8. Pacotes de prompts

### Carrossel
- Entregar um prompt autossuficiente por slide.
- Todos os prompts do carrossel devem ficar em um único bloco de texto copiável, identificados por SLIDE 01, SLIDE 02 etc.
- Declarar no topo do bloco: gerar arquivos de imagem independentes; não criar colagem, grid, storyboard ou mosaico.
- Repetir as regras de estilo e marca necessárias em cada prompt, porque cada geração pode ocorrer sem o contexto anterior.
- Se uma imagem de referência for usada, explicar o que ela controla (estilo, cenário, personagem, material) e o que deve variar.
- Não repetir a mesma composição em todos os slides; preservar sistema visual, variar enquadramento e ritmo.

### Stories
- Um prompt completo por frame, normalmente 9:16.
- Reservar safe zones de interface.
- Incluir a copy exata do frame.
- Polls, quizzes, link stickers e outros stickers nativos devem ser identificados como elementos a inserir na plataforma, não falsificados dentro da imagem.

### Post único / anúncio
- Um prompt autossuficiente com copy, hierarquia, CTA e área do logo.
- Variar direção visual de acordo com a mensagem, não usar template automático.
- Confirmar preço, condições e claims antes de incluí-los.

## 8.1 Continuidade espacial entre slides

Quando um elemento visual precisar atravessar a emenda entre páginas, consultar seamless-carousel-engine/SKILL.md antes de escrever os prompts.

- Diferenciar continuidade de sistema de continuidade de borda.
- Calcular a proporção total do master a partir da quantidade e dimensões das páginas; não presumir que 16:9 ou 21:9 atende a qualquer número de slides.
- Se o modelo suportar a proporção total, gerar uma única imagem panorâmica e fatiá-la. A geração ainda pode quebrar a coerência da cena nas emendas; conferir cada junção visualmente.
- Quando o destino for Google Flow/Nano Banana 2.1, preferir um único prompt panorama e uma única imagem fonte, com proporção calculada e regiões percentuais por slide; usar vector-studio/slice_panorama.py depois da exportação. Para texto vetorial, posicionamento rígido ou proporção não suportada, usar master SVG/HTML e vector-studio/seamless_carousel.py como fallback.
- Não gerar slides individuais e estimar offsets negativos em cada arquivo. Se HTML exigir deslocamento, calcular cada viewport a partir da mesma origem global.
- Em masters híbridos, incorporar a fotografia uma única vez e compor vetores/tipografia sobre o mesmo sistema de coordenadas.

## 9. Adaptar o prompt a cada modelo e plataforma — obrigatório

**Não existe um prompt universal que deva ser copiado sem alterações para todos os geradores.** O briefing visual master é a fonte comum de verdade, mas cada destino recebe uma versão de prompt própria, otimizada para seu modelo e sua interface/API.

### Identificar o destino exato

Antes de escrever o prompt de execução, identificar:
- Plataforma/interface de uso (por exemplo, Google Flow, ChatGPT Images, ComfyUI, fal.ai ou API direta).
- Modelo e, quando disponível, versão/ID exato selecionado dentro da plataforma.
- Modo de operação: geração do zero, edição com referência, variação, inpainting/outpainting ou lote.
- Formato e parâmetros que a interface aceita fora do texto do prompt.

Não confundir plataforma com modelo: Google Flow é uma interface que pode oferecer diferentes modelos; o prompt deve refletir o motor efetivamente selecionado. Se o usuário disser apenas "Flow" e não for possível determinar o modelo selecionado, não inventar. Consultar a seleção atual quando acessível ou perguntar qual modelo está ativo.

### Criar um adapter independente por destino

Para cada combinação plataforma + modelo:
1. Consultar documentação oficial atual e/ou referências confiáveis do modelo. Não presumir que recursos, sintaxe, limites ou parâmetros sejam iguais entre versões.
2. Adaptar a ordem das instruções, nível de detalhe, idioma, extensão e vocabulário ao modo como aquele modelo responde melhor.
3. Identificar suporte real a texto na imagem, idioma/acentos, uso de imagem de referência, preservação de identidade/objeto, edição localizada, proporções, resolução, batch/quantidade, seed e controles negativos.
4. Usar campos/controles dedicados da interface/API quando existirem. Não escrever no prompt parâmetros que pertencem a campos externos, nem inventar parâmetros não documentados.
5. Distinguir restrições que o modelo realmente interpreta de simples listas de "negative prompt". Se o campo negative prompt não existir ou não for suportado, converter as restrições em instruções claras no corpo do prompt.
6. Ajustar o prompt à tarefa específica: geração de imagens independentes em lote, edição de referência, variações consistentes, texto tipográfico ou imagem base sem texto.
7. Definir proporção, resolução, número de imagens e demais opções nos controles oficiais do destino quando disponíveis, documentando o que precisa ser configurado fora do prompt.
8. Fazer um pequeno teste de aderência antes de um lote grande quando houver incerteza relevante, principalmente para copy nativa, marca/produto e consistência.

### Regra de entrega multi-modelo

- Se o usuário indicar um único modelo/plataforma, entregar somente a versão otimizada para esse destino.
- Se indicar vários, entregar uma versão independente para cada combinação plataforma + modelo. Não reutilizar o mesmo texto com apenas o título trocado.
- Cada versão deve conter a mesma direção criativa e a mesma copy aprovada, mas pode mudar ordem, concisão, vocabulário, formato e instruções técnicas conforme o destino.
- Em carrosséis, dentro de cada versão de plataforma/modelo, agrupar todos os slides em um único bloco copiável; não misturar modelos diferentes no mesmo bloco. Cada slide continua sendo uma imagem independente.
- Identificar cada seção com o nome da plataforma, o modelo e, quando conhecido, sua versão/ID.
- Incluir uma nota curta de parâmetros externos que precisam ser selecionados na interface/API (proporção, tamanho, quantidade, referência, modo de edição ou batch).
- Se um modelo não suportar uma exigência crítica — por exemplo, texto longo exato — indicar a limitação e adaptar para hybrid/editable typography em vez de fingir suporte equivalente.

### Quando o destino não foi informado

Primeiro usar o destino explicitamente solicitado ou já estabelecido no contexto da tarefa. Caso continue ambíguo e a diferença altere materialmente o prompt, fazer uma única pergunta objetiva sobre a plataforma/modelo alvo. Não gerar versões para dezenas de plataformas por padrão e não entregar um único prompt genérico como se fosse otimizado para todas.

### Briefing master versus prompt de execução

Manter internamente um briefing master neutro com conceito, sujeito, enquadramento, iluminação, materiais, paleta, copy, camadas e restrições. Não entregar esse briefing como se fosse o prompt final multiuso. Derivar dele os adapters específicos de execução. Assim, a campanha permanece consistente, sem forçar a mesma gramática em modelos diferentes.

## 10. Roteamento do gerador

- Verificar ferramentas já disponíveis e o registro docs/visual-tool-registry.md.
- Para texto dentro da imagem, preferir modelos com capacidade demonstrada de composição tipográfica e texto no idioma desejado; fazer teste pequeno antes de lote.
- O skill upstream image-prompt oferece o roteamento entre ferramentas text-first e image-first. Consultar suas instruções atuais em vez de assumir uma vencedora universal.
- mcp-image tem uma skill de prompt independente de seu servidor, mas o MCP de geração exige chave de API de um provedor externo. Não instalar nem chamar o servidor sem validar credenciais, preços, Node e custo do modelo.
- Midjourney MCPs de terceiros não devem ser usados como integração automatizada: verificar API oficial e termos do serviço antes de qualquer sugestão.

## 11. QA obrigatório do resultado

Após gerar:
1. Conferir cada palavra, acento, pontuação e repetição da copy.
2. Conferir tipografia, tamanho, hierarquia, contraste, alinhamento e quebras.
3. Conferir foreground, midground e background: profundidade coerente, foco e ausência de oclusões ruins.
4. Conferir que a imagem não inventou logo, equipamento, interface, uniforme, certificação ou dado.
5. Conferir formato, safe zones, cortes e legibilidade em tamanho real/mobile.
6. Se o texto estiver errado ou ilegível, não declarar aprovado. Corrigir com geração orientada ou reconstruir os blocos como texto vetorial/editável.
7. Para peças finais com texto comercial exato, preferir master editável em SVG/Figma/Canva mesmo que a geração inicial já traga a copy.

### Gate adicional de direção visual

Antes de aprovar o prompt e a imagem, verificar:
- O conceito visual traduz uma ideia específica ou é apenas uma cena genérica?
- O ponto focal é dominante e tem escala suficiente?
- Enquadramento, perspectiva, lente aproximada e profundidade de campo são coerentes com a intenção?
- A iluminação tem direção, lógica, contraste e continuidade entre os planos?
- Materiais e superfícies possuem textura/reflexos plausíveis, sem aspecto plástico genérico?
- O tratamento de cor e os efeitos têm intenção e não mascaram o assunto?
- A fotografia tem uma assinatura visual própria, sem sacrificar naturalidade?
- Em série, a composição deste item é distinta das demais sem perder a unidade da campanha?
- A referência foi usada apenas nos aspectos autorizados e indicados?
- O produto, pessoa, local, dispositivo e marca foram representados com fidelidade ao material fornecido?

Rejeitar prompts que só acumulam adjetivos ou parâmetros de câmera sem uma decisão visual clara. Preferir menos instruções, mas específicas e verificáveis.

## 12. Multi-marca

Esta skill não contém paleta, fontes, serviços ou tom de uma marca específica. Sempre recebe esses dados de brands/<slug>/. Não transportar identidade, cenários ou equipamentos de um cliente para outro.

## Referências e proveniência

- upstream/social-media-skills/skills/image-prompt/ — MIT; briefing visual social, prompt anatomy, negative space e roteamento.
- upstream/social-media-skills/skills/carousel-writer/references/image-prompt-pack.md — MIT; prompts coordenados por slide e consistência de série.
- shinpr/mcp-image/skills/image-generation/SKILL.md — MIT; prompt natural em Subject/Context/Style, relações foreground/midground/background e texto literal. Adaptado para o fluxo TS; o servidor MCP externo não é requisito.
- Fei2-Labs/skill-genie/skills/image-prompt-engineer/SKILL.md — MIT; consultado como referência comparativa para estrutura, câmera e constraints; não copiado como skill canônica por seu foco em parâmetros específicos de Midjourney.


## 13. Aprendizado a partir de prompts e recursos de portfólio

Quando a pesquisa trouxer um projeto de Behance ou outro portfólio com seções de **AI Generative Resources**, **Image Generative Prompt** ou processo de produção:

1. Identificar quais peças são imagens finais, quais são recursos intermediários e quais são prompts, quando os rótulos e conteúdos estiverem legíveis.
2. Comparar instrução e resultado apenas quando ambos estiverem disponíveis. Não inventar texto de prompt a partir da imagem final.
3. Extrair o que é reutilizável: ordem das instruções, definição do protagonista, ação, mecanismo visual, relações espaciais, materialidade, luz, copy-space, restrições e controles externos.
4. Separar elementos fixos da campanha (paleta, acabamento, luz, identidade do produto) dos elementos variáveis de cada peça (conceito, pose, ângulo, cenário, ação e enquadramento).
5. Produzir um prompt original usando placeholders e instruções verificáveis. Não copiar frases, assinatura visual, personagem, layout distintivo ou campanha de terceiros.
6. Registrar a fonte e classificar cada conclusão como observada, inferida ou desconhecida.

Consultar creative-art-direction/references/ai-advertising-prompt-patterns.md como apoio para transformar a análise em estrutura de prompt. Quando houver pessoas, acionar Human Forge; quando a cena for fotográfica, TS Photography Director; quando houver contexto regional, Global Cultural Intelligence.

**Regra de honestidade:** uma seção que anuncia recursos generativos comprova que o projeto compartilha material de processo, mas não comprova que cada arte foi produzida integralmente por IA, nem revela por si só o modelo, a versão, o prompt completo ou o fluxo de pós-produção.
