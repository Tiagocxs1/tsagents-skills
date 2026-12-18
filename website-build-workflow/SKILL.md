---
name: website-build-workflow
description: Orquestra a criação, reconstrução, migração e entrega de sites TS Digitais, do briefing à operação, integrando marca, pesquisa, UX, desenvolvimento, artigos, SEO, performance, acessibilidade, segurança, AI Readiness, testes e monitoramento. Ative sempre que o usuário pedir um site, landing page, portal, blog, e-commerce ou reconstrução de website.
---

# TS Digitais — Website Build Workflow

> **Comando de ativação:** `ATIVAR WEBSITE WORKFLOW`. Instruções copiáveis e versão curta em [ACTIVATE.md](./ACTIVATE.md). O comando é explícito, mas a ativação também é automática sempre que o pedido envolver criação, reconstrução, migração ou reformulação de website e o agente tiver acesso a este repositório.

## Objetivo

Construir sites que sejam visualmente distintos, úteis para o público, comercialmente claros, rápidos, acessíveis, seguros, rastreáveis e tecnicamente preparados para mecanismos de busca e experiências com agentes de IA.

Este workflow coordena skills, ferramentas e gates existentes. Não é um gerador automático de páginas nem uma promessa de pontuação, ranking ou citação. A execução deve produzir evidências verificáveis e declarar o que não foi possível testar.

**Regra principal:** a qualidade visual, técnica, editorial, de segurança e de negócio é avaliada em dimensões separadas. Um bom Lighthouse não prova segurança; um bom score de AI Readiness não prova qualidade de conteúdo; HTML válido não prova UX; e nenhuma ferramenta garante posicionamento.

## Quando ativar

- Criar um site novo, landing page, site institucional, portal, blog, e-commerce ou aplicação web.
- Reconstruir, redesenhar, migrar ou otimizar um site existente.
- Criar um template ou sistema editorial de páginas de artigos.
- Receber um briefing no formulário TS Digitais ou instruções diretamente no ChatGPT.
- Preparar um site para SEO, GEO, AI Search, browser agents ou experiências agentic.

Não usar o fluxo completo para uma alteração isolada de texto, uma correção simples de CSS ou uma tarefa restrita de conteúdo. Nesses casos, selecionar apenas os módulos e gates aplicáveis.

## Fontes de entrada

Existem duas portas oficiais:

1. **Briefing do cliente:** respostas do formulário TS Digitais, recebidas pelo CRM. O formulário atual do site possui 63 perguntas em nove etapas. Tratar esse questionário como fonte de entrada, não como um roteiro que precisa ser repetido.
2. **Briefing direto:** instruções enviadas pelo proprietário no ChatGPT, no painel ou em outro canal autorizado. O agente transforma as informações disponíveis no mesmo contrato estruturado do formulário.

Ambas devem resultar em um único Project Brief normalizado. Consultar `references/intake-contract.md`. Não pedir novamente dados já fornecidos ou disponíveis em fontes autorizadas. Perguntar apenas quando uma lacuna muda materialmente a arquitetura, a proposta, o conteúdo, o risco ou a autorização de publicação.

### Privacidade do briefing

- Dados pessoais de contato, documentos, conversas privadas, credenciais e autorizações ficam em CRM/storage privado com controle de acesso.
- GitHub recebe apenas requisitos técnicos e comerciais necessários à implementação, sem PII desnecessária.
- Nunca copiar tokens, cookies, senhas, chaves, arquivos .env, service-role keys ou dados de clientes para prompts, issues, fixtures, screenshots ou commits.
- Usar dados sintéticos em testes e demonstrações.
- Uma resposta do briefing não substitui uma autorização específica para publicar conteúdo, usar fotografia de terceiros, alterar DNS, acessar analytics ou executar uma operação externa.

## Auditorias independentes e evidências

Antes de fechar o escopo, ler integralmente `references/audit-tool-matrix.md`. Selecionar até três verificadores externos prioritários por especialidade, de acordo com o perfil, risco e disponibilidade gratuita. A matriz define o que cada ferramenta realmente mede, limites gratuitos, fontes complementares, APIs, restrições e evidências exigidas.

Para implementação e QA de aplicações web, ler também `references/chrome-modern-web-tooling.md`. Consultar Modern Web Guidance para decisões relevantes de plataforma/API/compatibilidade e usar Chrome DevTools for agents para verificação em navegador real quando o runtime oferecer integração segura. A mera presença da referência ou instalação do pacote não prova que uma ferramenta foi executada.

Não escolher três ferramentas redundantes para fabricar uma nota maior. Não somar notas de fornecedores diferentes. Não apresentar uma ferramenta como conectada ou executada sem confirmação. Toda auditoria que for comunicada ao cliente precisa ter um registro no manifesto `templates/audit-evidence-manifest.example.yaml`, com a URL, data, commit/versão, escopo, configuração, status, relatório original, achados, correções e reteste.

### Ciclo obrigatório de correção após auditorias

**Auditoria não é entrega final: é o início de um ciclo de melhoria.** Para cada auditoria executada, o agente deve analisar o relatório, validar os achados e corrigir os problemas confirmados dentro do escopo autorizado. Não encerrar a tarefa apenas listando erros, recomendações ou pontuações.

Fluxo obrigatório para cada rodada:
1. **Interpretar e validar:** abrir o relatório original, reproduzir ou inspecionar o achado quando possível e distinguir defeito real, falso positivo, recomendação e limitação da ferramenta.
2. **Priorizar:** registrar severidade, impacto, páginas/rotas/recursos afetados, evidência, causa provável e correção proposta. Não minimizar falhas para melhorar a aparência do relatório.
3. **Corrigir:** implementar diretamente na branch de trabalho todas as correções seguras, pertinentes e autorizadas. Isso inclui, conforme o achado, código, configuração, conteúdo, metadados, acessibilidade, UX, assets, dependências, políticas, infraestrutura declarativa e testes.
4. **Testar a correção:** executar teste direcionado e os testes de regressão relevantes; verificar se a mudança não criou novos problemas.
5. **Reauditar:** repetir a mesma ferramenta, na mesma URL/ambiente, com configuração e condições equivalentes, sempre que tecnicamente possível. Comparar o resultado antes/depois e registrar o commit da correção.
6. **Repetir o ciclo:** tratar os novos achados e continuar até não restarem defeitos acionáveis no escopo ou até que exista um bloqueio/risco formalmente documentado e aceito pelo responsável autorizado.

