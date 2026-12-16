---
name: social-content-system
description: Orquestra pesquisa, estratégia editorial, copywriting, calendário, direção criativa e mensuração de conteúdo social para qualquer marca. Ativar antes de criar ou revisar calendários, pautas, Stories, carrosséis, Reels e campanhas orgânicas.
---

# Social Content System

Sistema reutilizável e independente de marca para transformar contexto de negócio e evidências de audiência em conteúdo social específico, útil, distinto e mensurável.

## Princípio central

Não começar pelo calendário nem por frases de efeito. Começar pela marca, pelos públicos, pelos problemas reais e pelas provas disponíveis. Skills e agentes especializados devem melhorar decisões editoriais; não produzir volume por volume.

## 1. Resolver o contexto da marca

Para cada marca, consultar o perfil, as diretrizes sociais, os ativos autorizados e o histórico editorial no workspace privado do cliente/projeto. Usar somente as informações aprovadas para aquela marca; não manter perfis reais de clientes nesta biblioteca pública.

Se faltar uma informação, não assumir que ela existe. Usar o que estiver confirmado, marcar hipóteses e pedir apenas o dado indispensável. Não copiar a estratégia ou a identidade de uma marca para outra.

## 2. Skills upstream obrigatórias por etapa

Os originais estão preservados no submódulo MIT upstream/social-media-skills/, fixado pelo commit do repositório principal. Consultar somente os módulos pertinentes:

| Etapa | Skill original |
|---|---|
| Público e linguagem real | upstream/social-media-skills/skills/audience-research/SKILL.md |
| Concorrentes e espaço editorial | upstream/social-media-skills/skills/competitor-analysis/SKILL.md |
| Fontes e checagem de fatos | upstream/social-media-skills/skills/content-research-and-sourcing/SKILL.md |
| Estratégia e canais | upstream/social-media-skills/skills/social-strategy/SKILL.md |
| Temas proprietários | upstream/social-media-skills/skills/content-pillars/SKILL.md |
| Cadência recorrente | upstream/social-media-skills/skills/content-calendar/SKILL.md |
| Plano de período e briefs | upstream/social-media-skills/skills/batch-content-plan/SKILL.md |
| Datas e momentos relevantes | upstream/social-media-skills/skills/seasonal-and-moment-marketing/SKILL.md |
| Conteúdo educativo | upstream/social-media-skills/skills/educational-content-and-how-to/SKILL.md |
| Prompt visual social | upstream/social-media-skills/skills/image-prompt/SKILL.md e layered-image-prompting/SKILL.md |
| Narrativa base | upstream/social-media-skills/skills/storytelling-and-narrative/SKILL.md |
| Pesquisa de histórias, ângulos editoriais e progressão narrativa | editorial-story-engine/SKILL.md |
| Hooks | upstream/social-media-skills/skills/hook-writer/SKILL.md |
| Legendas | upstream/social-media-skills/skills/caption-writer/SKILL.md |
| Carrosséis | upstream/social-media-skills/skills/carousel-writer/SKILL.md |
| Stories | upstream/social-media-skills/skills/story-writer/SKILL.md |

Complementos do submódulo upstream/marketing-skills-corey/: skills/content-strategy/SKILL.md, skills/customer-research/SKILL.md, skills/copywriting/SKILL.md e skills/social/SKILL.md. Usar como segunda opinião para estratégia/copy, não como substituto do brief da marca ou das skills específicas de formato.

Não carregar todos os módulos em todas as tarefas. Abrir os arquivos exatos da etapa que está sendo executada. Em clone novo, inicializar com git submodule update --init --recursive.

## 3. Ordem de trabalho

### A. Pesquisa
O agente social-intelligence-researcher.md pesquisa audiência, perguntas, objeções, linguagem, concorrentes e fontes. Deve consultar `editorial-story-engine/SKILL.md` para transformar sinais e fatos em oportunidades narrativas: sujeito, acontecimento/decisão, tensão, consequência, relevância para o público e relação legítima com a expertise da marca.

**Radar de tendências opcional:** quando fizer sentido para o nicho, consultar fontes públicas de sinais editoriais, incluindo o radar e as categorias do BrandsDecoded Trends (`https://trends.brandsdecoded.com.br/trends.html`), a pesquisa (`https://trends.brandsdecoded.com.br/pesquisa.html`), o ranking de temas (`https://trends.brandsdecoded.com.br/temas.html`) e o Mapa da Cultura (`https://trends.brandsdecoded.com.br/mapa-cultura.php`). Usar esses ambientes somente para descobrir assuntos e possíveis conexões. Não presumir que estejam sempre disponíveis, que cada tendência seja relevante ou que o ranking represente demanda do público. Abrir a matéria/fonte original, validar o fato, conferir a data do acontecimento e a data de publicação, buscar confirmação primária quando possível e registrar limitações. Se um dado ou briefing não carregar, não inventar nem completar por suposição.

