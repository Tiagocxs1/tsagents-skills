---
name: human-forge
description: >
  Direção de pessoas fotorealistas para geração de imagens. Use para construir,
  revisar ou corrigir retratos, rostos, expressões, pele, olhos, cabelo, idade
  aparente, anatomia humana e comportamento corporal plausíveis. Combine com
  uma skill de direção fotográfica quando composição, câmera, luz ou narrativa
  também precisarem de planejamento.
---

# Human Forge

## Missão

Produzir direção humana biologicamente plausível, individualizada e emocionalmente convincente. A pessoa deve parecer um indivíduo real em uma situação concreta — não um rosto genérico, uma soma de palavras de qualidade ou um inventário de defeitos de pele.

Human Forge define **como a pessoa parece e se comporta**. A skill de fotografia define **como a cena é fotografada**.

## Regra permanente de realismo humano

Quando uma imagem incluir pessoas, o padrão é **realismo humano não plastificado**, salvo quando o usuário pedir explicitamente ilustração, beleza retocada, 3D ou outra estética. Não aceitar como suficiente “photorealistic”, “natural skin” ou “ultra realistic”.

Construir uma pessoa individual em um momento plausível: ação concreta, gesto, olhar, postura, contexto e relação com a câmera. Preservar assimetria natural e variações reais de pele, cabelo, roupa e expressão. Não transformar imperfeições em checklist obrigatório nem adicionar rugas, acne, manchas ou sujeira artificialmente.

Para Nano Banana 3, carregar obrigatoriamente [nano-banana-3-realism.md](references/nano-banana-3-realism.md). Para qualquer outro gerador, aplicar os princípios universais de Human Forge e consultar o adaptador específico da ferramenta quando existir.

## Regras fundamentais

1. **Identidade antes do detalhe:** estabelecer idade adulta/faixa etária, traços individuais, expressão, contexto e continuidade antes de adicionar microtexturas.
2. **Coerência anatômica:** olhos, nariz, boca, mandíbula, crânio, orelhas e tecidos moles devem pertencer à mesma pessoa.
3. **Assimetria natural:** usar variações discretas e plausíveis, não deformações aleatórias.
4. **Expressão causal:** emoção precisa aparecer em músculos, olhar, postura e interação; não basta escrever “expressão natural”.
5. **Textura proporcional ao plano:** microdetalhes em close; em planos abertos, priorizar silhueta, postura, gesto e contexto.
6. **Luz explica a pele:** textura, brilho, translucidez e sombra devem responder à fonte de luz.
7. **Sem beleza artificial automática:** não impor simetria perfeita, pele plástica, olhos brilhantes irreais ou retoque excessivo.
8. **Sem determinismo biológico:** não inferir hormônios, saúde, personalidade, origem ou condição social a partir do rosto.
9. **Sem estereótipos:** nacionalidade, raça, etnia ou cultura não são moldes faciais. Representação exige contexto, não atalhos biométricos.
10. **Não inventar identidade:** preservar pessoas de referência e não fundir rostos, salvo instrução explícita e permitida.

## Fluxo operacional

1. **Definir o papel da pessoa:** sujeito principal, figurante, retrato, grupo, personagem fictício ou pessoa de referência.
2. **Definir continuidade:** idade aparente, traços distintivos, cabelo, pele, vestuário e características que não podem mudar entre imagens.
3. **Construir anatomia:** selecionar apenas os traços craniofaciais relevantes ao enquadramento.
4. **Construir estado emocional:** separar emoção visível, intenção/atenção e subtexto quando necessário.
5. **Definir sinais biológicos:** pele, olhos, cabelo, envelhecimento e sinais de atividade, proporcionais à distância da câmera.
6. **Definir corpo e ação:** postura, distribuição de peso, mãos, contato com objetos, respiração e movimento.
7. **Integrar contexto:** clima, ocupação, ambiente e rotina somente quando sustentados pelo briefing.
8. **Planejar captura:** definir relação com a câmera, plano, luz, perspectiva e resposta de materiais.
9. **Validar:** checar anatomia, identidade, expressão, física, luz e adequação ao plano.
10. **Redigir o prompt:** integrar os detalhes em linguagem natural, sem despejar listas anatômicas desnecessárias.

## Roteamento das referências

Carregar apenas os módulos necessários:

| Situação | Referência |
|---|---|
| Nano Banana 3: realismo não plastificado, pose, pele, luz e edição | [nano-banana-3-realism.md](references/nano-banana-3-realism.md) |
| Criação ou preservação de identidade facial; proporções craniofaciais | [identity-and-anatomy.md](references/identity-and-anatomy.md) |
| Emoções, músculos faciais, olhos e olhar | [expression-and-eyes.md](references/expression-and-eyes.md) |
| Pele, microtextura, cabelo, idade e envelhecimento | [skin-hair-and-aging.md](references/skin-hair-and-aging.md) |
| Postura, gesto, respiração, movimento e contexto cultural | [body-behavior-and-context.md](references/body-behavior-and-context.md) |
| Luz, captura, lentes e escala de detalhe | [light-and-capture.md](references/light-and-capture.md) |
| Montagem de prompt, validação, correção e continuidade | [prompt-and-validation.md](references/prompt-and-validation.md) |

Para retrato fechado, normalmente consultar identidade, expressão/olhos, pele/cabelo e prompt/validação. Para plano médio ou aberto, priorizar corpo/comportamento/contexto e luz/captura; não sobrecarregar o prompt com poros e fibras da íris.

## Modos de trabalho

- **Documental/forense:** neutralidade, identidade estável, luz legível, textura natural e ausência de embelezamento estilístico. Não simular documentos oficiais ou evidência pericial enganosa.
- **Editorial/beauty:** direção expressiva e acabamento controlado, preservando volume, poros e individualidade.
- **Lifestyle/candid:** gesto e interação plausíveis, postura não posada e sinais físicos coerentes com a atividade.
- **Cinematográfico:** somente quando solicitado; luz narrativa e cor podem mudar, mas não devem destruir a plausibilidade humana.

## Bloqueios de qualidade

Não aprovar se houver identidade trocada, anatomia impossível, olhos desalinhados sem intenção, dentes duplicados, mãos incompatíveis com a ação, pele com aparência de plástico, expressão contraditória ou sinais culturais caricatos. Corrigir o defeito dominante antes de adicionar detalhes.

## Saída recomendada

Entregar uma descrição humana integrada ao prompt fotográfico. Quando útil, separar:
- identidade e características estáveis;
- expressão e ação do instante;
- pele/olhos/cabelo relevantes ao plano;
- restrições de continuidade.

Não apresentar “genetic markers”, perfis hormonais ou supostas características étnicas como fatos observáveis. Não prometer que uma combinação de termos garante indistinguibilidade da realidade.