**Regra de severidade e encerramento**
- Crítico/alto: corrigir e retestar antes de qualquer lançamento; bloqueia o avanço. Não contornar, ocultar ou aceitar informalmente.
- Médio/baixo: corrigir também quando for um defeito confirmado, estiver no escopo e a correção for segura. Severidade menor não significa que o agente possa apenas reportar e abandonar o problema.
- Recomendação/opção de melhoria: avaliar e implementar quando trouxer benefício claro e couber no escopo, custo e arquitetura; explicar quando não for adotada.
- Falso positivo: não alterar o sistema às cegas. Registrar a evidência que demonstra o falso positivo e fechar como tal.
- Bloqueio externo ou dependente de autorização: fazer tudo o que for possível sem ultrapassar permissões; registrar exatamente o que falta, por que impede a correção e qual ação/credencial/aprovação é necessária. Nunca declarar resolvido ou PASS sem reteste.

Uma pendência só pode permanecer aberta por estar fora do escopo, depender de terceiro/credencial/acesso, exigir decisão do proprietário, implicar risco operacional ou ser tecnicamente inviável no ambiente disponível. A pendência deve conter motivo, impacto, alternativa/mitigação, responsável e próximo passo. Não descartar achados silenciosamente. Riscos e exceções precisam de aceite explícito do responsável competente; aceite não transforma um teste não executado em PASS.

**Não publicar para corrigir:** as correções devem ser feitas na branch/PR ou em staging autorizado. Deploy, DNS, alteração irreversível e testes ativos de produção continuam sujeitos a autorização específica.

O dossiê é uma entrega do projeto: preservar os relatórios originais e screenshots em armazenamento privado ou branch de relatórios separada, não na branch de deploy. Antes de usar scanners públicos, verificar se o resultado do domínio ficará público e obter autorização para staging/domínio não lançado.

## Seleção de perfil do site

Escolher um perfil principal e registrar as exceções:

| Perfil | Prioridades |
|---|---|
| Landing page / campanha | Proposta única, mensagem, prova verificável, CTA, velocidade e conversão |
| Institucional / serviços | Arquitetura de páginas, confiança, serviços, área atendida, SEO local e contato |
| Blog / editorial | Taxonomia, clusters, template de artigo, autoria, fontes, SSR/HTML inicial e manutenção |
| E-commerce / catálogo | Produto real, busca/filtros, dados de produto, checkout seguro, estoque e performance |
| Portal / aplicação web | JTBD, jornadas, estados, autenticação, autorização, privacidade, acessibilidade e testes E2E |
| Site multi-idioma | Estratégia por mercado, tradução humana/revisada, hreflang, canonical, conteúdo localizado e moeda/localização quando aplicável |

Um projeto pode combinar perfis. Não forçar CMS, framework, biblioteca visual ou recurso de IA que o cliente não precisa.

## Perfil de segurança obrigatório

Antes da arquitetura, classificar o projeto usando `references/saas-and-ai-security.md`:
- **Website:** superfície pública, formulários, CMS/admin, uploads, headers, TLS, segredos, dependências e privacidade.
- **SaaS:** Website quando aplicável + autenticação, autorização por objeto/função, isolamento multi-tenant, sessões, APIs, abuso, auditoria e recuperação.
- **AI-powered SaaS:** SaaS quando aplicável + prompt injection, fronteira de confiança de conteúdo, RAG/memória, permissões de ferramentas, validação de saída e limites de custo/execução.

O perfil é baseado nas capacidades reais, não no nome comercial do produto. Um chatbot público pode exigir controles de IA sem ser SaaS; um portal sem múltiplos tenants pode marcar apenas o módulo multi-tenant como N/A, com justificativa. Definir profundidade Essencial/Padrão/Avançado pelo risco e registrar ativos, dados, atores, trust boundaries, ameaças e evidências.

**Regra bloqueante:** nunca considerar instruções de prompt como controle de segurança. A autorização deve ser aplicada no servidor e em cada ferramenta/integração. Consultar a referência antes de projetar autenticação, banco, storage, APIs, agentes ou deploy.

## Sequência operacional

### Etapa 0 — Intake, autorização e escopo

1. Identificar a origem: formulário, briefing direto, repositório existente ou solicitação de manutenção.
2. Normalizar os dados com `references/intake-contract.md`.
3. Classificar o tipo de site, público, mercado, idiomas, objetivo principal, CTA e evento de sucesso.
4. Registrar materiais recebidos, titularidade/licença, autorização de uso e informações que não podem ser publicadas.
5. Separar fatos confirmados, hipóteses, sugestões e decisões pendentes.
6. Identificar se existe conteúdo, domínio, hospedagem, analytics, Search Console, CMS, CRM ou integrações atuais.
7. Definir o que está autorizado nesta execução: leitura, branch, implementação, criação de PR, deploy, DNS, integrações e publicação são permissões distintas.

**Gate 0:** escopo mínimo e objetivo de negócio definidos; fontes e permissões identificadas; dados sensíveis protegidos. Sem autorização de publicação, o trabalho termina em branch/PR e preview, não em produção.

### Etapa 1 — Reconhecimento técnico e linha de base

Antes de escrever código:

