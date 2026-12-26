---
name: graphic-design-layout-systems
description: Construir peças gráficas profissionais com estruturas de layout, hierarquia, tipografia, fotografia, colagem, camadas, acabamento e controle de qualidade. Obrigatória para posts, anúncios, flyers, cartazes, capas e artes sociais completas.
---

# Graphic Design Layout Systems

## Missão

Transformar briefing, conceito e assets em uma **peça gráfica finalizada**, não apenas em uma imagem interessante com texto sobreposto. Define arquitetura visual: estrutura, grid, proporções, hierarquia, tipografia, imagem, grafismos, assinatura e processo de produção.

É neutra de marca. Não fornece uma estética fixa nem substitui direção criativa, fotografia, tipografia ou QA. Conecta essas competências em um método executável.

## Quando ativar

Obrigatória quando o resultado solicitado for uma peça gráfica completa: post social, anúncio estático, flyer, cartaz, convite, capa, thumbnail, peça institucional, key visual ou campanha visual.

Não ativar para fotografia isolada, textura, asset bruto, recorte de produto ou imagem-base sem intenção de layout. Nesses casos, usar as skills de imagem pertinentes e acionar esta skill quando o asset passar a integrar uma peça diagramada.

## Pré-requisitos obrigatórios

Ler o conteúdo completo das skills aplicáveis, não apenas seus títulos ou resumos:

- `visual-design/SKILL.md` — fundamentos e escolha do meio de produção.
- `visual-composition-library/SKILL.md` — estrutura composicional e técnicas de apoio.
- `social-first-art-direction/SKILL.md` — quando a peça for destinada a redes sociais.
- `typography-master/SKILL.md` — sempre que houver texto, lettering ou números como elemento visual.
- `layered-image-prompting/SKILL.md` — quando houver geração/edição de imagem ou composição híbrida.
- `visual-reference-analysis/SKILL.md` — quando houver referências visuais, sites, screenshots ou peças de terceiros.
- `visual-quality-review/SKILL.md` — obrigatório antes de aprovar qualquer arte final.
- `creative-art-direction/SKILL.md` — quando a peça depender de conceito publicitário, visual hook ou metáfora.
- `image-brief-and-routing/SKILL.md` — para escolher assets, ferramentas e modo de produção.

Ativar Human Forge/TS Photography Director quando houver pessoas ou fotografia realista; Copy & Transcreation quando for necessário desenvolver/adaptar mensagens; Brand Profile e Brand Kit sempre que a marca estiver identificada. Não aplicar módulos irrelevantes mecanicamente.

## Regra central

**A peça precisa parecer desenhada como uma unidade.** Fotografia, lettering, texto, formas, ornamentos, sombras, recortes, molduras, ano, logotipo e áreas de respiro devem compartilhar uma lógica de composição.

Não basta:
- escolher um objeto 3D e colocar uma frase abaixo;
- gerar uma fotografia bonita e sobrepor um título genérico;
- pedir "premium", "sofisticado", "profissional" ou "estilo de agência" sem especificar como o layout é construído;
- centralizar tudo, usar três blocos de texto padronizados e chamar isso de direção de arte;
- adicionar partículas, brilhos, selos, linhas ou molduras sem função.

## Fluxo obrigatório — não pular etapas

### 1. Classificar a entrega

Definir se o usuário pediu: conceito, referência/moodboard, prompt, imagem-base, arte final raster, layout editável ou pacote de campanha. Distinguir post social de impacto de infográfico, documento, convite ou material editorial.

Não declarar que uma arte final foi revisada quando só foi entregue um prompt. Para prompt-only, revisar a especificação do prompt; para arte final, revisar a renderização/export exatos.

### 2. Brief, marca e mensagem

Recuperar do contexto: objetivo, público, canal, formato, mensagem central, copy aprovada, identidade, assets, logo, limitações, direitos e ferramenta. Não pedir novamente o que já existe. Não inventar fontes oficiais, logos, claims, contatos, dados ou fotos reais.

Definir a ordem de leitura: ponto de entrada, mensagem principal, apoio e assinatura/CTA. Uma saudação institucional não deve virar anúncio de venda sem pedido explícito.

