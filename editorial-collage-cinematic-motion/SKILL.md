---
name: editorial-collage-cinematic-motion
description: Direção de arte e engenharia de experiências web cinematográficas que combinam fotografia editorial, colagem em camadas, parallax de múltiplos planos e coreografia de câmera vinculada ao scroll. Ative quando o usuário descrever zoom que atravessa uma imagem, transformação em campo de cor, recuo que revela espaço negativo, cenas compostas ou transições visuais imersivas.
---

# Editorial Collage & Cinematic Scroll Motion

## Missão

Projetar páginas em que o scroll funciona como uma câmera percorrendo composições fotográficas e ambientes construídos. A fotografia não é um wallpaper atrás do texto: ela é o espaço narrativo. A colagem não é uma pilha de stickers: é uma composição editorial com hierarquia, profundidade, recorte e continuidade. O parallax não é um efeito isolado: é a percepção de planos distintos dentro de uma cena.

A qualidade deve existir em três estados: composição estática, movimento em scroll e experiência sem movimento. Motion nunca deve compensar direção de arte fraca.

## Quando ativar

- Sites institucionais, portfólios e landing pages com narrativa visual cinematográfica.
- Sequências de zoom-in/zoom-out que atravessam uma fotografia até ela preencher o viewport e depois recuam para revelar uma nova composição.
- Imagens monocromáticas, campos de cor, recortes fotográficos, colagem editorial e tipografia integrada ao espaço negativo.
- Parallax real em background, midground e foreground.
- Transições entre universos visuais, paisagens, territórios, arquitetura, esporte, cultura ou produto.

Não ativar para animações triviais de botões, dashboards densos ou uma simples entrada de cards.

## Precedência e limites

1. Respeitar a intenção explícita do usuário e os materiais reais do projeto.
2. Consultar `visual-design/SKILL.md`, `motion-systems/SKILL.md`, `visual-quality-review/SKILL.md` e `website-build-workflow/references/visual-experience-motion.md`.
3. Aplicar a pesquisa e o gate anti-template de `website-build-workflow/references/visual-distinctiveness-gate.md`.
4. Usar as referências externas listadas em **Pesquisa de métodos** como fontes de método, não como receitas obrigatórias.
5. Não impor bento, cards, badges, hero centralizado, paleta escura, fontes condensadas, 3D ou efeitos de tendência sem justificativa.
6. Não copiar composição completa, código, prompts proprietários, fotografias ou assets de referências. Registrar autoria, licença e atribuição de qualquer asset incorporado.
7. Não instalar dependências, contratar serviços, usar créditos pagos ou introduzir serviços externos sem avaliar custo e necessidade.

## Fluxo obrigatório

### 1. Entender o espaço narrativo

Antes de desenhar, escrever:
- O que o visitante precisa entender e sentir?
- Qual é o assunto/protagonista visual?
- Qual é a transformação narrativa da primeira cena?
- O que o scroll deve revelar que não seria tão forte em uma página estática?
- Qual é a ação principal e em que momento ela fica clara?
- Quais conteúdos precisam continuar imediatamente acessíveis?

Separar intenção emocional de técnica. "Cinematográfico" não é especificação suficiente; converter em enquadramento, escala, direção, velocidade, planos, transição e estado final.

### 2. Pesquisar e selecionar uma linguagem

- Inspecionar referências completas, não apenas thumbnails.
- Aplicar a pesquisa mínima do gate visual do workflow do site: referências de craft, composição, fotografia, interação e comportamento mobile.
- Escolher uma direção dominante e no máximo duas influências de apoio.
- Registrar anti-referências: soluções que tornariam o resultado genérico, lúdico demais, com aparência de videogame, excessivamente decorativo ou semelhante a outros projetos.
- A direção deve funcionar sem animação. Se a imagem parada não tiver força, voltar à composição.

### 3. Criar storyboard antes do código

Cada cena precisa declarar:
- função narrativa;
- composição inicial e composição final;
- imagem/asset principal e recorte;
- planos de fundo, meio e frente;
- posição e escala da câmera;
- faixa de scroll e duração espacial;
- comportamento de texto e espaço negativo;
- continuidade para a cena seguinte;
- adaptação mobile e fallback de movimento reduzido.

