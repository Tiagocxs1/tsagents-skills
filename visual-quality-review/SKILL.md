---
name: visual-quality-review
description: Revisão visual independente de artes, anúncios, posts, imagens, SVG, HTML/CSS, JSON, vetores, apresentações e motion antes da entrega.
---

# Visual Quality Review

Aplicar depois da primeira versão e antes da entrega. Atuar como diretor de arte e revisor técnico, procurando problemas concretos.

## 1. Abrir a saída real
- Inspecionar a renderização, screenshot, preview ou export final.
- Não aprovar apenas pela leitura do código ou por retorno de sucesso da ferramenta.
- Conferir versão e formato exatos da entrega.
- Em peças responsivas, testar o tamanho-alvo e uma viewport menor.
- Em carrosséis, revisar todos os slides, não apenas a capa.

### Evidência examinada, não apenas gerada
- Abrir cada screenshot/renderização em tamanho suficiente e examiná-la diretamente com visão multimodal. Descrever defeitos concretos encontrados; não inferir qualidade a partir do JSX/CSS, do DOM, dos metadados ou do sucesso do build.
- Para websites/interfaces, inspecionar desktop e mobile e tablet quando aplicável; revisar a página inteira quando a mudança afetar mais que a primeira dobra. Para motion, revisar quadros/estados de início, meio e fim, rolagem para frente e para trás e reduced motion.
- Para qualquer saída com texto visível, conferir o texto realmente renderizado contra a versão aprovada, caractere por caractere nos elementos críticos (headline, CTA, preço, número, URL, nome e data). Em páginas web, cruzar screenshot com DOM e árvore de acessibilidade.
- Usar OCR como conferência auxiliar independente quando o texto estiver rasterizado/embutido na imagem ou quando a extração visual do conteúdo precisar de confirmação, sempre que houver ferramenta adequada. OCR não substitui a inspeção visual; erros de OCR devem ser conferidos contra a imagem original. Se não houver ferramenta OCR adequada, registrar `NOT_VERIFIED` e usar outra fonte independente sem fingir que OCR foi executado.
- Se a captura não puder ser aberta ou examinada, registrar `NOT_VERIFIED`; screenshot existente, HTML correto, HTTP 200 ou build bem-sucedido não autorizam aprovação.
- Depois de corrigir, reabrir e inspecionar novas capturas da mesma versão/commit que será entregue. Não reutilizar a avaliação de uma prévia anterior.

## 2. Rubrica de 0 a 5
1. Conceito: relevância, originalidade e adequação ao objetivo.
2. Hierarquia: leitura natural entre mensagem principal, apoio e CTA.
3. Tipografia: escolha, escala, peso, entrelinha, quebra e legibilidade.
4. Composição: grid, alinhamento, margens, ritmo e espaço negativo.
5. Cor: contraste, paleta, função e consistência.
6. Imagem: resolução, recorte, luz, integridade e licença.
7. Marca: logo, cores, fontes e voz corretos.
8. Texto: grafia, nomes, números, URLs, preço, data e pontuação exatos.
9. Canal: proporção, safe zones, cortes e especificações.
10. Técnica: export, transparência, fontes, SVG, HTML, JSON e links.

Corrigir qualquer nota abaixo de 4 nos itens essenciais antes de entregar.

## Gate específico — design gráfico profissional

Quando a entrega for uma peça diagramada, aplicar `graphic-design-layout-systems/SKILL.md` e avaliar a arte como composição gráfica, além da qualidade do asset gerado.

Verificar:
- Estrutura de layout identificável e coerente com a mensagem.
- Grid, margens, alinhamentos ópticos, balanço de massas, ritmo e espaço negativo.
- Headline com personalidade, quebras intencionais, proporção e kerning revisados.
- Relação entre display, serifada, sans-serif, lettering e texto de apoio.
- Integração real de tipografia com fotografia, colagem, número, 3D, molduras e grafismos.
- Crop e sangria intencionais; elementos importantes não cortados por acidente.
- Rodapé, logo, clear space e elementos de assinatura consistentes.
- Ornamentação, brilho, textura, sombras e reflexos com função e coerência.
- Aparência de arte-final específica do briefing, sem layout genérico ou efeito acumulado.

A nota de composição e tipografia deve considerar desenho e acabamento, não apenas ordem e legibilidade. Para layouts gráficos, notas abaixo de 4/5 em tipografia, composição, marca ou texto impedem aprovação. Se a imagem parece apenas uma cena bonita com um texto aplicado sem integração, registrar como falha de direção gráfica e solicitar recomposição — não tentar resolver apenas aumentando fonte ou trocando cores.

