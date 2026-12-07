# Guardian Seg — Sistema de Direção de Arte Publicitária

**Versão:** 1.0 — 07/12/2026  
**Escopo:** Feed 4:5, Stories 9:16, anúncios e carrosséis panorâmicos 16:9 fatiados em dois slides 4:5.

Este documento é o bloqueio visual obrigatório para qualquer agente que crie prompts ou peças publicitárias da Guardian. A intenção é produzir **uma peça de design publicitário completa**, e não uma fotografia de fundo com texto aplicado por cima.

## Referências visuais fornecidas

As duas imagens anexadas pelo usuário nesta solicitação controlam a linguagem de composição, não o conteúdo factual nem a identidade de pessoas/cenas:

1. **Pedro_managing_condominium_acces…_f989d48c_2K.webp** — referência vertical 4:5. Usar a construção com fundo navy, moldura/estrutura vermelha, placa navy em camadas, fotografia recortada em janela assimétrica, headline condensada enorme em branco, palavra-chave destacada sobre uma faixa vermelha inclinada, kicker, texto de apoio e CTA vermelho horizontal.
2. **guardian_feed_condominium-management-adverti_20261204_1376x768_PTSD_v01.webp** — referência horizontal 16:9. Usar campos editoriais navy nas extremidades, fotografia arquitetônica recortada no centro, máscaras diagonais e bordas vermelhas estruturais, copy de cada lado com hierarquia display e CTA vermelho discreto.

Os arquivos acima são anexos desta conversa e não possuem URL pública fornecida. Não inventar URLs para eles. Para reuso em outra sessão, anexar os dois arquivos com esses nomes. A coleção pública de referência da Guardian Carousel v8 — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8 — é uma referência complementar de identidade/acabamento, não substitui os dois anexos novos.

## Gramática visual obrigatória

- **Navy #04344C é estrutura, não apenas fundo:** usar grandes campos tipográficos, placas, painéis laterais, molduras e recortes em camadas.
- **Vermelho Guardian #CB3033 é elemento gráfico estrutural:** usar faixas diagonais, paralelogramos, bordas de recorte, planos angulares e CTA. Não o reduzir a um pequeno ponto de cor.
- Branco #FFFFFF para headlines e contraste; cinza-azulado #506A76 como apoio/material; ciano #00FFFF apenas como detalhe mínimo. **Nunca usar verde.**
- Fotografia realista de condomínio, pessoas e equipamentos compõe a peça como **janela recortada/máscara assimétrica**, integrada ao layout. Não usar automaticamente a foto em full bleed ocupando todo o canvas.
- Hierarquia típica: kicker pequeno em caixa alta → headline display condensada extra-bold e grande → palavra/expressão-chave em faixa vermelha inclinada → apoio em sans-serif limpa → CTA vermelho retangular ou pill quando a posição no carrossel permitir.
- Usar assimetria deliberada, contraste de escala, planos sobrepostos, recortes arquitetônicos, diagonais, profundidade e sombras discretas. A arte precisa parecer dirigida por estúdio publicitário.
- Fontes display como Archivo Black, Anton, Bebas Neue ou equivalente são referências provisórias de estilo, não fontes oficiais declaradas da Guardian. Não alegar que uma fonte é oficial sem confirmação.
- Variar o enquadramento, a posição da janela fotográfica, o tamanho dos campos, as diagonais e a quebra da headline entre peças. Preservar a gramática da marca sem repetir um template rígido.

## Layout por formato

### Carrossel em pares 16:9 → dois slides 4:5

A origem 2400×1350 permanece uma única composição contínua. O centro fotográfico deve atravessar a emenda de x=1200 sem interrupção. Projetar a composição como dois campos navy externos e uma janela fotográfica arquitetônica central:

