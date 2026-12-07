---
name: seamless-carousel-engine
description: Planejar, construir, fatiar e validar carrosséis com continuidade visual matemática entre slides, usando panorama gerado ou master SVG/HTML em coordenadas globais.
---

# Seamless Carousel Engine — TS Digitais

Ativar quando um carrossel precisa manter continuidade visual/espacial entre slides. Em panorama fatiado, a origem deve ser uma única arte contínua: a mesma imagem-base, cena, composição global, enquadramento, luz e tratamento atravessam os recortes. A emenda é apenas uma coordenada de corte invisível, nunca uma divisão desenhada. A copy muda por slide; a imagem e a composição visual não viram duas peças independentes.

## Regra universal de capa, slides intermediários e encerramento

Em qualquer carrossel, as regras de navegação e identidade são aplicadas uma única vez por carrossel completo, nunca uma vez por prompt, panorama ou par:
- **Slide 1 geral:** logo oficial + botão/pill “Arraste para o lado →” (ou equivalente localizado).
- **Slides intermediários:** não repetir o logo da marca, o botão de swipe nem o CTA final, salvo se o briefing pedir expressamente uma assinatura recorrente.
- **Último slide geral:** logo oficial + botão/pill de CTA comercial. Usar a chamada aprovada; na ausência de texto específico, uma opção padrão é “FALE CONOSCO PELO LINK NA BIO”.
- Quando um carrossel de oito slides for gerado em quatro panoramas, Pair 1 = slides 1–2, Pair 2 = 3–4, Pair 3 = 5–6 e Pair 4 = 7–8. Portanto, só o slide 1 do Pair 1 recebe swipe/logo; somente o slide 8 do Pair 4 recebe logo/CTA final. Os slides 3, 5 e 7 não são capas.
- O prompt de cada par deve declarar explicitamente quais elementos pertencem ao slide daquele par e proibir os elementos de capa/encerramento nos demais slides.

## Direção de arte específica — Guardian Seg

Quando a marca for Guardian, aplicar também `brands/guardianseg/VISUAL-ART-DIRECTION.md`. A continuidade matemática não deve reduzir a direção de arte a uma fotografia panorâmica com copy sobreposta. Para pares 16:9, construir uma única janela fotográfica arquitetônica central, contínua através da emenda, ladeada por dois campos gráficos navy onde ficam as copies independentes. Usar máscaras/bordas diagonais vermelhas para recortar as laterais da fotografia; jamais usar a faixa vermelha como divisor na emenda central. No slide esquerdo, copy no campo navy externo esquerdo e foto no lado interno direito; no slide direito, foto no lado interno esquerdo e copy no campo navy externo direito. As colunas devem continuar dentro das safe zones e manter o corredor central de 160 px sem texto. O resultado de cada crop deve ser uma peça publicitária vertical completa, com campo gráfico e foto integrada. Para painel 4:5 isolado, usar placa navy em camadas, foto assimétrica recortada, borda/forma vermelha, headline condensada branca e palavra destacada em faixa vermelha; CTA/logo obedecem à posição do slide no carrossel inteiro.

## 1. Classificar antes de produzir

- Continuidade de sistema: slides independentes com identidade comum. Não exige panorama.
- Continuidade de borda: um ou mais elementos atravessam páginas. Exige origem espacial comum.
- Panorama raster: uma imagem larga será cortada em segmentos.
- Master vetorial/código: uma cena SVG/HTML/CSS é composta em coordenadas globais e recortada em viewports.
- Híbrido: uma imagem raster única no fundo e texto/grafismos vetoriais no mesmo master.

Uma borda contínua é uma escolha narrativa, não uma obrigação de todo carrossel. Não usar panorama se a solicitação pede apenas consistência de estilo.

## 1.1 Rota preferencial — Google Flow + Nano Banana 2.1

