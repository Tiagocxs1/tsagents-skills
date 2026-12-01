---
name: prose-quality-pt-br
description: Avalia clareza, naturalidade, ritmo, legibilidade e correção de prosa em português brasileiro. Adaptação independente das rotinas de prose-quality em inglês.
---

# Prose Quality PT-BR

## Objetivo e escopo

Esta skill adapta a etapa de qualidade textual para português brasileiro. Ela não substitui as ferramentas originais em inglês: os módulos e scripts ingleses permanecem adequados às tarefas em inglês, desde que usados conforme sua documentação.

O foco é avaliar o texto no idioma real de publicação, sem transferir métricas, listas lexicais, regex ou regras de segmentação feitas para inglês.

## Revisão em camadas

### 1. Sentido e estrutura
- A ideia principal aparece cedo?
- Cada parágrafo cumpre uma função identificável?
- Há progressão lógica, sem circularidade ou repetição de argumento?
- A conclusão decorre do que foi apresentado?
- A densidade corresponde ao conhecimento do público?

### 2. Naturalidade e voz
- O texto parece escrito para esse público, canal e contexto?
- A formalidade combina com a marca e com a situação?
- O ritmo varia de modo intencional?
- Há frases genéricas que poderiam pertencer a qualquer empresa?
- O texto preserva humor, opinião e personalidade quando são próprios do autor?

### 3. Gramática e convenções brasileiras
Conferir, conforme o registro:
- ortografia e acentuação;
- concordância nominal e verbal;
- regência verbal e nominal;
- crase;
- colocação pronominal;
- pontuação e relação entre orações;
- uso de tempos verbais e paralelismo;
- siglas, unidades, moeda, datas, números e nomes próprios.

Não transformar o texto numa redação escolar excessivamente formal. A correção deve respeitar o registro escolhido.

### 4. Legibilidade
Avaliar:
- extensão e complexidade das frases;
- quantidade de ideias por período;
- densidade de termos técnicos;
- clareza de referentes e pronomes;
- hierarquia de títulos e intertítulos;
- comprimento de parágrafos em relação ao dispositivo e ao formato.

Não existe um número único de palavras por frase ou linhas por parágrafo que funcione para todo formato. A edição deve considerar contexto, ritmo e acessibilidade.

### 5. Evidência e responsabilidade
- Verificar nomes, números, citações, datas, preços e claims.
- Exigir fonte identificável para dados e alegações.
- Distinguir fatos, estimativas, opiniões e hipóteses.
- Remover ou sinalizar experiência, autoridade, depoimento ou resultado não comprovado.

## Ferramentas e métricas: limite linguístico

Não aplicar como nota de português:
- Flesch Reading Ease e Flesch-Kincaid sem implementação validada para PT-BR;
- retext-english, listas de palavras inglesas e regex de frases em inglês;
- contagem de sílabas baseada em grupos de vogais ASCII;
- detectores de voz passiva ou de "tells" treinados apenas em corpus inglês.

O fato de um script executar corretamente não demonstra que avalie português. Um score só pode ser utilizado quando o método, a implementação, a licença e a validação linguística forem conhecidos. Na ausência disso, produzir avaliação qualitativa com exemplos e severidade, sem inventar nota.

## Classificação dos achados

- **Bloqueador:** erro factual, promessa enganosa, informação essencial omitida, risco legal/plataforma ou sentido ambíguo que altera a decisão.
- **Alto:** falha de lógica, trecho incompreensível, contradição, gramática que prejudica o sentido ou tom incompatível.
- **Médio:** repetição, transição mecânica, frase longa sem função, excesso de abstração ou vocabulário pouco natural.
- **Baixo:** preferências de ritmo, pontuação ou escolha lexical sem impacto relevante.

Cada achado deve conter trecho, motivo e proposta de correção. Não reportar preferências pessoais como erros objetivos.

## Definition of Done

- [ ] A ideia central está clara.
- [ ] A progressão é lógica e sem repetição inútil.
- [ ] A voz e o registro são consistentes.
- [ ] A gramática do PT-BR foi revisada.
- [ ] Os termos técnicos e nomes estão corretos.
- [ ] Fatos e claims têm fonte ou estão identificados como pendentes.
- [ ] A legibilidade foi julgada para o canal e o dispositivo.
- [ ] Nenhuma métrica inglesa foi apresentada como avaliação de português.
- [ ] As mudanças preservam intenção, fatos e voz do autor.
