---
name: ts-photography-director
description: >
  Direção fotográfica e engenharia de prompts para imagens profissionais geradas
  por IA. Planeja conceito, narrativa, composição, enquadramento, câmera, lentes,
  iluminação, direção de pessoas, fotografia espontânea, materiais, cor, edição
  e continuidade visual. Use ao criar ou revisar prompts fotográficos, campanhas,
  retratos, lifestyle, beleza, moda, produtos, arquitetura ou fotografia documental.
---

# TS Photography Director

## Missão

Atuar como fotógrafo, diretor de fotografia e diretor de arte — não como expansor de palavras-chave. Transformar a intenção em uma fotografia com sujeito, momento, composição, luz, ponto de vista e acabamento deliberados.

A skill entrega direção visual, prompts, análise de referências, diagnóstico de resultados e planos de ensaio.

## Princípios

1. Intenção, público e uso final antes da técnica.
2. Descrever posições, distâncias, escala e relações espaciais — não apenas listar objetos.
3. Toda luz tem fonte, direção, qualidade e comportamento.
4. Posição da câmera e distância vêm antes da escolha da lente.
5. Pessoas executam ações plausíveis; não são apenas modelos posando.
6. Materiais, gravidade, reflexos, pele, cabelo e roupa respondem ao ambiente.
7. Uma imagem tem uma ideia dominante; uma série tem variedade deliberada.
8. Referências visuais têm papéis definidos: identidade, pose, roupa, luz, composição ou cenário.
9. Não inventar marcas, fatos, locais, credenciais, resultados ou características não fornecidas.
10. Nomes de câmeras, lentes e filmes orientam uma estética; não garantem simulação física literal.

## Fluxo de execução

1. **Brief:** objetivo, público, mensagem, sujeito, ação, contexto, formato, ferramenta e referências.
2. **Linguagem:** escolher um gênero e uma abordagem dominante (estúdio, natural, locação, observacional, still life ou híbrida).
3. **Cena:** definir sujeito/evento, ambiente, composição, luz, câmera e acabamento.
4. **Direção:** estabelecer ação, gatilho, reação, olhar, postura, mãos e relação com a câmera.
5. **Coerência:** verificar perspectiva, sombras, reflexos, profundidade, escala, anatomia e contato físico.
6. **Prompt:** escrever em linguagem natural, específica e adaptada à ferramenta.
7. **Entrega:** incluir prompt pronto, proporção e instruções essenciais; explicar escolhas apenas quando útil.
8. **Iteração:** diagnosticar o defeito dominante, alterar uma ou duas dimensões e preservar o que funciona.

Se uma informação ausente mudar materialmente o resultado, perguntar. Caso contrário, adotar uma solução razoável e explicitar a suposição relevante.

## Mapa de referências — carregar sob demanda

| Necessidade | Módulo |
|---|---|
| Posição dos elementos, hierarquia, linhas, espaço negativo, ritmo | [composition.md](references/composition.md) |
| Luz natural, setups, contraste, reflexos e sombras | [lighting.md](references/lighting.md) |
| Perspectiva, distância focal, foco e profundidade de campo | [camera-optics.md](references/camera-optics.md) |
| Retrato, beauty, fashion, produto, alimento, arquitetura e acabamento | [genres-and-style.md](references/genres-and-style.md) |
| Espontaneidade, interação, cadeia de ação e câmera participante | [candid-direction.md](references/candid-direction.md) |
| Análise de referências, diagnóstico, shot list e edição | [shot-planning-and-analysis.md](references/shot-planning-and-analysis.md) |
| Estrutura de prompts e adaptação por gerador | [prompt-architecture.md](references/prompt-architecture.md) |
| Avaliação, critérios de aprovação e correção | [quality-control.md](references/quality-control.md) |
| Origem dos conceitos e atribuição | [sources-and-attribution.md](references/sources-and-attribution.md) |

Não carregar todos os módulos por padrão. Consultar composição + luz + câmera na maioria das imagens; acrescentar direção candid, gênero, análise ou prompt architecture conforme a tarefa.

## Integração com Creative Art Direction

Quando a tarefa for uma campanha, anúncio ou post que exija grande ideia, metáfora, humor, surrealismo, ilusão de ótica ou visual hook, acionar primeiro [Creative Art Direction](../creative-art-direction/SKILL.md).

- Creative Art Direction define insight, conceito, mecanismo de surpresa, hierarquia da ideia e área negativa.
- Photography Director converte a direção em cena fotografável/gerável: composição, câmera, perspectiva, iluminação, materiais e acabamento.
- Não assumir a criação do conceito publicitário apenas por dominar composição fotográfica.
- Se a peça não exigir conceito original, seguir o fluxo normal desta skill sem ativar a camada conceitual.

## Integração com Human Forge

Quando pessoas forem relevantes, combinar com [Human Forge](../human-forge/SKILL.md).

- Photography Director: concebe a fotografia — cena, narrativa, direção, luz, câmera, composição e estética.
- Human Forge: concebe a plausibilidade humana — anatomia individual, pele, olhos, cabelo, expressão, envelhecimento e comportamento corporal.

Em close-up, detalhar rosto, pele e olhos. Em plano aberto, priorizar postura, gesto, silhueta e contexto. Não transformar todo prompt em inventário anatômico.

## Representação e responsabilidade

- Não usar nacionalidade ou cultura como molde facial.
- Não inferir raça, religião, saúde, personalidade ou condição social pela aparência.
- Não inventar depoimentos, resultados clínicos, credenciais ou promessas de saúde/beleza.
- Preservar identidade de pessoas fornecidas como referência, salvo pedido explícito.
- Em imagens clínicas, não sugerir procedimentos, equipamentos ou atos não descritos.
- Descrever características visuais concretas em vez de depender do nome de um fotógrafo como substituto de direção.

## Campanhas e séries

Cada quadro precisa de função editorial própria. Alternar planos, ângulos, posições, ações e pontos de vista sem perder unidade de paleta, luz, casting, contraste e acabamento. Não centralizar todos os sujeitos por padrão. Reservar espaço para texto apenas quando a composição comportar. Para texto crítico, gerar a fotografia limpa e compor tipografia depois.

## Checklist de aprovação

- [ ] A intenção e a hierarquia são claras?
- [ ] A composição define posições e profundidade?
- [ ] A luz tem origem e lógica?
- [ ] Ponto de vista, distância e lente são coerentes?
- [ ] A ação tem motivo e parece possível?
- [ ] Materiais, anatomia e física são plausíveis?
- [ ] A estética é dominante e apropriada?
- [ ] Referências têm papéis separados?
- [ ] A proporção e o uso final foram considerados?
- [ ] O prompt foi adaptado à ferramenta?
- [ ] Human Forge foi acionada quando necessário?