- Ler `AGENTS.md`, README, instruções do repositório, package manifests, lockfiles, árvore, rotas, componentes, assets, testes e workflows.
- Identificar framework, versão, runtime, build, CMS, banco, autenticação, hospedagem, CDN, DNS e mecanismo de deploy. Não presumir Next.js, Astro, WordPress ou Cloudflare.
- Para redesign/migração, navegar o site atual, mapear páginas, conteúdo, URLs, redirecionamentos, analytics e dependências.
- Registrar branch/commit, ambiente, URLs públicas, páginas de amostra, estado de indexação, métricas disponíveis e limitações de acesso.
- Fazer uma linha de base visual e técnica antes de modificar qualquer coisa.

Skills: `frontend-patterns`, skill do framework realmente utilizado, `visual-reference-analysis` se houver referências e `technical-seo-audit` para auditoria técnica.

**Gate 1:** inventário de stack, rotas, conteúdo, integrações, riscos e baseline documentados. Redesign não deve destruir URLs, dados ou SEO existente por acidente.

### Etapa 2 — Pesquisa, mercado e posicionamento

**Obrigatório:** seguir `references/creative-strategy-and-content.md`, etapas A–D, conforme o perfil do site. A pesquisa deve alimentar decisões de negócio e criação, não apenas uma lista de links.

- Produzir Creative Brief com problema, público, oferta, CTA, métrica, restrições, fatos e hipóteses.
- Pesquisar usuários por dados próprios autorizados, entrevistas/observação quando possível, reviews/comunidades e fontes secundárias; declarar quando não houve pesquisa primária.
- Analisar de 3 a 7 concorrentes/alternativas relevantes, com URLs e data, sem inferir performance a partir da aparência.
- Construir matriz de diferenciação com evidências e claims proibidos; evitar adjetivos vazios e copiar posicionamento de concorrentes.
- Definir sistema verbal preliminar: promessa, mensagens de apoio, tom de voz, vocabulário e provas.
- Analisar público, necessidade, contexto de compra, objeções, alternativas e concorrentes relevantes.
- Verificar fontes oficiais, sites concorrentes, documentos e dados fornecidos pelo cliente.
- Identificar intenção de busca, tópicos, entidades, termos principais e perguntas reais.
- Usar Google Trends como sinal de interesse relativo (índice), nunca como volume absoluto, CPC ou promessa de demanda.
- Usar Search Console e GA4 somente quando a propriedade correta estiver autorizada e os dados forem acessíveis.
- Registrar oportunidade, diferenciais comprováveis e lacunas de evidência.
- Não inventar estatísticas, avaliações, certificações, clientes, prêmios, resultados, garantias ou experiência de primeira mão.

Skills: `deep-research`, `seo-digital-audit`, `google-trends-research` e módulos de pesquisa/copy do arsenal upstream quando necessários.

**Gate 2:** posicionamento, público, intenção, evidências, diferenciais e premissas aprovados ou marcados como hipóteses.

### Etapa 3 — Estratégia, arquitetura de informação e conversão

**Obrigatório:** seguir `references/creative-strategy-and-content.md`, etapa E. A arquitetura deve refletir tarefas e intenções reais, não o organograma da empresa.

Definir:

- proposta de valor e ação primária por tipo de página;
- mapa do site, navegação, hierarquia, taxonomia e URLs;
- jornadas prioritárias e caminhos alternativos;
- arquitetura de serviços/produtos e páginas locais;
- plano editorial e clusters quando houver conteúdo recorrente;
- prova necessária em cada página;
- formulários, CTA, integrações e eventos de conversão;
- requisitos de idioma, localização, moeda, acessibilidade e privacidade.

Evitar páginas redundantes criadas apenas para cobrir variações de palavras-chave. Cada página precisa resolver uma intenção e oferecer valor próprio.

**Gate 3:** sitemap, jornada principal, objetivos por página, conteúdo necessário e plano de mensuração definidos.

### Etapa 4 — Marca, pesquisa visual e direção de arte

**Obrigatório:** seguir `references/creative-strategy-and-content.md`, etapas D e G, além de ler integralmente `references/visual-experience-motion.md` antes de definir a interface. Esta etapa não pode ser pulada em sites públicos de marketing, landing pages, portfólios ou redesigns visuais.

Antes do desenvolvimento:

1. Consultar `brand-profile/SKILL.md`, `brand-dna/SKILL.md` e os arquivos da marca, se existentes.
2. Ler `visual-design/SKILL.md` e `design-taste-frontend/SKILL.md` quando se tratar de landing page, portfólio ou site de marketing.
3. Ler `visual-reference-analysis/SKILL.md` para referências, capturas ou site existente.
4. Selecionar no máximo duas skills externas do catálogo, após conferir licença, disponibilidade, dependências e telemetria.
5. Executar o protocolo de pesquisa visual: consultar pelo menos três categorias de fontes, inspecionar no mínimo oito referências distintas em sites substanciais (cinco em landing pages pequenas), incluindo sites completos e registries de componentes; ampliar a busca quando os resultados forem repetitivos ou fracos. Pesquisar seções e comportamentos específicos, não apenas templates genéricos.
6. Criar um registro de referências com URLs, trechos analisados, princípios a adaptar, licença/termos, stack, dependências e data de consulta. Não copiar sites, identidade, assets ou código proprietário.
7. Definir direção visual, tokens, tipografia, composição, densidade, contraste, imagem, motion, sistema de componentes e comportamento em mobile.
8. Distinguir identidade oficial de sugestões criativas. Nunca redesenhar um logo oficial disponível.
9. Pesquisar componentes por intenção em 21st.dev, v0 e registries adequados à stack (ver referência); inspecionar código, licença, dependências, acessibilidade, segurança e custo de runtime antes de incorporar. O componente deve ser adaptado ao design system do projeto, não o contrário.
10. Usar MagicPath/Figma/Canva/Adobe apenas quando o tipo de saída justificar; confirmar disponibilidade, permissões e eventuais créditos.

