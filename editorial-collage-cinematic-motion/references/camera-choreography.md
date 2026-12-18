# Camera Choreography — scroll como câmera

## Modelo mental

A página é uma cena com coordenadas próprias. O viewport é a janela da câmera. As imagens e recortes existem em planos; o scroll controla a progressão da câmera e a transformação da composição.

Não confundir:
- **Zoom:** mudança de escala da câmera ou da mídia.
- **Reenquadramento:** deslocamento do ponto de interesse dentro da janela.
- **Parallax:** planos diferentes mudam de posição em proporções diferentes.
- **Reveal:** uma máscara ou recorte mostra conteúdo que já existe na composição.
- **Transição:** uma cena entrega continuidade espacial, formal, tonal ou narrativa para outra.

Uma imagem que apenas aumenta no centro pode parecer uma ampliação de CSS. Para parecer que a câmera está atravessando a fotografia, escala, posição, crop, profundidade e ponto de interesse precisam trabalhar juntos.

## Exemplo de sequência: monocromia → campo de cor → espaço negativo

Este é um padrão de storyboard, não uma receita de valores fixos. Adaptar enquadramento e progressão ao material real.

| Progresso ilustrativo | Câmera/composição | O que o visitante percebe |
|---|---|---|
| 0–15% | Fotografia monocromática em crop expressivo; protagonista reconhecível apenas em parte. | Descobre a textura e o gesto antes de entender toda a cena. |
| 15–38% | Push-in contínuo; ponto focal se aproxima; planos secundários deslizam em fatores diferentes. | A imagem deixa de parecer uma fotografia distante e passa a ocupar o campo visual. |
| 38–52% | O crop ultrapassa as bordas; textura, sombra ou área tonal domina o viewport. | A tela se aproxima de uma superfície monocromática. |
| 52–64% | A imagem atinge um estado de cobertura total, podendo se tornar um campo preto ou uma cor que já existe na própria fotografia. | Pausa visual/limiar entre capítulos. Não inserir um flash ou corte abrupto. |
| 64–82% | Pull-back começa; a escala diminui enquanto a câmera se desloca para um novo ponto da composição. | O visitante percebe que estava dentro de uma imagem maior. |
| 82–100% | A fotografia se reposiciona e revela uma área de espaço negativo. Tipografia e conteúdo entram nessa área, sem competir com o protagonista. | A imagem passa a funcionar como layout editorial e prepara a próxima cena. |

### Como o campo de cor deve acontecer

- Preferir que o campo monocromático venha da própria fotografia ampliada: sombra profunda, tecido, parede, pele, superfície ou fundo tonal.
- Se for necessário chegar a preto puro, planejar uma transição tonal contínua e mascarada, sem um flash repentino.
- Não cobrir a fotografia com uma placa preta muito cedo; isso interrompe a sensação de atravessá-la.
- O estado de cor deve ocupar realmente o viewport em desktop e mobile, não deixar bordas ou texto residual sem intenção.

### Como o espaço negativo deve ser revelado

- Planejar a imagem-mãe já com uma área de baixa informação visual ou usar uma composição em camadas que a câmera possa revelar.
- Recuar e deslocar a câmera em conjunto. O zoom-out sozinho não garante espaço para texto.
- Manter o sujeito em uma região forte da composição e deslocar a tipografia para o vazio criado.
- A tipografia pode entrar durante o pull-back, mas deve estar legível antes de o visitante precisar agir.
- Não usar um bloco de cor vazio para simular espaço negativo se a composição fotográfica puder criá-lo com mais naturalidade.

## Parallax em planos independentes

Mapear os elementos antes de animar:

| Plano | Conteúdo possível | Resposta ao scroll |
|---|---|---|
| Background distante | atmosfera, arquitetura, paisagem, textura, luz, campo tonal | deslocamento amplo e lento; pode mudar crop, escala ou luminosidade |
| Midground | cenário principal, edifícios, objetos, estruturas e formas grandes | deslocamento intermediário, conectado à câmera |
| Foreground | recortes fotográficos, protagonista, fragmentos de colagem | deslocamento distinto, com oclusão e escala coerentes |
| Tipografia/interface | headline, texto, CTA e navegação | movimento contido; preservar leitura e ordem |

Não é necessário usar todos os planos em todas as cenas. É necessário que a profundidade seja percebida e que o background também responda quando o projeto pede parallax.

Evitar velocidades tão diferentes que os planos pareçam flutuar sem relação física. A direção e a magnitude devem reforçar a hierarquia, não competir com ela.

## Pinning e duração espacial

- Usar pinning apenas quando a cena muda de forma significativa durante o período fixado.
- Cada intervalo fixado precisa de novos beats visuais; não manter uma imagem parada por vários viewports apenas para alongar a animação.
- Não esconder conteúdo importante sob o pin ou atrasar o CTA.
- Manter scroll reversível. Ao rolar para cima, a cena deve retornar sem saltos ou estado inconsistente.
- Definir uma saída clara da cena e continuidade para o capítulo seguinte.
- Não bloquear wheel, touch, teclado ou navegação por âncoras.

## Implementação técnica

- Criar um wrapper de cena com dimensões e overflow definidos; separar a câmera visual dos elementos que precisam permanecer legíveis.
- Usar uma timeline única por cena como fonte de verdade para escala, posição, crop, máscaras, opacidade e mudanças dos planos.
- Em GSAP, usar ScrollTrigger com scrub para progressão diretamente ligada ao scroll; pin somente quando necessário e limpar a timeline/trigger ao desmontar.
- Para scrub, preferir progressão linear da timeline e desenhar a curva nos próprios keyframes; não aplicar easing contraditório que faça o movimento perder correspondência com o scroll.
- Evitar animar `top`, `left`, `width` e `height` em cada frame. Priorizar transforms e opacity.
- Evitar filtros caros em imagens de tela inteira durante o scroll. Pré-processar versões de imagem quando o tratamento for pesado.
- Recalcular medidas após fontes e imagens carregarem e após mudanças relevantes de layout.
- Não usar listener de scroll que leia e escreva layout continuamente. Preferir ScrollTrigger, CSS scroll-driven animations ou uma atualização de frame cuidadosamente medida.

## Mobile e reduced motion

- Reescrever o crop e a posição do sujeito para o formato vertical; não simplesmente reduzir o zoom de desktop.
- Diminuir número de camadas e amplitude, mas preservar uma relação de profundidade quando viável.
- Reduzir ou remover pinning se ele tornar a leitura longa ou instável.
- Com `prefers-reduced-motion: reduce`, exibir a composição final em sequência estática, com todos os textos e CTAs visíveis.
- Sem JavaScript, entregar uma imagem e conteúdo estáticos que comuniquem o mesmo assunto.

## Erros que reprovam

- Apenas o texto se move sobre um fundo estático.
- O zoom ocorre no centro sem reenquadramento e sem mudança de narrativa.
- A imagem desaparece para preto por um corte ou overlay sem continuidade.
- A composição final não tem espaço real para a tipografia.
- A animação só funciona rolando para baixo, mas quebra ao voltar.
- O pin prende o usuário ou atrasa conteúdo essencial.
- O crop mobile corta o protagonista ou a headline.
- O estado sem animação fica vazio ou incompleto.
