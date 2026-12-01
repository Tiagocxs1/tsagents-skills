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

## 1.1 Rota preferencial — Google Flow + Nano Banana 2.1

Quando o usuário indicar Google Flow/Nano Banana 2.1, gerar a imagem no próprio Flow e tratar o corte como uma etapa matemática posterior. Escolher o formato pelo tipo de continuidade desejada: panorama longo para muitos slides conectados ou pares horizontais para carrosséis de oito slides com maior variedade de direção de arte.

### Configuração da interface

- Usar a caixa de comando padrão do Flow, não o Agente, quando for necessário fixar o modelo: o Agente pode encaminhar a solicitação ao modelo que considerar melhor.
- Selecionar manualmente Nano Banana 2.1, modo Imagem, proporção indicada abaixo, uma saída por prompt e resolução adequada.
- Conferir o modelo e os controles disponíveis na interface antes de gerar.
- Documentação consultada em 01/12/2026: https://support.google.com/flow/answer/16729550 ; https://support.google.com/flow/answer/16352836 ; https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1

Nano Banana 2.1 documenta as proporções `1:1`, `3:2`, `2:3`, `3:4`, `1:4`, `4:1`, `4:3`, `4:5`, `5:4`, `1:8`, `8:1`, `9:16`, `16:9` e `21:9`, além de resoluções 1K, 2K e 4K. **8:5 não consta na lista documentada.** A lista visível no Flow prevalece; não presumir que aceita proporções arbitrárias.

### Rota A — quatro panoramas em pares para um carrossel de oito slides

Esta é a rota recomendada quando o briefing pede oito slides com variedade visual e continuidade espacial apenas entre cada par.

- Criar **quatro prompts independentes**. Cada prompt gera exatamente uma imagem panorâmica horizontal em `16:9`, que será convertida em dois slides consecutivos de `4:5`.
- Quatro imagens-mestre produzem oito slides finais: par 1 = slides 1–2; par 2 = slides 3–4; par 3 = slides 5–6; par 4 = slides 7–8.
- Cada imagem-mestre de destino precisa ter proporção `8:5` (duas telas 4:5 lado a lado). Como 8:5 não é uma saída nativa documentada, selecionar `16:9` no Flow e usar o modo `cover` do fatiador para fazer um corte central, sem deformação, até a proporção exata de 8:5.
- O fatiador calcula o corte usando as dimensões reais do arquivo. Não fixar cegamente um percentual de corte: dimensões raster podem variar ou ser arredondadas pela plataforma.
- Após a normalização, a emenda fica exatamente no centro, em `x = 50%`. Cada metade tem proporção `4:5` e vira um slide de `1080 × 1350 px`.
- Executar o fatiador uma vez para cada imagem, com `--slides 2 --slide-width 1080 --slide-height 1350 --fit cover`, ou usar o workflow batch `Google Flow — Four Pair / Eight Slide Carousel` para processar os quatro arquivos numa única execução.
- **Não selecionar 9:16 para criar um par lado a lado.** 9:16 é vertical e serve para uma arte individual; não tem geometria compatível com duas telas 4:5 lado a lado. Se a interface estiver em 9:16, mudar para 16:9 antes de gerar.

#### Uma única direção de arte para os oito slides

**Não interpretar oito slides como oito estilos visuais.** Em uma campanha de marca, isso fragmenta o conjunto, quebra a hierarquia, confunde a identidade e pode produzir uma colagem de linguagens sem coerência. O padrão obrigatório é um único *Campaign Art Direction Lock* aplicado a todos os prompts e a todos os slides.

- Os quatro prompts devem repetir as mesmas regras de linguagem visual, renderização, paleta, luz, contraste, materialidade, tratamento tonal e identidade da marca.
- A variação acontece por meio da narrativa, do ambiente, do protagonista, da ação, do plano, do ângulo, da escala e do enquadramento — não pela troca de estilo (ex.: blueprint, brutalismo, colagem, fotografia macro) a cada slide.
- Dentro de cada panorama de duas telas, ambas as metades pertencem à mesma cena e à mesma linguagem fotográfica. A transição é espacial/narrativa, nunca uma mudança brusca de técnica ou estética.
- Entre os quatro panoramas, manter a mesma assinatura de campanha. Pode mudar o cenário específico e a ação, mas não a lente/família de câmera sem motivo, a lógica de luz, o tratamento de cor, o tipo de render ou o padrão de contraste.
- Não usar oito estilos, oito fontes, oito layouts pré-formatados nem oito protagonistas aleatórios. Só variar estilos se o usuário solicitar explicitamente uma campanha multiestilo e aprovar essa escolha antes da geração.
- A matriz dos oito slides deve ser revisada como uma campanha única antes de escrever prompts: função narrativa, assunto, cenário, personagem/produto, plano, ação, ponto focal e área de copy.