Usar `references/camera-choreography.md` como modelo. Não iniciar a implementação integral sem storyboard e plano de assets.

### 4. Construir os assets como matéria-prima

Planejar os assets necessários como peças separadas:
- fotografia principal em resolução adequada ao maior crop;
- recortes fotográficos com transparência quando a composição pedir;
- imagens de ambiente/território;
- texturas, mapas, superfícies e grafismos de apoio;
- variações de crop para desktop e mobile;
- fontes e elementos tipográficos com licença conhecida.

Consultar `references/collage-art-direction.md`. A colagem precisa ter hierarquia e intenção: um protagonista, planos reconhecíveis e poucos fragmentos com função clara. Não usar SVG ilustrado como substituto de uma fotografia ou recorte humano quando a direção exige fotografia real.

### 5. Coreografar a câmera e os planos

- Pensar em uma cena com coordenadas próprias, não em elementos que entram aleatoriamente na viewport.
- O scroll controla a progressão de uma timeline reversível.
- A câmera pode aproximar, afastar, deslocar, reenquadrar e mudar a relação entre os planos.
- O background também precisa se mover ou se transformar quando o briefing pede parallax. Mover apenas headline ou recortes no foreground não cumpre o requisito.
- Construir o movimento com uma gramática pequena e coerente. Uma cena principal memorável vale mais do que dezenas de efeitos simultâneos.
- Para a sequência de zoom e espaço negativo, seguir o exemplo detalhado em `references/camera-choreography.md`.

### 6. Implementar com a menor stack capaz

- Preservar framework, arquitetura e dependências existentes.
- CSS transforms/sticky e APIs nativas bastam para cenas simples.
- Usar GSAP + ScrollTrigger para timelines encadeadas, pinning e scrub de múltiplos elementos.
- Lenis é opcional; não é pré-requisito para parallax. Só adicionar se a experiência melhorar de forma demonstrável e a integração preservar scroll nativo, âncoras, teclado, touch e foco.
- Não combinar GSAP, Motion, Lenis, Three.js, Lottie e outras engines sem motivo independente.
- Animar preferencialmente `transform` e `opacity`; evitar animar propriedades de layout a cada frame.
- Definir dimensões e aspect ratio de mídia para evitar CLS. Não atrasar LCP com preloader ou asset não crítico.
- Isolar timelines por componente/cena e executar cleanup em unmount, resize e navegação.
- Não prender o scroll indefinidamente, ocultar conteúdo essencial ou exigir que o visitante percorra uma sequência longa para chegar ao CTA.

### 7. Integrar conteúdo à composição

- O texto pode surgir no espaço negativo criado pela câmera, mas deve permanecer semanticamente presente e legível.
- Não posicionar copy sobre áreas de alto ruído visual apenas para preencher espaço.
- A tipografia deve ser composta para a imagem e para o viewport, não adicionada como legenda genérica.
- CTAs, navegação, contato, informações essenciais e conteúdo principal não podem depender de animação para aparecer.
- Manter contraste e leitura em todos os pontos intermediários da timeline, não apenas no frame inicial/final.

### 8. Criar continuidade entre cenas

Preferir continuidade visual com:
- match de forma, direção, luz ou escala;
- imagem que atravessa o limite entre capítulos;
- máscara que revela o próximo ambiente;
- recuo da câmera que transforma uma fotografia em parte de uma composição maior;
- mudança de temperatura, textura ou cor que nasce da própria imagem.

Evitar transições genéricas de fade entre blocos independentes. Cada transição deve explicar por que o visitante está entrando no próximo capítulo.

### 9. Adaptar sem destruir a ideia

- Mobile não é desktop reduzido. Recompor escala, crop, posição do protagonista, espaço negativo e duração da cena.
- Reduzir quantidade de planos e amplitude do movimento quando necessário; não remover toda a profundidade automaticamente.
- Em `prefers-reduced-motion`, entregar a composição final completa e conteúdo em ordem lógica, sem pinning ou scrub desconfortável.
- Sem JavaScript, mídia ou GPU, manter conteúdo, hierarquia e imagem estática útil.
- Testar touch, teclado, orientação, zoom e dispositivos de baixo desempenho.

