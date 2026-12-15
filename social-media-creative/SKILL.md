---
name: social-media-creative
description: Planejar e criar posts, stories, carrosséis, pins, thumbnails e peças multiplataforma com identidade de marca, copy precisa e margens seguras.
---

# Social Media Creative

Usar junto com visual-design/SKILL.md. A peça precisa ser compreendida rapidamente no celular e no contexto real da plataforma.

## 1. Fundação da marca
- Consultar Brand Kit, logo, cores, fontes, voz, assets e publicações anteriores.
- Se não houver identidade confirmada, definir uma direção provisória sem chamá-la de identidade oficial.
- Identificar público, objetivo do conteúdo e ação esperada.
- Separar texto da arte, legenda, hashtags e CTA.

## 2. Estrutura
### Post único
- Uma mensagem principal e um elemento visual dominante.
- Headline, apoio e CTA com hierarquia clara.
- O assunto precisa ser compreendido sem depender da legenda.

### Carrossel
1. Capa com promessa, pergunta ou gancho específico.
2. Uma ideia principal por slide.
3. Progressão que justifique continuar deslizando.
4. Fechamento com conclusão e CTA.
5. Continuidade de tipografia, grid, margens, paleta e motivo recorrente.
6. Variar ritmo e composição; não transformar todos os slides em cartões idênticos.

### Acabamento universal de carrossel — obrigatório para todos os clientes
Aplicar uma única vez por carrossel completo, nunca por prompt, panorama ou par:
- **Somente a capa geral (slide 1):** logo oficial + botão/pill “Arraste para o lado →” (ou equivalente natural no idioma do público).
- **Slides intermediários:** não repetir logo, botão de swipe nem CTA final.
- **Somente o último slide geral:** logo oficial + botão/pill de CTA comercial com a chamada aprovada. Quando não houver copy específica, usar uma chamada direta como “FALE CONOSCO PELO LINK NA BIO”, adaptada ao canal/idioma.
- Em carrosséis de oito slides produzidos em quatro pares, a regra é: Par 1 = slides 1–2; Par 2 = slides 3–4; Par 3 = slides 5–6; Par 4 = slides 7–8. Portanto, swipe/logo apenas no slide 1 do Par 1; logo/CTA apenas no slide 8 do Par 4. Slides 3, 5 e 7 não são novas capas.
- Usar o arquivo original do logo como asset/referência. Não redesenhar, reescrever, aproximar, distorcer ou recolorir. Se o gerador não preservar a identidade do logo, compor o arquivo original na pós-produção; não aprovar a arte sem ele.
- Os botões devem ser visíveis e legíveis em celular, subordinados à hierarquia da peça e não podem parecer controles de um aplicativo.
- Conferir a distribuição antes de exportar todos os slides. Só omitir mediante instrução expressa ou restrição documentada da marca.

Títulos devem ser curtos e corpo conciso. Reduzir o texto em vez de comprimir fontes até ficarem ilegíveis. Textos longos pertencem à legenda.

## 3. Formato e plataforma
- Definir canal, placement, proporção, orientação e quantidade de slides.
- Consultar especificações oficiais atuais sempre que formato, safe zone, limites ou duração possam ter mudado.
- Não tratar medidas comuns como garantia de especificação vigente.
- Considerar botões, legendas e sobreposições da interface, sobretudo em vídeos verticais.
- Conferir em tamanho real e em telefone.

## 4. Precisão
- Conferir nome, data, preço, telefone, URL, perfil, números, pontuação e acentos.
- Não inventar fatos, tendências, depoimentos, resultados ou promessas.
- Preservar texto aprovado literalmente.
- Entregar legenda com gancho, informação útil e um CTA coerente.
- **Social SEO obrigatório:** inserir o termo principal de busca naturalmente na primeira linha ou no início da legenda, distribuir variações semânticas, produto/serviço e localização pertinente sem repetição artificial. Não declarar volume de busca sem pesquisa.
- **Extensão padrão PT-BR:** 100–150 palavras na legenda, sem contar hashtags. Usar no máximo 5 hashtags, escolhidas por relevância; não é obrigatório preencher as cinco. Reduzir apenas quando houver limite rígido de caracteres da plataforma ou pedido explícito, registrando a exceção.
- **Alt text obrigatório:** um texto alternativo individual para cada imagem/slide sempre que a plataforma permitir. Descrever com precisão o conteúdo visual e a informação essencial escrita na imagem. Acessibilidade vem primeiro; não usar alt text como campo de keyword stuffing. Revisar depois de ver cada export final; rascunho feito antes das imagens deve estar identificado como provisório.

## 5. Adaptações
Não apenas cortar a mesma arte para todo canal. Adaptar hierarquia e linguagem para cada placement. Nomear exports por plataforma e proporção, preservar o master editável e revisar cada versão separadamente.