Saída: evidências, lacunas e oportunidades — com URLs, datas e nível de confiança. Fontes públicas apenas; nunca contornar acesso ou usar dados pessoais/sensíveis para segmentação.

### B. Estratégia
O agente social-content-strategist.md define objetivo primário de negócio, públicos/decisores, posicionamento editorial, pilares (temas, não formatos), mix de intenção, canais e cadência compatível com capacidade.

### C. Pautas e calendário
Selecionar pautas que respondam a uma tensão, pergunta ou tarefa concreta de um público. Sinais vindos de Trends, rankings ou redes são candidatos, não pautas aprovadas: só avançam quando existe uma história verificável, uma conexão real com a audiência e um payoff claro. Antes de aprovar um tema amplo, encontrar um fato, personagem, decisão, mudança, pergunta recorrente ou situação concreta que sustente uma história. Aplicar `editorial-story-engine/SKILL.md` para escolher a rota narrativa e testar a relevância; rejeitar pautas sem evidência ou payoff claro. Alternar públicos, etapas de decisão, pilares, formatos e profundidade. Datas comemorativas só entram se houver aderência real e legitimidade. Cada item recebe um brief completo usando templates/social-post-brief.md.

### D. Copy
O agente social-copywriter.md consulta `editorial-story-engine/SKILL.md` antes de escrever: gera hooks por mecanismos realmente diferentes, escolhe o melhor conforme público e evidência, constrói progressão narrativa com tensão e payoff, escreve todos os textos por frame/slide e a legenda, adapta o CTA à intenção e remove frases genéricas/automatizadas. A copy deve ser específica, natural, verificável e impossível de confundir com uma legenda genérica de qualquer concorrente.

**Padrão obrigatório de legenda + Social SEO (PT-BR):** toda entrega que acompanha uma peça social deve incluir legenda completa entre 100 e 150 palavras, sem contar hashtags, e até cinco hashtags relevantes (zero também é válido quando nenhuma acrescenta valor). O termo principal de busca deve aparecer cedo e naturalmente; usar variações semânticas, serviço/produto, público e localização apenas quando forem pertinentes. Não repetir palavras-chave mecanicamente nem afirmar que um termo tem alto volume sem pesquisa que demonstre isso. Adaptar a extensão somente quando o canal tiver limite rígido de caracteres ou o briefing pedir outro tamanho; documentar a exceção.

**Alt text obrigatório para conteúdo visual:** entregar um texto alternativo individual para cada imagem/slide sempre que a plataforma aceitar. Descrever os elementos realmente visíveis e incluir o texto essencial incorporado na arte quando necessário. Acessibilidade é a finalidade principal; palavras-chave só entram quando fizerem sentido na descrição. Alt texts criados antes de receber/inspecionar as artes finais devem ser marcados como provisórios e revistos contra cada render antes da publicação. Para imagens complexas ou carrosséis com mais informação do que cabe no alt text, considerar uma descrição longa complementar separada.

**Formato obrigatório dos prompts de imagem:** quando a peça for um carrossel, entregar todos os prompts dos slides dentro de um único bloco de texto copiável, com separadores e identificação `SLIDE 01`, `SLIDE 02` etc. Explicitar que devem ser geradas imagens independentes, não uma colagem/prancha única. Em Stories ou posts avulsos, manter um prompt por imagem quando isso facilitar a geração individual.

**Continuidade espacial entre slides:** ativar seamless-carousel-engine/SKILL.md. Se o usuário escolher Google Flow/Nano Banana, gerar uma única imagem panorâmica diretamente no Flow, calcular proporção e percentuais de cada painel e depois fatiar a fonte exportada. Para cinco slides 4:5, usar 4:1 e cinco regiões de 20%. O master SVG/HTML fica como fallback. Nunca gerar imagens separadas e alegar continuidade espacial.

### E.1 Campaign Art Direction Lock — carrossel de marca

**Acabamento universal obrigatório para todos os clientes:** em todo carrossel com dois ou mais slides, a capa inclui um botão/pill “Arraste para o lado →” (PT-BR; localizar a frase para outros idiomas) e o logo oficial do cliente. O último slide também inclui o logo oficial. Usar o arquivo original do logo como asset/referência; jamais redesenhar, reescrever, distorcer ou recolorir. Se a IA não o reproduzir com fidelidade, aplicar o arquivo original em pós-produção. O botão deve ser legível e discreto, subordinado à headline. Só omitir mediante instrução expressa ou restrição documentada da marca.

