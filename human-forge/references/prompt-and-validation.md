# Prompt humano e validação

Consultar para montar o trecho humano de um prompt, corrigir resultados ou manter continuidade entre imagens. Para Nano Banana 3, carregar também [nano-banana-3-realism.md](nano-banana-3-realism.md).

## Ordem do trecho humano

1. Papel da pessoa e faixa etária adulta quando relevante.
2. Âncoras de identidade e anatomia individual.
3. Cabelo, vestuário e elementos estáveis.
4. Ação, postura e relação com o ambiente.
5. Expressão visível, atenção e olhar.
6. Pele, olhos e detalhes proporcionais ao plano.
7. Luz e captura que expliquem a aparência.
8. Restrições de identidade e continuidade.

Integrar no prompt fotográfico completo; não criar uma lista de atributos sem relação com a cena.

## Modelo reutilizável

    A [adult person / role] with [distinctive, coherent facial features],
    [hair and stable identity details], is [specific physical action].
    Their posture shows [weight distribution / gesture], while their
    expression communicates [visible emotion] and their gaze is directed
    toward [specific target]. Preserve natural facial asymmetry and
    individual skin texture appropriate to [age, lighting and camera distance].
    Describe how the actual light source affects skin, hair and eyes.
    Maintain the same identity across the image set; do not alter
    [identity anchors].

Substituir campos conforme o briefing. Não incluir detalhes irrelevantes ao plano.

## Continuidade em séries

Definir âncoras fixas: formato facial, relação entre olhos/nariz/boca, cabelo, marcas distintivas e idade aparente. Variar pose, expressão, roupa ou iluminação apenas quando a narrativa permitir. Não usar descrições incompatíveis entre quadros.

## Checklist de revisão

- [ ] Identidade estável e individual?
- [ ] Anatomia coerente em frontal e três quartos?
- [ ] Idade aparente e tecidos compatíveis?
- [ ] Expressão corresponde à ação?
- [ ] Olhar tem alvo e reflexo plausível?
- [ ] Textura proporcional ao enquadramento, sem virar ruído uniforme?
- [ ] Pele, cabelo e roupa respondem à fonte de luz?
- [ ] Há sinais de retoque excessivo, pele cerosa ou brilho plástico?
- [ ] Postura, mãos e contato físico funcionam?
- [ ] Contexto não depende de estereótipos?
- [ ] O prompt evita alegações biológicas não observáveis?

## Diagnóstico de falhas

Corrigir pela ordem:
1. identidade/estrutura facial;
2. anatomia e proporção;
3. ação, expressão e olhar;
4. postura e contato;
5. pele/cabelo;
6. coerência com luz e câmera;
7. detalhes finos.

Não tentar resolver uma falha estrutural adicionando mais adjetivos de qualidade. Se a pessoa parecer plastificada, carregar o módulo específico do gerador e corrigir pose, luz, textura e aparência de retoque como problemas distintos.