Quando o usuário indicar Google Flow/Nano Banana 2.1, gerar a imagem no próprio Flow e tratar o corte como etapa matemática posterior. **Padrão TS: usar pares horizontais 16:9, um prompt e uma origem contínua para cada dupla de slides 4:5.** Usar panorama longo 4:1/8:1 somente quando o usuário solicitar expressamente uma única origem contínua para todo o carrossel.

### Configuração da interface

- Usar a caixa de comando padrão do Flow, não o Agente, quando for necessário fixar o modelo: o Agente pode encaminhar a solicitação ao modelo que considerar melhor.
- Selecionar manualmente Nano Banana 2.1, modo Imagem, proporção indicada abaixo, uma saída por prompt e resolução adequada.
- Conferir o modelo e os controles disponíveis na interface antes de gerar.
- Documentação consultada em 01/12/2026: https://support.google.com/flow/answer/16729550 ; https://support.google.com/flow/answer/16352836 ; https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1

Nano Banana 2.1 documenta as proporções `1:1`, `3:2`, `2:3`, `3:4`, `1:4`, `4:1`, `4:3`, `4:5`, `5:4`, `1:8`, `8:1`, `9:16`, `16:9` e `21:9`, além de resoluções 1K, 2K e 4K. **8:5 não consta na lista documentada.** A lista visível no Flow prevalece; não presumir que aceita proporções arbitrárias.


## 1.2 Rota padrão TS por pares 16:9

Como padrão, cada prompt gera exatamente dois slides 4:5 em uma imagem contínua 16:9. Essa preferência explícita prevalece sobre as rotas de panorama único 4:1/8:1. A rota por pares é útil quando se deseja continuidade forte dentro de cada dupla, mantendo liberdade de enquadramento e narrativa entre duplas.

Para Guardian, usar o gabarito de três retângulos documentado para o fatiador:
- Origem: 2400 × 1350 px (16:9).
- Crop final central: 2160 × 1350 px, x=120–2280 e y=0–1350; os 120 px externos de cada lado são sangria descartável.
- Slide esquerdo: x=120–1200; slide direito: x=1200–2280; cada um resulta em 1080 × 1350 px.
- Safe zone esquerda: x=230–1120, y=50–1300; direita: x=1280–2170, y=50–1300.
- Coluna máxima de texto: x=324–1026 (esquerda) e x=1374–2076 (direita), no máximo 702 px de largura.
- Corredor central sem copy: x=1120–1280, 80 px para cada lado da emenda x=1200. Não criar vazio visual; a cena continua normalmente.
- Logo e pills de navegação/CTA ficam inteiros dentro da safe zone do slide a que pertencem; headlines, apoios e CTA respeitam a coluna tipográfica máxima.
- Em outra resolução, escalar os limites proporcionalmente ou usar os percentuais: crop x=5%–95%; safe zones x=9,5833%–46,6667% e x=53,3333%–90,4167%; colunas de copy x=13,5%–42,75% e x=57,25%–86,5%; corredor sem copy x=46,6667%–53,3333%; y=3,7037%–96,2963%.

Quantidade ímpar: para cinco slides, gerar Pair 1 (1–2), Pair 2 (3–4) e o slide 5 em uma imagem individual 4:5. Para sete slides, gerar três pares e um último 4:5. Não acrescentar, duplicar nem eliminar slide para fechar pares.

Navegação e identidade: somente slide 1 geral recebe logo + “Arraste para o lado →”; somente último slide global recebe logo + CTA aprovado. Não reiniciar logo, swipe ou CTA no início de novos pares.

