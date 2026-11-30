---
name: art-direction-atlas
description: Catálogo e método para pesquisar, classificar, combinar e aplicar movimentos, estilos, subestilos, escolas regionais, linguagens fotográficas, tipografia, ilustração e técnicas em direção de arte.
---

# Art Direction Atlas — TS Digitais

## Missão

Ajudar os agents a descobrir e aplicar linguagens visuais originais, culturalmente informadas e adequadas ao objetivo, à marca e ao público. O atlas deve ampliar o repertório, evitar repetição de templates e orientar decisões de direção de arte com referências verificáveis.

**O atlas não é uma lista de filtros.** É um sistema de conhecimento que diferencia movimentos históricos, escolas, tradições regionais, práticas vernaculares, linguagens fotográficas, técnicas de reprodução e descritores contemporâneos.

## Quando consultar

Consultar esta skill antes de:
- criar campanhas, posts, pôsteres, anúncios, capas, identidades, ilustrações e moodboards;
- produzir prompts de imagem para fotografia, arte editorial, arquitetura, pessoas, produtos ou cenas;
- explorar estilos pouco usuais, subestilos ou referências de uma região/cultura;
- combinar mais de uma linguagem visual;
- ampliar ou revisar a taxonomia de estilos.

Ela complementa — não substitui — `visual-design/SKILL.md`, `social-first-art-direction/SKILL.md`, `layered-image-prompting/SKILL.md`, `image-brief-and-routing/SKILL.md`, `typography-master/SKILL.md`, `client-contextual-visual-assets/SKILL.md` e `visual-quality-review/SKILL.md`.

Se pessoas forem representadas, consultar também `human-forge/SKILL.md`. Para trabalhos sociais, seguir `social-media-creative/SKILL.md` e `social-content-system/SKILL.md`.

## Princípios de classificação

### Não misturar categorias

Todo registro deve ter um tipo principal:

- `art_movement`: movimento artístico historicamente reconhecido.
- `design_movement`: movimento de design/gráfico.
- `school_or_group`: escola, coletivo, ateliê ou grupo organizado.
- `regional_tradition`: tradição visual ligada a território, comunidade ou prática cultural.
- `vernacular_practice`: prática popular ou cotidiana, sem presumir manifesto ou movimento formal.
- `style_descriptor`: descritor de direção de arte contemporânea, não necessariamente movimento histórico.
- `photographic_language`: linguagem ou gênero fotográfico.
- `illustration_language`: linguagem de ilustração.
- `typographic_language`: sistema de lettering, tipografia ou composição tipográfica.
- `production_technique`: técnica material ou digital de reprodução/produção.
- `architectural_language`: linguagem arquitetônica usada como referência visual.
- `digital_aesthetic`: estética de mídia digital, interface, computação ou cultura online.

Não promover uma técnica (risografia, xilogravura), um gênero (fotojornalismo) ou um descritor recente (neo-brutalismo editorial) ao mesmo status histórico de um movimento sem evidência.

### Separar os tipos de relação

Use relações explícitas:
- `influenced_by`: influência histórica documentada.
- `reaction_to`: reação ou oposição documentada.
- `developed_from`: derivação histórica reconhecida.
- `shares_technique_with`: técnica compartilhada.
- `formal_affinity_with`: afinidade formal, sem alegar filiação histórica.
- `regional_variant_of`: variação regional documentada.
- `contemporary_reinterpretation_of`: releitura contemporânea.
- `often_combined_with`: combinação frequente na prática de direção de arte.

Nunca inferir relação histórica somente porque duas estéticas “se parecem”.

### Temporalidade e território

Sempre que possível, registrar:
- período histórico aproximado e grau de precisão;
- país, região, cidade ou comunidade de origem;
- idioma/nome original e variantes de tradução;
- contexto social, político, tecnológico ou material;
- distinção entre local de origem, local de desenvolvimento e área de circulação.

Evite atribuir uma tradição a um país inteiro quando ela pertence a uma cidade, comunidade ou grupo específico.