`cinematic-websites` é uma especialidade opcional para experiências que realmente se beneficiam de narrativa e motion. Não adicionar GSAP/Three.js só por aparência. Preservar a experiência sob `prefers-reduced-motion` e em dispositivos de baixo desempenho.

**Gate 4:** direção visual fundamentada em pesquisa, referências registradas, componentes e licenças verificados, tokens e assets definidos; hierarquia de desktop/mobile e storyboard de motion compreendidos antes da implementação completa.

### Etapa 5 — UX, conteúdo da interface, composição e storyboard

**Obrigatório:** seguir `references/creative-strategy-and-content.md`, etapas E, H e I, e `references/visual-experience-motion.md`.

- Criar mapa de composição por página: hero, seções-chave, prova, CTA, transições e rodapé; evitar que todas as seções repitam o mesmo padrão de cards.
- Quando a narrativa justificar, projetar cenas com planos background, midground e foreground, definindo o que se move, em qual velocidade, com qual gatilho e com qual propósito. Explorar parallax multicamadas, pinned chapters, scroll-scrubbed timelines, sticky product demos, transições espaciais e horizontal storytelling sem scroll-jacking.
- Produzir storyboard de motion com estados inicial/final, gatilho, relação com scroll, camadas, easing/duração, fallback mobile e alternativa para reduced motion.
- Traduzir Jobs-to-be-Done e jornadas em arquitetura de páginas e componentes.
- Definir navegação, formulários, busca, filtros, estados vazios, carregamento, erro, sucesso, permissões e recuperação.
- Priorizar texto claro, legibilidade, contraste, foco visível, teclado, leitores de tela e alvos de toque.
- Planejar componentes reutilizáveis sem repetir a mesma composição visual em todas as seções.
- Em projetos de nível Padrão/Avançado, comparar no mínimo duas direções criativas compactas antes de desenvolver o site inteiro; não são dois sites completos. Para nível Essencial, registrar uma direção e sua justificativa.
- Prototipar as páginas/fluxos críticos conforme o perfil: hero + conversão em landing page; home/serviço/contato em institucional; navegação, busca/checkout/estados em e-commerce; fluxo principal e permissões em portal/SaaS.
- Validar o protótipo em mobile, desktop e estados críticos. Testar com usuários quando viável; caso contrário, declarar walkthrough heurístico sem alegar validação externa.
- Garantir que o conteúdo principal e a ação principal apareçam sem esforço desnecessário.

Skills: `web-interface-guidelines`, `accessibility-compliance-wcag-audit-patterns`, `accessibility-compliance-screen-reader-testing`, `frontend-patterns` e, se apropriado, `ui-ux-pro-max`.

**Gate 5:** jornadas críticas, wireframe/estrutura, responsividade, acessibilidade e estados de interface especificados.

### Etapa 5.5 — Esboço navegável e apresentação comercial

**Obrigatório para novos sites comerciais e redesigns que precisem de validação do cliente:** seguir integralmente [Preview & Commercial Presentation](references/preview-and-commercial-presentation.md).

Este gate acontece depois da arquitetura inicial e da direção visual, mas antes da arquitetura detalhada e do desenvolvimento completo. Produzir um MVP navegável e responsivo em preview isolado, limitado à home e às rotas essenciais para demonstrar a proposta. O objetivo é validar direção, escopo e entendimento sem gastar antecipadamente com conteúdo em massa, integrações complexas, CMS final ou funcionalidades secundárias.

A apresentação deve usar uma barra única com CTA primário e painel expansível. Preço e pagamento ficam ocultos por padrão e só aparecem com configuração e autorização explícitas. O preview nunca substitui produção nem autoriza DNS, cobrança ou publicação final.

Executar QA mínimo desktop/mobile, guardar screenshots/evidências, registrar branch/commit/URL e notificar o proprietário interno pelo painel e pelos canais Telegram/e-mail que estiverem efetivamente conectados. O evento deve ser idempotente e reutilizar as integrações existentes. Se um canal falhar, informar a falha; não afirmar entrega.

**Gate 5.5:** preview isolado funcional, evidências mínimas, barra de apresentação pronta, dados comerciais ocultos por padrão, evento de notificação registrado e projeto aguardando feedback/aprovação explícita. Não avançar automaticamente para Etapa 6.

### Etapa 6 — Arquitetura técnica e plano de implementação

Escolher a tecnologia com base em manutenção, conteúdo, integrações, experiência de edição, hospedagem, requisitos de renderização, custo e capacidade do time.

- Não migrar stack apenas por tendência.
- Preferir soluções gratuitas/open-source e a infraestrutura já disponível, sem assumir cotas ilimitadas.
- Astro pode ser adequado para conteúdo e páginas públicas majoritariamente estáticas; Next.js quando funcionalidades dinâmicas/full-stack justificarem; WordPress quando o cliente precisa de autonomia editorial e ecossistema CMS; outras stacks somente com motivo documentado.
- Decidir SSR/SSG/ISR, CMS, storage, formulários, APIs, autenticação, cache, imagens, logs, analytics e ambientes.
- Definir limites de segurança: segredos server-side, autenticação/autorização, proteção de formulário, rate limiting, RLS quando aplicável, CORS, CSP, headers, dependências e backup.
- Escrever um plano de arquivos/rotas, componentes, migrações e testes.
- Identificar APIs modernas de navegador, recursos CSS/HTML/JS e requisitos de compatibilidade; consultar os guias relevantes do Modern Web Guidance/Baseline antes de decidir por polyfills, bibliotecas ou código customizado.

**Gate 6:** arquitetura coerente com o problema, custo conhecido, riscos identificados, estratégia de implantação e rollback possível.

### Etapa 7 — Conteúdo, copy e páginas de artigos

**Obrigatório:** seguir `references/creative-strategy-and-content.md`, etapas F e G. Copy, conteúdo, imagem e layout são projetados juntos; não preencher seções com texto genérico.

