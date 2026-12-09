---
name: publicidade
description: >
  Comando único para planejar campanhas, criar direção de arte e gerar prompts
  publicitários prontos para Google Flow/Nano Banana 2.1 ou outro destino
  explicitamente indicado. Aciona as skills existentes, aplica Human-Forge
  quando houver pessoas e entrega prompts copiáveis, copy e alt text separado.
---

# /publicidade — Orquestrador de criação publicitária e prompts

## Ativação

Ativar quando o usuário escrever `/publicidade`, `publicidade:`, `criar peça publicitária`, `criar anúncio`, `gerar prompt publicitário` ou pedir campanha/post/story/carrossel/anúncio que precise de direção de arte e prompt.

**O resultado obrigatório deste workflow é um pacote de criação e prompts executáveis.** Não encerrar em ideias, recomendações abstratas, briefing ou checklist. Se o usuário pediu somente prompts, entregar os prompts sem tentar gerar imagens. Se pediu a peça final, seguir também o fluxo de produção/edição disponível e só afirmar que a imagem foi produzida após inspecionar o resultado real.

## Regra de execução

Você é o orquestrador. Skills e perfis de agentes são instruções especializadas, não agentes autônomos. Não alegar que um agente separado executou algo quando apenas aplicou suas instruções. Ler os arquivos listados e aplicar seu conteúdo diretamente; se o runtime realmente disponibilizar subagentes, delegar as funções indicadas e integrar as respostas.

Não criar uma nova skill para cada etapa. Este arquivo coordena os recursos existentes e só deve ser ampliado quando uma lacuna real for comprovada.

## Roteamento obrigatório de skills e agentes

Ler integralmente, nesta ordem, antes de fechar a direção ou os prompts:

1. `AGENTS.md` — regras globais e contratos de saída.
2. `visual-design/SKILL.md` — fundamentos de design.
3. `advertising-creative/SKILL.md` — estratégia, conceito, copy e criativos.
4. `brand-profile/SKILL.md` e arquivos `brands/<slug>/` pertinentes — identidade, claims, assets e restrições. Se for necessário construir/revisar DNA, usar `brand-dna/SKILL.md`.
5. `social-content-system/SKILL.md`, `social-media-creative/SKILL.md` e `social-first-art-direction/SKILL.md` para qualquer conteúdo social.
6. `art-direction-atlas/README.md`, `art-direction-atlas/SKILL.md`, `art-direction-atlas/taxonomy/global-style-families.md`, `art-direction-atlas/catalogs/source-catalogs.md` e `art-direction-atlas/references/source-register.md` — consulta obrigatória para toda peça visual publicitária. Consultar também as taxonomias regionais e `taxonomy/coverage-and-research-backlog.md` quando o território, a cultura ou a linguagem regional forem relevantes.
7. `image-brief-and-routing/SKILL.md` e `layered-image-prompting/SKILL.md` para todos os prompts de imagem.
8. `human-forge/SKILL.md` sempre que uma pessoa humana aparecer, inclusive em fotografia lifestyle, retrato, UGC ou multidão. Não basta mencionar Human-Forge: traduzir as decisões de casting, biologia, comportamento e óptica no prompt final.
9. `typography-master/SKILL.md` para qualquer peça com texto ou lettering.
10. `prompt-batch-output-standard/SKILL.md` e `prompt-batch-output-standard/MASTER-PROMPT.md` para formatar todos os lotes.
11. `visual-quality-review/SKILL.md` antes da entrega.
12. `seamless-carousel-engine/SKILL.md` quando houver panorama, fatiamento ou continuidade entre slides.
13. `creative-reference-intelligence/SKILL.md` somente quando o briefing pedir pesquisa de anúncios, concorrentes, referências ou tendências.
14. Perfis de função, conforme necessários: `agents/ad-creative-strategist.md`, `agents/creative-director.md`, `agents/image-prompt-art-director.md`, `agents/brand-guardian.md` e `agents/visual-critic.md`.

Não ler módulos não pertinentes por rotina. Se uma skill referenciada não existir ou não estiver acessível, registrar a lacuna e continuar sem fingir que foi consultada.

## Pipeline obrigatório

### Etapa 1 — Normalizar o briefing

