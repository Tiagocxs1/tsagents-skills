---
name: seamless-carousel-engine
description: Planejar, construir, fatiar e validar carrosséis com continuidade visual matemática entre slides, usando panorama gerado ou master SVG/HTML em coordenadas globais.
---

# Seamless Carousel Engine — TS Digitais

Ativar quando um elemento visual — linha, arquitetura, ilustração, fotografia, objeto ou cena — precisa atravessar a borda entre slides. Não confundir continuidade de identidade (mesma paleta/tipografia) com continuidade espacial (o mesmo elemento continua do outro lado da emenda).

## 1. Classificar antes de produzir

- Continuidade de sistema: slides independentes com identidade comum. Não exige panorama.
- Continuidade de borda: um ou mais elementos atravessam páginas. Exige origem espacial comum.
- Panorama raster: uma imagem larga será cortada em segmentos.
- Master vetorial/código: uma cena SVG/HTML/CSS é composta em coordenadas globais e recortada em viewports.
- Híbrido: uma imagem raster única no fundo e texto/grafismos vetoriais no mesmo master.

Uma borda contínua é uma escolha narrativa, não uma obrigação de todo carrossel. Não usar panorama se a solicitação pede apenas consistência de estilo.

## 2. Decisão de método

1. Use panorama gerado por IA quando a cena for pictórica, a interface/documentação aceitar a proporção calculada e a coerência nas emendas puder ser revisada.
2. Use master SVG/HTML quando posição, corte, texto ou geometria exigirem precisão determinística.
3. Use híbrido quando fotografia/ilustração raster deve atravessar slides, mas copy, logo e grafismos precisam de precisão/editabilidade.
4. Use imagens independentes quando nenhum elemento precisa cruzar a borda.

Precisão do recorte e continuidade visual são testes separados. Um crop pixel-perfect não conserta uma linha quebrada, uma pessoa duplicada ou uma arquitetura incoerente que o modelo gerou.

## 3. Matemática

Defina W = largura final de cada slide, H = altura final e N = quantidade de slides.

- Largura do master: W_total = N × W.
- Altura do master: H_total = H.
- Proporção total: R = (N × W) / H.
- O slide i (índice começando em zero) ocupa x = i × W até (i + 1) × W.
- O viewport de cada slide é viewBox = (i × W, 0, W, H), ajustado à origem real do master.

Exemplo 4:5 com slides de 1080 × 1350:

| Slides | Master | Proporção total |
|---:|---:|---:|
| 2 | 2160 × 1350 | 1,6:1 |
| 3 | 3240 × 1350 | 2,4:1 |
| 4 | 4320 × 1350 | 3,2:1 |
| 5 | 5400 × 1350 | 4:1 |
| 6 | 6480 × 1350 | 4,8:1 |

Não presuma que 16:9 ou 21:9 atende a qualquer carrossel. Calcule a proporção pelo número e dimensão dos slides. Se a ferramenta não aceitar a proporção total, use um master SVG/HTML, um fluxo híbrido ou divida o panorama em segmentos compatíveis sem alegar continuidade exata ainda não validada. Nunca estique a imagem para encaixar.

## 4. Método A — panorama gerado por IA

Use apenas se o modelo/plataforma aceitar a proporção calculada. O prompt deve declarar:

- uma única imagem panorâmica sem bordas ou divisórias;
- proporção total, quantidade de painéis e dimensões de destino;
- coordenadas e percentuais das emendas (x = k × W; percentual = 100 × k/N);
- o elemento que cruza cada emenda e sua continuação do outro lado;
- elementos que precisam permanecer inteiros dentro de um slide;
- safe zones para headline, logo, CTA e informação essencial;
- perspectiva, luz, materiais, paleta e linguagem contínuas.

Limites: o modelo pode deslocar, duplicar, deformar ou interromper elementos nas emendas. O corte posterior pode ser exato sem que a cena seja coerente. Texto crítico, números, marcas, preços e CTA devem ser aplicados em camada editável se a tipografia nativa tiver risco de erro. Não gere imagens individuais separadas e alegue continuidade espacial matemática.

## 5. Método B — master SVG/HTML

Para precisão, construa a cena uma única vez no artboard total. Posicione formas e objetos que cruzam bordas em coordenadas globais; não recrie cópias separadas por slide.

Para SVG, mantenha um único viewBox mestre de N × W por H. Cada saída deve mudar apenas o viewBox para a janela correspondente, mantendo a escala, rotação, tamanho e coordenadas de todos os elementos.

Utilitário disponível: vector-studio/seamless_carousel.py

Exemplo:

    python vector-studio/seamless_carousel.py --input MASTER.svg --slides N --slide-width W --slide-height H --prefix nome --out-dir output/carousel

O utilitário valida o SVG e gera um SVG editável por viewport. Para PNG, renderiza o master uma única vez e corta cada imagem com coordenadas inteiras de pixel; depois recompõe as fatias e compara a reconstrução com o master. Isso evita variações de antialiasing de renderizadores ao desenhar viewports isoladas. O manifesto registra dimensões, offsets e hashes. O processo deve falhar se houver divergência.

Para HTML/CSS, um único master de largura N × W deve ser recortado por viewports com origem global; qualquer translação deriva de -i × W. Não posicione manualmente duplicatas independentes.

## 6. Método C — master híbrido

Quando fotografia ou ilustração raster atravessa slides, incorporar uma única fonte raster no master e dimensioná-la uma única vez. Aplicar tipografia, logo original, linhas, máscaras e grafismos em SVG sobre o mesmo sistema global. Fazer todos os recortes a partir desse master. Registrar proveniência e direitos do asset.

Não produzir cinco crops independentes com enquadramentos divergentes. Se a imagem panorâmica vier de IA, a coerência semântica das emendas ainda exige revisão visual.

## 7. Tipografia e safe zones

- Cada slide precisa funcionar individualmente e manter sua própria leitura.
- Headline, logo, CTA, rosto, produto e informação essencial ficam dentro das safe zones de cada slide.
- Elementos decorativos podem atravessar a emenda; texto essencial não deve ser dividido entre slides, salvo solicitação explícita.
- Preservar literalmente copy aprovada, acentos, pontuação, nomes e números.
- Continuidade nunca justifica reduzir texto a ponto de prejudicar a legibilidade.

## 8. QA obrigatório

### Matemático
- W_total = N × W e H_total = H.
- Cada viewport mede exatamente W × H.
- Offsets = 0, W, 2W, ... (N−1)W.
- Reunir os PNGs na ordem e comparar pixel a pixel com a renderização do master.
- Confirmar dimensões, ausência de gaps/sobreposição e manifesto completo.

### Visual
- Ampliar cada emenda e revisar forma, escala, perspectiva, cor, luz, alinhamento e continuidade.
- Verificar duplicações, cortes acidentais, saltos ou artefatos do gerador.
- Conferir cada slide isolado em tamanho de feed e em miniatura mobile.
- Inspecionar a faixa completa como composição única.
- Garantir que headline, logo, CTA e produtos não sejam cortados.

Relatar três resultados separados: corte matemático (passou/falhou), continuidade visual (aprovada/ajustes) e qualidade individual dos slides (aprovada/ajustes). Reconstrução pixel-perfect comprova apenas o corte/exportação, não aprova automaticamente a direção de arte.

## 9. Entrega

Quando o fluxo for executado, entregar master editável, PNGs individuais, preview da faixa completa, manifesto de dimensões/offsets/hashes e parecer separado de QA matemático e visual. Se não houver renderização real, declarar exatamente o que não foi testado.
