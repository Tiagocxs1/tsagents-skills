# Guardian Seg — pacote de produção publicitária para Instagram

**Período:** 23/11/2026 a 31/01/2027  
**Status:** copies, legendas, roteiros de Stories, direções visuais e prompts concluídos e salvos. **As imagens finais ainda não foram geradas, revisadas visualmente ou publicadas.**

**Direção de arte Guardian atualizada em 07/12/2026:** os briefings executáveis da semana 30/11–06/12 e da campanha especial de dezembro foram refeitos com o sistema de composição publicitária em camadas (campos navy, fotografia recortada, diagonais vermelhas e display tipográfico). Guia obrigatório para futuras produções: https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md

## Campanha especial de dezembro — pacote adicional

Além dos dez lotes semanais, foi preparado um pacote sazonal e educativo separado:

- [Campanha especial de dezembro/2026 — carrossel IoT, 10 Stories HIV/ISTs, Natal, retrospectiva e Ano Novo](./campanha-especial-2026-12.md)
- 1 carrossel de cinco slides sobre segurança de roteadores e câmeras IoT.
- 15 alternativas de posts de Feed: cinco para Natal, cinco para retrospectiva e cinco para Ano Novo.
- 25 Stories individuais: dez sobre prevenção ao HIV/ISTs, cinco de Natal, cinco de retrospectiva e cinco de Ano Novo.
- 43 unidades de geração para Google Flow: 2 pares 16:9 + 1 painel final 4:5 do carrossel IoT, além de 15 posts sazonais e 25 Stories.
- 43 briefings estruturados no formato solicitado pelo Google Flow, com 5 famílias de MASTER_PROMPT e descrição visual individual por slide/frame: https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/content/producao/campanha-especial-2026-12-briefs-flow.md
- Legendas, termos de Social SEO, interações sugeridas e alt texts provisórios.

As cinco alternativas por data e formato são opções de seleção, não publicações cumulativas. As imagens ainda precisam ser geradas, revisadas e aprovadas. Este pacote não foi agendado nem publicado.

## Escopo entregue

- **70 carrosséis**, com 5 slides cada.
- **350 slides** com headline, apoio e direção de imagem.
- **70 legendas** completas.
- **70 Stories** de um frame, com copy e interação sugerida.
- **Observação sobre o acervo anterior:** os 700 prompts já existentes nos dez lotes foram escritos no formato antigo (blocos por slide agrupados por modelo). Para qualquer pacote migrado para a rota por pares, não os use como instrução de geração: use os briefings estruturados 16:9 correspondentes. A semana 30/11–06/12 e a campanha especial IoT já foram convertidas. A regra nova para futuros carrosséis é: duas telas 4:5 por origem 16:9; se a quantidade de slides for ímpar, o último slide é uma imagem 4:5 isolada.
- Arquivos divididos em **10 lotes semanais**, para facilitar a execução, revisão e substituição de peças.

## Arquivos por semana

- **23–29/11/2026** — [abrir pacote](./semana-01-2026-11-23-a-11-29.md)
- **30/11–06/12/2026** — [abrir pacote](./semana-02-2026-11-30-a-12-06.md) · Brief Flow (7 carrosséis + 7 Stories, 7 famílias visuais): https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/content/producao/semana-02-2026-11-30-a-12-06-briefs-flow.md
- **07–13/12/2026** — [abrir pacote](./semana-03-2026-12-07-a-12-13.md)
- **14–20/12/2026** — [abrir pacote](./semana-04-2026-12-14-a-12-20.md)
- **21–27/12/2026** — [abrir pacote](./semana-05-2026-12-21-a-12-27.md)
- **28/12/2026–03/01/2027** — [abrir pacote](./semana-06-2026-12-28-a-2027-01-03.md)
- **04–10/01/2027** — [abrir pacote](./semana-07-2027-01-04-a-01-10.md)
- **11–17/01/2027** — [abrir pacote](./semana-08-2027-01-11-a-01-17.md)
- **18–24/01/2027** — [abrir pacote](./semana-09-2027-01-18-a-01-24.md)
- **25–31/01/2027** — [abrir pacote](./semana-10-2027-01-25-a-01-31.md)

## Direção criativa e regras da marca