## Protocolo territorial obrigatório

Sempre que a marca, o público, a pauta ou o cenário tiverem uma localidade identificável, consultar protocols/territorial-context-and-local-identity.md e usar templates/location-context-record.yaml para referências reutilizáveis.

O agent deve pesquisar o lugar real antes de fechar a composição: landmarks, monumentos, estátuas, edifícios, parques, praças, paisagens, centros culturais, espaços cotidianos, arquitetura residencial, comércio, sinalização, lettering, eventos, clima e hábitos locais. A pesquisa deve corresponder à escala certa (país, região, cidade, bairro ou comunidade).

**A direção de arte não pode ser apenas um estilo transplantado para um fundo genérico.** O estilo controla composição, forma, tipografia, materialidade e tratamento; o território controla a coerência geográfica, arquitetônica, cultural e humana da cena. Um briefing de Florianópolis não deve receber um muro abstrato de concreto só porque a opção selecionada é brutalista, nem pode usar um landmark de outra cidade como atalho de identidade.

Escolher uma âncora local principal e, quando necessário, até duas secundárias. Registrar por que pertencem à história, fontes, grau de confiança e direitos. Um ponto turístico não é obrigatório: comércio, praça, fachada, edifício residencial, vegetação, transporte ou rotina cotidiana podem ser mais autênticos.

Quando houver pessoas, cruzar o mapa territorial com human-forge/SKILL.md: representar papéis, idades, comportamentos, roupas e diversidade plausíveis para a situação, sem inventar um fenótipo único para país/região e sem transformar culturas locais em fantasia ou caricatura. Consultar a identidade que a comunidade usa para si mesma quando a representação for de um grupo específico.

Para landmarks reconhecíveis ou eventos atuais, verificar a aparência, localização e data em fontes confiáveis. Se o modelo de imagem não conseguir reproduzir o local com fidelidade, usar asset real licenciado ou deixar o cenário como referência local não específica; nunca apresentar arquitetura inventada como patrimônio real.

## Fluxo de trabalho do agent

### 1. Interpretar o briefing

Identificar marca, público, canal, intenção, emoção, texto, imagem principal, território exato (país/região/cidade/bairro, conforme o briefing), restrições e referências existentes. Consultar primeiro o Brand Profile, o histórico de aprovações/rejeições e o mapa territorial do protocolo local. Pesquisar o lugar e as pessoas antes de fechar o cenário. A identidade do cliente e a coerência do território prevalecem sobre qualquer estilo selecionado.

### 2. Gerar opções de estilo

Pesquisar no mínimo:
- uma linguagem coerente com a mensagem e a marca;
- uma alternativa visualmente contrastante;
- quando fizer sentido, uma escola/tradição regional relevante.

Para uma série de muitas peças, criar uma matriz de variação com composição, protagonista, enquadramento, escala, ritmo, fotografia, tipografia, material e cor. Não repetir a mesma estrutura trocando apenas o rótulo do estilo.

### 3. Conferir a classificação e a evidência

Antes de recomendar um estilo:
- confirmar que o termo existe e que sua natureza foi classificada corretamente;
- distinguir nome histórico, subestilo, técnica, escola e descritor contemporâneo;
- consultar fontes independentes ou primárias;
- verificar país, período, artistas, obras e contexto;
- apontar controvérsias, lacunas ou nomenclaturas alternativas;
- verificar licença de imagens de referência antes de incorporá-las.

Não inventar subestilos para preencher uma árvore. Se a relação for uma interpretação criativa atual, marcar como tal.

### 4. Selecionar e combinar

Escolher:
- **estilo líder**: define a linguagem dominante;
- **subestilo/variante**: refina uma característica;
- **linguagem de imagem**: documental, editorial, Fine Art, retrato ambiental etc.;
- **técnica/material**: serigrafia, colagem, gravura, 3D, textura etc.;
- **referência regional**: somente quando relevante e fundamentada.