### 10. Revisar o resultado renderizado

Aplicar `references/visual-motion-qa.md`. Inspecionar a página real em movimento, inclusive no sentido inverso. Um build bem-sucedido, um screenshot do hero ou um teste de contraste não aprovam a experiência inteira.

## Pesquisa de métodos e fontes

Estas fontes foram inspecionadas para construir esta metodologia. Usar apenas o que é adequado ao projeto; não tratar popularidade como prova de qualidade.

| Fonte | Contribuição aproveitável | Limite/precaução | Licença consultada |
|---|---|---|---|
| [UI Motion Atlas](https://github.com/Talhaer/ui-motion-atlas) | Composição de cena primeiro; a cena-base governa hierarquia, continuidade, mídia e comportamento responsivo. | Repositório pequeno; aproveitar o método scene-first, não presumir validação ampla. | MIT |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Direção de arte apoiada em referências, inspeção de assets, navegador real e crítica de screenshots. | Suas preferências de uma grande cena por página e revelações contidas são referências, não limites universais para narrativas que exigem mais capítulos. | MIT |
| [Collage Design](https://github.com/polgarp/collage-design) | Recorte, tratamento, montagem, coerência de paleta e proveniência de fragmentos de imagem. | Gera peças estáticas; não resolve sozinho a arquitetura de uma página ou sua timeline. | Apache-2.0 |
| [MixMatter](https://github.com/galokme/MixMatter) | Reconstrução editorial de fotografias com duotone, halftone, campos gráficos e fragmentação tátil. | É tratamento de imagem, não motor de motion; validar a identidade do assunto depois da estilização. | MIT |
| [GSAP Skills](https://github.com/greensock/gsap-skills) | API e padrões corretos para timelines, ScrollTrigger, scrub, pinning, cleanup e performance. | Técnica não substitui storyboard ou direção de arte. | MIT |
| [Meng To — Skills](https://github.com/MengTo/Skills) | Vocabulário de storytelling cinematográfico, parallax, pan, grow, mask e cenas fixadas. | Evitar acumular padrões demonstrativos sem função narrativa. | MIT |
| [RC's Frontend Skill](https://github.com/RitvikChunamari/rcs-frontend-skill) | Design contract, seleção de stack, revisão de render real, acessibilidade e QA de produção. | Framework amplo e opinativo; carregar referências específicas sob demanda. | MIT |

Não copiar arquivos ou trechos dessas fontes para esta skill. Quando uma implementação futura reutilizar material de terceiros, revisar a licença e preservar avisos/atribuição exigidos. A licença de uma skill não concede automaticamente direitos sobre as fotografias de seus exemplos.

## Referências internas obrigatórias

- `../visual-design/SKILL.md`
- `../motion-design/SKILL.md`
- `../motion-systems/SKILL.md`
- `../visual-quality-review/SKILL.md`
- `../visual-reference-analysis/SKILL.md`
- `../website-build-workflow/references/visual-experience-motion.md`
- `../website-build-workflow/references/visual-distinctiveness-gate.md`

## Critérios de aprovação

A experiência só passa quando:
- a composição é forte sem movimento;
- a cena possui intenção narrativa identificável;
- câmera, fundo, meio e frente têm relações espaciais coerentes;
- o parallax de fundo é observável, não apenas declarado;
- a timeline tem estados inicial, intermediário e final bem compostos;
- o zoom não vira uma simples escala sem reenquadramento ou revelação;
- o espaço negativo é deliberado e a tipografia cabe nele;
- as colagens têm proveniência e não parecem stickers aleatórios;
- a experiência funciona em mobile e com movimento reduzido;
- conteúdo, navegação e CTA continuam acessíveis;
- o movimento é reversível e não prende o visitante;
- screenshots, gravação/inspeção e testes comprovam o resultado real.

Se qualquer critério central falhar, não chamar de premium, cinematográfico ou concluído. Registrar o que foi testado, o que falhou e corrigir antes da entrega.