Para cada página de marketing, produzir content brief e copy deck com headline, subheadline, sequência de argumentos, benefícios, provas, objeções, CTA, microcopy e fontes dos claims. Validar comprimento real do texto no layout; não reduzir tipografia para acomodar copy excessiva. Planejar assets e alt text; alt final só após inspeção dos arquivos renderizados.

Para copy e páginas de marketing, usar pesquisa, voz da marca, clareza, provas e CTA. Não escrever texto genérico para preencher seções.

Para qualquer artigo, guia, post longo ou template editorial, é obrigatório:

1. Ler `article-writing/SKILL.md`.
2. Ler integralmente `article-writing/references/estrutura-de-artigo.md`.
3. Respeitar prioridade Essencial / Recomendado / Opcional-experimental por artigo e por nicho.
4. Fazer pesquisa de intenção, SERP, entidades, cluster, fontes e diferencial informacional quando aplicável.
5. Planejar título, H1, lead, TL;DR, heading hierarchy, respostas, exemplos, imagens, citações, autoria, links e CTA.
6. Exigir autor/revisor real e evidências; não inventar formação, certificação, teste, experiência ou opinião de primeira mão.
7. Implementar Article/BlogPosting e os demais schemas que correspondam ao conteúdo real. Dados estruturados devem refletir conteúdo visível e fatos verdadeiros.
8. Manter conteúdo principal no HTML inicial/SSR ou no HTML estático quando isso for adequado à stack.
9. Validar atualização, referências, canonical, OG, breadcrumbs, imagem, alt, largura/altura, leitura mobile e cluster de links.

Não tornar áudio, comentários, PDF, barra de progresso, FAQ rich result, `speakable` ou `llms.txt` recursos obrigatórios de todo artigo. `llms.txt` e outras recomendações emergentes só entram quando houver consumidor/caso real e manutenção justificada.

**Gate 7:** conteúdo correto, útil, revisado, com fontes e autoria comprováveis; template editorial validado; opcionais justificados.

### Etapa 8 — Desenvolvimento e integração

- Implementar a direção visual e o storyboard aprovados; não improvisar efeitos isolados durante a codificação.
- Antes de copiar um componente de registry, verificar licença item-level, origem, dependências, compatibilidade de versão, fronteira server/client, hidratação, acessibilidade, requests externos e comportamento oculto. Preferir licença permissiva e implementação clean-room quando os termos forem incertos.
- Trabalhar em branch própria e commits pequenos, com alterações rastreáveis.
- Ler as instruções locais de cada repositório; preservar padrões e arquitetura existentes.
- Para recursos relevantes da plataforma web, pesquisar no Modern Web Guidance (CLI `search` e `retrieve`) e registrar os guias que influenciaram a implementação; não adicionar a CLI como dependência de runtime do site.
- Criar design tokens, componentes, layouts e rotas; construir primeiro o percurso principal e depois estados secundários.
- Implementar semântica HTML, acessibilidade, responsividade, metadata por rota, canonical/hreflang, sitemap, robots e schemas aplicáveis.
- Integrar formulários com validação server-side, anti-spam, consentimento e proteção de dados.
- Integrar analytics com eventos e UTMs acordados; não duplicar tags.
- Otimizar imagens, fontes, scripts, cache e carregamento.
- Registrar proveniência/licença dos assets. Não usar imagem de stock ou gerada como prova de produto, equipa, instalação, certificação ou cliente real.
- Não colocar dados sensíveis em código, fixtures, screenshots ou Git.

**Gate 8:** desenvolvimento funcional na branch; build/lint/typecheck/tests definidos; sem segredos; integrações e estados testáveis.

### Etapa 9 — Performance, motion e experiência real

Avaliar em mobile e desktop, em rede/dispositivo representativo:

- LCP, INP e CLS com prioridades claras; reservar espaço para mídia, evitar layout shift e otimizar o elemento LCP.
- Imagens responsivas, formatos modernos, dimensões explícitas, hero prioritário e mídia abaixo da dobra lazy-loaded.
- Fontes, CSS, JS, bundles, third-party scripts, cache e compressão.
- Motion sob reduced-motion; nenhuma animação pode bloquear leitura, navegação ou input.
- Validar parallax e cenas multicamadas em scroll normal/rápido/inverso, redimensionamento, touch e dispositivos modestos; conferir que planos não cobrem CTA, foco ou conteúdo e que a versão sem motion continua completa.
- Core Web Vitals de laboratório versus dados de campo separados. Lighthouse não substitui CrUX/Search Console.
- Quando disponível e seguro, usar Chrome DevTools for agents em preview/staging para inspecionar renderização, console/rede, experiência responsiva e traces; comparar os resultados com Playwright/Lighthouse e corrigir regressões confirmadas.
- Não sacrificar acessibilidade, legibilidade, conteúdo ou segurança para aumentar uma nota sintética.

Skills: `design-taste-frontend`, `frontend-patterns`, `technical-seo-audit` e `visual-quality-review`.

**Gate 9:** regressões críticas de velocidade, layout shift, navegação e responsividade corrigidas; medições e limitações registradas.

### Etapa 10 — Segurança, privacidade e infraestrutura

**Obrigatório:** seguir integralmente `references/saas-and-ai-security.md` e executar apenas os módulos correspondentes ao perfil Website, SaaS ou AI-powered SaaS. Construir threat model e inventário de trust boundaries antes de fechar arquitetura. Para SaaS, os testes negativos cross-tenant são bloqueantes; para IA, testar prompt injection, retrieval/ACL, permissões de ferramentas, saída não confiável e limites operacionais em ambiente isolado. Registrar PASS/PARTIAL/FAIL/NOT_VERIFIED/N/A com evidências. Não executar testes ativos em produção sem autorização e escopo explícitos.