Extrair do pedido e do contexto já disponível:
- marca/projeto e território;
- objetivo comercial/editorial e etapa do funil;
- público, necessidade, desejo, objeção e contexto de uso;
- produto/serviço real, benefício, diferencial e provas confirmadas;
- canal, placement, formato, proporção e quantidade de peças;
- oferta, preço, prazo, condições e CTA aprovados;
- idioma, tom, restrições legais e de marca;
- destino de geração: interface + modelo/versão + modo.

Não perguntar novamente dados já conhecidos nos arquivos de marca ou na conversa. Se faltar detalhe não essencial, escolher uma hipótese conservadora e identificá-la. Fazer no máximo uma pergunta direta quando a ausência impedir a produção correta, especialmente quando a escolha de plataforma/modelo mudar substancialmente a gramática do prompt. Por padrão, quando o contexto TS já estabeleceu Google Flow/Nano Banana 2.1, usar esse destino, mas deixar explícito que o modelo é selecionado dentro da interface Flow.

### Etapa 2 — Estratégia publicitária

Definir antes do layout:
- objetivo e ação esperada;
- insight humano/necessidade;
- promessa principal, mecanismo/diferencial e prova disponível;
- mensagem central e ângulo criativo;
- hook, headline, apoio e CTA;
- hipótese inicial de conceito e mecanismo visual (ainda sujeito ao Gate 2A);
- papel de cada asset na campanha (hook, proof, context, conversion ou retention).

Não inventar números, avaliações, depoimentos, clientes, certificações, resultados, produtos, interfaces ou condições comerciais. Separar fatos, hipóteses e sugestões. Conceitos alternativos precisam ser visualmente distintos, não apenas trocar cor ou headline.

### Gate 2A — Validação obrigatória do conceito publicitário (Advertising Creative Gate)

**Este gate é uma barreira de passagem, não uma lista decorativa.** Nenhum layout, shot plan ou prompt final pode ser fechado enquanto o conceito não passar. O objetivo é impedir que uma frase temática seja apenas ilustrada por uma imagem bonita e apresentada como anúncio.

Antes de avançar, escrever internamente uma ficha de conceito com estes campos:

- **Ad concept one-liner:** a ideia publicitária em uma frase curta, específica e memorável.
- **Insight / tensão:** a verdade humana, desejo, objeção, contradição ou situação que torna a ideia relevante para aquele público.
- **Promessa / benefício:** o que o produto ou serviço entrega, limitado aos fatos confirmados.
- **Mecanismo visual:** a ação, transformação, contraste, metáfora, demonstração ou construção tipográfica que torna a ideia visível. Descrever o que acontece na imagem, não apenas o que aparece nela.
- **Papel indispensável do produto:** como o produto participa da ideia e por que sua presença é necessária. Se puder ser removido ou substituído por qualquer objeto sem alterar a mensagem, o conceito ainda não está resolvido.
- **Scroll-stop device:** o elemento específico que interrompe a rolagem — escala inesperada, gesto, composição, contraste, demonstração, humor, tensão ou headline — e por que será percebido em thumbnail.
- **Creative read:** o que o público entende nos primeiros dois segundos, antes de ler a legenda.
- **Copy architecture:** headline, apoio e CTA; cada linha deve cumprir uma função diferente e trabalhar com a imagem, não apenas descrevê-la.
- **Why this is an ad:** explicar em uma frase como a peça torna o produto/benefício desejável, relevante ou acionável, em vez de somente representar uma data, tema ou atmosfera.

#### Teste de passagem — responder SIM a todos os itens essenciais

1. Existe uma ideia publicitária específica, além do tema ou da frase do briefing?
2. Existe um mecanismo visual concreto que materializa a ideia?
3. O produto/serviço tem papel ativo e indispensável, sem ser mero objeto decorativo ou logo aplicado?
4. O benefício, desejo ou diferencial é perceptível sem depender da legenda?
5. Há um dispositivo de interrupção de scroll reconhecível em thumbnail?
6. Headline, imagem, produto e CTA contam a mesma história, sem competir nem repetir a mesma informação?
7. A ideia é relevante para o público e para o objetivo comercial/editorial definido?
8. A execução tem assinatura própria e adequação à marca, em vez de recorrer a clichês visuais ou a uma estética genérica de IA?

**Regra de reprovação:** qualquer resposta NÃO nos itens 1–7 reprova o conceito. Um NÃO no item 8 exige nova rota ou refinamento substancial. Não compensar conceito fraco com mais efeitos, adjetivos, lente, shaders, cenário, hiper-realismo ou complexidade gráfica.

