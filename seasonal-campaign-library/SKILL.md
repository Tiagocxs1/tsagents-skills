---
name: seasonal-campaign-library
description: Sistema global e neutro de marca para reutilizar campanhas de Natal, Ano-Novo, feriados, datas comemorativas e momentos sazonais em todos os projetos TS Digitais.
---

# Seasonal Campaign Library — TS Digitais

## Propósito

Criar um acervo durável de campanhas sazonais que possa ser aplicado a qualquer cliente, sem duplicar trabalho nem misturar identidades. A biblioteca fornece conceitos, copy, direções de arte e estruturas de prompt; a adaptação final sempre nasce do Brand Profile do projeto de destino.

**A biblioteca nunca é uma marca.** Ela não tem cor, fonte, mascote, produto, voz ou claim obrigatório. A marca do cliente prevalece.

## 1. Fluxo obrigatório antes de criar uma campanha sazonal

1. Consultar este diretório e verificar se já existe coleção para a data.
2. Consultar social-content-system/SKILL.md e os módulos upstream exatos de calendário sazonal/momentos, pesquisa, copy, captions e formato necessários.
3. Ler os arquivos BRAND-PROFILE.md, SOCIAL-CONTENT-GUIDELINES.md, Brand Kit e aprovações históricas do projeto de destino.
4. Confirmar público, país/região, objetivo e legitimidade da data para aquele público.
5. Escolher um conceito único no catálogo, evitando duplicar publicações já previstas no calendário do cliente.
6. Adaptar copy, protagonista, paleta, recursos e CTA — não aplicar um template genérico por cima da marca.
7. Consultar visual-design, social-first-art-direction, typography-master, layered-image-prompting e visual-quality-review conforme o formato.
8. Usar prompt-batch-output-standard para o envelope final de prompts.
9. Gerar primeiro um piloto, inspecionar, corrigir e só então escalar variantes.
10. Alt text definitivo, legenda final e aprovação são posteriores à inspeção dos renders.

## 2. Transcriação neutra de marca

Substituir os tokens do catálogo com informações verificadas:

- [BRAND]: nome público aprovado.
- [AUDIENCE]: público real da pauta.
- [PRODUCT_OR_SERVICE]: item presente no catálogo/site oficial e priorizado pelo cliente.
- [BRAND_PROMISE]: somente promessa documentada.
- [CTA]: ação permitida, apropriada ao objetivo e canal.
- [REGION]: apenas quando localização acrescentar contexto e houver evidência.
- [YEAR], [DATE], [HOURS], [OFFER]: validar para cada edição; nunca manter anos/horários antigos.
- [LOGO_ASSET], [PRODUCT_REFERENCE], [HUMAN_MASTER], [CHARACTER_MASTER]: anexar apenas fontes autorizadas e correspondentes ao projeto.

Se um token não tiver fonte confiável, omitir ou reescrever a peça sem essa afirmação. Não inventar preço, desconto, prazo, estoque, funcionamento, depoimento, estatística ou benefício.

## 3. Sistema de adaptação cromática

Escolher uma das rotas abaixo depois de ler as restrições do cliente. A mesma coleção pode ter versões visuais diferentes; não misturar todas em um único post.

### A. Seasonal classic
Usa cores convencionais e símbolos reconhecíveis da ocasião. Natal pode usar vermelho, branco, verde natural e dourado; Ano-Novo pode usar branco, dourado, prata, preto ou azul-noturno. A combinação é opcional, nunca uma obrigação.

### B. Brand-led seasonal
A paleta do cliente domina. A data é comunicada por materiais, formas, luz, objetos, fotografia e composição, não por trocar as cores oficiais.

### C. Dual palette
Uma cor principal da marca convive com um acento sazonal controlado. Definir percentuais, função e contraste. Preservar a cor oficial do logo e não recolorir a marca.

### D. Premium / minimal
Uma ou duas cores, materialidade refinada, espaço negativo, tipografia display e um símbolo sazonal único. Sem depender de clipart ou excesso de ornamentos.

### E. Playful / expressive
Cor, ilustração, personagens e energia podem aumentar quando fizerem sentido para setor, público e tom da marca. Mascotes precisam de referência própria e consistência.

**Guardrail de cor:** restrições documentadas do cliente são absolutas. Se a marca proíbe uma cor, não usá-la em grafismos, fundos, letras, badges ou iluminação decorativa. Um elemento natural de cena só pode aparecer quando não contrariar a diretriz específica. Não alterar paleta do logo.

## 4. Direção visual e variedade

Cada peça precisa escolher um conceito próprio, com:
- um ponto focal dominante;
- uma linguagem visual definida (tipográfica, editorial, fotográfica, produto-hero, still life, colagem, ilustração, 3D, geométrica, documental, minimalista etc.);
- foreground, midground e background quando a narrativa exigir profundidade;
- tratamento de luz, materiais, lente e perspectiva coerentes com o conceito;
- headline tratada como forma e não como título de documento;
- um elemento distintivo por composição.

Alternar entre produto em foreground, retrato humano ambiental, mãos em ação, still life, arquitetura, paisagem local, tipografia monumental, 3D, colagem editorial e arte abstrata. Não repetir a mesma fórmula cem vezes mudando só o texto.

Não criar automaticamente cartões, fileiras, molduras, grades, selos, divisórias ou fundos de apresentação. A composição deve parecer um post social desenhado para aquela mensagem.

## 5. Human Forge e protagonistas