Limitar a mistura a 2–3 influências dominantes, salvo quando o conceito exigir hibridismo mais complexo. Dizer o que cada referência controla (composição, tipografia, paleta, material, luz, ritmo) para evitar uma mistura caótica.

### 5. Traduzir estilo em decisões observáveis

Nunca escrever apenas “inspired by Bauhaus”, “premium”, “cinematic” ou “Brazilian style”. Traduzir em:
- formas, geometria e estrutura;
- layout, alinhamento e hierarquia;
- desenho tipográfico e quebras;
- paleta e relações tonais;
- materiais, texturas e processo;
- ponto de vista, enquadramento, lente e profundidade quando úteis;
- fonte, direção e qualidade da luz;
- plano de fundo, plano médio e primeiro plano;
- gesto, expressão e comportamento humano, quando aplicável.

### 6. Aplicar Human Forge quando houver pessoas

Não usar retrato genérico de banco de imagens como substituto para direção de personagem. Definir:
- identidade funcional e contexto brasileiro/regional, se o briefing pedir;
- idade, postura, ação e relação com outras pessoas;
- anatomia facial plausível e assimetria natural;
- pele com poros, linhas, pigmentação e microtextura coerentes com idade;
- olhos vivos com reflexos, umidade e foco;
- cabelo com fios irregulares e textura natural;
- mãos e gestos fisicamente plausíveis;
- emoção visível, latente e reprimida coerente com a cena.

Para campanhas regionais, representar pessoas coerentes com o público e a situação local, sem estereótipos, caricaturas, exotização ou homogeneização fenotípica. Não existe um único rosto nacional. Definir casting, rotina, roupa, postura e interação a partir do contexto pesquisado; cruzar com o lugar real da cena. Se o objetivo pede comunidade, mostrar interação verdadeira entre as pessoas, com olhares, gestos e posições diferentes. Não converter Human Forge em lista mecânica de defeitos ou hiper-retouch.

### 7. Preservar identidade e direitos

- Não reconstruir logotipo, marca, obra protegida, poster histórico ou personagem de terceiro.
- Não usar imagens históricas como referência anexada em ferramentas comerciais sem licença confirmada.
- Preferir imagens em domínio público, CC0 ou licenças comerciais verificadas.
- Uma imagem estar acessível em um museu, arquivo ou site não significa que possa ser reutilizada em anúncio.
- Não usar texto, imagem ou conjunto de dados de fonte com restrição comercial dentro do catálogo local sem autorização.
- Guardar fonte, URL, data de consulta, licença, atribuição e limitações de cada dado importado.

### 8. Montar o prompt para o destino exato

Identificar plataforma/interface + modelo/versão + modo de uso. Não confundir Google Flow com o modelo de imagem selecionado dentro dele. Criar um adapter por destino quando houver mais de um.

O prompt deve definir conceito, protagonista, composição, plano de câmera, luz, materialidade, cor, tipografia, copy aprovada, área do logo e restrições. Se a reprodução exata de texto não for confiável, usar estratégia híbrida/editável e reservar área limpa para composição posterior.

### 9. QA

Revisar se:
- o estilo está corretamente nomeado e não mistura categorias;
- o resultado tem características visuais reais do estilo;
- a combinação não está incoerente ou superficial;
- o cliente continua reconhecível;
- a referência cultural foi contextualizada;
- pessoas parecem humanas e estão corretamente representadas;
- texto, logo, contraste, margens e formato estão corretos;
- cada asset tem licença/proveniência válida;
- a peça não parece um template genérico.

Não afirmar que a imagem foi aprovada sem inspecionar a geração real.

## Taxonomia do catálogo

O esquema canônico está em `templates/style-record.yaml`. Cada ficha precisa de:
- identificador estável;
- nome preferencial, alias e idioma;
- tipo principal;
- origem, período e contexto;
- hierarquia e relações qualificadas;
- assinatura visual;
- aplicações e contraindicações;
- referências, fontes e direitos;
- confiança, revisão e status.