## 6. Checklist
- A peça prende a atenção sem clickbait?
- O assunto é entendido rapidamente?
- Texto e logo ficam fora das sobreposições da plataforma?
- A leitura funciona em tela pequena?
- O carrossel tem ritmo e continuidade?
- Marca, copy e CTA estão corretos?
- A legenda tem 100–150 palavras, Social SEO natural e até 5 hashtags?
- Cada imagem/slide tem alt text próprio e conferido com o render final?
- Todos os previews foram abertos e inspecionados?

Não publicar ou agendar sem autorização expressa.

## Fundação e consistência — obrigatório

Consultar brand-profile/SKILL.md primeiro. A ficha é a fonte única para identidade, voz, público, provas e guardrails. Se estiver completa e atualizada, reutilizá-la sem reentrevistar o usuário.

Quando houver publicações recorrentes, desenhar um sistema pequeno de templates reutilizáveis baseado na marca: priorizar aproximadamente 5–7 estruturas realmente recorrentes (por exemplo, carrossel, anúncio, quote card, capa de Reel, comunicado e pin). O sistema serve para consistência e velocidade; não transformar tudo em um template igual. Ferramenta de layout cria a peça, a pessoa aprova e só depois ela pode ser publicada.

## Regra de carrossel reforçada

A capa precisa combinar gancho e promessa específica. Cada slide leva uma ideia adiante e merece o próximo swipe. Definir a quantidade pelo conteúdo, não por uma meta arbitrária; não preencher slides para chegar a 10. O carrossel deve fechar com payoff e um CTA principal. Planejar direção visual e prompts/asset pack junto com a copy.

## Continuidade espacial entre páginas

Quando a composição atravessar emendas e o destino for Google Flow, gerar uma única imagem panorâmica diretamente no Flow, com um único prompt e faixas percentuais calculadas. Depois, fatiar a fonte com vector-studio/slice_panorama.py. Usar master SVG/HTML como fallback. Headline, CTA, logo e informação essencial ficam inteiros dentro de cada faixa; elementos cênicos podem cruzar a borda. Revisar emenda ampliada e cada slide isolado.


### Panorama 4:1 para cinco slides 4:5

Quando um carrossel tiver exatamente cinco slides 4:5 e o modelo aceitar 4:1, usar uma única imagem panorâmica e um único prompt. Dividir em cinco faixas iguais de 20% da largura, cada uma com proporção 4:5. **As cinco faixas são janelas de recorte da mesma cena, não cinco slides de apresentação:** não criar fundos, quadros, cards, molduras, painéis ou composições independentes. Construir foreground, midground e background dentro de um mesmo espaço físico, mantendo arquitetura, horizonte, perspectiva, luz, sombras, materialidade e cor contínuos. Permitir que assunto, objetos, pessoas secundárias e grafismos atravessem duas ou mais zonas; a progressão acontece pela profundidade e evolução espacial da mesma cena. Quando houver produto identificável, usar referência exata em foreground e integrá-lo com escala, perspectiva, foco, oclusão, iluminação e sombras corretas; nunca inventar modelos ou sugerir instalação/case real. Variar alinhamento e quebras da copy, mas travar a escala tipográfica quando o equilíbrio entre slides for prioridade. Reservar pelo menos 2,0% da largura de cada slide em cada lateral. A sequência-base é capa, problema/contexto, solução/método, benefícios/resultado e CTA. Logo + swipe somente na capa; logo + CTA somente no último slide. Normalizar o panorama inteiro para 5.400 × 1.350 antes de cortar cinco arquivos 1080 × 1350. Revisar a cena completa, as quatro emendas e cada recorte. Para geometria, fatiamento e QA, consultar `seamless-carousel-engine/SKILL.md`.

### Panorama 8:1 para dez slides 4:5

Quando um carrossel de dez slides tiver continuidade visual global e o modelo aceitar 8:1, usar uma única imagem panorâmica e um único prompt de geração. Dividir em dez faixas iguais de 10% da largura, cada uma com proporção 4:5. **O panorama deve ser tratado como uma única cena cinematográfica, nunca como dez slides de apresentação:** as faixas são apenas janelas matemáticas de recorte e áreas de copy, não quadros com fundos, molduras ou layouts independentes. Construir foreground, midground e background dentro de um mesmo espaço físico, com arquitetura, horizonte, luz, perspectiva e materialidade contínuos. A narrativa deve fluir pela profundidade e pela evolução espacial da mesma cena, sem reiniciar o cenário a cada 10%. Não exigir um foco isolado por faixa; permitir que o principal assunto visual atravesse várias zonas. Quando houver produto, usar um modelo real com referência visual exata em foreground, integrando escala, perspectiva, foco, oclusão, iluminação e sombras; não inventar produtos ou atribuir instalação/case à marca. Variar a posição da copy entre as zonas para evitar dez composições tipográficas repetidas, mantendo a mesma hierarquia tipográfica. Deixar pelo menos 1,5% da largura de cada slide livre em cada lateral; manter headlines, frases, rostos principais, produto protagonista, logo e CTA longe das linhas de corte. Cenário, arquitetura, pessoas secundárias e grafismos podem atravessar as emendas naturalmente, sem divisores ou gutters. A narrativa começa com a capa no slide 1, progride nos slides 2–9 e encerra com CTA no slide 10. Logo + swipe somente na capa; logo + CTA somente no encerramento. Usar tipografia compacta e legível, nunca microtexto nem display gigante colado às bordas. Conferir dimensões reais antes de fatiar e revisar cada export isolado e em sequência. Para proporções, coordenadas e fallback técnico, consultar `seamless-carousel-engine/SKILL.md`. Para export final 1080 × 1350, exigir preferencialmente saída nativa 4K: em 8:1, 4K fornece aproximadamente 1.229 × 1.536 px por faixa; 2K fornece apenas cerca de 614 × 768 px e serve como prévia, salvo super-resolução validada.