Fatiamento: usar o script/workflow do projeto em modo --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. Validar dimensões raster e manifesto após o crop central; não esticar. Revisar primeiro um par piloto, incluindo ambos os recortes isoladamente, a emenda e safe zones, antes de processar o lote. Esta geometria Guardian não deve ser transferida a outras marcas sem verificar seu fatiador.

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
Para a campanha Guardian/App Guardian, documentada em `examples/guardian-app-guardian-ad-campaign-v8.md`, o Brand Profile não identifica uma fonte oficial. Usar **Archivo Black / Archivo 900** para display e **DM Sans 600–700** para apoio e CTA, como direção provisória desta campanha, não como tipografia oficial. A antiga direção Manrope/native-ad está obsoleta.
Na campanha App Guardian, a identidade cromática deve estar presente no próprio anúncio: navy em grandes planos/máscaras, vermelho como Red Slab/diagonal tipográfica, branco como cor principal de texto e ciano apenas como marcador de precisão quando houver função visual clara. Cada arte precisa conter uma composição gráfica própria — tipografia display, recortes fotográficos e formas sólidas — e não apenas texto sobre fotografia. Não exigir todos os efeitos em cada slide:
A campanha App Guardian é uma exceção deliberada ao modo hybrid/editable padrão: o usuário quer ver a copy e os elementos gráficos dentro da imagem gerada no Flow, portanto executar primeiro em native-ad. Cada metade do panorama deve sair como anúncio completo, com headline literal, tipografia display, Red Slabs, Navy Cutouts, recortes fotográficos e hierarquia publicitária. O SVG editável é fallback exclusivo para corrigir erros de caracteres ou logo, preservando o restante da composição. A primeira dupla deve ser um piloto publicitário completo: slides 1 e 2 com fotografia, copy, formas gráficas, tratamento cromático e logo original reservado para aplicação do arquivo oficial. O slide 2 deve apresentar o nome App Guardian; “condomínio na palma da mão” é benefício, não nome de produto. O slide 8 deve usar a CTA aprovada “Conheça o App Guardian e tenha o condomínio na palma da mão.” Não aprovar nem mostrar apenas o panorama fotográfico como peça pronta. Salvar a imagem aprovada como Campaign Visual Master.
- O logo oficial deve aparecer na capa e no último slide, a partir do arquivo original do cliente anexado como referência/asset; nunca pedir ao modelo para redesenhá-lo. Para carrosséis de qualquer cliente, a capa também recebe um botão/pill de swipe com seta à direita e texto localizado (PT-BR padrão: “Arraste para o lado”). Se a IA não respeitar o logo original, aplicar o asset em pós-produção.

#### Geometria Guardian — três retângulos invisíveis em uma origem 16:9

Para a campanha Guardian App Guardian v8, cada prompt deve gerar uma única imagem horizontal 16:9. A composição usa três retângulos concêntricos de referência, invisíveis no resultado:

1. **Retângulo 1 — origem:** 2400 × 1350 unidades (16:9).
2. **Retângulo 2 — crop final:** 2160 × 1350 unidades, centralizado em x=120–2280 e y=0–1350. Os 120 px externos de cada lado são sangria descartável. O crop contém duas pranchas finais 4:5: esquerda x=120–1200; direita x=1200–2280.
3. **Retângulo 3 — área interna protegida:** 1940 × 1250 unidades, centralizado no crop, em x=230–2170 e y=50–1300.

**Vão central de copy:** a emenda está em x=1200. Reservar um corredor sem texto de 160 px, de x=1120 a x=1280 — exatamente 80 px para cada lado da emenda. Esse corredor já está descontado do retângulo interno; não descontar outra margem de 160 px nas bordas externas.

**Safe zones e colunas tipográficas independentes:**
- Safe zone do slide esquerdo: x=230–1120, y=50–1300; largura 890 px.
- Coluna máxima de copy do slide esquerdo: x=324–1026, y=50–1300; largura 702 px.
- Safe zone do slide direito: x=1280–2170, y=50–1300; largura 890 px.
- Coluna máxima de copy do slide direito: x=1374–2076, y=50–1300; largura 702 px.

A coluna de 702 px equivale a 65% da largura final de cada slide (1080 px) e fica centralizada dentro da safe zone de 890 px. Nenhuma linha de copy ou forma gráfica que carregue texto pode ultrapassar 702 px de largura. Se uma palavra não couber, alterar escala/entrelinha/quebra, mantendo legibilidade — nunca esticar, comprimir ou deslocar texto para a emenda. O corredor central de exclusão tipográfica não é um espaço visual vazio: fotografia, fundo e grafismos continuam através dele. Não é necessário criar um bridge element; a própria arte panorâmica contínua garante a continuidade.