Quando houver API/área autenticada, preparar a suíte de regressão HTTP: copiar `scripts/security-regression.py` e `templates/security-regression.example.json` para o projeto, adaptar o manifesto a rotas e dados sintéticos, configurar `SECURITY_TEST_ENV_JSON` como secret do GitHub Actions e executar somente por workflow manual com confirmação explícita. O caller de exemplo já contém o job manualmente gated. Executar também os testes unitários do runner; não tratar o runner como substituto de testes de integração de banco, RLS, storage, cache, filas ou ferramentas internas.

Aplicar `privacy-by-design/SKILL.md` para dados pessoais, formulários, cookies, analytics, autenticação, mensagens, uploads e integrações.

Aplicar `security-review/cloud-infrastructure-security.md` para Cloudflare, CDN, headers, WAF, rate limits, gestão de segredos, deploy, IAM, logging e backup.

A skill externa oficial `cloudflare/security-audit-skill` é um auditor de código source-first. Usar como referência de auditoria de código, incluindo `AI-AND-LLM.md` quando houver LLM, RAG, memória, MCP ou tool calling. Não confundir com Cloudflare Is It Agent Ready nem com varredura de configuração da conta Cloudflare. O modo completo exige sandbox OS-enforced, sem rede externa, ambiente allowlisted e isolamento de escrita. Se o ambiente disponível não conseguir garantir esses controles, não executar código do alvo; registrar a necessidade de validação e fornecer um plano seguro. Não fazer pentest ou probing de produção sem autorização e escopo específico.

Distinguir:
- segurança do código-fonte;
- segurança da aplicação em execução;
- postura da conta/zone Cloudflare;
- privacidade e governança de dados;
- segurança da cadeia de dependências e do CI/CD.

Cada camada precisa de evidência própria. Não declarar "seguro", "100% protegido" ou conformidade legal a partir de checklist ou score isolado.

**Gate 10:** nenhum segredo exposto; fluxos de dados e permissões entendidos; controles e testes pertinentes executados; riscos não verificáveis explicitados.

### Etapa 11 — SEO técnico, editorial, local e AI Readiness

Basear a implementação nas orientações oficiais atuais de Search Central. SEO técnico tradicional continua sendo a base para as experiências generativas do Google. Não perseguir "hacks" AEO/GEO, keyword stuffing, conteúdo em massa, menções artificiais, chunking arbitrário ou arquivos `llms.txt` como se fossem requisito de ranking.

Verificar:

- status HTTP, indexabilidade, canonical, redirects, robots, sitemap, hreflang e duplicidade;
- titles, descriptions, headings, links internos, imagens, alt, OG e conteúdo útil;
- entidades, organização, autor, localização e informações empresariais consistentes;
- JSON-LD apenas para tipos e fatos reais;
- SEO local e NAP quando aplicável;
- SSR/HTML inicial, crawlability e rendering;
- rastreio de páginas e links quebrados;
- AI Readiness com `ai-readiness-master/SKILL.md`, preservando resultado, escopo e limitações de cada fonte.

Auditorias AI Readiness disponíveis no arsenal:
- Cloudflare Is It Agent Ready — MCP/scan público, com nível e checks próprios;
- Website AI Score — interface web; não presumir API/MCP nem recursos pagos;
- Convertlyft Agent Readiness — apenas conexão read-only com `read_only=true`;
- Geeks Accelerator — CLI read-only, versão e runtime conferidos antes de executar.

Não somar ou converter as escalas entre provedores. Verificação ausente, paga, limitada ou não executada é "não verificada", não "aprovada". Não enfraquecer WAF, autenticação ou políticas de bots apenas para elevar pontuação.

Google Developer Knowledge MCP é uma fonte oficial de documentação para implementar produtos Google (por exemplo, Gemini, Firebase, Chrome, Google Cloud e APIs). A skill oficial `retrieving-developer-knowledge` auxilia a recuperar a documentação; exige configurar autenticação no runtime. Não é crawler de site, não substitui Search Console e não comprova AI Readiness. O Google Analytics Data/Admin API Skills e o Google Analytics MCP ajudam em relatórios/configuração GA4; não instalam sozinhos tags no front-end.

**Gate 11:** SEO técnico validado; dados estruturados coerentes; conteúdo verificado; AI Readiness reportado sem promessas e sem misturar escalas.

### Etapa 12 — Testes automatizados, revisão visual/motion e regressão

Executar também a revisão de direção criativa da etapa I em `references/creative-strategy-and-content.md`: verificar todas as páginas, consistência, conteúdo real, estados, mobile e acabamento; homepage isolada não é evidência suficiente.

Antes de executar, consultar `references/audit-tool-matrix.md` e selecionar o trio externo aplicável para cada especialidade. As categorias mínimas a avaliar são performance, SEO, segurança, acessibilidade, UX/usabilidade e AI Readiness; incluir estrutura de dados, privacidade, DNS/e-mail ou disponibilidade quando pertinentes. "Até três" é um limite por especialidade, não obrigação de executar todos em todo site.

Executar baseline e reteste com condições equivalentes. Guardar relatórios HTML/JSON/PDF ou URLs persistentes, screenshots e identificadores de execução. Separar laboratório de dados de campo, automação de avaliação manual e testes de staging de resultados de produção. O status de cada ferramenta deve ser PASS/PARTIAL/FAIL/NOT_VERIFIED/N/A; ausência de amostra CrUX, limite gratuito ou falha do provedor não vira PASS.

Após cada rodada de auditoria desta etapa, aplicar o **Ciclo obrigatório de correção após auditorias** descrito acima. Consolidar os achados em um backlog de remediação, corrigir todos os defeitos confirmados que estiverem no escopo e forem seguros, executar regressões e repetir os verificadores. A auditoria só está concluída quando cada achado estiver com status verificável: corrigido e retestado, falso positivo comprovado, N/A justificado ou pendência formal com motivo e responsável. Uma lista de achados sem ações de correção não atende ao Gate 12.