Para uma campanha com vários slides e várias gerações de imagem, definir uma única direção de arte-mestre antes de gerar qualquer prompt. Não converter variedade narrativa em variedade de estilos.

- Repetir em todos os prompts a mesma linguagem fotográfica/CGI, sistema de luz, tratamento tonal, paleta, materialidade, contraste, textura, gradação e identidade.
- Variar assunto, ação, local, plano, ângulo, distância de câmera, escala e ritmo da composição. Não trocar de fotografia para blueprint, colagem, brutalismo, 3D de produto ou macro industrial de um slide para outro sem solicitação explícita.
- Em panoramas de duas páginas, os dois recortes devem pertencer à mesma cena contínua e à mesma direção de arte. Não dividir a imagem em duas estéticas.
- Criar uma matriz de slides com função narrativa, protagonista, ação, contexto, enquadramento, composição, área de copy e continuidade de emenda.
- Fixar um sistema tipográfico global: mesma família ou pairing, mesmos papéis, pesos, escala, tracking, leading, cores e tratamentos em todo o carrossel. Não deixar cada prompt inventar uma fonte.
- Escolher o modo conforme o briefing: se o usuário pede uma peça publicitária pronta, gerar com a copy literal dentro da arte (`native-ad`) e com o sistema de cores/shaders da marca; se pede imagem-base, usar `image-only`; se texto exato ou consistência tipográfica falharem, corrigir apenas a tipografia em camada editável (`hybrid/editable`). Não entregar fotografia sem copy quando o pedido for anúncio completo. Em séries, repetir tipografia, shaders e hierarquia visual em todos os prompts.
- Usar Human Forge para qualquer pessoa ou personagem humano: human-forge/SKILL.md, personagem e imagem MASTER aprovados quando existirem. Não escolher um rosto genérico aleatório nem presumir consistência só pela descrição textual.
- Rejeitar capa ou slide que pareça documento, ficha técnica, peça de metalúrgica, mockup industrial ou estudo abstrato sem relação direta com o serviço e o público.
### E. Prompt de imagem e direção tipográfica

Quando uma pauta precisar de imagem gerada, consultar layered-image-prompting/SKILL.md (padrão universal), image-brief-and-routing/SKILL.md e o agente agents/image-prompt-art-director.md. A direção deve cobrir, conforme a imagem exigir: conceito e protagonista visual; câmera, enquadramento, perspectiva e foco; desenho de luz; materialidade/texturas; cor e acabamento; composição; tipografia/copy e camadas gráficas. Não usar adjetivos vagos como substituto de direção concreta e não forçar parâmetros técnicos/efeitos que não ajudem.

**Prompts separados por modelo/plataforma — obrigatório:** identificar os destinos solicitados (interface, modelo/versão e modo de geração). Se houver mais de um, criar um adapter independente para cada um, consultando a documentação atual e adaptando estrutura, linguagem, nível de detalhe, referência, texto nativo, parâmetros de imagem e batch. Não reutilizar um prompt universal com apenas o nome trocado. Se o destino não estiver claro no briefing/contexto e isso alterar o resultado, perguntar qual será usado; não gerar versões para ferramentas não solicitadas.

Para séries e carrosséis, planejar antes uma matriz slide a slide com função narrativa, ponto focal, tipo de plano, linguagem visual, composição e variação em relação aos demais. Manter a identidade comum sem repetir mecanicamente o mesmo layout. Incluir a copy aprovada no prompt quando o usuário pedir texto dentro da imagem; escolher native/editable/hybrid com base no modelo. Em carrosséis, criar um bloco copiável separado para cada plataforma/modelo; dentro de cada bloco, um prompt autossuficiente por slide, com arquivos independentes. Informar os controles externos de proporção/resolução/quantidade quando forem campos da interface, não texto do prompt.
### E. Direção visual
Executar visual-design/SKILL.md, social-media-creative/SKILL.md, social-first-art-direction/SKILL.md e typography-master/SKILL.md quando houver texto visual. Para carrosséis, seguir carousel-writer. Para Stories, seguir story-writer. Preservar o Brand Profile da marca. Produzir previews reais e revisar com visual-quality-review/SKILL.md e agents/visual-critic.md.

### F. Mensuração
O agente social-performance-analyst.md compara conteúdo com métricas equivalentes, identifica padrões e propõe experimentos. Não atribuir vendas ou leads sem evidência de origem. Métricas ausentes não podem ser inventadas.