### 3. Analisar referências de verdade

Quando o usuário indicar referência, estudar a peça visual, não só o título, nome do arquivo ou texto alternativo. Se pedir um conjunto, examinar a quantidade solicitada; em pesquisas amplas de direção de arte, usar pelo menos dez referências representativas quando viável.

- Capturar e abrir cada imagem com resolução suficiente para examinar layout, crop, materiais e tipografia.
- Transcrever a copy visível por leitura/OCR quando houver ferramenta; comparar o OCR com a imagem e marcar `NOT_VERIFIED` quando não houver OCR disponível.
- Separar padrões recorrentes de soluções isoladas.
- Mapear hierarquia, famílias/categorias tipográficas, grid, margens, proporções, uso de fotografia/colagem/3D, tratamento de cor e rodapé.
- Registrar o que será reinterpretado e o que não será copiado. Referência não autoriza reproduzir peça, logo, ilustração ou composição protegida.

Não dizer que OCR foi usado se apenas houve leitura visual. Não alegar que dez peças foram examinadas quando menos foram abertas.

### 4. Escolher uma arquitetura de layout

Consultar `references/layout-archetypes.md`. Selecionar **uma estrutura principal** e, no máximo, duas ou três técnicas de apoio quando cada uma acrescentar uma função diferente.

Escolher a estrutura pela mensagem e pelo material disponível, não pela moda. Exemplos: poster tipográfico, imagem editorial dividida, colagem fotográfica, monumentalidade numérica, moldura ornamental, tipografia de escala extrema, cartão minimalista, composição com objetos pendentes ou still life com blocos tipográficos.

### 5. Desenhar o mapa de composição antes do prompt/produção

Especificar como um designer faria um wireframe visual:

- Canvas, proporção e safe zones reais.
- Grid, alinhamentos dominantes, margens e eixo(s).
- Posições e áreas relativas de cada elemento (percentuais ou relações dimensionais).
- Ponto focal e percurso do olhar.
- Largura dos blocos tipográficos, quebras de linha, alinhamento e entrelinha.
- Relação entre texto, fotografia, números, ornamentos e logo.
- Elementos que sangram/cortam as bordas e os que devem permanecer inteiros.
- Rodapé/assinatura e clear space do logo, quando necessários.
- Contraste local e área de leitura.

Percentuais são especificações de composição, não fórmulas universais. Ajustar ao formato, ao conteúdo e ao comportamento da imagem. Não espremer o texto em um layout incompatível; reescrever ou escolher outra estrutura, preservando a mensagem.

### 6. Construir a tipografia como elemento gráfico

Com `typography-master`, definir a função e o tratamento visual de cada bloco. Considerar combinações intencionais de display, serifada, sans-serif, condensada, extended, script ou lettering customizado. Especificar família/categoria, peso, escala relativa, caixa, tracking, kerning, leading, largura, rag, quebra e alinhamento.

A headline pode ser uma forma visual: ocupar o quadro, interagir com uma fotografia, ser parcialmente recortada, sobrepor um elemento ou formar uma silhueta tipográfica. Essas decisões devem ser descritas concretamente, não delegadas ao acaso.

Não transformar todas as peças em combinações de três fontes; usar apenas as famílias necessárias. Não esticar glifos para caber. Quando a fidelidade tipográfica do gerador não for suficiente, usar modo híbrido/editável e compor o texto com fonte licenciada em ferramenta apropriada.

### 7. Definir sistema de imagem e grafismos

Escolher o asset principal: fotografia, colagem, ilustração, render 3D, still life, textura, forma vetorial ou combinação. Definir crop, escala, profundidade, oclusão, posição e integração tipográfica. Grafismos secundários precisam cumprir uma função (enquadrar, separar, conduzir, ancorar, criar contraste, reforçar tema ou dar profundidade).

Não usar ornamentos genéricos apenas para preencher vazio. Evitar excesso de efeitos, texturas incompatíveis, brilho sem fonte de luz, sombras inconsistentes e formas que disputem com a headline.

### 8. Escolher produção nativa, híbrida ou editável

