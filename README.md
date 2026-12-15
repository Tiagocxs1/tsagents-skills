# TS Agents Skills

Biblioteca reutilizável de skills para os projetos TS Digitais. As skills são organizadas em pastas com um arquivo `SKILL.md` e referências/scripts quando aplicável. Os projetos originais avaliados ficam separados como Git submodules em `upstream/`; nossas adaptações permanecem na raiz.

## Websites: criação e quality gates

O processo oficial de criação, reconstrução e migração de sites está em [Website Build Workflow](./website-build-workflow/SKILL.md). Ele unifica briefing do formulário TS Digitais e instruções diretas no mesmo Project Brief, pesquisa, posicionamento, arquitetura, direção visual, UX, desenvolvimento, artigos, SEO, AI Readiness, segurança, performance, QA, lançamento e monitoramento.

| Recurso | Função |
|---|---|
| [Website Build Workflow](./website-build-workflow/SKILL.md) | Orquestração das etapas e seleção das skills por tipo de site |
| [Intake Contract](./website-build-workflow/references/intake-contract.md) | Normalização do briefing do formulário ou do chat, privacidade e permissões |
| [Creative Strategy and Content](./website-build-workflow/references/creative-strategy-and-content.md) | Pesquisa de audiência/concorrentes, posicionamento, marca, arquitetura, copy, direção de assets, prototipação e revisão criativa, com referências específicas por etapa |
| [SaaS and AI Security](./website-build-workflow/references/saas-and-ai-security.md) | Segurança por perfil Website/SaaS/AI-powered SaaS: threat model, isolamento multi-tenant, agentes, APIs, segredos, abuso, testes e gates verificáveis |
| [Chrome Modern Web Tooling](./website-build-workflow/references/chrome-modern-web-tooling.md) | Modern Web Guidance para implementação/modernização e Chrome DevTools para QA em navegador real, com limites e guardrails de segurança |
| [Website Workflow Activation](./website-build-workflow/ACTIVATE.md) | Comando canônico `ATIVAR WEBSITE WORKFLOW` e regras de ativação automática |
| [Security Regression Runner](./website-build-workflow/scripts/security-regression.py) | Runner HTTP sem dependências externas para regressões autorizadas em staging |
| [Security Regression Manifest](./website-build-workflow/templates/security-regression.example.json) | Exemplo de cobertura multi-tenant, prompt injection, RAG ACL e tool authorization |
| [Website Security Manifest](./website-build-workflow/templates/security-regression-website.example.json) | Casos de smoke test e validação de formulários para sites |
| [SaaS Security Manifest](./website-build-workflow/templates/security-regression-saas.example.json) | Testes negativos de autorização e isolamento entre tenants A/B |
| [Quality Gates](./website-build-workflow/references/quality-gates.md) | Critérios PASS / PARTIAL / FAIL / NOT_VERIFIED / N/A e evidências por etapa |
| [Independent Audit Matrix](./website-build-workflow/references/audit-tool-matrix.md) | Até três ferramentas externas por especialidade, APIs gratuitas, limites, relatórios e dossiê para o cliente |
| [Audit Evidence Manifest](./website-build-workflow/templates/audit-evidence-manifest.example.yaml) | Registro reproduzível de ferramenta, URL, data, commit, resultado, achados e reteste |
| [Website Quality Gate](./.github/workflows/website-quality-gate.yml) | GitHub Actions reutilizável para CI de projetos Node: lint, typecheck, testes, Playwright opcional, auditoria de dependências configurável e build |
| [Caller example](./website-build-workflow/templates/caller-website-ci.yml) | Exemplo para chamar CI, Lighthouse e SiteOne no repositório de um site |
| [Project profile](./website-build-workflow/templates/project-profile.example.yaml) | Exemplo de configuração sem segredos ou dados pessoais |

O CI reutilizável não cria sites nem faz deploy. O repositório do site precisa adicionar um caller e adaptar os comandos à sua stack. Os crawlers Lighthouse e SiteOne são jobs distintos e periódicos, não executados a cada commit. Projetos WordPress/PHP e outras stacks precisam de um runner/caller próprio.

## Conteúdo editorial e artigos