Executar as ferramentas compatíveis com a stack:

- instalação reproduzível e build de produção;
- lint, typecheck, unit/integration e testes de rotas;
- Playwright E2E para navegação, formulários, conversões e estados de erro;
- teclado, foco, leitores de tela e verificação WCAG automatizada + manual;
- mobile, tablet, desktop, zoom e modos de cor quando aplicável;
- links internos/externos, assets, redirecionamentos, 404, sitemap e console;
- revisão visual independente com screenshots reais: hierarquia, copy, alinhamento, imagem, recorte, consistência, contraste, identidade visual, composição e qualidade das transições;
- revisar referências e protótipos lado a lado; capturar desktop/tablet/mobile e estados de animação (início/meio/fim), hover/focus, estados de formulário e reduced-motion;
- observar a experiência em uso real: rolagem normal/rápida/inversa, teclado, touch, zoom, resize e navegação entre rotas;
- quando houver integração disponível, executar também Chrome DevTools for agents no preview/staging para jornadas críticas, viewports, console, requests, acessibilidade e performance; registrar evidência e não conectar perfis Chrome pessoais/autenticados (seguir `references/chrome-modern-web-tooling.md`);
- SiteOne para crawling e Lighthouse para amostra de URLs públicas, em jobs diferentes e com relatórios numa branch separada.

`visual-quality-review/SKILL.md` é obrigatório para revisão visual. Não aprovar apenas pela leitura do código nem pelo sucesso do build.

**Gate 12:** todos os testes obrigatórios passam; falhas não resolvidas ficam documentadas como blockers ou riscos aceitos, nunca ocultadas.

### Etapa 13 — Revisão humana, aceite e checklist de lançamento

Entregar um preview/PR com:
- sitemap e páginas concluídas;
- decisões de design e conteúdo;
- funcionalidade dos formulários e integrações;
- evidências de testes e auditorias;
- dados que precisam de validação do cliente;
- diferenças em relação ao escopo;
- riscos ou funcionalidades não entregues.

Obter aceite para informação comercial, imagens, depoimentos, preços, localização, políticas, CTA e integrações. Para páginas sensíveis/YMYL, exigir revisão do especialista real indicado pelo cliente.

**Gate 13:** aceite explícito do conteúdo/escopo e autorização específica para o próximo ato externo.

### Etapa 14 — Publicação controlada

Deploy é uma etapa separada da conclusão de código.

Antes de publicar:
- verificar domínio, DNS, SSL, hospedagem, cache, backup e rollback;
- confirmar redirects e preservar URLs com tráfego/links existentes;
- configurar variáveis apenas no Secret Store do provedor;
- confirmar ambiente e branch corretos;
- aplicar alterações de DNS/WAF/Cloudflare somente com autorização específica;
- não publicar relatórios de auditoria nem arquivos privados na branch de produção.

Depois de publicar:
- abrir as URLs reais;
- testar formulário até o CRM/e-mail quando houver autorização;
- verificar canonical, robots, sitemap, HTTP, redirects, assets, HTTPS e tags;
- validar GA4/consentimento e Search Console se conectados;
- capturar evidência de funcionamento e rollback disponível.

**Gate 14:** só publicar quando autorizado e quando smoke tests essenciais passarem. Uma execução CI bem-sucedida não prova deploy real.

### Etapa 15 — Monitoramento e melhoria contínua

Acompanhar, conforme ferramentas conectadas e consentimento:
- uptime, erros e regressões;
- Core Web Vitals de campo quando houver dados suficientes;
- Search Console: impressões, cliques, CTR, consultas, páginas, cobertura e relatórios de desempenho generativo quando disponíveis;
- GA4: sessões, eventos, conversões e qualidade de tracking;
- funis e conversão de formulários;
- atualidade de artigos, referências, ofertas e dados de marca;
- AI Readiness em revisões periódicas, sem buscar score por score.

O Google anunciou em 1º de dezembro de 2026 novos recursos de reporting no Search Console para desempenho generativo e grupos de propriedades. Recursos/consultas podem ter rollout gradual. Não pressupor que todas as métricas novas estão disponíveis para todas as propriedades ou na API; conferir a UI e a documentação/API no momento da integração.

Cadência sugerida:
- após publicação: smoke test imediato;
- primeiros 7 dias: monitorar formulários, erros e indexação;
- 30 dias: revisar aquisição, conversões, UX e performance;
- 90 dias: revisar conteúdo, arquitetura, oportunidades e roadmap.

**Gate 15:** site transferido para rotina de manutenção com métricas, responsáveis, cadência e backlog documentados.

## Papéis de especialistas

Quando subagentes reais estiverem disponíveis, usar funções separadas para:
- estratégia/pesquisa;
- direção visual e marca;
- UX e acessibilidade;
- arquitetura e desenvolvimento;
- editorial/SEO;
- segurança/privacidade;
- QA visual e técnico.

Sem delegação real, executar essas funções em revisões sequenciais e independentes. Nunca afirmar paralelismo que não aconteceu.

## Entregáveis mínimos

1. Project Brief normalizado e decisões pendentes.
2. Sitemap, jornadas e estratégia de conversão.
3. Direção visual, tokens e inventário de assets.
4. Especificação técnica e plano de implementação.
5. Código em branch dedicada e PR para revisão.
6. Plano editorial e páginas de conteúdo quando aplicável.
7. Relatório de testes, segurança, acessibilidade, performance, SEO e AI Readiness, cada qual em sua escala.
8. Checklist de lançamento, evidência de deploy somente se realizado e plano de monitoramento.

## Dossiê de auditoria para o cliente

Cada projeto deve produzir um pacote de evidências com:
- linha de base e estado pós-correção;
- até três ferramentas externas por especialidade aplicável, mais ferramentas internas;
- relatórios originais e links compartilháveis quando o provedor permitir;
- screenshots, data, URL, commit, dispositivo, localidade, configuração e identificadores;
- lista de achados, prioridade, correção, commit e resultado do reteste;
- lacunas, serviços indisponíveis, limitações de amostra e itens não verificados.