#### Referências persistentes no Google Flow — piloto antes do lote

Quando forem necessárias quatro gerações independentes, não confiar apenas na repetição textual do prompt para manter identidade e estilo.

1. Se houver um personagem humano recorrente, consultar `human-forge/SKILL.md` e a ficha individual em `brands/<slug>/characters/`. Gerar e aprovar primeiro a imagem MASTER do personagem, se ainda não existir. Para campanhas Guardian/App Guardian, usar a ficha COM-09 Pedro; anexar a mesma MASTER em todas as gerações em que Pedro aparecer.
2. Gerar a primeira dupla como piloto, com a direção de arte completa. Revisar capa, cena, realismo, materiais, luz, paleta, profundidade, emenda e adequação ao serviço. Não iniciar os outros seis slides enquanto o piloto não estiver aprovado.
3. Após a aprovação, definir o panorama do piloto como **Campaign Visual Master**. Guardar essa referência no mesmo projeto Flow.
4. Em cada prompt posterior, anexar o Campaign Visual Master para controlar apenas linguagem de imagem, realismo, iluminação, materialidade, contraste, tratamento tonal e paleta. Anexar também a MASTER do personagem quando ele aparecer, controlando exclusivamente identidade humana.
5. Não usar a geração mais recente como nova referência. O Campaign Visual Master e a personagem MASTER permanecem constantes para todo o lote; isso evita deriva progressiva.
6. Explicitar no prompt o papel de cada referência: visual master controla o tratamento; character master controla somente a identidade; o novo prompt controla cena, ação, enquadramento e composição. Não copiar a composição da imagem piloto nem introduzir personagens/cenas que não pertencem ao slide atual.
7. Se a interface ou o modelo não permitir anexar e reutilizar as referências necessárias, interromper o lote e informar a limitação. Não alegar consistência garantida só por repetir o texto.


#### Tipografia e copy publicitária — escolher o modo pelo resultado solicitado

Não entregar uma fotografia vazia quando o usuário pede um anúncio final. Distinguir a etapa de geração da imagem do arquivo publicitário concluído.