- No futuro slide esquerdo, manter a copy no campo navy externo à esquerda; a fotografia recortada ocupa a região interna à direita.
- No futuro slide direito, a fotografia contínua entra pela região interna à esquerda; a copy ocupa o campo navy externo à direita.
- Criar bordas diagonais vermelhas em torno das laterais da janela fotográfica, fora do corredor central sem copy. Essas diagonais são máscaras/limites da fotografia, nunca um divisor na emenda.
- Na origem de referência: copy esquerda preferencialmente em x=324–720; copy direita em x=1680–2076. Manter todos os elementos essenciais nas safe zones já especificadas pelo Seamless Carousel Engine. Se a copy for longa, simplificar a quebra visual sem alterar o texto aprovado; não invadir a fotografia ou o corredor central apenas para caber.
- A fotografia é uma cena única, com o mesmo ponto de vista, arquitetura e luz, contínua através de x=1120–1280. Nenhum painel, borda, barra ou faixa deve marcar o corte em x=1200.
- O resultado de cada recorte precisa parecer um anúncio vertical completo, com campo gráfico, fotografia integrada e hierarquia própria — não metade de um slide ou uma foto com legenda.

### Feed 4:5 estático ou painel final isolado

Usar base navy com estrutura vermelha na borda/lateral e uma placa navy interna em camadas. Integrar uma janela fotográfica vertical/assimétrica ocupando parte direita ou superior do canvas, com um corte diagonal ou base recortada. Reservar à esquerda uma composição tipográfica própria: kicker, headline condensada enorme, palavra-chave em faixa vermelha inclinada, apoio e CTA vermelho horizontal. Variar a posição da foto e o desenho da placa sem abandonar a gramática.

### Stories 9:16

Adaptar a mesma linguagem para o eixo vertical: fundo navy, moldura ou plano vermelho estrutural, fotografia em janela recortada, headline display de leitura imediata, apoio conciso e área reservada para sticker nativo. Nunca desenhar enquete, quiz, caixa de pergunta ou botão que será inserido como interação nativa do Instagram.

## Proibições

- Não entregar uma fotografia full bleed com headline branca simplesmente sobreposta como solução padrão.
- Não substituir a direção de arte por adjetivos vagos como “cinematográfico”, “premium” ou “sofisticado”.
- Não criar cartões genéricos, mockups, dashboards, interfaces falsas, HUDs, grids decorativos, molduras sem função, painéis de apresentação ou layouts de PowerPoint.
- Não copiar literalmente as pessoas, uniformes, cenas, textos, equipamentos, logotipos ou composição exata das imagens de referência. Copiar a linguagem gráfica, nunca o conteúdo factual.
- Não fabricar funcionários, clientes Guardian, instalações reais, uniformes identificáveis, equipamentos Intelbras ou telas de App. Pessoas de elenco Guardian exigem ficha e MASTER aprovadas; demais pessoas devem ser genéricas e não apresentadas como funcionários reais.
- Não inserir logo em slides intermediários. Aplicar a regra de logo/swipe/CTA uma única vez por carrossel completo, nunca por par.

## Assets de marca

- Logo oficial: **guardian-logo-original.png** — https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/revisao-criativos/guardian-carousel-v8/referencias/guardian-logo-original.png — anexar o PNG original e aplicar sem redesenhar, reescrever, recolorir, distorcer ou aproximar. Se o modelo não preservar o arquivo, reservar o espaço e inserir o PNG na pós-produção.
- Referência complementar: **Guardian Carousel v8** — https://github.com/guardianmonitoramento24h/guardianseg/tree/main/docs/revisao-criativos/guardian-carousel-v8 — consultar acabamento e identidade, sem copiar composição.
- Esta direção de arte deve ser lida junto com **BRAND-PROFILE.md**, **SOCIAL-CONTENT-GUIDELINES.md**, **seamless-carousel-engine/SKILL.md** e **agents/image-prompt-art-director.md**.

## Bloco obrigatório para prompts

Sempre incorporar no MASTER_PROMPT de cada unidade Guardian uma versão autossuficiente desta regra:

“Create a finished Guardian advertising design, not a plain photograph with text overlaid. Build a deliberate navy graphic layout with large asymmetric panels, a central or side photographic cutout, bold angular Guardian-red framing/ribbons, oversized condensed white display typography, one deliberate red-backed keyword, clean supporting type and a red CTA only when the carousel position permits. For paired 16:9 panoramas, keep the photograph as one continuous central architectural window crossing the crop seam, with navy copy panels on the far left and far right; the red diagonals frame the photo edges and never mark the seam. For standalone 4:5 and 9:16 pieces, adapt the same layered navy/red/photo-cutout grammar to the native vertical composition. Never default to full-bleed photography with simple text overlay.”
