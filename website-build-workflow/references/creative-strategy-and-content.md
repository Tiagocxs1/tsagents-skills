# Creative Strategy, Brand, UX and Content System

Este documento transforma estratégia criativa, posicionamento, pesquisa de usuários, arquitetura de informação, conteúdo, copywriting, direção de imagem e prototipação em etapas operacionais. Deve ser usado junto com `SKILL.md`, `visual-experience-motion.md`, `intake-contract.md` e `quality-gates.md`.

**Princípio:** um website não começa pela escolha de um template, por um prompt de geração ou pela primeira tela do Figma. Começa pela compreensão do negócio, das pessoas, do contexto competitivo e da tarefa que o site precisa resolver. A criação visual deve tornar essa estratégia perceptível, e não escondê-la sob efeitos.

## 1. Como usar este manual

Para cada etapa, o agente deve:
1. confirmar quais dados já existem no Project Brief, CRM, repositório, conversas autorizadas e arquivos da marca;
2. não reentrevistar nem pedir novamente informações já disponíveis;
3. pesquisar somente as lacunas que podem alterar uma decisão;
4. registrar fatos, evidências, hipóteses, decisões e pendências separadamente;
5. consultar as referências indicadas para a pergunta de design em questão — não navegar em todos os sites por hábito;
6. produzir os artefatos definidos e obter aprovação nos gates aplicáveis antes de avançar.

### Níveis de profundidade

| Nível | Quando usar | Pesquisa e validação |
|---|---|---|
| Essencial | Página isolada, manutenção visual pequena ou landing page simples | Brief validado, concorrentes diretos, 5 referências úteis, uma direção, estrutura/copy, revisão desktop e mobile |
| Padrão | Site institucional, serviços, portfólio ou landing page comercial completa | Pesquisa de mercado e público, 8+ referências, mapa de páginas/jornada, direção visual, protótipo das páginas-chave, copy revisada e QA por breakpoint |
| Avançado | Marca nova, projeto estratégico, e-commerce, portal, SaaS, experiência narrativa ou mercado competitivo | Pesquisa primária quando possível, análise competitiva aprofundada, 2–3 conceitos comparados, protótipo testável, conteúdo estruturado, validação com usuários e plano de experimentação |

A quantidade de referências é um piso, não uma meta de volume. Uma referência só conta se tiver sido aberta e analisada para uma pergunta concreta. Capturas isoladas e thumbnails não comprovam inspeção do site.

---

## 2. Etapa A — Diagnóstico do negócio e briefing criativo

### Objetivo
Converter informações dispersas em uma definição clara do problema, do público, da oferta, da personalidade da marca e do resultado comercial esperado.

### Investigar
- O que a empresa vende, entrega ou resolve; como funciona a entrega; onde atende; para quem; e o que não oferece.
- Qual é a principal ação desejada: solicitar orçamento, comprar, agendar, ligar, visitar, baixar, entrar em contato ou usar uma ferramenta.
- Quais serviços/produtos são prioritários e quais têm maior importância estratégica, margem ou capacidade operacional — somente se os dados estiverem disponíveis.
- Qual problema faz o visitante procurar a empresa; o que ele já tentou; quais riscos percebe; o que precisa saber antes de agir.
- Quais diferenciais são demonstráveis e quais são apenas adjetivos genéricos.
- Qual percepção a marca deseja transmitir e quais percepções precisa evitar.
- Quais são as restrições: orçamento, prazo, stack, hospedagem, autonomia de edição, idioma, localização, acessibilidade, manutenção e licenças.
- Quem aprova fatos, copy, marca, imagens e publicação.

### Método
1. Extrair dados do contrato de intake e fontes autorizadas.
2. Separar declarações do cliente, fatos verificados em fontes públicas, inferências e hipóteses.
3. Escrever o problema em uma frase: “Pessoas [público/contexto] precisam [tarefa], mas encontram [barreira]; o site deve [resultado observável]”.
4. Definir uma métrica de negócio principal e métricas de proteção (por exemplo: leads qualificados, taxa de conclusão do formulário, erros, acessibilidade e velocidade).
5. Registrar decisões que o design não pode contradizer.