- **Modo hybrid/editable (padrão para anúncios e posts com exigência de marca/legibilidade):** gerar uma fotografia com composição publicitária no modelo de imagem; depois integrar copy, display typography, máscaras de contraste, grafismos e logo original em SVG/Figma/Canva. A entrega final é a peça completa, nunca apenas a foto.
- **Modo native-ad:** usar quando o usuário pedir explicitamente lettering dentro do gerador ou quando um piloto provar qualidade tipográfica confiável para aquela campanha. Incluir a copy literal, hierarquia e safe zones. Não assumir que repetir a fonte no prompt garante consistência.
- **Modo image-only:** somente quando o usuário pedir fotografia-base, asset visual ou fundo sem texto. Não usar esse modo como entrega final quando o briefing pede anúncio completo.
- Em todas as modalidades, usar a mesma família, papéis, escala relativa, tracking, leading, margem, cores e tratamento em todos os slides. Não permitir que cada geração invente uma fonte.
- Respeitar a fonte oficial quando houver. Se o Brand Profile não declarar fonte, escolher uma direção provisória, documentar que não é oficial e manter a escolha em todos os slides.
Para a campanha Guardian/App Guardian, documentada em `examples/guardian-app-guardian-ad-campaign-v6.md`, o Brand Profile não identifica uma fonte oficial. Usar **Archivo Black / Archivo 900** para display e **DM Sans 600–700** para apoio e CTA, como direção provisória desta campanha, não como tipografia oficial. A antiga direção Manrope/native-ad está obsoleta.
Na campanha App Guardian, a identidade cromática deve estar presente no próprio anúncio: navy em grandes planos/máscaras, vermelho como Red Slab/diagonal tipográfica, branco como cor principal de texto e ciano apenas como marcador de precisão quando houver função visual clara. Cada arte precisa conter uma composição gráfica própria — tipografia display, recortes fotográficos e formas sólidas — e não apenas texto sobre fotografia. Não exigir todos os efeitos em cada slide:
A campanha App Guardian é uma exceção deliberada ao modo hybrid/editable padrão: o usuário quer ver a copy e os elementos gráficos dentro da imagem gerada no Flow, portanto executar primeiro em native-ad. Cada metade do panorama deve sair como anúncio completo, com headline literal, tipografia display, Red Slabs, Navy Cutouts, recortes fotográficos e hierarquia publicitária. O SVG editável é fallback exclusivo para corrigir erros de caracteres ou logo, preservando o restante da composição. A primeira dupla deve ser um piloto publicitário completo: slides 1 e 2 com fotografia, copy, formas gráficas, tratamento cromático e logo original reservado para aplicação do arquivo oficial. O slide 2 deve apresentar o nome App Guardian; “condomínio na palma da mão” é benefício, não nome de produto. O slide 8 deve usar a CTA aprovada “Conheça o App Guardian e tenha o condomínio na palma da mão.” Não aprovar nem mostrar apenas o panorama fotográfico como peça pronta. Salvar a imagem aprovada como Campaign Visual Master.
- O logo oficial pode ser inserido depois a partir do arquivo original; nunca pedir ao modelo para redesenhá-lo.

#### Geometria de cada par — duas pranchas 4:5 dentro de uma origem 16:9

O prompt solicita uma única imagem horizontal `16:9`, mas a arte é desenhada sobre duas pranchas verticais invisíveis de `4:5`, lado a lado. Cada prancha recebe sua copy independente. A imagem inteira é uma única cena contínua, não um diptych.

**Ordem matemática obrigatória:**
1. Fazer o corte central horizontal da origem 16:9 para obter o master `8:5`.
2. Dividir o master 8:5 exatamente ao meio, na vertical.
3. Exportar cada metade em `1080 × 1350 px` (`4:5`).
4. Nunca dividir a origem 16:9 diretamente ao meio antes de fazer o crop central.

Exemplo em 3840 × 2160: o master retido mede 3456 × 2160 e ocupa x=192–3648; as bordas x=0–192 e x=3648–3840 são sangria descartável de 5% em cada lado. A prancha esquerda é x=192–1920; a direita x=1920–3648. Cada uma mede 1728 × 2160, exatamente 4:5.

| Área na origem 16:9 | Função |
|---|---|
| x=0–5% | sangria lateral esquerda, sem conteúdo essencial |
| x=5–50% | frame esquerdo, post A |
| x=50% | emenda real entre os posts |
| x=50–95% | frame direito, post B |
| x=95–100% | sangria lateral direita, sem conteúdo essencial |

**Composição no prompt:**
- Tratar os dois frames como duas pranchas de design independentes dentro de uma fotografia panorâmica única.
- Frame esquerdo: copy A completa dentro da sua safe zone. Frame direito: copy B completa dentro da sua safe zone. Não dividir uma frase entre os dois.
- A cena, câmera, perspectiva, arquitetura, luz e momento são contínuos de ponta a ponta. Não criar duas fotos, ambientes ou enquadramentos.
- Definir pelo menos um *bridge element* que atravesse intencionalmente x=50% — uma faixa diagonal Guardian, plano arquitetônico, corrimão, balcão, braço/objeto ou outro elemento narrativo. A continuação deve coincidir em direção, escala, perspectiva, cor, material e luz.
- O elemento que atravessa pode ser fotográfico ou gráfico. Ele conecta os posts no swipe, mas nunca carrega texto obrigatório. Não cortar rostos, logotipos, nomes do app, telas ou detalhes críticos pela emenda.
- Manter copy, logo e elementos essenciais fora da sangria de 5% e afastados da emenda central. Não desenhar borda, gutter, moldura, linha divisória, marca de corte ou número.
- Cada crop precisa funcionar sozinho no feed e também revelar continuidade quando o usuário deslizar para o próximo.