Use status:
- `verified`: fatos-chave corroborados por fontes confiáveis;
- `provisional`: termo ou relação promissora, ainda sem evidência suficiente;
- `disputed`: nomenclatura, origem ou classificação contestada;
- `deprecated`: mantido apenas por compatibilidade, não recomendado;
- `blocked_rights`: informação útil como ponteiro, mas conteúdo não pode ser importado/reproduzido.

## Fontes e regras de uso

Consultar sempre `references/source-register.md` e `catalogs/source-catalogs.md`.

Resumo operacional:
- Getty AAT: dados de vocabulário abertos sob ODC-By 1.0; registrar atribuição do Getty e dos contribuidores pertinentes.
- When Design: usar como mapa de descoberta; não copiar seus painéis ou imagens. Consultar os créditos das fontes originais (Wikipedia/Wikidata CC BY-SA) antes de reutilizar dados derivados.
- The Art Story: índice de consulta externo; não copiar descrições, textos, imagens ou estrutura de artigos para o catálogo comercial.
- The Graphic Design School: índice externo; conteúdo, imagem e descrição protegidos. Não raspar ou reproduzir.
- ICAA: pesquisa humana e referência bibliográfica; termos proíbem uso comercial do conteúdo sem autorização, cópia/redistribuição e mineração automatizada. Não baixar, raspar ou armazenar seus documentos.

## Entrega mínima do agent

Para cada recomendação:
1. Nome do estilo e classificação correta.
2. Origem/período/contexto, se confirmados.
3. Por que se encaixa no briefing e marca.
4. Quais atributos visuais serão aplicados.
5. Quais atributos serão evitados.
6. Referências e direitos.
7. Prompt ou plano visual adaptado ao destino.
8. Nível de confiança e lacunas.
9. Âncora territorial local usada, sua função narrativa, fontes, confiança e direitos, quando o lugar for relevante para a peça.


## Tipografia vernacular, lettering e memória gráfica regional

Quando a direção de arte envolver letras com identidade cultural ou geográfica, consultar `catalogs/brazilian-vernacular-type-and-lettering.md` e tratar a letra como artefato situado: cidade/comunidade, período, suporte, técnica, autoria, circulação e função. Consultar Tupigrafia como referência editorial de tipografia brasileira, mas não confundir a revista com um movimento ou estilo. Não assumir que exista um estilo único “gaúcho”, “nordestino” ou “latino”; procurar manifestações e letristas específicos. Distinguir desenho de tipo digital, lettering pintado, caligrafia, gravura, impressão e sinalização popular. Não copiar obra ou traço de artistas identificáveis sem licença/consentimento, nem usar acervos online como autorização automática para publicidade. Aplicar a ficha metodológica de análise tipográfica de letreiramentos populares e registrar fontes, autoria e direitos.


## Cobertura regional e pesquisa de memória gráfica

Para pesquisa de tradições culturais e lettering, consultar os catálogos regionais antes de propor uma linguagem: `taxonomy/south-america-visual-traditions.md`, `taxonomy/central-america-caribbean-visual-traditions.md` e `taxonomy/european-visual-traditions.md`. Para localizar autores, peças e coleções, usar `catalogs/global-regional-archives.md`. Os registros têm diferentes níveis de evidência: tradição documentada não equivale a estilo tipográfico digital; um arquivo não é uma licença; e uma lacuna de fontes deve permanecer marcada como lacuna. Expandir pesquisas por cidade/comunidade, língua, técnica, autor e período antes de atribuir um rótulo nacional.


Para distinguir cobertura real de lacuna, consultar também `taxonomy/coverage-and-research-backlog.md`; não preencher país com pouca documentação por meio de estereótipos ou nomes de estilos não confirmados.


## Referências territoriais

- Protocolo operacional: [Contexto Territorial e Identidade Local](./protocols/territorial-context-and-local-identity.md).
- Esquema de dados: [Registro de Contexto Territorial](./templates/location-context-record.yaml).