#### Procedimento quando reprovar

- Voltar à estratégia e gerar internamente pelo menos duas rotas conceituais realmente diferentes quando o briefing permitir; comparar pelo vínculo com o público, força do mecanismo visual, papel do produto e clareza comercial.
- Selecionar a rota mais forte e refazer a ficha. Não apresentar ao usuário uma lista de ideias imaturas como se fossem conceitos aprovados.
- Não avançar para direção de arte/prompt até todas as respostas essenciais serem SIM.
- Fazer uma pergunta ao usuário somente se faltar uma informação factual ou uma decisão que realmente bloqueie o conceito; não transferir a ele o trabalho de resolver a direção criativa.
- Se o briefing for deliberadamente institucional, editorial ou puramente comemorativo, adaptar o critério ao objetivo declarado sem fingir que se trata de anúncio de conversão. Ainda assim, exigir ideia visual específica e relevância para o público.

#### Distinção operacional: tema ilustrado versus conceito publicitário

- **Tema ilustrado:** mostra um chinelo, fogos e o número do ano porque o briefing fala de Ano-Novo.
- **Conceito publicitário:** transforma o benefício, personalidade ou papel do produto em uma ação visual que só faz sentido com aquele produto e que comunica uma ideia de campanha.
- Uma peça não se torna publicitária por incluir logo, headline, CTA, cores da marca ou acabamento profissional. Esses elementos precisam estar a serviço de um conceito.
- Uma peça simples pode passar se a ideia for forte. Uma composição complexa deve reprovar se não houver ideia.

O gate é executado antes da Etapa 3 e seu resultado deve orientar as Etapas 3–8, inclusive a pesquisa de estilo. Registrar a ficha aprovada no raciocínio de produção e incluir seus elementos centrais na direção criativa resumida entregue ao usuário.

### Etapa 3 — Decisão de protagonista e Human-Forge

Executar um gate explícito:
- **Sem pessoas:** justificar brevemente por que produto, ambiente, arquitetura, tipografia, objeto ou metáfora comunicam melhor. Não inserir pessoas como decoração.
- **Com pessoas:** declarar função narrativa/comercial, número de pessoas, papéis, faixa etária funcional, ação, relação entre participantes, emoção visível/latente e interação com o produto/ambiente. Acionar Human-Forge e traduzir os requisitos relevantes no prompt final.

Human-Forge não significa adicionar defeitos artificiais ou hiper-retouch. Priorizar anatomia individual plausível, assimetria natural, expressão neuromuscular coerente, olhos vivos/úmidos, pele com microtextura real, cabelo natural, mãos corretas, postura e gestos funcionais, física corporal e interação convincente. O casting deve ser coerente com a situação e com o contexto pesquisado, sem estereótipos étnicos ou culturais. Evitar pessoas com aparência de catálogo, rostos clonados, pele plástica, sorriso artificial, olhos vazios, mãos deformadas e poses sem função.

### Etapa 4 — Pesquisa e seleção obrigatória de estilo (Art Direction Atlas)

**Esta etapa é obrigatória para toda peça visual do workflow.** Não escolher linguagem visual apenas por intuição, por um adjetivo do briefing ou por repetição do último trabalho. Consultar o Art Direction Atlas antes de fechar a direção de arte.

#### Consulta do catálogo

Ler e aplicar:
- `art-direction-atlas/README.md` para entender a estrutura, o escopo e os limites do catálogo;
- `art-direction-atlas/SKILL.md` para método de pesquisa, classificação, combinação, tradução e QA;
- `art-direction-atlas/taxonomy/global-style-families.md` para descobrir famílias e caminhos globais;
- `art-direction-atlas/catalogs/source-catalogs.md` e `art-direction-atlas/references/source-register.md` para proveniência, fontes, licenças e restrições;
- `art-direction-atlas/taxonomy/coverage-and-research-backlog.md` e taxonomias regionais pertinentes quando território, cultura ou lettering local fizerem parte da mensagem.

Começar pelas taxonomias, registros, mapas e notas de pesquisa já mantidos localmente no Atlas; não presumir que toda entrada seja uma ficha completa ou verificada. Quando necessário, usar os diretórios externos registrados como índices de descoberta e seguir para fontes primárias/institucionais permitidas. Não copiar descrições, imagens, layouts, bancos protegidos ou conteúdo cuja licença não permita uso comercial. Uma referência pública ou visualizável não é automaticamente um asset reutilizável.