## 3. Bloqueadores
Não entregar sem corrigir:
- Texto cortado, ilegível, incorreto ou sobreposto.
- Logo deformado ou identidade incorreta.
- CTA ou informação principal coberta pela interface da plataforma.
- Contraste insuficiente em texto essencial.
- Elementos fora de margem ou sangria.
- Dados, depoimentos, selos ou promessas inventados.
- Export corrompido, dimensões erradas ou código que não renderiza.
- Slides com estilos inconsistentes sem intenção.

## 4. Crítica contra estética genérica
Perguntar:
- A arte tem uma ideia própria ou apenas efeitos da moda?
- Existe um elemento de assinatura?
- A composição tem ritmo ou tudo está centralizado e igual?
- A tipografia foi escolhida ou é padrão automático?
- O que pode ser removido para aumentar clareza?
- A peça conversa com a marca e o público?

## 5. Corrigir e validar
Registrar problemas, priorizar os de maior impacto, aplicar correções direcionadas, reabrir a renderização e revisar novamente. Não reconstruir tudo quando uma correção pontual resolver.

## 6. Parecer
Indicar aprovado ou precisa de ajustes, principais correções, o que foi realmente testado e limitações que permaneceram. Não usar elogios genéricos como evidência.


## 7. Teste social-first / anti-documento

Para posts únicos, Stories, capas e thumbnails, avaliar:
- Em thumbnail, o assunto e a headline são reconhecidos de imediato?
- Existe um único ponto focal dominante?
- A peça tem ritmo visual e uma assinatura própria, ou é apenas um template de cards, colunas e rodapé?
- Ela parece campanha/post social ou um documento/jornal/relatório comprimido em 9:16?
- A quantidade de texto é compatível com uma tela única? Conteúdo denso deveria estar na legenda ou em carrossel?
- A direção visual é própria da marca e da mensagem, sem copiar automaticamente o estilo de outro cliente?

Quando a intenção era impacto social e o resultado parecer documento, nota de conceito/composição não deve passar: refazer a direção de arte, não apenas trocar cores ou ampliar fontes.

## 8. Verificação real de imagens incorporadas

Para cada SVG/HTML com fotografia, logo ou ilustração:
- conferir a lista de assets esperados versus os encontrados;
- decodificar Base64/data URI e validar assinatura binária coerente com o MIME e dimensões plausíveis;
- detectar href/src vazios, undefined, URLs externas inesperadas e recursos que falham ao carregar;
- abrir o arquivo final em navegador e confirmar visualmente, item por item, que cada imagem está realmente visível e com enquadramento correto;
- verificar se clipPath, máscara, viewBox, dimensões e posicionamento não escondem ou deslocam a fotografia;
- inspecionar a exportação efetivamente entregue, não só outra prévia/cache anterior.

HTTP 200, Content-Type, XML válido ou uma tag de imagem presente não contam como prova visual. Se só a estrutura foi testada, declarar que a revisão visual não foi concluída.


## 9. Gate de direção fotográfica e imagem gerada

Quando houver fotografia, imagem gerada ou produto/ambiente realista, avaliar:
- O conceito tem uma ideia e um protagonista visual claros, além de simplesmente representar o tema?
- O ponto de vista, escala do plano, ângulo, perspectiva e distância focal escolhida (quando declarada) favorecem a cena ou geram distorções?
- O plano de foco e a profundidade de campo guiam o olhar sem apagar o contexto necessário?
- A iluminação tem direção e lógica? Luz principal, preenchimento, recorte, luz ambiente, contraste e temperatura são coerentes entre os objetos?
- Materiais, superfícies, pele, vidro, metal, madeira, água e reflexos parecem fisicamente plausíveis?
- Cor, sombras, highlights, saturação e atmosfera formam um tratamento tonal intencional?
- Efeitos como grain, bloom, haze, flare, glow ou vinheta são controlados e justificáveis, ou apenas decorativos?
- A interação entre pessoas e objetos é natural e anatomicamente/fisicamente coerente?
- Produtos, modelos, logotipos, interfaces e instalações respeitam as referências reais disponíveis?
- Em uma série, há variedade planejada de enquadramento, escala, ponto focal e composição, sem perder a unidade da marca?

Não aprovar descrições que dependam apenas de palavras como “cinematográfico”, “realista” ou “premium”. A revisão deve apontar escolhas visuais observáveis e problemas concretos. Não exigir lente, sensor ou esquema de luz específico quando a peça não depende disso.

## 10. Gate específico de tipografia publicitária