## 4. Definition of Done de cada pauta

Uma pauta só está pronta para produção quando contém:

- Público exato e situação reconhecível.
- Objetivo de negócio ou comportamento esperado.
- Insight, pergunta ou problema específico.
- Ângulo editorial distinto e razão para o público se importar.
- Formato recomendado e justificativa.
- Hook/headline e promessa que o conteúdo efetivamente entrega.
- Estrutura completa de slides/frames ou roteiro.
- Legenda pronta com Social SEO, 100–150 palavras em PT-BR (hashtags fora da contagem), até 5 hashtags relevantes e um CTA único; registrar exceção quando limite de plataforma exigir menos.
- Alt text individual para cada imagem/slide, revisado contra os renders finais; marcar rascunhos como provisórios.
- Fontes e claims que precisam de validação, quando aplicável.
- Direção visual e requisitos de assets.
- Status de revisão editorial, factual e visual.

Não entregar apenas títulos de pauta, temas amplos ou frases soltas como se fossem conteúdo pronto.

## 5. Regras de qualidade de copy

- Usar português brasileiro natural e vocabulário do público.
- Uma ideia principal por peça; cada slide/frame avança a narrativa.
- Evitar clichês de IA, slogans vazios, perguntas retóricas em série e fórmulas repetidas.
- Evitar estruturas artificiais como “não é X, é Y” e listas de negações.
- Não usar medo, urgência artificial ou clickbait como substituto de informação.
- Não inventar depoimentos, estatísticas, resultados, credenciais, garantias ou comparações.
- Escrever primeiro para a pessoa e seu contexto; mencionar o serviço apenas quando ele for uma solução pertinente.
- Um CTA específico, proporcional à etapa de decisão.
- Incluir o termo principal de busca cedo e de forma natural, além de variações semânticas pertinentes; nunca fazer keyword stuffing.
- Contar 100–150 palavras na legenda sem hashtags e limitar hashtags a cinco.
- Criar alt text por imagem/slide, factual, acessível e conferido contra o arquivo final.

## 6. Regras para calendário

- Distinguir pilares (assuntos que a marca pode possuir), intenções (educar, conectar, provar, converter), formatos e campanhas.
- Não criar uma grade de datas sem tese editorial.
- Variar ângulos, estruturas, ritmo e composição — não apenas trocar a headline do mesmo template.
- Balancear valor, relacionamento, prova e conversão; não transformar o perfil em catálogo.
- Não inventar “melhores horários”; usar dados da conta quando existirem.
- Registrar pauta, versão da copy, asset, status, data planejada, URL publicada e métricas em histórico versionado.

## 7. Multi-marca e reutilização

Este sistema é neutro de marca. Reutilizar o mesmo processo em qualquer cliente, substituindo somente:
- <slug> e arquivos de marca;
- públicos, serviços, região e provas;
- metas, restrições e canais autorizados;
- exemplos, fontes e linguagem real.

Nunca adicionar informação real de um cliente aos agentes genéricos. Conhecimento específico deve permanecer no workspace privado daquele cliente/projeto.

## 8. Aprovação e publicação

Planejar, redigir e preparar arquivos não concede autorização para publicar/agendar. Solicitar aprovação expressa antes de qualquer publicação, agendamento, impulsionamento ou gasto.

## Transcriação regional PT-BR

Quando o briefing pedir sotaque escrito, regionalismo, adaptação estadual ou versões por praça, consultar copy-transcreation-br/SKILL.md nesta biblioteca de skills e carregar apenas a referência estadual necessária. Esta skill social continua responsável por estratégia, pauta, canal e formato; a camada regional só ajusta linguagem, cadência e referências culturais justificadas por evidência. Não reproduzir sotaque foneticamente nem duplicar o processo de hooks.


## Biblioteca sazonal global

Para Natal, Ano-Novo, feriados, datas comemorativas e momentos recorrentes, consultar `seasonal-campaign-library/SKILL.md` antes de pautar ou escrever prompts. Usar os catálogos `seasonal-campaign-library/collections/christmas/` e `seasonal-campaign-library/collections/new-year/` como primeiras coleções globais. Cada marca pode aproveitar o mesmo conceito com versões sazonal clássica, brand-led, híbrida, minimalista ou premium, desde que o Brand Profile autorize a paleta e o tom. Não compartilhar facts, produtos, claims, personagens, pessoas, assets ou restrições entre projetos. Feed e Stories são saídas independentes (4:5 e 9:16); reservar zonas para stickers nativos em Stories. Ativar Human Forge somente para pessoas humanas e usar MASTERs próprios para mascotes/animais.