### Referências e quando usar
- [Strategyzer](https://www.strategyzer.com/library): Value Proposition Canvas e Business Model Canvas quando a oferta, o público ou o valor percebido estiverem confusos.
- [Jobs to Be Done — Intercom](https://www.intercom.com/blog/jobs-to-be-done/): investigar a situação que dispara a procura, progresso esperado e alternativas atuais; não transformar JTBD em persona fictícia.
- [GOV.UK Service Manual — Discovery](https://www.gov.uk/service-manual/user-research/user-research-in-discovery): descobrir quem usa o serviço, o que tenta fazer, barreiras e canais atuais.
- [Google Trends](https://trends.google.com/): comparar interesse relativo e sazonalidade; não tratar índice 0–100 como volume absoluto.
- [Google Search Console](https://search.google.com/search-console/about): consultar consultas e páginas existentes quando houver propriedade autorizada.
- [Similarweb](https://www.similarweb.com/): usar somente como estimativa de contexto competitivo quando houver acesso; não apresentar estimativas como dados internos do concorrente.
- [Meta Ad Library](https://www.facebook.com/ads/library/) e [Google Ads Transparency Center](https://adstransparency.google.com/): observar mensagens, ofertas e posicionamentos publicamente veiculados; não presumir performance nem copiar anúncios.

### Entregáveis
- Creative Brief de uma página;
- problema, público prioritário, tarefa e barreiras;
- objetivo primário, CTA e métrica de sucesso;
- oferta, provas disponíveis e claims proibidos;
- restrições e aprovações;
- lista de fatos confirmados, hipóteses e lacunas.

### Gate A
Nenhum conceito visual é aprovado sem objetivo, público, oferta e ação principal definidos. Se faltar dado que não bloqueia a estratégia, registrar hipótese e continuar; não inventar.

---

## 3. Etapa B — Pesquisa de audiência, usuários e contexto

### Objetivo
Entender necessidades e comportamentos reais, evitando criar personas decorativas ou projetar apenas para a opinião do proprietário.

### Fontes, em ordem de preferência
1. Dados próprios autorizados: CRM, perguntas recebidas, atendimento, analytics, Search Console, vendas, formulários e pesquisas anteriores.
2. Conversas com clientes/usuários e observação de tarefas reais, quando viável e autorizada.
3. Reviews públicos, fóruns, comunidades e perguntas recorrentes — registrar origem e contexto, sem assumir que uma opinião representa todo o mercado.
4. Pesquisa de palavras-chave, SERP, concorrentes e documentação setorial.
5. Hipóteses da equipe, sempre marcadas como hipóteses até validação.

### Procedimento
- Identificar segmentos por necessidade, contexto, urgência, conhecimento, barreiras e comportamento — não apenas idade ou gênero.
- Investigar vocabulário real, perguntas, receios, critérios de escolha e sinais de confiança.
- Incluir pessoas com deficiência, baixa literacia digital, dispositivos modestos e conexões lentas no raciocínio de acessibilidade.
- Distinguir comprador, usuário, influenciador, aprovador e operador quando forem pessoas diferentes.
- Não criar personas com nome, foto, biografia e estatísticas inventadas. Usar perfis provisórios baseados em evidências, com nível de confiança.
- Se não for possível entrevistar, declarar a limitação e usar dados secundários; nunca dizer que houve pesquisa com usuários quando não houve.

### Referências
- [Nielsen Norman Group — User Research](https://www.nngroup.com/topic/user-research/): métodos de pesquisa, entrevistas, surveys, observação e síntese.
- [GOV.UK — User research in discovery](https://www.gov.uk/service-manual/user-research/user-research-in-discovery): pesquisa antes de planejar, desenhar e construir.
- [GOV.UK — Experience maps](https://www.gov.uk/service-manual/user-research/creating-an-experience-map): mapear etapas, pontos de contato, necessidades e altos/baixos da experiência.
- [Microsoft Clarity](https://clarity.microsoft.com/): mapas de calor e gravações quando instalado com consentimento/privacidade adequados; mascarar campos e nunca capturar dados sensíveis.
- [Google Analytics](https://analytics.google.com/): comportamento agregado, somente com acesso e configuração corretos.
- [AnswerThePublic](https://answerthepublic.com/), [AlsoAsked](https://alsoasked.com/) e [Google autocomplete](https://www.google.com/): descobrir formulações de perguntas; conferir limites e disponibilidade dos planos atuais e não alegar volume sem fonte.

### Entregáveis
- segmentos e necessidades prioritárias;
- jobs-to-be-done / tarefas;
- mapa de dores, dúvidas, objeções e critérios de escolha;
- vocabulário do público;
- fontes, nível de confiança e lacunas;
- riscos de exclusão e requisitos de acessibilidade.

### Gate B
Cada decisão importante de conteúdo ou UX deve estar ligada a evidência ou marcada como hipótese. Não usar persona fictícia como substituto de pesquisa.

---

## 4. Etapa C — Análise competitiva e posicionamento distintivo

### Objetivo
Encontrar espaço de diferenciação real sem replicar a estética ou o discurso do concorrente.

### Analisar de 3 a 7 concorrentes/alternativas relevantes
Selecionar concorrentes diretos, substitutos e referências aspiracionais. Para cada um, inspecionar o site vivo e registrar:
- público e oferta aparente;
- proposta de valor e headline;
- navegação e arquitetura;
- sequência de argumentos e provas;
- CTAs, formulários e fricções;
- identidade, tipografia, fotografia, cor e composição;
- experiência mobile, velocidade e acessibilidade observável;
- conteúdo, SEO, páginas e presença local;
- diferenciais percebidos, lacunas e padrões repetidos.

Não inferir conversão, faturamento, tráfego ou satisfação apenas pelo visual. Não copiar textos, imagens, marcas ou componentes protegidos.

### Matriz de posicionamento
Comparar dimensões que importam para o público: especialização, rapidez, cobertura, transparência, suporte, experiência, preço, conveniência, tecnologia, personalização e prova. Só pontuar quando houver evidência. A matriz serve para revelar espaços não ocupados, não para fabricar superioridade.

### Referências
- [Similarweb](https://www.similarweb.com/): contexto estimado de tráfego e canais, sujeito a cobertura/erro.
- [Ahrefs](https://ahrefs.com/): análise orgânica/backlinks quando acesso disponível; planos gratuitos têm limites.
- [Semrush](https://www.semrush.com/): pesquisa competitiva e palavras-chave; conferir limites atuais.
- [Google Search](https://www.google.com/): SERP real por país/idioma/localidade e intenção.
- [Meta Ad Library](https://www.facebook.com/ads/library/) e [Google Ads Transparency Center](https://adstransparency.google.com/): mensagens e criativos publicados.
- [Awwwards](https://www.awwwards.com/) e [CSS Design Awards](https://www.cssdesignawards.com/): referências aspiracionais de craft, interação e apresentação, não prova de adequação comercial.

### Entregáveis
- matriz comparativa com URLs e data;
- padrões saturados e oportunidades;
- declaração de posicionamento;
- diferenciais verificáveis;
- mensagem que a marca não deve imitar.

### Gate C
O posicionamento precisa ser específico, compreensível e sustentado por prova. “Qualidade”, “inovação”, “excelência” e “solução completa” isolados não constituem diferenciação.

---

## 5. Etapa D — Estratégia de marca e sistema verbal

### Objetivo
Definir como a marca deve ser reconhecida e compreendida, mantendo consistência sem tornar todas as marcas visualmente iguais.

### Definir
- essência, propósito comercial e promessa;
- personalidade com 3–5 atributos observáveis;
- tom de voz por contexto (home, serviço, artigo, erro, formulário, suporte);
- vocabulário preferido e termos proibidos;
- nível de formalidade, humor e tecnicidade;
- mensagens centrais, pilares e provas;
- assinatura verbal/tagline, somente se agregar clareza;
- hierarquia de mensagens: promessa, explicação, prova e ação;
- regras para números, preços, garantias, depoimentos e claims.

### Referências
- [The Futur](https://thefutur.com/): posicionamento, proposta de valor, estratégia e apresentação de marca.
- [Interbrand](https://interbrand.com/): estudos e pensamento sobre estratégia/gestão de marca; usar como repertório, não como template.
- [Brand New — UnderConsideration](https://www.underconsideration.com/brandnew/): análise crítica de identidades e sistemas visuais.
- [Google Material Design — Writing](https://m3.material.io/foundations/content-design/overview): conteúdo de interface, linguagem clara e consistência em produtos digitais.
- [Mailchimp Content Style Guide](https://styleguide.mailchimp.com/): exemplo público de sistema editorial e voz consistente.

### Entregáveis
- Brand Strategy Snapshot;
- mensagem principal e mensagens de apoio;
- matriz de tom de voz;
- glossário e lista de claims;
- evidências que sustentam cada promessa.

### Gate D
A identidade verbal deve ser reconhecível, apropriada ao público e factual. Não atribuir personalidade, missão ou valores que conflitem com o briefing aprovado.

---

## 6. Etapa E — Arquitetura da informação, páginas e jornadas

### Objetivo
Organizar o conteúdo pelo modelo mental e pelas tarefas do visitante, não pelo organograma interno da empresa.

### Procedimento
1. Listar todas as páginas e conteúdos existentes/propostos.
2. Classificar cada item por público, intenção, tarefa, estágio, prioridade e fonte.
3. Agrupar por afinidade; usar card sorting quando houver dúvida real sobre categorias.
4. Definir sitemap, navegação global, navegação local, breadcrumbs, busca e taxonomia.
5. Mapear a jornada principal do primeiro contato até a conversão e o pós-conversão.
6. Mapear rotas alternativas: comparação, dúvida, contato, suporte, retorno, erro e abandono.
7. Definir objetivo único e CTA primário por página; CTAs secundários não podem competir sem motivo.
8. Planejar links internos, páginas-pilar, clusters e conteúdo relacionado.
9. Para sites locais, organizar páginas por serviço/localidade apenas quando houver conteúdo e operação reais para cada combinação.
10. Definir URLs curtas, estáveis e legíveis; preservar URLs existentes e planejar redirects.

### Ferramentas e referências
- [Sitemap — Slickplan](https://www.slickplan.com/) e [Octopus.do](https://octopus.do/): visualizar sitemap e estrutura; usar alternativa gratuita/manual se houver paywall.
- [Optimal Workshop](https://www.optimalworkshop.com/): card sorting/tree testing; confirmar plano gratuito atual.
- [Maze](https://maze.co/): testes de protótipos e pesquisa; confirmar limites do plano.
- [GOV.UK — Map a user's whole problem](https://www.gov.uk/service-manual/design/map-a-users-whole-problem): jornada de ponta a ponta e dependências entre serviços.
- [NN/g — Journey Mapping](https://www.nngroup.com/articles/journey-mapping-approaches/): escolher mapa atual/futuro e abordagem baseada em pesquisa/hipótese.
- [Page Flows](https://pageflows.com/) e [Mobbin](https://mobbin.com/): estudar padrões de fluxos reais em produtos; não copiar telas isoladas fora de contexto.
- [Sitemap XML protocol](https://www.sitemaps.org/protocol.html): formato técnico de sitemap, não substitui arquitetura de conteúdo.

### Entregáveis
- sitemap hierárquico;
- matriz página × público × intenção × CTA × prova;
- journey map da tarefa principal;
- fluxos alternativos e pontos de abandono;
- inventário de conteúdo e plano de redirects;
- mapa de links internos.

### Gate E
Nenhuma página entra no sitemap sem público, intenção, conteúdo próprio e função. Não criar páginas de cidade/serviço vazias nem duplicadas para manipular SEO.

---

## 7. Etapa F — Estratégia de conteúdo e copywriting

### Objetivo
Transformar estratégia em conteúdo claro, convincente, útil e verificável, integrado ao layout desde o início.

### Antes de escrever
- Confirmar oferta, público, intenção, estágio de decisão e ação desejada.
- Consultar voz da marca, concorrência, perguntas reais e evidências.
- Definir uma mensagem principal por página.
- Selecionar prova adequada: números datados, processo, demonstração, certificação verificável, depoimento autorizado, casos reais, fotos próprias ou documentos.
- Identificar objeções e respondê-las com fatos, não com slogans.
- Definir CTA específico, expectativa após o clique e fricção mínima.

### Estrutura de copy por página
1. **Headline:** comunica resultado ou valor concreto, sem superlativo vazio.
2. **Subheadline:** explica para quem, o que é e como funciona.
3. **Prova imediata:** evidência proporcional à promessa.
4. **Contexto/problema:** mostra compreensão da necessidade.
5. **Solução/processo:** explica o serviço/produto com clareza.
6. **Benefícios:** traduz recursos em resultados plausíveis.
7. **Objeções:** responde preço, prazo, confiança, compatibilidade, suporte e risco quando relevantes.
8. **Prova aprofundada:** casos, avaliações autorizadas, equipe real, certificações ou demonstrações.
9. **CTA:** verbo + resultado esperado; informar o próximo passo.
10. **Microcopy:** privacidade, requisitos, prazo de resposta, validação, erro e sucesso.

### Regras editoriais
- Escrever para leitura escaneável: títulos informativos, parágrafos curtos, listas quando ajudam e linguagem concreta.
- Usar o vocabulário do público sem imitar erros, estigmatizar ou fazer keyword stuffing.
- Evitar “somos líderes”, “número 1”, “o melhor”, “garantido” e claims absolutos sem prova.
- Não inventar estatísticas, depoimentos, logos de clientes, certificações, prêmios, resultados, preços ou políticas.
- Não usar urgência falsa, contadores artificiais, dark patterns ou formulários enganosos.
- Não escrever texto placeholder como se fosse final.
- Copy deve caber no layout real; não reduzir fonte para acomodar texto excessivo. Reescrever, dividir ou alterar a composição.
- CTA deve ser consistente em toda a jornada e não prometer algo que o backend não entrega.
- Para sites multilíngues, adaptar contexto, unidades, moeda, referências culturais e termos; tradução literal não basta.

### Referências
- [Nielsen Norman Group — Writing for the Web](https://www.nngroup.com/articles/how-users-read-on-the-web/): escaneabilidade e comportamento de leitura.
- [GOV.UK Content Design](https://www.gov.uk/guidance/content-design): escrever para necessidades do usuário e eliminar conteúdo desnecessário.
- [Mailchimp Content Style Guide](https://styleguide.mailchimp.com/): tom de voz, linguagem e padrões de conteúdo.
- [Google Search Central — Helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): conteúdo útil, confiável e centrado nas pessoas.
- [CXL](https://cxl.com/): repertório de pesquisa de conversão e experimentação; separar evidência de opinião e verificar acesso aos materiais.
- [Copyhackers](https://copyhackers.com/): frameworks e pesquisa de copy; não tratar fórmulas como substituto de pesquisa.
- [Ahrefs Blog](https://ahrefs.com/blog/): pesquisa de intenção, conteúdo e SEO; validar recomendações com documentação oficial atual.
- [Google Trends](https://trends.google.com/) e [Search Console](https://search.google.com/search-console/about): descobrir linguagem e consultas reais quando os dados estiverem disponíveis.

### Entregáveis
- content brief por página;
- copy deck com headlines, subheadlines, seções, CTAs e microcopy;
- matriz de objeções e provas;
- mapa de conteúdo e links;
- lista de claims e respectivas fontes;
- alt text planejado e validado após renderização.

### Gate F
A copy é clara, específica, factual, alinhada à marca e compatível com o layout. Toda promessa relevante tem evidência ou é reescrita como intenção/possibilidade.

---

## 8. Etapa G — Direção de fotografia, imagem, ilustração e vídeo

### Objetivo
Criar uma linguagem de imagem própria e coerente, com assets que expliquem, valorizem e diferenciem a oferta.

### Planejamento de assets
Para cada página/seção, registrar:
- função da imagem (prova, contexto, produto, emoção, explicação, orientação ou decoração);
- assunto/protagonista e contexto;
- origem: cliente, equipe, produção própria, stock licenciado ou geração;
- licença, autorização, atribuição e prazo de uso;
- proporção, resolução, safe area e comportamento de crop;
- ponto focal em desktop/mobile;
- versão responsiva, formato, peso e alt text;
- necessidade de vídeo, poster, legenda/transcrição e fallback estático.

### Direção de fotografia
Definir intencionalmente: tipo de plano, distância, ângulo, lente/perspectiva quando relevante, luz, horário, cenário, paleta, textura, materialidade, profundidade, casting, gesto e relação com a copy. Em fotografia comercial, preferir cenas com contexto e ação a retratos genéricos de banco de imagens.

### Regras
- Não representar stock/IA como cliente, funcionário, instalação, produto real, certificação ou resultado.
- Não inventar instalações, fachadas, equipamentos, uniforme, uniforme oficial ou cenário local específico.
- Não alterar logo, embalagem, produto ou detalhes técnicos de forma enganosa.
- Não usar assets sem licença/consentimento verificáveis.
- Para geração de imagem, consultar as skills de prompt, Human Forge e direção visual já exigidas em `AGENTS.md`.
- Para marcas locais, pesquisar contexto territorial real e documentar fontes; não usar estereótipos.
- Para vídeo, planejar roteiro, cenas, duração, ritmo, áudio, legendas, transcrição, poster e carregamento.
- Não usar vídeo pesado como fundo obrigatório em mobile; fornecer imagem estática e respeitar redução de dados/motion.

### Referências
- [Unsplash License](https://unsplash.com/license), [Pexels License](https://www.pexels.com/license/) e [Pixabay License](https://pixabay.com/service/license-summary/): verificar a licença vigente e restrições do asset específico; não presumir que qualquer uso comercial/editorial esteja liberado.
- [Wikimedia Commons](https://commons.wikimedia.org/): conferir licença e atribuição de cada arquivo individual.
- [Google Fonts](https://fonts.google.com/): conferir licença e self-hosting quando adequado.
- [Material Symbols](https://fonts.google.com/icons) e [Lucide](https://lucide.dev/): ícones; manter consistência e licença.
- [Cloudinary Image Optimization](https://cloudinary.com/documentation/image_optimization): referência técnica de formatos, transformações e entrega; escolher solução gratuita/local compatível com o orçamento.
- [web.dev — Image performance](https://web.dev/learn/images/): dimensões, responsive images, formatos e carregamento.
- [MDN — Responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images): `srcset`, `sizes` e seleção por viewport.

### Entregáveis
- art direction / visual asset brief;
- shot list ou image list por página;
- asset register com origem/licença/consentimento;
- regras de crop e focal point;
- plano de otimização e alt text.

### Gate G
Nenhuma imagem essencial sem origem e permissão conhecidas. Os assets devem ser visualmente coerentes, verdadeiros quanto ao que representam e legíveis em todos os crops.

---

## 9. Etapa H — Exploração de conceitos e prototipação

### Objetivo
Evitar a primeira solução óbvia e testar cedo se a direção criativa comunica a estratégia.

### Exploração de conceitos
Para projetos Padrão e Avançado, produzir pelo menos duas direções criativas comparáveis antes de desenvolver o site inteiro. Não são dois sites completos: são propostas compactas para as páginas-chave.

Cada direção deve apresentar:
- conceito e racional estratégico;
- moodboard com referências e anti-referências;
- paleta, tipografia e sistema de formas;
- abordagem de fotografia/ilustração;
- composição do hero e pelo menos uma seção de conteúdo;
- comportamento de navegação e mobile;
- assinatura visual/interação/motion quando fizer sentido;
- riscos, custo de implementação e manutenção.

As direções precisam ser realmente distintas em linguagem, composição ou narrativa — não apenas duas cores sobre o mesmo template. Apresentar prós/contras e relação com público, marca e objetivo. Não escolher por gosto pessoal isolado.

### Prototipação
- Landing page simples: wireframe + protótipo navegável do hero e fluxo de conversão.
- Institucional: prototipar home, página de serviço e contato; incluir mobile.
- E-commerce/portal/SaaS: prototipar navegação, busca/catálogo ou fluxo principal, estados vazios/erro/sucesso e permissões.
- Experiência narrativa: storyboard de cenas, scroll, camadas e fallback reduzido.
- Testar com usuários quando possível; caso contrário, fazer walkthrough heurístico e declarar que não houve validação externa.
- Validar conteúdo real ou conteúdo representativo com comprimento realista. Não usar lorem ipsum para decidir layout final.

### Ferramentas e referências
- [Figma](https://www.figma.com/): protótipos, componentes e revisão colaborativa; usar plano disponível sem presumir recursos pagos.
- [Penpot](https://penpot.app/): alternativa open-source para design e prototipação.
- [Framer](https://www.framer.com/): explorar protótipos e experiências publicadas; avaliar dependência de plataforma antes de adotar em produção.
- [Webflow Showcase](https://webflow.com/made-in-webflow): estudar construções reais e interações; não confundir showcase com garantia de qualidade.
- [v0](https://v0.app/): explorar direções e gerar rascunhos de interface; revisar código, acessibilidade, segurança, responsividade, dependências e termos antes de usar.
- [MagicPath](https://www.magicpath.ai/): explorar fluxos visuais quando acesso estiver disponível; confirmar créditos/limites.
- [Maze](https://maze.co/): testes de protótipo; verificar plano e amostra.
- [Playwright](https://playwright.dev/): testes automatizados de fluxos implementados, não substitui pesquisa qualitativa.

### Entregáveis
- Concept Board A/B (ou A/B/C no Avançado);
- protótipo das páginas/fluxos críticos;
- notas de walkthrough/teste;
- decisão de direção com justificativa;
- backlog de ajustes antes do desenvolvimento completo.

### Gate H
A direção escolhida precisa resolver melhor o briefing e ser viável. Não avançar com problemas críticos de compreensão, navegação ou conversão conhecidos.

---

## 10. Etapa I — Direção criativa, consistência e acabamento

### Revisão como diretor de criação
Avaliar o conjunto, não só componentes isolados:
- a primeira dobra explica imediatamente o que é, para quem e o próximo passo?
- existe hierarquia clara entre promessa, prova, conteúdo e CTA?
- a linguagem visual é própria da marca e diferente do padrão genérico do setor?
- cada seção tem função e ritmo; há variação de composição sem perder coerência?
- imagens e ilustrações têm propósito, contexto e qualidade?
- a tipografia tem escala, pesos, largura de linha e contraste adequados?
- há alinhamento, grid, espaçamento e consistência entre páginas?
- o conteúdo real cabe sem cortes, sobreposições ou redução artificial da fonte?
- menus, formulários, cards, links, botões, tabs, accordions e estados têm comportamento coerente?
- mobile é uma composição pensada, não apenas desktop comprimido?
- motion reforça narrativa sem atrasar ou bloquear a tarefa?
- existe consistência entre favicon, logo, OG image, footer, emails transacionais e páginas legais?
- erros, vazios, loading, sucesso e permissões foram desenhados e testados?

### Antipadrões
- hero genérico com gradiente, mockup e três cards sem ligação ao negócio;
- repetição de grid de cards em todas as seções;
- texto genérico gerado para preencher espaço;
- fotos de stock intercambiáveis sem relação com a oferta;
- animação excessiva para esconder falta de hierarquia;
- mobile tratado como uma versão residual;
- botões com aparência de ação que não funcionam;
- ícones, cores e componentes sem sistema;
- seção de depoimentos com conteúdo inventado;
- efeitos pesados que só funcionam em desktop potente.

### Referências de acabamento
- [Awwwards](https://www.awwwards.com/) e [FWA](https://thefwa.com/): craft, narrativa e interações experimentais.
- [SiteInspire](https://www.siteinspire.com/) e [Minimal Gallery](https://minimal.gallery/): contenção, tipografia e estrutura.
- [A1 Gallery](https://www.a1.gallery/) e [One Page Love](https://onepagelove.com/): inspeção de páginas completas e seções.
- [Mobbin](https://mobbin.com/) e [Page Flows](https://pageflows.com/): consistência de fluxos e padrões de interface.
- [Web Interface Guidelines](https://webinterfaceguidelines.com/): checklist de detalhes de interface.
- [Refactoring UI](https://www.refactoringui.com/): princípios práticos de hierarquia, espaçamento, cor e componentes; não copiar layouts.

### Entregáveis
- relatório de Creative Direction Review;
- lista priorizada de correções;
- screenshots comparativos;
- checklist de consistência por página e breakpoint.

### Gate I
Nenhum defeito visual/funcional crítico pode ser escondido por uma boa homepage. Revisar o site inteiro, estados reais e breakpoints.

---

## 11. Biblioteca de referências por pergunta

Use esta tabela como roteador. As categorias não são intercambiáveis: uma galeria de inspiração não prova UX; um registry de componentes não define posicionamento; uma tela do Dribbble não comprova que o fluxo funciona.

| Pergunta | Começar por | O que observar |
|---|---|---|
| Como são sites completos do setor? | [SiteInspire](https://www.siteinspire.com/), [A1](https://www.a1.gallery/), [Awwwards](https://www.awwwards.com/) | Navegação, estrutura, narrativa, páginas internas, comportamento vivo |
| Como são landing pages comerciais? | [Land-book](https://land-book.com/), [Lapa Ninja](https://www.lapa.ninja/), [One Page Love](https://onepagelove.com/) | Sequência de argumentos, prova, CTA, densidade e seção |
| Como fazer uma experiência experimental? | [FWA](https://thefwa.com/), [CSS Design Awards](https://www.cssdesignawards.com/), [Awwwards](https://www.awwwards.com/) | Interação, performance, acessibilidade e propósito da experimentação |
| Como deve funcionar um fluxo de produto? | [Mobbin](https://mobbin.com/), [Page Flows](https://pageflows.com/), [Refero](https://refero.design/) | Sequência de telas, feedback, estados, erros, onboarding e recuperação |
| Como explorar composição e estética? | [Behance](https://www.behance.net/), [Dribbble](https://dribbble.com/), [Savee](https://savee.it/), [Are.na](https://www.are.na/) | Sistemas visuais, processos e repertório; validar no site real |
| Como estudar minimalismo/editorial? | [Minimal Gallery](https://minimal.gallery/), [Httpster](https://httpster.net/), [Typewolf](https://www.typewolf.com/) | Tipografia, ritmo, grid, espaço negativo e legibilidade |
| Como encontrar referências de SaaS? | [SaaSpo](https://saaspo.com/), [SaaS Pages](https://saaspages.xyz/), [Refero](https://refero.design/) | Posicionamento, pricing, produto, prova e conversão |
| Como escolher componentes? | [21st.dev](https://21st.dev/), [shadcn/ui](https://ui.shadcn.com/), [Magic UI](https://magicui.design/), [React Bits](https://www.reactbits.dev/) | Código, licença, dependências, acessibilidade e adequação à stack |
| Como pesquisar padrões acessíveis? | [W3C WAI](https://www.w3.org/WAI/), [Inclusive Components](https://inclusive-components.design/), [ARIA APG](https://www.w3.org/WAI/ARIA/apg/) | Semântica, teclado, foco, leitor de tela e comportamento |
| Como estudar motion? | [Codrops](https://tympanus.net/codrops/), [GSAP](https://gsap.com/), [Motion](https://motion.dev/), [Web.dev](https://web.dev/) | Técnica, custo, fallback, acessibilidade e compatibilidade |
| Como escolher imagens? | [Unsplash](https://unsplash.com/), [Pexels](https://www.pexels.com/), [Wikimedia Commons](https://commons.wikimedia.org/) | Licença individual, autenticidade, contexto e crop |
| Como validar conteúdo e SEO? | [Google Search Central](https://developers.google.com/search/docs), [Search Console](https://search.google.com/search-console/about), [Ahrefs](https://ahrefs.com/) | Intenção, indexação, conteúdo útil, links e dados observados |

### Referências adicionais de UI e componentes
- [21st.dev](https://21st.dev/) — descobrir componentes e composições por intenção; revisar código e licença.
- [shadcn/ui](https://ui.shadcn.com/) — base copiável e acessível para React; adaptar tokens e comportamento.
- [Radix UI](https://www.radix-ui.com/) — primitivas de interação; estudar acessibilidade e estados.
- [React Aria](https://react-spectrum.adobe.com/react-aria/) — interações acessíveis e internacionalização.
- [Base UI](https://base-ui.com/) e [Headless UI](https://headlessui.com/) — primitivas sem impor direção visual.
- [Magic UI](https://magicui.design/), [Aceternity UI](https://ui.aceternity.com/), [React Bits](https://www.reactbits.dev/), [Motion Primitives](https://motion-primitives.com/) — efeitos e componentes de movimento; usar seletivamente e testar performance.
- [Origin UI](https://originui.com/), [Park UI](https://park-ui.com/), [Preline](https://preline.co/), [Flowbite](https://flowbite.com/) — bibliotecas e exemplos; verificar licença e dependências.
- [Tailwind UI](https://tailwindui.com/) — referência de padrões comerciais; não assumir licença de cópia gratuita.
- [v0](https://v0.app/) — exploração assistida por IA, não auditoria nem aprovação automática.

### Regra de licença e custo
Registrar licença do projeto e do componente específico, versão, dependências e termos de uso. A licença do repositório não necessariamente cobre assets de terceiros. Verificar se o componente exige conta, API, serviço externo, créditos, telemetria ou plano pago. Se licença ou termos forem ambíguos, usar apenas como referência e implementar uma solução original. Preferir soluções gratuitas/open-source e não inserir dependência paga no projeto sem aprovação.

---

## 12. Protocolo de pesquisa visual replicável

Para projetos Padrão/Avançado:
1. Converter o briefing em 5–10 consultas específicas (setor + tipo de site + estilo + função + região quando relevante).
2. Pesquisar três categorias: sites completos, páginas/seções e padrões/componentes. Incluir pelo menos uma fonte de UX real quando houver fluxo interativo.
3. Selecionar referências diversas: concorrente direto, setor adjacente, referência de craft e referência funcional.
4. Abrir e inspecionar cada site ao vivo; desktop e mobile; página interna; menu; CTA; formulário ou interação relevante.
5. Salvar screenshot/URL e anotar o que funciona, o que falha, o que é transferível e o que não deve ser copiado.
6. Criar moodboard com tags: tipografia, composição, imagem, cor, densidade, motion, navegação e conteúdo.
7. Criar uma lista de anti-referências: soluções genéricas, confusas, lentas, inacessíveis ou inadequadas à marca.
8. Transformar a pesquisa em decisões próprias e justificar cada uma.

### Reference Log — modelo
| Campo | Conteúdo |
|---|---|
| URL e nome | Link direto e título |
| Data | Data de inspeção |
| Categoria | Site completo, landing, fluxo, componente, fotografia, motion etc. |
| Trecho | Hero, navegação, pricing, formulário, footer etc. |
| Observação | O que foi visto de fato |
| Princípio adaptável | Ideia abstrata a aplicar |
| O que não copiar | Marca, copy, asset, código ou padrão inadequado |
| Licença/termos | Fonte e status verificado/pendente |
| Aplicação | Página/componente do projeto |
| Evidência | Screenshot/nota de QA ou arquivo de referência |

Não declarar “pesquisa concluída” com uma lista de URLs sem inspeção. Atualizar referências e planos conforme a natureza do projeto; não usar a mesma seleção em todos os clientes.

---

# Gate de Distinção Visual e Pesquisa Anti-Template

Este documento é obrigatório para todo site público de marketing, institucional, portfólio, landing page ou redesign. Complementa website-build-workflow/SKILL.md e references/creative-strategy-and-content.md.

## Objetivo

Evitar que projetos de clientes diferentes recebam a mesma página com troca de logotipo, cores, textos e fotografias. A distinção visual deve ser demonstrável por pesquisa e decisões, não apenas declarada.

## 1. Diagnóstico comparativo antes da criação

Inspecionar os três sites TS Digitais mais recentes disponíveis. Comparar:

- silhueta e composição do hero;
- estrutura e ritmo das seções;
- grid, alinhamentos e densidade;
- paleta, contraste e tratamento de superfícies;
- tipografia e escala;
- fotografia, ilustração, textura e recortes;
- linguagem de ícones e grafismos;
- navegação e comportamento mobile;
- CTA, formulários e caminhos de conversão;
- motion, transições e feedback.

Registrar o que pode ser compartilhado como infraestrutura e o que deve ser exclusivo. A diferença precisa aparecer em pelo menos cinco dimensões adequadas ao projeto. Não existe obrigação de mudar tudo se uma convenção de usabilidade for importante; a repetição deve ser intencional e justificada.

## 2. Pesquisa visual com evidência

Para nível Padrão/Avançado:

1. Escrever 5–10 buscas específicas combinando setor, público, tipo de página, função e linguagem visual.
2. Pesquisar pelo menos três categorias de fontes: sites reais completos, portfólios/case studies com preview navegável e galerias/registries de padrões ou componentes. Para fluxos, incluir fonte de UX/produto.
3. Inspecionar no mínimo oito referências substanciais, com pelo menos quatro papéis: concorrente direto, setor adjacente, referência de craft e referência funcional.
4. Abrir o site real, não apenas a página do case study. Ver desktop e mobile; hero, navegação, uma página interna, CTA e interação pertinente.
5. Registrar URL completa, data, seção observada, evidência visual, princípio adaptável, limitações, licença/termos e aplicação proposta.
6. Criar anti-referências explícitas: padrões que parecem genéricos, não representam o negócio, prejudicam clareza ou tornam o projeto parecido com outro cliente.
7. Não repetir o mesmo conjunto de referências de projetos consecutivos. Repetições exigem justificativa.

Uma referência só conta quando foi aberta e analisada. URLs, screenshots de thumbnail e resultados de busca não comprovam inspeção.

## 3. Direções criativas e seleção

Criar duas ou três direções para projetos Padrão/Avançado. Cada direção deve explicar:

- ideia central e sensação desejada;
- paleta e contraste;
- tipografia e hierarquia;
- composição e ritmo de página;
- sistema de imagem e grafismos;
- navegação e comportamento mobile;
- movimento e interação, se houver;
- vantagens, riscos e adequação ao público.

Comparar as direções com critérios de marca, diferenciação, legibilidade, acessibilidade, performance, capacidade de produzir assets e conversão. Escolher uma e registrar por que as outras foram descartadas. Não fazer votação baseada apenas em gosto.

## 4. Artefatos bloqueantes antes do desenvolvimento

- Creative Brief normalizado;
- Reference Log com evidências;
- moodboard com categorias visuais;
- anti-referências;
- matriz de diferenciação em relação aos projetos anteriores;
- duas ou três direções comparadas e uma selecionada;
- sitemap e jornadas;
- mapa de composição por página (não um template repetido);
- tokens visuais e tipográficos;
- inventário/proveniência de assets;
- storyboard de motion/interação, quando aplicável.

O documento de decisão pode ficar em design/visual-direction.md no repositório privado do cliente. Não inserir briefing privado em repositório público de skills.

## 5. Regras de implementação

- Não iniciar pelo template favorito do agente, pelo boilerplate ou por uma sequência padrão de hero + cards + benefícios + CTA.
- Não aplicar automaticamente dark mode, minimalismo, brutalismo, estética editorial, bento, gradientes, fontes condensadas ou animações.
- Reutilizar componentes técnicos apenas quando não imponham a mesma composição visual. Criar variantes estruturais reais quando necessário.
- Construir primeiro a página-chave com sua direção visual, revisar a renderização real e só então expandir o sistema.
- Usar fotografia autêntica fornecida/licenciada ou assets específicos do projeto. Não apresentar imagens genéricas como retratos dos profissionais, instalações ou alunos reais.
- Manter a experiência completa sem motion e em prefers-reduced-motion; não introduzir bibliotecas pesadas sem benefício claro.

## 6. Revisão visual comparativa

Antes do Gate 12, gerar capturas reais em desktop e mobile e comparar lado a lado com referências e com os três projetos anteriores. Avaliar:

- reconhecimento da identidade sem depender do logo;
- composição e hierarquia próprias;
- variedade de ritmo sem repetição mecânica;
- correspondência entre imagens, conteúdo e público;
- clareza do próximo passo;
- legibilidade, contraste, acessibilidade e responsividade;
- fidelidade à direção documentada.

Reprovar se a página puder ser confundida com outro site da carteira após ocultar logotipo, textos e imagens. A correção deve acontecer antes do lançamento.

## 7. Modelo de matriz

| Dimensão | Projeto atual | Projeto anterior A | Projeto anterior B | Evidência/decisão |
|---|---|---|---|---|
| Hero e composição | | | | |
| Ritmo e sequência | | | | |
| Tipografia | | | | |
| Cor e superfícies | | | | |
| Imagem e grafismos | | | | |
| Navegação/mobile | | | | |
| Interação/motion | | | | |
| Conversão | | | | |

Não preencher com adjetivos. Descrever decisões observáveis.

## 13. Checklist final de criação

- [ ] Briefing, objetivo, público, oferta e CTA claros.
- [ ] Fatos, hipóteses e claims separados e rastreáveis.
- [ ] Pesquisa de usuários/mercado proporcional ao projeto.
- [ ] Concorrentes e alternativas analisados sem cópia.
- [ ] Posicionamento e mensagens sustentados por evidências.
- [ ] Sitemap, páginas, jornadas e links internos definidos.
- [ ] Copy completa e revisada com conteúdo realista.
- [ ] Direção de imagem, origem, licença e crops documentados.
- [ ] Referências abertas, analisadas e registradas.
- [ ] Duas direções criativas comparadas nos projetos Padrão/Avançado.
- [ ] Protótipo das páginas/fluxos críticos validado.
- [ ] Design system e componentes coerentes com a marca.
- [ ] Desktop, tablet, mobile e estados críticos revisados.
- [ ] Motion tem propósito, fallback e reduced-motion.
- [ ] Visual QA revisa todas as páginas, não apenas a homepage.
- [ ] Pendências, limites e itens não verificados declarados.

**Definição de pronto criativo:** a experiência comunica a proposta, ajuda o público a concluir tarefas, expressa uma identidade própria, sustenta suas afirmações, funciona em dispositivos e estados reais e tem evidências de revisão. “Bonito” sem clareza, confiança, usabilidade e propósito não passa.