Para posts, anúncios e pôsteres, a nota de tipografia não pode passar apenas por legibilidade. Avaliar também desenho e direção de arte:
- A família display foi escolhida por personalidade ou é fallback de sistema/documento?
- A headline tem presença e uma silhueta própria?
- Cada quebra é intencional e semântica?
- As linhas equilibram peso, largura e ritmo sem uniformidade mecânica?
- A entrelinha foi ajustada pelas formas reais dos glifos, incluindo acentos e descendentes?
- Tracking e kerning são específicos para fonte, caixa e tamanho?
- Tipografia, fotografia e grafismos parecem uma composição única, não camadas independentes?
- O bloco funciona isolado, em thumbnail e integrado na arte?
- O arquivo exportado usa exatamente a mesma família e os mesmos pesos do preview?

**Bloqueadores:** headline com fonte genérica escolhida por conveniência; fonte substituída silenciosamente; texto deformado por compressão/estiramento; quebra automática sem revisão; linhas visivelmente desequilibradas; entrelinha que cola ou separa o bloco; acentos cortados.

Se qualquer bloqueador ocorrer, refazer o bloco tipográfico e recompor a peça antes da entrega.


## Campaign consistency gate — eight-slide social series

For a campaign built from multiple Flow generations, review the whole series as one visual system, not only each image separately.

- Compare all slides side by side for art-direction continuity: same image language, realism level, light quality, color grade, contrast, texture, material response and depth.
- Compare character identity whenever a recurring person appears. The same face, age, proportions, hair, wardrobe and signature accessory must be preserved through the approved MASTER reference.
- Compare typography across all slides: same family/pairing, weight roles, hierarchy, tracking, leading, text color, margin and logo treatment. Font drift or different typographic styles without approval is a blocker.
- Check the cover separately at thumbnail size. It must stop the scroll with one clear focal point, an immediately relevant condominium/security context and a memorable human or service-led idea. It must not resemble a technical drawing, machinery catalogue, metalworking poster, dashboard or abstract art study.
- Confirm every visual asset relates to Guardian's actual service and public. An attractive image that does not communicate condominium management, monitoring or the stated solution fails the relevance test.
- Do not mistake variation for inconsistency: vary framing, point of view, action, subject scale and scene while keeping the campaign's art direction locked.
- Confirm the approved copy is actually visible in each requested finished-ad slide (native generated lettering or a faithful hybrid correction), not absent as in a photo-only base. Check exact wording, accents, punctuation, line breaks and one-time placement.
- For Guardian Condomínio na Mão v3, also confirm that each finished slide contains its specified graphic-design system: display typography, purposeful red/navy colour planes, angular photo masks/cutouts, designed hierarchy and original logo. A photograph with only a generic text overlay is not a completed ad; a photograph without copy or graphic elements is an automatic blocker. Compare each slide against the slide-specific layouts in `seamless-carousel-engine/examples/guardian-condominio-na-mao-ad-campaign-v3.md`.
- Confirm the Guardian palette is used with restraint and purpose. Do not require every colour or shader on every slide: navy should shape a local readability area when needed; slate is tonal support, not low-contrast text; Guardian red may be a solid high-contrast typographic block or a controlled environmental accent; cyan is optional and rare; white is the primary readable type colour. Reject flat navy wallpapers, excessive colour washes, decorative waves/rings/grids and neon/HUD effects. The photograph must retain natural skin/material colours, visible detail and enough brightness/contrast to function as an advertising image. Check actual foreground/background contrast; never use red text on navy for essential copy.
- If the campaign was explicitly requested as image-only, do not require copy; verify the mode was intentional.

## Gate de continuidade entre slides

Quando houver composição panorâmica ou elementos atravessando emendas, revisar além dos critérios gerais:
- conferir que o master tem dimensões N × W por H e cada viewport possui exatamente W × H;
- conferir offsets 0, W, 2W... e ausência de gaps/sobreposição;
- reconstruir a faixa com as fatias PNG e comparar pixel a pixel com o master;
- ampliar cada borda compartilhada e verificar forma, escala, cor, luz, perspectiva e alinhamento;
- conferir que texto, logo, CTA, rosto e produto não foram cortados;
- abrir cada slide isoladamente em tamanho de feed e avaliar a faixa completa.

A reconstrução exata comprova apenas o corte/exportação. A continuidade visual e a qualidade de cada slide recebem parecer separado. Se o modelo gerador criou uma quebra, duplicação ou deformação, corrigir a origem visual antes de aprovar.