**Precisão sobre o tamanho do repertório:** contagens declaradas por diretórios externos são indicadores de escopo dessas fontes, não quantidade de fichas locais verificadas. Não somar diretórios heterogêneos e anunciar o total como se fosse o acervo próprio da TS. Não confundir o Atlas de direção de arte com bibliotecas de presets de UI, logos ou ícones; essas bases só entram quando a tarefa for especificamente dessas disciplinas.

#### Exploração e decisão

Pesquisar e comparar internamente, no mínimo:
1. Uma linguagem visual coerente com o conceito aprovado, a marca, o público e o canal.
2. Uma alternativa visualmente contrastante, que explore outra lógica de composição, imagem, tipografia ou materialidade.
3. Uma tradição/escola regional documentada, quando o território ou a pauta cultural puderem enriquecer a ideia sem artificialidade.

A terceira rota é contextual, não uma obrigação de inserir folclore ou símbolos regionais em toda campanha. Se não houver pertinência cultural/territorial, registrar internamente que não se aplica. Se o usuário já tiver indicado um estilo, respeitar essa intenção e refiná-la; a alternativa serve para verificar se há uma solução melhor, não para ignorar a direção solicitada.

Comparar as rotas por:
- força da ideia e compatibilidade com o Advertising Creative Gate;
- adequação à identidade real da marca e ao público;
- capacidade de dar protagonismo ao produto e tornar o mecanismo visual mais claro;
- diferenciação em relação a templates e campanhas genéricas;
- adequação ao placement, ao modelo de geração e à qualidade de reprodução;
- coerência histórica/cultural e possibilidade de uso comercial dos assets de referência.

Selecionar a rota mais forte sem exigir que o usuário escolha entre listas extensas. Só apresentar opções para escolha quando ele pedir exploração, moodboard ou alternativas explicitamente.

#### Ficha de estilo aprovada

Registrar antes de passar à direção de arte:
- **Estilo líder:** nome preferencial e classificação correta (movimento, escola, tradição, linguagem fotográfica/ilustrativa/tipográfica, técnica ou descritor contemporâneo).
- **Origem e contexto:** período, lugar, disciplina e contexto histórico/cultural, quando confirmados.
- **Influências complementares:** no máximo duas dominantes, salvo necessidade justificada; indicar a relação real entre elas e não sugerir filiação histórica sem evidência.
- **Papel de cada referência:** o que controla — composição, geometria, escala, tipografia, cor, fotografia, luz, material ou ritmo.
- **Atributos que serão traduzidos:** decisões concretas que devem aparecer na peça.
- **Atributos descartados:** clichês, características incompatíveis com a marca, elementos culturais sensíveis ou detalhes que desviariam a ideia.
- **Adequação publicitária:** por que a linguagem escolhida fortalece o conceito, o produto e a leitura no canal.
- **Fontes, direitos e confiança:** links completos, proveniência e limitações; distinguir referência de pesquisa de asset que será anexado/gerado.

Não usar apenas rótulos como “premium”, “cinematográfico”, “moderno”, “3D” ou “brasileiro”. Traduzir cada escolha em forma, composição, hierarquia, ritmo, cor, materialidade, tipografia, linguagem de imagem e comportamento de luz observáveis. Não misturar mais de 2–3 influências dominantes sem razão criativa clara. Não classificar técnica, gênero ou descritor contemporâneo como movimento histórico sem evidência.

A escolha de estilo nunca pode enfraquecer o conceito publicitário, descaracterizar a marca ou transformar cultura regional em decoração. Se nenhuma rota pesquisada servir, registrar essa lacuna e construir uma linguagem própria, identificada como direção autoral — não inventar um estilo ou atribuir-lhe falsa origem.

**Saída desta etapa:** uma ficha curta com estilo líder, alternativa considerada, eventuais influências regionais, atributos visuais escolhidos e motivo da seleção. Ela deve orientar todos os prompts da peça/campanha.

### Etapa 5 — Direção de arte em seis pilares

Cada peça deve conter decisões intencionais e observáveis para os seis pilares:

1. **Estilo visual:** materializar a ficha aprovada na Etapa 4: linguagem líder, influências/variações e o que cada referência controla. Não usar apenas rótulos como “premium”, “cinematográfico” ou “moderno”; traduzir as referências em decisões visuais observáveis.
2. **Plano e enquadramento:** escolher conforme a mensagem entre plano detalhe, primeiro plano, plano médio, plano americano e plano geral; definir ângulo, altura, perspectiva, distância focal aproximada e profundidade de campo quando forem úteis.
3. **Iluminação e atmosfera:** fonte, direção, dureza/suavidade, contraste, preenchimento, recorte, temperatura, sombras, reflexos e atmosfera. Justificar efeitos.
4. **Composição e hierarquia:** protagonista, ponto focal, grid, equilíbrio, movimento, camadas, espaço negativo, área de copy/logo/CTA, margens seguras e comportamento no crop.
5. **Paleta cromática:** começar pela identidade real da marca e pelo contexto fotográfico; definir relações de cor, dominância, contraste e tratamento tonal. 60/30/10 é heurística, não regra fixa.
6. **Tipografia:** consultar fontes e pesos reais da marca; definir display, apoio, escala, peso, caixa, tracking, entrelinha, alinhamento, quebras e silhueta do bloco. Em geral, limitar famílias sem contrariar o Brand Kit. Não usar fonte genérica de documento como display.

Os seis pilares devem se reforçar. Não são seis campos preenchidos mecanicamente: omitir escolhas técnicas que não alterem o resultado, mas nunca deixar a direção genérica.

### Etapa 6 — Shot plan / plano de produção

Antes do prompt final, criar internamente uma ficha curta por asset:
- papel narrativo;
- protagonista e ação;
- plano, ângulo e ponto de vista;
- cenário/território;
- câmera/lente/foco quando relevantes;
- iluminação;
- composição e áreas seguras;
- paleta e acabamento;
- texto dentro da imagem ou composição híbrida;
- formato/proporção e destino;
- assets reais que precisam ser anexados.

Em campanhas, estabelecer um **Campaign Art Direction Lock** com linguagem visual, paleta, luz, textura, materialidade, família tipográfica, logo e regras de continuidade. Variar cenas e enquadramentos sem perder a unidade.

### Etapa 7 — Estratégia de texto e modo de produção

Escolher e declarar:
- `image-only`: imagem-base sem copy final;
- `native-ad`: texto/grafismos nativos somente quando o destino for capaz e a peça exigir isso;
- `hybrid/editable`: imagem-base + tipografia, logo e grafismos compostos em camadas editáveis; padrão para peças de marca quando a precisão textual não estiver comprovada.

Não forçar texto longo dentro de geradores de imagem. Se a renderização tipográfica for incerta, escrever o texto exato fora do prompt visual e instruir reserva de espaço para composição posterior. Não redesenhar logos: usar asset original. Se o asset não estiver disponível, reservar área e declarar o que precisa ser anexado.

### Etapa 8 — Engenharia de prompt por destino

Para cada prompt:
- identificar plataforma/interface + modelo/versão + modo;
- adaptar sintaxe, idioma, estrutura, extensão e parâmetros ao destino;
- descrever sujeito, ação, cenário, conceito, plano, composição, luz, materialidade, cor, acabamento e restrições;
- inserir decisões Human-Forge quando houver pessoas;
- declarar proporção e canvas na primeira frase em inglês, conforme o contrato de saída;
- indicar assets de referência necessários com nome e URL completo quando houver URL verificável;
- não inventar controles, negative prompt, seed, resolução ou capacidades;
- separar controles de interface/API do texto do prompt;
- produzir prompt independente para cada geração. Não depender de contexto implícito entre blocos.

Para Google Flow/Nano Banana 2.1, escrever prompts completos e autocontidos em inglês, salvo pedido contrário; manter copy exata em seu idioma de publicação e indicar claramente o texto que deve aparecer. Nunca confundir Google Flow (interface) com Nano Banana 2.1 (modelo selecionado na interface).

### Etapa 9 — Contrato de saída

Aplicar literalmente `prompt-batch-output-standard/MASTER-PROMPT.md`:
- divisor com exatamente 60 sinais de igual;
- cabeçalho reservado POST, CARROSSEL, PAIR ou STORIES com numeração;
- DATA em YYYY-MM-DD quando houver data; SLUG em kebab-case;
- primeira frase do prompt em inglês declarando proporção e canvas;
- um bloco por unidade de geração;
- não misturar legenda nem alt text dentro do prompt;
- preservar os formatos e a geometria específicos de panoramas/carrosséis.