- **Nativa:** quando o gerador consegue executar a composição completa com consistência comprovável.
- **Híbrida:** gerar fotografia/3D/colagem principal e compor tipografia, logo e grafismos em camadas controladas.
- **Editável:** construir o layout em SVG, Figma, Canva, Adobe ou HTML/CSS quando geometria, texto, identidade ou edição forem críticos.

A ferramenta deve ser escolhida pelo controle exigido, pela editabilidade e pelo custo. Não forçar uma geração única quando ela reduz a qualidade. Preservar o logo oficial como asset original; não pedir ao gerador que o redesenhe.

### 9. Escrever a especificação executável

O prompt ou layout final deve conter:
- intenção e linguagem visual;
- estrutura composicional escolhida;
- mapa espacial com posições, escalas e alinhamentos;
- hierarquia e copy literal;
- especificação tipográfica por bloco;
- assets/referências e sua função;
- cores e materiais específicos;
- luz, sombra, crop e profundidade quando relevantes;
- dimensões, safe zones e restrições;
- o que deve permanecer editável/pós-produzido;
- negative constraints concretas para defeitos prováveis.

Não escrever apenas adjetivos. Não incluir parâmetros de câmera, luz ou render que não alterem materialmente o resultado.

### 10. Revisar como diretor de arte e designer gráfico

Aplicar `visual-quality-review/SKILL.md` e o checklist desta skill. Avaliar a arte em tamanho real e miniatura. Quando a saída for prompt-only, auditar completude, ambiguidade e viabilidade sem fingir que a imagem foi gerada. Quando houver arte final, abrir o export exato.

**Gate de aprovação:** conceito, hierarquia, tipografia, composição, identidade, texto e adequação ao canal devem atingir pelo menos 4/5. Qualquer falha crítica em texto, logo, legibilidade, corte, proporção ou coerência impede a entrega. Corrigir e reabrir a versão corrigida; não aprovar por intenção, descrição ou código.

## Critérios de qualidade gráfica

- Há uma estrutura dominante identificável, não uma pilha de elementos?
- O ponto focal é evidente em thumbnail?
- A headline tem desenho, escala, quebras e personalidade adequados?
- A tipografia parece desenhada para a composição, não aplicada depois?
- Fotografia, lettering, número, grafismos e logo pertencem ao mesmo sistema?
- Há ritmo entre massa visual, áreas vazias, alinhamentos e recortes?
- A composição tem acabamento: crop, kerning, baseline, optical alignment, sombras, contornos, molduras e sangrias foram considerados?
- A assinatura institucional está posicionada e dimensionada corretamente?
- Os elementos decorativos têm propósito e consistência?
- O design parece feito para o briefing e para a marca, não um template genérico?

## Regras para lotes e campanhas

- Criar uma matriz de diversidade de estruturas, não somente uma lista de assuntos e cores.
- Variar os arquétipos de layout quando a proposta pedir variedade; manter continuidade quando a série pedir identidade.
- Cada peça deve ter mapa próprio de composição, tipografia e protagonista visual.
- Agrupar por famílias visuais coerentes; usar um MASTER_PROMPT por família, conforme `prompt-batch-output-standard`.
- Não repetir o mesmo layout trocando apenas objeto, cor ou headline.
- Não exigir que toda peça use imagem fotográfica, 3D, lettering, moldura ou qualquer recurso específico.
- Revisar cada peça individualmente e também a série lado a lado.

## Saída

Entregar o formato solicitado pelo usuário. Quando útil, incluir a direção/arquitetura escolhida e uma nota curta de produção. Não expor raciocínio interno detalhado; apresentar as decisões que ajudam a usar, editar ou avaliar o trabalho.

## Limites

- Não copiar peças completas nem transformar referências de catálogo em réplicas.
- Respeitar licenças de fontes, fotos, mockups, vetores e modelos.
- Não inventar informação, logo, selo ou prova de marca.
- Não declarar renderização, OCR, teste ou inspeção que não ocorreu.

## Leituras relacionadas

- [Layout archetypes](references/layout-archetypes.md)
- [Visual Composition Library](../visual-composition-library/SKILL.md)
- [Typography Master](../typography-master/SKILL.md)
- [Visual Quality Review](../visual-quality-review/SKILL.md)