**Percentuais para renderizações com resolução diferente de 2400 × 1350:**
- Crop central: x=5%–95%, y=0%–100%.
- Área interna: x=9,5833%–90,4167%, y=3,7037%–96,2963%.
- Safe zone esquerda: x=9,5833%–46,6667%, y=3,7037%–96,2963%.
- Safe zone direita: x=53,3333%–90,4167%, y=3,7037%–96,2963%.
- Coluna máxima de copy esquerda: x=13,5%–42,75%, y=3,7037%–96,2963%.
- Coluna máxima de copy direita: x=57,25%–86,5%, y=3,7037%–96,2963%.
- Corredor sem texto: x=46,6667%–53,3333%.

Guias são instruções geométricas, não elementos gráficos: jamais desenhar molduras, retângulos, bordas, divisores, gutters visíveis, linhas de corte, números ou rótulos. A posição da emenda deve ser visualmente imperceptível; a imagem não pode parar, clarear, escurecer ou mudar de composição no centro.

**Pós-geração:** o fatiador vector-studio/slice_panorama.py faz crop central da origem 16:9 para master 2160 × 1350 e divide em duas imagens 1080 × 1350. Executar com --slides 2 --slide-width 1080 --slide-height 1350 --fit cover. O script calcula a janela com base nos pixels reais; não fixar coordenadas de origem nem esticar a imagem. Depois, verificar se a composição respeitou as zonas da copy — corte matemático correto não corrige texto fora de área.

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
| 8 | 6,4:1 | 8:1 como origem, crop lateral central para reter 80% da largura | oito faixas de 12,5% da área retida |
| 9 | 7,2:1 | 8:1 como origem, crop lateral central para reter 90% da largura | nove faixas de 11,111% da área retida |
| 10 | **8:1** | **8:1 exato, sem crop** | **dez faixas iguais de 10%** |

Escolha a proporção suportada que maximize a área retida sem deformar. Calcular e documentar o corte com base nas dimensões reais da imagem. Não deixar copy, rostos, produto ou logo na área descartável.


### Rota B1 — alternativa de panorama único 8:1 para dez slides 4:5

Usar somente quando o usuário solicitar expressamente uma única origem 8:1 para todo o carrossel: **um prompt, uma imagem panorâmica 8:1 e dez recortes iguais**. Não criar dez imagens independentes nem cinco pares separados.

**Geometria exata (exemplo final 1080 × 1350):**
- Master: 10.800 × 1.350 px, proporção 8:1.
- Cada slide: 1.080 × 1.350 px, proporção 4:5.
- Faixa `i` (índice de 0 a 9): `x = i × 10%` até `(i + 1) × 10%` da largura total, altura integral.
- Linhas de corte: x = 10%, 20%, 30%, 40%, 50%, 60%, 70%, 80% e 90%.
- Manter no mínimo 1,5% da largura de cada slide como margem interna livre em cada lateral da faixa. Isso equivale a 0,15% da largura total do panorama por lado. A margem é um mínimo; ampliar quando a copy, o logo ou a safe zone da plataforma exigir.

**Resolução da geração — não confundir proporção com resolução:** a tabela oficial do Nano Banana 2.1 informa, para 8:1, aproximadamente 3.072 × 384 px em 1K, 6.144 × 768 px em 2K e 12.288 × 1.536 px em 4K. Assim, cada faixa nativa tem cerca de 307 × 384 px, 614 × 768 px ou 1.229 × 1.536 px, respectivamente. Para export final de 1080 × 1350, priorizar 4K: as faixas oferecem pixels suficientes para reduzir até o tamanho final. 2K e 1K servem para estudo de conceito/layout, não devem ser aprovados como masters finais 1080 × 1350 sem uma etapa de super-resolução validada.