| Recurso | Uso |
|---|---|
| [Article Writing](./article-writing/SKILL.md) | Skill de redação, revisão e arquitetura de conteúdo longo |
| [Estrutura de Artigo](./article-writing/references/estrutura-de-artigo.md) | Checklist compartilhado de estrutura, SEO, GEO, UX, confiança e camada técnica; mantém prioridades essencial, recomendado e opcional/experimental |

A **Estrutura de Artigo** é a referência transversal para todos os artigos e templates de páginas de artigos dos projetos TS Digitais, próprios ou de clientes. A aplicação deve ser adaptada ao nicho e à capacidade de cada projeto.

## SEO, pesquisa e auditoria técnica

| Skill / runtime | Uso |
|---|---|
| [Google Trends Research](./google-trends-research/SKILL.md) | Trendspyg 1.9.0 (MIT), compatibilidade para projetos Pytrends, comparação de interesse e tendências |
| [Technical SEO Audit](./technical-seo-audit/SKILL.md) | Lighthouse 13.6.0 para lab de 1–5 URLs e SiteOne Crawler v2.5.1 para crawls limitados do site; relatórios HTML/JSON sem servidor permanente |
| [AI Readiness Master](./ai-readiness-master/SKILL.md) | Auditoria cruzada GEO/Agent Readiness com Cloudflare, Website AI Score, Convertlyft e Geeks Accelerator; inclui matriz de evidências e plano seguro de correções |
| [Coletor Google Trends](./.github/workflows/google-trends-collect.yml) | GitHub Actions reutilizável, execução mensal/manual e relatórios numa branch privada separada, sem tocar na branch de deploy |
| [Coletor Lighthouse](./.github/workflows/lighthouse-collect.yml) | GitHub Actions reutilizável, até cinco URLs por execução, mobile/desktop e relatórios na branch separada seo-reports |
| [Coletor SiteOne](./.github/workflows/siteone-crawler-audit.yml) | GitHub Actions reutilizável, crawler Rust MIT com URL/depth/rate limits e relatório de site inteiro na branch separada seo-reports |

Para auditoria de GEO e prontidão para agentes, consultar também [AI Readiness Master](./ai-readiness-master/SKILL.md), [crosswalk das quatro auditorias](./ai-readiness-master/references/audit-crosswalk.md) e [configuração dos MCPs](./ai-readiness-master/references/mcp-setup.md). O OpenCode deste repositório tem configuração de projeto em [opencode.json](./opencode.json): registra Cloudflare e Convertlyft em modo de auditoria; Website AI Score continua na interface web e Geeks Accelerator usa CLI. Registro de configuração não comprova handshake nem conexão ativa.

Google Trends fornece índice relativo 0–100, não volume absoluto, CPC ou concorrência de anúncios. Lighthouse fornece medições de laboratório, não dados de campo nem garantia de ranking. SiteOne usa uma escala própria de qualidade de 0–10; não comparar diretamente com Lighthouse. Os workflows dos repositórios privados consomem minutos da cota incluída do GitHub Actions; não são execução ilimitada. O Pytrends original está arquivado; projetos novos devem usar Trendspyg e a camada de compatibilidade quando aplicável.

## Analytics, GA4 e mensuração