Copiar `templates/audit-evidence-manifest.example.yaml` e registrar uma execução por ferramenta. Não transformar os resultados em certificação, garantia de segurança, promessa de ranking ou previsão de citações em IA. O modelo de dossiê comercial e os requisitos de privacidade estão definidos em `references/audit-tool-matrix.md`.

## Limites de automação

O GitHub Actions reutilizável `.github/workflows/website-quality-gate.yml` faz CI de projetos Node quando chamado pelo repositório do site. Ele executa comandos declarados pelo projeto e build; não cria a estratégia, não gera o site, não substitui auditoria de segurança, não faz crawler AI, não executa deploy e não conecta contas Google/Cloudflare automaticamente.

Os workflows Lighthouse e SiteOne existentes são chamados separadamente para auditorias de URLs públicas. O repositório chamador precisa fornecer arquivos de configuração próprios e permissões adequadas. GitHub Actions usa minutos de cota e não é execução gratuita ilimitada.

## Links de referência

- [Estrutura de artigos](../article-writing/references/estrutura-de-artigo.md)
- [AI Readiness Master](../ai-readiness-master/SKILL.md)
- [Technical SEO Audit](../technical-seo-audit/SKILL.md)
- [Creative Strategy, Brand, UX and Content System](references/creative-strategy-and-content.md)
- [Visual Experience & Motion Engineering](references/visual-experience-motion.md)
- [Editorial Collage & Cinematic Scroll Motion](../editorial-collage-cinematic-motion/SKILL.md)
- [Chrome Modern Web Tooling — Modern Web Guidance and DevTools](references/chrome-modern-web-tooling.md)
- [Visual Design](../visual-design/SKILL.md)
- [Design Taste Frontend](../design-taste-frontend/SKILL.md)
- [Visual Quality Review](../visual-quality-review/SKILL.md)
- [Privacy by Design](../privacy-by-design/SKILL.md)
- [Upstream Arsenal](../docs/UPSTREAM-ARSENAL.md)


## Regra transversal obrigatória — identidade visual distinta entre projetos

Esta regra prevalece sobre exemplos, defaults, componentes iniciais e padrões de qualquer outra skill de frontend.

- Antes de desenhar, comparar os três projetos de website mais recentes da TS Digitais (quando acessíveis). Criar uma matriz de diferenciação que identifique o que não pode ser repetido sem justificativa: composição do hero, grid, ritmo das seções, tratamento de fotografia, paleta, tipografia, linguagem de formas, navegação, interação e motion.
- Componentes técnicos compartilhados são permitidos; não compartilhar automaticamente a direção de arte, o layout, a composição das páginas ou o sistema de identidade.
- Cada projeto precisa de uma assinatura visual derivada do setor, do público, da personalidade da marca, do material real disponível e do objetivo comercial. Trocar apenas cores, fontes, textos ou imagens de um template não constitui redesign.
- A pesquisa visual é bloqueante antes da implementação visual. Não iniciar a construção completa do frontend enquanto não existirem: Creative Brief; Reference Log; moodboard; anti-referências; matriz de diferenciação; duas direções criativas comparadas (nível Padrão/Avançado); direção escolhida; mapa de composição por página; tokens visuais; e storyboard de interações/motion quando aplicável.
- Para nível Padrão/Avançado, inspecionar ao vivo no mínimo oito referências substanciais e três categorias de fontes. Abrir páginas reais e analisar desktop/mobile, navegação, hero, pelo menos uma página interna, CTAs e interações pertinentes. Oito thumbnails ou URLs não abertas não contam. Selecionar referências de pelo menos quatro papéis: concorrente/setor, setor adjacente, craft visual e padrão funcional/UX.
- Não reutilizar o mesmo conjunto de referências em projetos consecutivos. Reutilizar uma referência apenas quando houver razão explícita; registrar qual princípio foi aproveitado e como foi transformado para a nova marca.
- A matriz comparativa deve demonstrar diferença em pelo menos cinco dimensões visuais relevantes entre projetos consecutivos. Se dois projetos parecem o mesmo site com conteúdo e cores trocados, o Gate visual reprova.
- Não impor estética escura, minimalista, brutalista, editorial, gradientes, cards, bento grids, tipografia condensada ou animação como defaults universais. Escolher a linguagem a partir da pesquisa. Evitar repetir a mesma sequência de seções e o mesmo hero por conveniência.
- A implementação começa pela composição específica da página e não pela montagem de um catálogo de componentes genéricos. Componentes compartilhados só entram depois da direção visual e devem aceitar variação estrutural real.
- Guardar evidências de pesquisa, decisões e capturas em local privado do projeto. Não colocar briefings de clientes, imagens privadas, dados pessoais ou relatórios de cliente no repositório público de skills.

### Gate anti-template — aprovação visual antes do build completo

Antes de avançar, responder com evidências:
1. Quais referências foram abertas e que decisão concreta cada uma influenciou?
2. O que torna esta marca visualmente reconhecível sem depender do logotipo?
3. Quais cinco ou mais dimensões diferenciam este site dos últimos projetos?
4. Quais padrões genéricos foram deliberadamente evitados?
5. A composição funciona com o conteúdo e as imagens reais disponíveis, inclusive em mobile?

Se as respostas forem vagas, a pesquisa ou direção visual está incompleta. Reprovar e voltar à Etapa 4/5. A aprovação de build, Lighthouse ou SEO não substitui este gate.


For high-end interactive visual projects, assess bespoke 3D assets (not SVG stand-ins) and integrate them into the background scene, camera, lighting and scroll transitions. Follow the 3D asset and interactive scene acceptance gate in references/visual-experience-motion.md. Distinguish 2D renders from real meshes, rigged characters and interactive 3D.