**Composição e narrativa — panorama cinematográfico, não deck de slides:**
- Tratar as dez faixas como coordenadas invisíveis de recorte e áreas seguras para copy, nunca como dez quadros, cartões ou cenas independentes. O resultado deve parecer uma única fotografia publicitária panorâmica ou uma única cena 3D/fotorrealista ampla, não uma apresentação, storyboard, mosaico ou sequência de layouts.
- Construir um espaço contínuo com foreground, midground e background coerentes. Manter o mesmo ambiente, geometria arquitetônica, horizonte, perspectiva, direção de luz, sombras, paleta e materialidade através dos dez recortes.
- Criar um fio visual dominante que atravesse várias faixas. A progressão acontece por deslocamento espacial, profundidade, revelação natural de detalhes e evolução da ação dentro do mesmo local — não por troca de fundo, mudança de cenário, repetição de cartões ou reinício de composição a cada 10%.
- Não exigir um ponto focal isolado em cada faixa. Permitir que objetos, arquitetura, pessoas secundárias, luz e grafismos atravessem duas ou mais faixas. Cada crop herda a mesma cena e usa a copy local para comunicar sua ideia, sem receber um painel próprio.
- Usar foreground real quando a ideia comportar: produto autêntico, objeto contextual ou detalhe arquitetônico próximo da câmera. Se houver produto identificável, anexar a referência exata do modelo; preservar forma, proporção, marca, botões, lentes, conectores e detalhes. Integrar escala, perspectiva, foco, oclusão, luz de contato e sombra ao ambiente. Nunca inventar outro modelo, kit ou recurso. Produto ilustrativo não pode sugerir instalação, cliente ou case real.
- Variar a posição e o alinhamento dos blocos de copy dentro das zonas seguras, mantendo a mesma família e hierarquia tipográfica. Evitar dez headlines no mesmo lugar com a mesma caixa, dez fundos escuros idênticos, faixas de texto repetidas ou qualquer estrutura visual de slide.
- Slide 1: capa com gancho forte, logo oficial e “Arraste para o lado →”. Slides 2–9: progressão narrativa, uma ideia por slide, sem logo repetido, swipe ou CTA final. Slide 10: conclusão, CTA comercial aprovado e logo oficial.
- Elementos cênicos, arquitetura, superfícies e grafismos podem atravessar as linhas de corte. Não colocar palavras, headlines, números, rostos principais, logos, CTA ou o produto protagonista exatamente sobre as emendas nem permitir que sejam divididos.
- Não desenhar linhas, guias, divisores, molduras, gutters, cartões, painéis, cenários em blocos, áreas vazias ou marcadores para indicar cortes. Manter copy integral dentro da faixa correspondente, com pelo menos 1,5% de margem livre em cada lateral. Preservar logo e produto originais como assets; se o modelo os alterar, compor os arquivos originais em pós-produção.

**Fatiamento e validação:**
1. Baixar a imagem original sem recompressão adicional, quando possível, e conferir as dimensões reais e a proporção `largura / altura`.
2. Para o master de 1080 × 1350 por slide, executar `python vector-studio/slice_panorama.py --input panorama-8x1.png --slides 10 --slide-width 1080 --slide-height 1350 --fit strict --prefix campanha-8x1 --out-dir output/campanha-8x1`.
3. O slicer normaliza a imagem panorâmica inteira proporcionalmente para um master de 10.800 × 1.350 px e só depois cria dez faixas inteiras de 1.080 × 1.350 px. Em uma origem 8:1 exata, não há crop; há apenas redimensionamento proporcional do panorama inteiro. Isso evita depender de divisões fracionárias em uma fonte como 12.288 px, cuja largura não é divisível por dez.
4. O modo `strict` rejeita proporções com diferença superior à tolerância configurada (1% por padrão). Se a proporção divergir mais, não usar `cover` automaticamente: avaliar uma correção intencional ou voltar ao método de pares/segmentos. Nunca esticar a imagem.
5. Revisar os dez arquivos individualmente e em sequência: texto, rostos, emendas, margens, legibilidade, logo do slide 1 e logo/CTA do slide 10. O manifesto deve registrar proporção, caixa de crop, offsets, dimensões, hashes e reconstrução pixel a pixel. Um crop matematicamente correto não garante que a arte gerada respeitou o layout.