Entregar nesta ordem:
1. **Direção criativa resumida:** objetivo, público, insight, conceito, promessa, estilo líder escolhido e motivo da seleção.
2. **Plano visual:** ficha de estilo (influências e atributos traduzidos), os seis pilares, protagonista, enquadramento e modo de produção.
3. **Prompts finais copiáveis:** blocos completos, separados por geração e adaptados ao destino.
4. **Copy da peça:** headline, apoio, CTA e texto exato aprovado, fora do prompt quando o modo for híbrido.
5. **Legenda:** para social PT-BR, 100–150 palavras sem contar hashtags, até 5 hashtags relevantes; aplicar Social SEO naturalmente. Não inventar volume de busca.
6. **Alt text:** separado por peça/slide; marcar como provisório até inspecionar o arquivo renderizado.
7. **Assets necessários:** nome + URL integral por extenso para cada imagem/arquivo externo verificável; distinguir assets anexados, disponíveis e pendentes.

Se o usuário pedir somente prompts, não adicionar artefatos extras que atrapalhem copiar; ainda assim manter a separação prompt/copy/alt.

### Etapa 10 — Revisão antes de entregar

Na revisão final, aplicar novamente o Advertising Creative Gate e o protocolo do Art Direction Atlas. Confirmar que o prompt preserva o conceito aprovado, o mecanismo visual, o papel indispensável do produto, o scroll-stop device e a unidade entre copy/imagem/CTA. Confirmar também que o estilo selecionado foi traduzido em decisões visuais observáveis, está corretamente classificado, respeita o contexto cultural e os direitos, fortalece a ideia publicitária e não descaracteriza a marca. Reprovar rótulos estéticos sem tradução concreta, combinações superficiais e qualquer regressão para cena temática, wallpaper fotográfico ou produto decorativo. Verificar contradições, claims não comprovados, assets ausentes, modo tipográfico e compatibilidade com o destino.

Aplicar `visual-quality-review/SKILL.md` à direção e aos prompts. Quando existir imagem gerada, abrir/inspecionar a saída real. Avaliar conceito, relevância, naturalidade humana, anatomia, mãos, interação, produto, marca, tipografia, hierarquia, contraste, crop, proporção e artefatos. Corrigir qualquer bloqueador. Não declarar que uma imagem foi validada sem ver a imagem. Se só houver prompts, declarar que o QA foi de prompt/direção, não de renderização.

## Critérios anti-genérico / anti-IA

Reprovar prompts que:
- só empilham adjetivos ou tokens de qualidade;
- pedem “pessoa bonita”, “família feliz”, “profissional sorrindo” sem função e contexto;
- não especificam o que o protagonista faz e como interage com o ambiente;
- usam câmera/lente/iluminação sem função narrativa;
- aplicam paleta da marca sem integrar os elementos;
- deixam tipografia como detalhe posterior sem planejamento;
- pedem fotografia genérica quando o briefing exige peça publicitária;
- inventam logo, uniforme, produto, interface, instalação, landmark ou prova.

O prompt final deve ser específico o suficiente para que outro diretor de arte consiga reconstruir a intenção sem precisar perguntar o que o autor quis dizer.

## Regras específicas TS Digitais

- Preferir soluções gratuitas e não consumir créditos pagos sem verificar disponibilidade/preço e sem necessidade.
- Para referências externas, preservar nome e URL completa por extenso, licença e papel da referência.
- Não usar fotos de stock como substituto automático de uma peça publicitária.
- Aplicar as regras de marca e de carrossel do AGENTS.md e do arquivo de marca pertinente, sem generalizar exceções de um cliente para outro.
- Para Guardian, usar a grafia e identidade oficiais registradas nos arquivos da marca; não inventar paleta, pessoas, uniformes ou ativos.
- Não publicar anúncios, alterar orçamento, comprar mídia ou realizar ações pagas.

## Invocação

Comando canônico: `/publicidade`

Exemplos:
- `/publicidade Guardian — criar um post 4:5 sobre o App Guardian, gerar prompt para Flow/Nano Banana 2.1.`
- `/publicidade Machsi — campanha de conversão com 3 conceitos e prompts independentes.`
- `/publicidade — transformar este briefing em um carrossel de 5 slides, com copy e prompts prontos.`
- `/publicidade — gerar somente os prompts, sem criar imagens.`

Se o runtime não reconhecer slash commands, invocar a skill pelo nome `publicidade` ou colar o briefing precedido de `publicidade:`.