## Gate obrigatório — contexto do cliente, território e protagonista em primeiro plano
Antes de selecionar imagens, consultar `client-contextual-visual-assets/SKILL.md`: estudar nicho, público, produtos/serviços, catálogo oficial e regiões atendidas; construir mapa de contexto visual; pesquisar assets locais com licença adequada; não usar fotografia estrangeira/genérica para representar campanha regional. Planejar protagonista real em foreground (produto autêntico, pessoa, objeto ou cena isolada em PNG/foto/3D) quando o conceito comportar. Definir background/midground/foreground e integrar perspectiva, escala, luz, foco, oclusão e sombras. Registrar proveniência e direitos. Reprovar wallpaper fotográfico + texto quando a narrativa exigir presença visual, produto falso, localidade errada ou asset sem permissão.


## 11. Gate de identidade territorial, lugares e vida local

Quando o território for parte do briefing, revisar a arte junto ao protocolo art-direction-atlas/protocols/territorial-context-and-local-identity.md e à skill client-contextual-visual-assets/SKILL.md.

Avaliar:
- A localidade corresponde à área de atuação e ao público, na escala correta?
- Existe uma âncora local real e relevante — landmark, edifício, parque, praça, paisagem, comércio, evento, arquitetura residencial ou detalhe da vida cotidiana?
- O cenário tem relação com o território ou é apenas uma parede, skyline ou textura genérica escolhida por causa do estilo?
- O landmark, prédio, evento, vegetação, clima, transporte, sinalização e arquitetura foram conferidos e pertencem ao mesmo lugar?
- O estilo foi traduzido para aquele território ou apagou o contexto local?
- As pessoas parecem plausíveis naquela situação social e geográfica, com ações, roupas e comportamentos coerentes, sem casting genérico nem um “rosto nacional” estereotipado?
- Se há comunidade, tradição ou evento específico, a nomenclatura, autoria, contexto e sensibilidade cultural foram pesquisados?
- O uso de fotos e assets tem licença comercial ou autorização documentada?
- Se o gerador alterou a arquitetura ou inventou detalhes, o resultado foi corrigido com referência/asset real ou apresentado como cenário não específico?

**Bloqueadores:** cidade, monumento ou evento incorreto; mistura acidental de lugares; paisagem/arquitetura incompatível; cenário genérico quando a localidade é parte da mensagem; caracterização humana estereotipada; símbolo comunitário usado fora de contexto; ou asset sem permissão de publicação.

A pergunta final é: **uma pessoa que vive naquela região reconheceria a relação da arte com seu cotidiano, sem precisar ler a legenda?**

## Gate de panorama gerado no Google Flow

Quando o carrossel vier de uma imagem panorâmica do Flow:
- conferir o modelo/proporção selecionados e os percentuais das emendas;
- confirmar que a fonte é uma única imagem, não outputs independentes;
- confirmar que o crop não deformou a imagem e registrar qualquer recorte central;
- validar dimensões iguais e reconstrução pixel a pixel dos slides contra o master normalizado;
- ampliar cada emenda e revisar geometria, linha, perspectiva, iluminação e objetos duplicados;
- avaliar cada slide como peça independente e o panorama como composição única.

A igualdade de pixels comprova somente a divisão da imagem; não aprova automaticamente a coerência visual criada pelo modelo.

## Universal carousel finish gate — all clients
For every social carousel with two or more slides, regardless of brand:
- The cover includes a legible, discreet swipe cue/button and right arrow (PT-BR default: “Arraste para o lado →”, localized when needed).
- The official client logo appears on the cover and final slide.
- Logo artwork matches the supplied original asset; no redrawn, retyped, approximated, stretched or recoloured logo passes review.
- If native generation distorts the logo, the original asset is composited in post-production before approval.
- The swipe button does not compete with the cover headline or resemble a fake app control.
Missing swipe cue or missing logo on either required slide is a blocker unless explicitly waived by the user or documented brand rules.


## Verificação anti-template entre projetos

Em todo website novo ou redesign, além da revisão de acabamento, comparar a página com os três projetos mais recentes da carteira TS Digitais e com a direção documentada em design/visual-direction.md (ou equivalente privado).

- Comparar hero, composição, ritmo de seções, paleta, tipografia, imagens/grafismos, navegação e motion.
- Confirmar diferenças em pelo menos cinco dimensões relevantes, sem exigir mudanças artificiais em padrões de usabilidade.
- Reprovar quando a página puder ser confundida com outro projeto após ocultar logotipo, copy e imagens.
- Reutilização de componentes técnicos não é falha; repetição da mesma direção de arte ou estrutura sem justificativa é.
- Registrar evidências e correções; não aprovar somente com base em build, código ou screenshot isolado da homepage.