**Prompt e saída:** declarar explicitamente “one continuous 8:1 panorama for exactly ten 4:5 slides”, dez zonas de 10%, coordenadas das nove emendas, copy de cada slide separada e regras de margem. A unidade de geração no contrato de lote é um único bloco `CARROSSEL`, não dez blocos `POST` nem cinco blocos `PAIR`.

### Rota B2 — alternativa de panorama único 4:1 para cinco slides 4:5

Usar somente quando o usuário solicitar expressamente uma única origem 4:1 para todo o carrossel: **um prompt CARROSSEL, uma imagem panorâmica 4:1 e cinco recortes iguais**.

**Geometria exata (exemplo final 1080 × 1350):**
- Master normalizado: 5.400 × 1.350 px, proporção 4:1.
- Cada slide final: 1.080 × 1.350 px, proporção 4:5.
- Faixa `i` (índice de 0 a 4): `x = i × 20%` até `(i + 1) × 20%` da largura total, altura integral.
- Linhas de corte: x = 20%, 40%, 60% e 80%.
- Margem segura: manter no mínimo 2,0% da largura de cada slide livre em cada lateral. Isso corresponde a 0,4% da largura total do panorama por lado. Aumentar quando headline, produto, logo, CTA ou safe zone da plataforma exigirem.

**Composição: uma cena contínua, não cinco layouts:**
- As cinco faixas são somente coordenadas de recorte e áreas seguras para a copy. A imagem precisa parecer uma única tomada panorâmica, com o mesmo espaço físico, arquitetura, perspectiva, horizonte, câmera, iluminação, sombras, materiais e tratamento cromático.
- Não criar cinco fundos, cenários, cards, molduras, quadrantes, painéis ou composições de apresentação. Não reiniciar o ponto de vista a cada 20%.
- Construir foreground, midground e background contínuos. Permitir que arquitetura, superfícies, objetos contextuais e grafismos atravessem duas ou mais faixas.
- A narrativa deve evoluir espacialmente na mesma cena. Não exigir um protagonista isolado por faixa nem um layout tipográfico idêntico em todos os recortes.
- Variar apenas o alinhamento e as quebras de linha da copy dentro das zonas seguras. Quando a consistência de escala for importante, travar tamanho/cap-height de headline e apoio em toda a série; nunca ampliar slides com pouco texto nem encolher o slide com texto longo.
- Quando houver produto identificável, usar referência exata do modelo e integrá-lo em foreground com escala, perspectiva, foco, oclusão, luz, sombra e contato físico plausíveis. Não inventar carcaças, acessórios, especificações, interfaces, capacidades ou instalações reais.
- Manter headline, apoio, rostos principais, mãos essenciais, produto protagonista, logo e CTA inteiros dentro da faixa correspondente, fora das quatro emendas.
- Não desenhar linhas, guias, divisores, gutters, bordas, molduras, áreas vazias ou marcadores de corte. O fundo e a cena continuam normalmente através das emendas.

**Narrativa-base de cinco slides:**
1. Slide 1 — capa/abertura: gancho e promessa específica; logo original + “ARRASTE PARA O LADO →”.
2. Slide 2 — problema/contexto: necessidade, desafio ou contexto do público.
3. Slide 3 — solução/método: processo, infraestrutura, método ou solução.
4. Slide 4 — benefícios/resultado: valor entregue ou aplicação; sem claims não comprovados.
5. Slide 5 — CTA/encerramento: síntese comercial, CTA aprovado e logo original.
Slides 2–4 não recebem logo, swipe ou CTA final.