O fatiador `vector-studio/slice_panorama.py` já calcula o crop pela dimensão real do arquivo, normaliza para `2160 × 1350` e divide em duas imagens `1080 × 1350`. Não inventar pixels de corte nem deformar a imagem.

### Rota B — um panorama longo para vários slides

Use quando o usuário pedir uma única cena contínua em três ou mais slides, com origem visual única.

Defina `N` = número de slides, `W` = largura de cada slide e `H` = altura de cada slide. O panorama alvo é `W_total = N × W`, `H_total = H`, `R_alvo = N × W / H`. Para slides 4:5, `R_alvo = 0,8 × N`.

| Slides 4:5 | Panorama alvo | Opção Flow indicada | Faixas de cada slide |
|---:|---:|---:|---:|
| 2 | 1,6:1 | 16:9, corte central para 8:5 | 0–50%, 50–100% |
| 3 | 2,4:1 | 21:9, corte central | três faixas de 33,333% |
| 4 | 3,2:1 | 4:1, corte central | quatro faixas de 25% |
| 5 | 4:1 | **4:1 exato** | **cinco faixas de 20%** |
| 6 | 4,8:1 | 4:1, corte vertical central | seis faixas de 16,667% |
| 7 | 5,6:1 | comparar 4:1 e 8:1 pela área retida | sete faixas de 14,286% |
| 8 | 6,4:1 | 8:1, corte lateral central | oito faixas de 12,5% |

Escolha a proporção suportada que maximize a área retida sem deformar. Calcular e documentar o corte com base nas dimensões reais da imagem. Não deixar copy, rostos, produto ou logo na área descartável.

### Estrutura do prompt panorama

- Pedir uma única imagem na proporção selecionada; nunca solicitar uma imagem por slide quando a continuidade espacial for necessária.
- Declarar quantidade de zonas de corte, dimensões finais e limites percentuais de cada região.
- Colocar a copy completa de cada slide dentro de sua própria região, literal e em português brasileiro.
- Especificar o elemento gráfico/cênico que atravessa cada emenda e descrever a continuidade exata de forma, escala, cor e direção.
- Cada recorte precisa funcionar isoladamente; a imagem inteira deve formar uma composição conectada.
- Emendas são coordenadas invisíveis de corte, não separadores desenhados.
- Proibir numeração, marcas de corte, pseudo-texto, colagens, storyboards, duplicação de objetos e copy cruzando emendas.

Depois da geração, baixar a imagem original e executar `vector-studio/slice_panorama.py`. O script ajusta o panorama sem esticá-lo, redimensiona a fonte inteira uma única vez, corta cada segmento e comprova a reconstrução pixel a pixel.

**Privacidade:** não commitar imagem ou arte privada de cliente no repositório público `tsagents-skills`. Manter no GitHub apenas motor, skills, testes e prompts não confidenciais. Usar anexo de trabalho ou repositório privado para as imagens geradas.

Se o usuário escolheu explicitamente Google Flow, não substituir essa rota por SVG como solução principal. SVG permanece fallback quando a proporção necessária não for viável ou quando o conteúdo exigir coordenadas/vetores precisos.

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


## Brief ativo — campanha Guardian App Guardian

Para a campanha atual de oito slides da Guardian, usar o briefing específico [Guardian — App Guardian / campanha publicitária v6](./examples/guardian-app-guardian-ad-campaign-v6.md). Não usar os briefings v3, v4 e v5, que foram descontinuados.

Cada prompt gera uma única cena contínua 16:9 com dois frames 4:5 invisíveis; cada frame tem sua própria copy, e pelo menos um elemento fotográfico ou gráfico cruza a emenda central como bridge element. O corte é primeiro para 8:5 e só depois dividido em duas metades 4:5. A progressão é: slide 1 apresenta a dor; slide 2 apresenta o App Guardian e o benefício “condomínio na palma da mão”; slides 3–4 contextualizam a operação; slides 5–6 mostram monitoramento de dispositivos e avisos sobre eventos importantes; slide 7 apresenta o benefício para a gestão; slide 8 usa a CTA “Conheça o App Guardian e tenha o condomínio na palma da mão.”