## Regra de imagem

Antes de gerar, consultar image-brief-and-routing/SKILL.md. Uma foto verdadeira do produto/local/equipe, um screenshot ou um gráfico real pode ser melhor do que uma imagem sintética genérica. Não fabricar o que deveria ser prova documental.

## Dados e infográficos

Quando houver números, gráficos ou pesquisa, consultar infographic-design/SKILL.md. Exibir fonte e data, usar escalas honestas e alt text; nunca inventar dados ou manipular visualização.

## Direção social-first — obrigatória em post único e Story

Um post de impacto é uma peça de comunicação para feed, não uma página informativa reduzida. Antes de compor, escolher um gancho, uma mensagem principal, um ponto focal dominante e uma direção visual que pertença àquela campanha.

- Preferir headline curta, imagem protagonista e apoio mínimo. O essencial precisa ser entendido sem abrir a legenda.
- Usar diferença de escala, posicionamento, recortes, assimetria, tipografia expressiva, sobreposição e blocos de cor com intenção; não centralizar tudo nem repetir a mesma caixa sete vezes por comodidade de código.
- Não transformar posts em jornal, relatório, catálogo, ficha biográfica ou dashboard, a menos que o briefing peça deliberadamente um infográfico/editorial.
- Se houver muitos dados, pessoas ou explicações, decidir entre síntese fiel, carrossel ou infográfico; não espremer todos os detalhes em uma única tela.
- Não usar placeholders ou áreas de imagem vazias na entrega. Se um retrato não tiver autorização adequada para o uso, buscar asset autorizado ou representar a pessoa tipograficamente de modo explícito, sem simular fotografia.
- Variar layouts de uma campanha com um sistema visual comum, sem obrigar todos os posts a terem o mesmo esqueleto.

Consultar `social-first-art-direction/SKILL.md` para a direção de arte detalhada, direitos dos assets e QA de SVG/HTML. O checklist final deve perguntar explicitamente: “Isto parece um post de rede social ou um documento com proporção vertical?” Se parecer documento quando o pedido era post, refazer a composição.


## Tipografia como elemento de arte — obrigatório

Em post único, story, capa e criativo publicitário, headline não é texto corrido e não deve ser composta como título de documento. Consultar `typography-master/SKILL.md` antes da produção.

- Escolher fonte display com personalidade e licença verificada; não usar Arial/DejaVu/Inter ou fonte padrão como escolha automática de impacto.
- Definir manualmente as quebras e o desenho do bloco tipográfico: largura visual das linhas, rag, alinhamento, ritmo, entrelinha e tracking.
- Equilibrar pelo peso óptico das formas, sem forçar todas as linhas à mesma largura.
- Integrar a headline à fotografia, ao recorte e aos elementos gráficos como parte da composição; não acrescentar um título genérico no final.
- Distinguir tracking de display em caixa alta de tracking de labels; não abrir automaticamente as letras da headline.
- Nunca comprimir ou esticar texto para caber. Corrigir copy, fonte, quebra ou composição.
- Validar o bloco isolado e depois integrado, em thumbnail e em tamanho integral.


## Gate obrigatório — contexto do cliente, território e protagonista em primeiro plano
Antes de selecionar imagens, consultar `client-contextual-visual-assets/SKILL.md`: estudar nicho, público, produtos/serviços, catálogo oficial e regiões atendidas; construir mapa de contexto visual; pesquisar assets locais com licença adequada; não usar fotografia estrangeira/genérica para representar campanha regional. Planejar protagonista real em foreground (produto autêntico, pessoa, objeto ou cena isolada em PNG/foto/3D) quando o conceito comportar. Definir background/midground/foreground e integrar perspectiva, escala, luz, foco, oclusão e sombras. Registrar proveniência e direitos. Reprovar wallpaper fotográfico + texto quando a narrativa exigir presença visual, produto falso, localidade errada ou asset sem permissão.