**Resolução, fatiamento e QA:**
1. Definir a resolução no Flow separadamente da proporção e conferir as dimensões reais da saída.
2. Normalizar o panorama inteiro proporcionalmente para 5.400 × 1.350 px e só então cortar cinco arquivos de 1.080 × 1.350 px; nunca esticar nem redimensionar cada faixa separadamente.
3. Executar `python vector-studio/slice_panorama.py --input panorama-4x1.png --slides 5 --slide-width 1080 --slide-height 1350 --fit strict --prefix campanha-4x1 --out-dir output/campanha-4x1`.
4. O modo `strict` usa tolerância padrão de 1%. Se a proporção real divergir mais, não usar `cover` automaticamente: corrigir a origem ou regenerar em 4:1.
5. Revisar primeiro a imagem inteira, depois as quatro emendas ampliadas e os cinco recortes isolados. Validar copy, margens, escala tipográfica, produto, logo de capa e logo/CTA final. O manifesto deve confirmar cinco faixas e reconstrução pixel a pixel.

**Prompt e saída:** declarar literalmente “one finished continuous 4:1 horizontal panorama advertising image for an Instagram Carousel of exactly five 4:5 slides”, cinco zonas iguais de 20%, as quatro emendas e a dimensão final de 1.080 × 1.350 por slide. A unidade é um bloco `CARROSSEL`, não cinco blocos POST nem vários PAIR.

### Estrutura do prompt panorama

- Pedir uma única imagem na proporção selecionada; nunca solicitar uma imagem por slide quando a continuidade espacial for necessária.
- Declarar quantidade de zonas de corte, dimensões finais e limites percentuais de cada região.
- Colocar a copy completa de cada slide dentro de sua própria região, literal e em português brasileiro.
- Descrever uma única cena panorâmica com continuidade cinematográfica. As dez zonas são janelas de crop/copy, não painéis visuais: não criar dez cenas, cartões ou fundos separados.
- Planejar foreground, midground e background como um espaço físico contínuo, com um fio visual principal atravessando várias zonas. Variar a posição da tipografia em cada zona sem repetir um template de slide.
- Quando houver produto, usar a referência exata em foreground e descrever sua escala, posição, perspectiva, foco, oclusão e sombra; não inventar modelos nem sugerir instalação real.
- Cada recorte precisa funcionar isoladamente por meio da copy e de um trecho coerente da mesma cena; a imagem inteira deve formar uma composição conectada.
- Emendas são coordenadas invisíveis de corte, não separadores desenhados. O corredor central sem copy continua preenchido pela mesma imagem e pela composição global; não criar ali uma faixa vazia.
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
- a continuidade da imagem-base/composição através de cada recorte; qualquer elemento que cruze a emenda deve fazê-lo naturalmente, sem ser criado como marcador;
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
- A imagem-base, cenário e composição gráfica continuam sem interrupção entre os slides; a emenda não aparece na arte. Somente a copy muda entre recortes; texto essencial não deve ser dividido, salvo solicitação explícita.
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

Para a campanha atual de oito slides da Guardian, usar o briefing específico [Guardian — App Guardian / campanha publicitária v6](./examples/guardian-app-guardian-ad-campaign-v8.md). Não usar os briefings v3, v4 e v5, que foram descontinuados.

Cada prompt gera uma única cena contínua 16:9 com dois frames 4:5 invisíveis e copy independente. Aplicar o gabarito Guardian de três retângulos: origem 2400×1350; crop central 2160×1350; área interna 1940×1250; vão central sem copy de 160 px (80 px por lado); zonas de copy de 890×1250 por slide. O fatiador normaliza para 2160×1350 e então divide em duas metades 1080×1350. A progressão é: slide 1 apresenta a dor; slide 2 apresenta o App Guardian e o benefício “condomínio na palma da mão”; slides 3–4 contextualizam a operação; slides 5–6 mostram monitoramento de dispositivos e avisos sobre eventos importantes; slide 7 apresenta o benefício para a gestão; slide 8 usa a CTA “Conheça o App Guardian e tenha o condomínio na palma da mão.”