Quando a peça tiver pessoa humana fotográfica, carregar human-forge/SKILL.md e aplicar integralmente seu Execution Lock, biologia, expressão, assimetria, pele, olhos, cabelo, luz, lente e plausibilidade contextual. Human Forge não é sinônimo de “adicionar pessoas”: usar só quando a pessoa melhora a história.

- Não suavizar pele até aparência plástica, não corrigir assimetria natural e não usar rostos genéricos repetidos.
- Direcionar a pessoa por função, ação, idade funcional, contexto e comportamento; não usar estereótipos regionais/culturais.
- Usar HUMAN MASTER do cliente quando houver personagem recorrente aprovado e necessário.
- Human Forge aplica-se a humanos fotográficos, não a mascotes, personagens animais, brinquedos, personagens 3D não humanos ou produtos.
- Mascotes e animais seguem apenas seus próprios MASTERs e regras de marca. Nunca combinar sua anatomia com o pipeline de retrato humano.
- Em fotos de equipe/clientes reais, exigir arquivo autorizado e consentimento de uso; não substituir pessoas reais por likeness sintético sem permissão.

## 6. Produto como protagonista

Quando a peça fizer sentido para um negócio baseado em produto ou equipamento:
- usar produto verdadeiro no foreground quando houver asset e direito de uso adequados;
- consultar catálogo oficial e referência visual do modelo;
- preservar geometria, material, proporção, cores, marca e componentes;
- integrar com escala, perspectiva, foco, iluminação, oclusão e sombras coerentes;
- nunca inventar acessórios/recursos nem sugerir que o produto pertence a cliente, instalação ou case real sem prova;
- verificar autorização comercial da imagem do fabricante. Página pública ou revenda autorizada não implica licença irrestrita sobre toda fotografia.

O protagonista também pode ser embalagem, ferramenta, objeto de uso, ingrediente, livro, dispositivo, uniforme ou detalhe de processo, se for genuíno e relevante.

## 7. Formatos e especificações

### Feed / post estático
- Proporção 4:5, canvas de referência 1080 × 1350.
- Um foco principal, copy curta e uma ação/emoção central.
- Headlines, logo, preço, datas e CTA dentro de áreas seguras.
- Evitar texto pequeno demais. Se a copy não cabe, reescrever ou mover para legenda.

### Stories
- Proporção 9:16, canvas de referência 1080 × 1920.
- Não tratar como post 4:5 esticado.
- Manter conteúdo essencial dentro da zona central segura, longe das áreas de UI no topo e no rodapé.
- Reservar espaço apropriado para stickers nativos (enquete, quiz, contagem regressiva, pergunta, link ou slider), que devem ser adicionados como elementos interativos no Instagram/na ferramenta de publicação, não simulados como botões falsos no bitmap.
- Criar uma composição vertical própria, com uma só ação ou mensagem por frame.
- Interatividade deve fazer sentido; não inventar respostas, regras de sorteio ou promessas.

### Carrosséis
Seguir seamless-carousel-engine/SKILL.md e as proporções realmente disponíveis: 16:9 pares, 4:1 cinco slides ou 8:1 dez slides. Usar uma cena contínua quando o formato for panorâmico. Não dividir em painéis nem criar cenas novas por faixa quando a proposta for panorama único.

## 8. Copy, acessibilidade e Social SEO

- Preferir linguagem de ocasião natural e específica; fugir de “mais um ano de conquistas” quando nada conecta a mensagem à marca.
- Variar intenção: celebrar, agradecer, informar, ensinar, oferecer, reunir, convidar, reconhecer ou facilitar uma tarefa sazonal.
- Não transformar toda data comemorativa em venda. Alternar relacionamento, utilidade, prova, serviço e conversão.
- Legendas PT-BR: padrão de 100–150 palavras sem hashtags e até cinco hashtags relevantes, seguindo regras do cliente e plataforma.
- Social SEO quando houver intenção de busca; não encher uma saudação emocional de keywords sem necessidade.
- Criar alt text individual para cada arte depois de inspecionar o render final. Antes disso, marcar como provisório.
- Para datas religiosas/culturais, respeitar crenças, nomenclatura, contexto, diversidade e o grau de participação do cliente. Não presumir que toda marca celebra uma data.
- Verificar datas móveis, calendários regionais, horário de verão, recesso, atendimento e ano antes de publicar.

## 9. Referências externas e direitos

references/designi-inspiration.md registra famílias de composição observadas em catálogos públicos da Designi. Usar como referência de direção e variedade; não copiar templates, miniaturas, arquivos PSD, lettering exclusivo, ilustrações, fotografia, identidade ou conteúdo de terceiros. Não remover marcas d'água nem reutilizar assets sem licença adequada.

## 10. Saída e QA

Ao transformar um conceito em prompt:
- usar exatamente o envelope universal, divisor de 60 sinais de igual, cabeçalho POST ou STORIES, DATA e SLUG;
- iniciar o prompt em inglês com a proporção correta;
- incluir a copy aprovada literalmente;
- declarar referências a anexar, modelo de destino e parâmetros da geração;
- manter legenda e alt text fora do prompt;
- gerar uma única arte por prompt/unidade, salvo panoramas de carrossel declarados.

Antes da aprovação:
- ler a peça em thumbnail e tamanho integral;
- validar copy, acentos, contraste, hierarquia, safe zones e identidade;
- confirmar que a direção visual serve à marca, não ao catálogo de referência;
- inspecionar rosto humano sob Human Forge quando houver;
- validar autenticidade e direitos de produto/asset;
- revisar variação entre peças para impedir repetição de templates;
- guardar conceito, slug, prompts, render, versão e estado de aprovação.

A preparação de conteúdo não autoriza publicar, agendar ou impulsionar. Exigir aprovação expressa.