A ideia é interromper o scroll com uma headline curta e dominante, ponto focal fotográfico claro, contraste e recortes arquitetônicos/humanos com intenção. Cada carrossel tem uma sequência própria: capa com promessa, desenvolvimento de uma ideia por slide, síntese e CTA. Há variação de cena, escala, ângulo e composição entre slides; a unidade vem da paleta e do tratamento, não da repetição de um template.

**Paleta Guardian:** vermelho `#CB3033`, azul `#04344C`, cinza azulado `#506A76`, ciano `#00FFFF` em pequenos acentos e branco. **Não usar verde.**

**Guardrails:** equipamentos de produto apenas Intelbras; não inventar modelos, interfaces, painéis, aplicações, instalações, telas da central, pessoas, clientes, procedimentos ou resultados. Imagens geradas são ilustrativas, não registros reais da operação. Não mostrar acessos, endereços, mapas, rotinas ou dados de moradores. Não usar números internos, preços, promoções, prazos, SLA ou garantias sem validação. O logo original deve ser inserido manualmente — nunca recriado pelo gerador.

## Como produzir

1. Abra o lote da semana. Em cada carrossel, copie **o bloco inteiro** do modelo escolhido: todos os cinco slides já estão no mesmo campo, separados pelos marcadores `SLIDE 1/5` a `SLIDE 5/5`. Não copie slide por slide. Para Stories, copie o bloco individual do gerador escolhido.
2. Gere **um arquivo por prompt**, sem pedir um mosaico ou uma folha de contato.
3. Para carrossel, exporte todos os slides em **4:5 (referência de layout: 1080 × 1350)**. Para Story, use **9:16 (1080 × 1920)**.
4. No Google Flow, selecione manualmente o modo de imagem e **Nano Banana Pro** para estes prompts; não deixe o Agent encaminhar para outro modelo. Confira a proporção e a quantidade na interface.
5. Use a capa como referência de paleta e acabamento, não como molde de enquadramento. Cada slide deve manter o estilo da campanha sem repetir a composição do slide anterior.
6. Insira o **logo oficial original** numa camada posterior. No Story, adicione enquete, quiz ou caixa como sticker nativo do Instagram; não gere um falso sticker na imagem.
7. Confira a copy renderizada letra por letra. Caso haja erro, refaça a geração ou aplique a tipografia numa camada editável. Não publique uma imagem com texto incorreto.
8. Revise cada sequência em tamanho real e no celular: legibilidade, contraste, acentos, corte, margens, safe zones, anatomia, perspectiva, materiais, coerência da luz, identidade e variedade.

## Custo e ritmo de geração

A rota Google Flow pode ser a opção gratuita mais prática quando a conta tem a cota informada pelo Google: a documentação consultada indica até **20 gerações diárias com Nano Banana Pro sem plano Google AI**, sujeitas às condições/cotas exibidas na conta. Para 420 imagens finais, isso representa pelo menos 21 dias se a cota estiver disponível continuamente. O pacote não exige gerar ambas as alternativas; escolha um modelo por peça e mantenha o outro como rota de contingência. Como a cadência é diária, cada dia exige 6 imagens finais (5 slides + 1 Story), abaixo do limite diário citado quando a cota está disponível. Consulte os limites atuais antes de iniciar, pois cotas e disponibilidade podem mudar.

Referências oficiais:
- [Google Flow — criar e editar imagens](https://support.google.com/flow/answer/16729550?hl=pt-br)
- [Google — dicas oficiais de prompt para Nano Banana Pro](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)
- [OpenAI — guia de prompts para imagens](https://developers.openai.com/api/docs/guides/image-prompting)
- [ChatGPT — geração de imagens](https://openai.com/academy/image-generation/)

## Gate de publicação

Este pacote entrega o conteúdo e os prompts, não os exports finais. Antes de publicar, ainda é necessário:
- gerar as 420 imagens finais (ou selecionar uma rota por asset);
- aplicar o logo oficial e os stickers nativos;
- inspecionar visualmente todas as 350 artes de carrossel e 70 artes de Story;
- corrigir qualquer erro de texto, imagem ou marca;
- confirmar dados de contato, disponibilidade comercial, cobertura e claims ainda não validados;
- obter aprovação da Guardian Seg.

**Nada foi agendado ou publicado.**