| Skill / fonte | Uso |
|---|---|
| [Google Analytics Implementation](./google-analytics-implementation/SKILL.md) | Roteador transversal para tracking, gtag.js/GTM, eventos, consentimento, Data API, Admin API, MCP e validação em produção |
| [Google Analytics MCP](./google-analytics-mcp/SKILL.md) | Referência do servidor MCP do Google Analytics; requer Python, ADC, APIs ativadas e acesso à propriedade; leitura somente |
| [Corey Haines — Analytics](./upstream/marketing-skills-corey/skills/analytics/SKILL.md) | Planejamento e auditoria de tracking, GA4/GTM, UTMs, qualidade de métricas e eventos |
| [Google Analytics Agent Skills](https://github.com/google/skills/tree/main/skills/analytics) | Skills oficiais `google-analytics-data-api-basics` e `google-analytics-admin-api-basics` para desenvolvimento com as APIs Google |

Para instalar no Codex de um projeto, use `npx skills add google/skills/skills/analytics --agent=codex` e `npx skills add coreyhaines31/marketingskills --skill analytics --agent=codex`. O roteador local está disponível por `npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill google-analytics-implementation --agent=codex`. Troque o agente pelo runtime suportado e confirme o destino de instalação. A instalação de skills não conecta contas nem configura credenciais. O inventário das coleções Marketingskills/Makerskills e dos demais repositórios públicos do mantenedor está em [Corey Haines — catálogo de repositórios e Agent Skills](./docs/COREY-HAINES-REPOSITORY-CATALOG.md).

## UI, UX e qualidade de produto

| Skill | Uso |
|---|---|
| [ui-ux-pro-max](./ui-ux-pro-max/SKILL.md) | Design systems, padrões visuais, UX, pesquisa de estilos e boas práticas por stack |
| [responsive-web-adaptation](./responsive-web-adaptation/SKILL.md) | Adaptação de app shells, navegação, painéis e layouts para desktop/tablet/mobile |
| [web-interface-guidelines](./web-interface-guidelines/SKILL.md) | Acessibilidade, teclado, foco, formulários, navegação e acabamento web |
| [accessibility-compliance-wcag-audit-patterns](./accessibility-compliance-wcag-audit-patterns/SKILL.md) | Auditoria e correção de acessibilidade WCAG |
| [accessibility-compliance-screen-reader-testing](./accessibility-compliance-screen-reader-testing/SKILL.md) | Testes de leitores de tela |
| [design-system](./design-system/SKILL.md) | Tokens, componentes, tipografia, cores e consistência |
| [design-taste-frontend](./design-taste-frontend/SKILL.md) | Direção visual e revisão de landing pages/portfólios (não usar como regra única para dashboards) |

## Engenharia e especificação

| Skill | Uso |
|---|---|
| [spec-driven-development](./spec-driven-development/SKILL.md) | Especificar, planejar, dividir tarefas, implementar e verificar mudanças; inspirado no GitHub Spec Kit |
| [privacy-by-design](./privacy-by-design/SKILL.md) | Engenharia de privacidade e minimização para qualquer produto que trate dados pessoais |
| [privacy-legal](./privacy-legal/SKILL.md) | Análise procedimental LGPD/GDPR, direitos, RIPD/DPIA e fontes oficiais |
| [leis-mcp](https://github.com/mazulo/leis-mcp) | MCP opcional e local para consultar e citar legislação brasileira (inclui LGPD); requer configuração no cliente MCP |
| [messaging-private-storage](./messaging-private-storage/SKILL.md) | Segurança de mensageria, isolamento de usuários, uploads, downloads e retenção |

## Disponibilizar o formato de prompts em todos os agentes

Para agentes compatíveis com a CLI de skills, instale o padrão no escopo global uma vez:

~~~bash
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill prompt-batch-output-standard -g -a '*' -y
~~~

A instalação global disponibiliza a skill aos agentes selecionados pela CLI; ela não altera automaticamente as instruções de todas as IAs. Em ChatGPT, Claude, Gemini ou outros ambientes que não leem esse repositório/skills automaticamente, cole o conteúdo de [MASTER-PROMPT.md](./prompt-batch-output-standard/MASTER-PROMPT.md) nas instruções do projeto ou do sistema. O arquivo acima é a fonte única para copiar e atualizar.

## Instalação por projeto

Use a CLI de skills para instalar somente o que o projeto precisa:

```bash
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill responsive-web-adaptation
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill web-interface-guidelines
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill spec-driven-development
```

Para UI/UX, instale também `ui-ux-pro-max`. Para auditorias de acessibilidade, instale as duas skills WCAG conforme o escopo do projeto.

## Fontes e atribuição

- UI/UX Pro Max: [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), MIT.
- Responsive adaptation: [pbakaus/impeccable](https://github.com/pbakaus/impeccable), Apache-2.0; também consulta [UI Skills](https://www.ui-skills.com/skills/frontend).
- Web Interface Guidelines: [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines), MIT.
- Spec-driven development: [github/spec-kit](https://github.com/github/spec-kit).

As skills agregadoras são guias de trabalho, não substituem a leitura das fontes oficiais. Revise os repositórios de origem antes de atualizar cópias locais e não instale dependências de UI sem necessidade demonstrada.

## Privacidade, LGPD/GDPR e segurança de agentes

| Recurso | Uso |
|---|---|
| [Privacy by Design](./privacy-by-design/SKILL.md) | Guardrails técnicos para todo tratamento de dados pessoais |
| [LGPD/GDPR](./privacy-legal/SKILL.md) | Mapeamento jurídico-procedimental com fontes oficiais e decisões pendentes |
| [Mensageria e arquivos privados](./messaging-private-storage/SKILL.md) | Autorização por objeto, RLS, storage privado, URLs assinadas, retenção e expurgo |
| [Privacy Engineer](./agents/privacy-engineer.md) | Implementação de controles e testes |
| [Privacy Reviewer](./agents/privacy-reviewer.md) | Revisão independente de segurança e privacidade |
| [MCP Privacy Auditor](./agents/mcp-privacy-auditor.md) | Avaliação de origem, licença, permissões e rede de agentes/MCPs |
| [Curadoria de ferramentas](./docs/PRIVACY-TOOLING.md) | OTTO, skills jurídicas, limitações, templates e critérios para MCPs |

Para disponibilizar as três skills em todos os projetos no computador, use a instalação global da CLI:

~~~bash
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill privacy-by-design --skill privacy-legal --skill messaging-private-storage -g -a '*' -y
~~~

O workflow OTTO é opcional e está em [templates/github-actions/otto-privacy-review.yml](./templates/github-actions/otto-privacy-review.yml). Os templates de exclusão de arquivos sensíveis estão em [templates/privacy/](./templates/privacy/). Não foi conectado nenhum MCP jurídico externo sem origem/código verificável. Consulte a curadoria antes de ativar automações ou serviços de terceiros.

## Direção de arte, social e publicidade

| Skill | Uso |
|---|---|
| [Prompt Batch Output Standard](./prompt-batch-output-standard/SKILL.md) + [MASTER-PROMPT copiável](./prompt-batch-output-standard/MASTER-PROMPT.md) | Envelope universal dos prompts em lote: separador, identificadores, DATA, SLUG, proporção e estrutura compatível com TS Flow Bridge em todos os projetos/IA |
| [visual-design](./visual-design/SKILL.md) | Skill obrigatória antes de qualquer arte, SVG, HTML, CSS ou JSON visual |
| [social-media-creative](./social-media-creative/SKILL.md) | Posts, stories, carrosséis, thumbnails, formatos e safe zones |
| [social-first-art-direction](./social-first-art-direction/SKILL.md) | Direção de arte social-first transversal; composições de impacto, anti-documento, imagens licenciadas e validação visual real |
| [advertising-creative](./advertising-creative/SKILL.md) | Criativos de anúncios, hooks, ofertas e testes A/B |
| [creative-reference-intelligence](./creative-reference-intelligence/SKILL.md) | Pesquisa de anúncios, acervos de campanhas, tendências e síntese de referências em briefings originais com rastreabilidade e direitos |
| [motion-design](./motion-design/SKILL.md) | Vídeos, animações e motion graphics |
| [visual-quality-review](./visual-quality-review/SKILL.md) | Revisão de qualidade antes da entrega |
| [layered-image-prompting](./layered-image-prompting/SKILL.md) | Prompts com copy literal, foreground/midground/background, direção tipográfica e camadas gráficas |
| [art-direction-atlas](./art-direction-atlas/SKILL.md) | Taxonomia e pesquisa de movimentos, subestilos, escolas regionais, fotografia, tipografia e técnicas visuais |
| [Contexto Territorial e Identidade Local](./art-direction-atlas/protocols/territorial-context-and-local-identity.md) | Pesquisa obrigatória de landmarks, arquitetura, paisagem, eventos, vida cotidiana e representação humana regional |

## Sistema de conteúdo social multi-marca

| Recurso | Uso |
|---|---|
| [Social Content System](./social-content-system/SKILL.md) | Orquestra pesquisa, estratégia, copy, calendário, direção visual e análise para qualquer marca |
| [Brand Social Foundation](./templates/brand-social-foundation.md) | Modelo neutro para registrar públicos, posicionamento, pilares, voz, ativos e métricas de cada cliente |
| [Social Post Brief](./templates/social-post-brief.md) | Brief obrigatório por publicação: evidência, público, hook, copy completa, visual e QA |
| [Métricas no Google Sheets](./docs/SOCIAL-METRICS-GOOGLE-SHEETS.md) | Arquitetura direta via Apps Script e APIs oficiais Google; conexão depende de autorização da conta proprietária |

Agentes reutilizáveis: [Social Intelligence Researcher](./agents/social-intelligence-researcher.md), [Social Content Strategist](./agents/social-content-strategist.md), [Social Copywriter](./agents/social-copywriter.md) e [Social Performance Analyst](./agents/social-performance-analyst.md). Os agentes não carregam identidade de cliente: leem o Brand Profile específico em brands/<slug>/.

## Perfis de agentes criativos

- [Creative Director](./agents/creative-director.md)
- [Brand Guardian](./agents/brand-guardian.md)
- [Ad Creative Strategist](./agents/ad-creative-strategist.md)
- [Visual Critic](./agents/visual-critic.md)
- [Image Prompt Art Director](./agents/image-prompt-art-director.md)
- [Art Direction Atlas Researcher](./agents/art-direction-atlas-researcher.md)

Esses arquivos são perfis reutilizáveis para subagentes ou etapas sequenciais; não representam agentes autônomos implantados.

## Regras globais

O arquivo [AGENTS.md](./AGENTS.md) exige consulta às skills visuais antes de qualquer criação e revisão do preview real antes da entrega. Para posts sociais, também exige [Social-First Art Direction](./social-first-art-direction/SKILL.md), uma regra transversal que impede que posts de impacto sejam tratados como documentos ou templates genéricos.

## Catálogos e fontes externas

- [Catálogo visual de ferramentas e MCPs](./docs/visual-tool-registry.md): ferramentas conectadas, opções externas, custos e roteamento.
- [Arsenal upstream completo](./docs/UPSTREAM-ARSENAL.md): originais, commits fixados, licenças, riscos e recomendações para copy, estratégia, UX/UI, marketing brasileiro, dados, GA4 e MCPs.
- [Fontes originais](./.gitmodules): lista de repositórios preservados como submódulos.

## Recuperar os projetos originais completos

```bash
git clone --recurse-submodules https://github.com/Tiagocxs1/tsagents-skills.git
```

Em um clone existente:

```bash
git submodule update --init --recursive
```

Os submódulos preservam o código e os arquivos originais sem modificações. O repositório principal fixa cada origem em um commit específico. Eles não ficam automaticamente instalados ou conectados em runtime.

## Instalação da biblioteca TS Digitais

    npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill visual-design
    npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill social-media-creative
    npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill advertising-creative
    npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill creative-reference-intelligence
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill social-content-system
    npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill visual-quality-review

Instalar os módulos adicionais apenas quando necessários. O AGENTS.md é lido automaticamente apenas por agentes/ambientes que adotem esse padrão; o ChatGPT também precisa consultar os arquivos pelo conector GitHub quando iniciar uma tarefa visual.

## Runtimes MCP

- [Arquitetura de execução](./docs/MCP-RUNTIME-ARCHITECTURE.md): diferença entre GitHub Actions, Cloudflare Workers, Render e runtimes locais.
- [MCP Brasil — Render Free Docker](./runtimes/render-mcp-brasil/README.md): runtime Python/Linux com CI aprovado.
- [Checklist de implantação](./docs/RENDER-DEPLOY-CHECKLIST.md): configuração pendente na conta Render.
- [Cloudflare Python Worker experimental](./runtimes/cloudflare-mcp-brasil/README.md): não apto ao deploy devido a dependências sem wheels Pyodide compatíveis.

**Estado MCP Brasil:** CI aprovado em 18/11/2026 (build Docker, container limitado a 512 MiB, health check, handshake Bearer, descoberta BM25 e chamada read-only `listar_features`). O endpoint ainda não foi publicado; falta criar o Blueprint e definir `MCP_BRASIL_API_TOKEN` como segredo no Render. A conta ChatGPT Free não pode conectar um MCP personalizado; esse endpoint não habilita acesso automático neste chat.

## Apresentações e propostas comerciais

| Skill / referência | Uso |
|---|---|
| [presentation-studio](./presentation-studio/SKILL.md) | Orquestra a criação e revisão de PowerPoint editável, Google Slides e apresentações HTML |
| [commercial-proposal](./commercial-proposal/SKILL.md) | Propostas comerciais com escopo, entregáveis, cronograma, investimento e condições verificáveis |
| [slides](./slides/SKILL.md) | Estratégia de slides, copywriting, layouts e apresentações HTML |
| [frontend-slides](./frontend-slides/SKILL.md) | Apresentações web responsivas e animadas |
| [Catálogo de ferramentas de apresentação](./docs/PRESENTATION-TOOLING.md) | Ranking conferido, licenças, MCPs, custos e roteamento de ferramentas |

Upstreams adicionados: Frontend Slides, Guizang PPT Skill e pptx-tools. O PPT Master é instalado pelo comando da Skill CLI para evitar clonar o histórico completo do repositório. Consulte o catálogo antes de habilitar serviços por créditos ou MCPs com permissões externas.

## Perfis de marca

- [Guardian Seg — Brand Profile](./brands/guardianseg/BRAND-PROFILE.md): serviços, área de atuação, identidade visual, claims e restrições.
- [Guardian Seg — Diretrizes de conteúdo social](./brands/guardianseg/SOCIAL-CONTENT-GUIDELINES.md): pilares editoriais e guardrails para calendário/postagens.

As fichas da marca são a fonte única antes de criar conteúdo. Os números internos recebidos da equipe estão marcados como pendentes de validação de data/base. Nunca versionar tokens, chaves ou credenciais.


## Biblioteca temporária de imagens
- [Image Asset Ingestion](./image-asset-ingestion/SKILL.md): regra universal para importar, usar, recuperar e expirar fotografias de terceiros.
- [Cloudflare Image Library](./runtimes/cloudflare-image-library/README.md): Worker/MCP remoto, API, bucket R2, catálogo D1 e retenção temporária.
- Regra padrão: os binários em R2 expiram após sete dias (com processamento de exclusão normalmente concluído até 24h depois). O catálogo mantém somente metadados e URLs de origem para tentar baixar novamente — não garante recuperação se a fonte sair do ar ou exigir URL temporária.


## Arsenal externo de Design, Conteúdo e Agents

Os 15 repositórios estudados estão registrados com commits e licenças em [`external/design-library/registry.json`](./external/design-library/registry.json). O índice de uso está em [`docs/EXTERNAL-DESIGN-ARSENAL.md`](./docs/EXTERNAL-DESIGN-ARSENAL.md) e o roteador de tarefas em [`external-design-library-router/SKILL.md`](./external-design-library-router/SKILL.md).

O TS Brain/LangGraph lê até duas Skills locais relevantes por briefing a partir de `upstream/`, sem sincronização de rede durante a execução. O catálogo de 350 composições tem CSV de metadados local; as imagens originais não foram baixadas. O wrapper ogimagecn fornece instruções para adaptação React/Satori; não é um MCP.

Para inventário e teste local: `ts-brain skills --sources`, `ts-brain skills --all` e `ts-brain skills --name <id>`. O conteúdo das Skills não é enviado ao provider NVIDIA atual.

**Recuperação seletiva:** não inicialize todos os submodules novos com `--recursive`. OpenDesign, AiToEarn e 350 Layout Compositions contêm arquivos muito grandes. Use `git submodule update --init <path>` somente para o projeto necessário. Yingzao está documentado apenas como link até que a licença seja esclarecida.

## Componentes reutilizáveis de interface

| Skill | Uso |
|---|---|
| [Floating Profile Dock](./floating-profile-dock/SKILL.md) | Barra fixa inferior com painel expansível, abas contextuais, perfil, links rápidos e conteúdo configurável; referência original no redesign Social CEO |

Instalação por projeto:

```bash
npx skills add https://github.com/Tiagocxs1/tsagents-skills --skill floating-profile-dock
```

A skill descreve o padrão e aponta para a implementação canônica em `Tiagocxs1/socialceo`. Cada projeto deve adaptar identidade, conteúdo, links, tokens visuais e comportamento ao próprio contexto.


## Criação publicitária e geração de prompts

| Recurso | Uso |
|---|---|
| [Publicidade — workflow unificado](./publicidade/SKILL.md) | Comando único `/publicidade` para estratégia, direção de arte, shot plan, Human-Forge, engenharia e entrega de prompts para Google Flow/Nano Banana 2.1 ou outro destino, copy, legenda, alt text e QA. |

Use `/publicidade` seguido do briefing. O workflow reutiliza as skills especializadas já existentes e não substitui os módulos de marca, tipografia, prompt engineering ou revisão visual. O resultado obrigatório inclui prompts completos e independentes, não apenas ideias ou recomendações. Se o ambiente não reconhecer slash commands, invoque a skill `publicidade` ou use `publicidade:` como prefixo.


## Workflow editorial integrado e publicação de artigos

| Recurso | Uso |
|---|---|
| [Article Publishing Workflow](./article-publishing-workflow/SKILL.md) | Orquestra pesquisa, redação, fact-check, revisão independente, SEO, GEO, QA técnico, GitHub e painel |
| [Review Contract](./article-publishing-workflow/references/review-contract.md) | Integração com o score existente do painel e contrato do revisor independente qualitativo |
| [Quality Gates](./article-publishing-workflow/references/quality-gates.md) | Cinco gates com evidências, status PASS/PARTIAL/FAIL/NOT_VERIFIED/N/A e revisão vinculada ao SHA |
| [Matriz Claude Blog → TS](./article-publishing-workflow/references/claude-blog-adaptation-matrix.md) | Auditoria de skills/agentes externos, itens mesclados, não importados e justificativas |

O workflow reutiliza `article-writing`, `article-content-strategy`, `article-research-synthesis`, `article-fact-check`, `article-library-audit`, a estrutura canônica de artigos, pesquisa de tendências, auditoria técnica, AI Readiness, Analytics, Brand Profile e o sistema social/visual existente. Não duplica essas especialidades. A biblioteca de artigos do painel mantém o Markdown no GitHub como fonte de verdade; o modal existente continua sendo o editor. O score checklist de conteúdo + SEO on-page do modal é preservado; a revisão independente acrescenta veredito e P0–P3, sem outro score numérico. GEO, auditoria técnica e métricas de tráfego permanecem separados. Consulte o workflow antes de criar ou revisar artigos.


### Skills editoriais adicionadas após auditoria do Claude Blog

| Skill TS Digitais | Responsabilidade |
|---|---|
| [article-content-strategy](./article-content-strategy/SKILL.md) | Briefs, outlines, clusters, calendário e refresh queue |
| [article-research-synthesis](./article-research-synthesis/SKILL.md) | Pesquisa, fontes primárias, diversidade e síntese com evidências |
| [article-fact-check](./article-fact-check/SKILL.md) | Verificação de claims e URLs, sem reescrever ou publicar |
| [article-library-audit](./article-library-audit/SKILL.md) | Cannibalização, páginas órfãs, links internos e content decay |


## Fiscal brasileiro, MEI, NFS-e e Reforma Tributária

O roteador fiscal oficial é [fiscal-brasil-agent](./fiscal-brasil-agent/SKILL.md). Antes de interpretar ou emitir NFS-e, ler também [fontes e licenças](./fiscal-brasil-agent/references/arsenal-e-licencas.md) e o [checklist NFS-e MEI/Asaas](./fiscal-brasil-agent/references/nfse-mei-asaas.md).

| Recurso | Uso |
|---|---|
| [MCP Fiscal Brasil](./upstream/mcp-fiscal-brasil) | Consultas fiscais, CNPJ/MEI, leitura/validação e consulta de NFS-e; não é emissor |
| [Finance AI Lab](./upstream/financeailab-skills-financas-br) | Leitor de notas fiscais e consulta datada das tabelas da Reforma |
| [MCP Brasil](./upstream/mcp-brasil) | Dados públicos brasileiros; conferir fontes e política de uso |
| [Awesome IA Contabilidade](./upstream/awesome-ia-contabilidade) e [Awesome MCP Brasil](./upstream/awesome-mcp-brasil-ciro) | Diretórios de descoberta, não servidores executáveis |
| [Fontes e licenças](./fiscal-brasil-agent/references/arsenal-e-licencas.md) | Restrições da ASV, VVerner e plataformas comerciais |

Os originais permitidos são versionados como Git submodules, sem alterar seus arquivos. Para obter todos os códigos-fonte, clonar com `--recurse-submodules`. A listagem não significa que um MCP esteja instalado ou conectado ao runtime.


### Caso fiscal em andamento: MEI + NFS-e Nacional + Asaas
O caso anonimizado, a decisão sobre a série DPS e a pergunta técnica ao suporte Asaas estão em [caso TS Digitais](./fiscal-brasil-agent/references/caso-tsdigitais-mei-asaas.md). Os limites dos conectores estão em [MCPs neste caso](./fiscal-brasil-agent/references/mcp-capabilities-for-this-case.md). A conclusão documental atual é: o Asaas prescreve série 80000 / DPS 1 para Portal Nacional com CNPJ + senha própria; falta confirmar com o fornecedor qual canal nacional seu backend usa, pois o FAQ nacional distingue API/Web Service e transcrição manual.
