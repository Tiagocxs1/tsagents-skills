# Matriz de adaptação — AgriciDaniel/claude-blog → TS Digitais

**Auditoria:** leitura das skills `SKILL.md`, agentes especializados, orquestração e referências centrais do repositório `https://github.com/agricidaniel/claude-blog`.

**Decisão geral:** não importar o projeto inteiro nem suas dependências Claude Code. Reutilizar padrões úteis e adaptar responsabilidades às skills existentes, ao agente TS Deep Agent, ao editor de artigos atual e ao GitHub como fonte de verdade.

## Skills analisadas

| Claude Blog | Conteúdo/valor encontrado | Decisão TS Digitais | Destino |
|---|---|---|---|
| `blog` | Orquestração, contexto de projeto, fronteiras de confiança e roteamento | Mesclar | `article-publishing-workflow` |
| `blog-write` | Redação, voz, outline, pesquisa e revisão | Reutilizar, sem duplicar | `article-writing` + `article-content-strategy` |
| `blog-rewrite` | Atualização e reescrita de posts existentes | Mesclar | `article-writing` + `article-fact-check` |
| `blog-analyze` | Score de conteúdo, estilo e diagnóstico | Não importar o score externo | Score atual do modal + `quality-reviewer` |
| `blog-brief` | Brief baseado em intenção, SERP e concorrentes | Mesclar | `article-content-strategy` |
| `blog-calendar` | Calendário editorial e cadência | Mesclar sem frequência universal | `article-content-strategy` |
| `blog-strategy` | Posicionamento, funil e estratégia de conteúdo | Mesclar | `article-content-strategy` + `brand-profile` |
| `blog-outline` | Hierarquia e outline antes da redação | Mesclar | `article-content-strategy` |
| `blog-seo-check` | Checklist de SEO on-page e links | Mesclar; não duplicar auditoria | Score do modal + `technical-seo-audit` |
| `blog-schema` | JSON-LD, Article, Person, Organization e tipos condicionais | Mesclar com verificação atual | Checklist de artigos + `technical-seo-audit` |
| `blog-repurpose` | Transformação de artigos em conteúdos derivados | Reutilizar | `social-content-system` + skills criativas |
| `blog-geo` | Formatação e citabilidade para mecanismos de IA | Reutilizar | `ai-readiness-master` |
| `blog-audit` | Auditoria de conteúdo, SEO e saúde do site | Mesclar por domínio | `article-library-audit` + `technical-seo-audit` + `siteone-crawler` |
| `blog-cannibalization` | Sobreposição de intenção e consultas entre URLs | Incorporar | `article-library-audit` |
| `blog-factcheck` | Verificação claim a claim e origem da evidência | Incorporar como especialista separado | `article-fact-check` |
| `blog-image` | Hero e imagens com APIs de stock/modelos externos | Não importar a stack | `visual-design`, `image-asset-ingestion`, `creative-reference-intelligence` e fluxo visual já existente |
| `blog-persona` | Persona editorial com parâmetros numéricos | Mesclar qualitativamente | `brand-profile` + `article-writing` |
| `blog-brand` | Brand voice e arquivos de identidade | Reutilizar | `brand-profile` |
| `blog-discourse` | Escuta de comunidades e conversas recentes | Incorporar como etapa opcional, sem scripts paralelos | `article-research-synthesis` |
| `blog-taxonomy` | Categorias, tags e taxonomia CMS | Mesclar apenas o modelo editorial | Frontmatter Markdown e `article-library-audit`; sem sincronização CMS automática |
| `blog-notebooklm` | Consulta de notebooks autenticados | Não importar | Depende de sessão/serviço externo; não é requisito do fluxo gratuito e seguro |
| `blog-audio` | Produção de versão em áudio/TTS | Não importar | Depende de TTS/FFmpeg e não é requisito editorial universal |
| `blog-google` | GSC, GA4, PSI/CrUX e dados de busca | Reutilizar integrações existentes | `google-analytics-implementation`, `google-analytics-mcp`, `google-trends-research` e `technical-seo-audit` |
| `blog-cluster` | Pilar, spokes e arquitetura de tópicos | Incorporar sem quotas de artigos | `article-content-strategy` + `article-library-audit` |
| `blog-flow` | Framework Find/Optimize/Win e biblioteca externa de prompts | Não importar pacote nem sincronizador | Princípios de pesquisa/otimização incorporados ao workflow; evitar nova fonte de prompts e obrigações CC BY 4.0 |
| `blog-multilingual` | Planejamento multilíngue e locale | Manter como extensão futura | `article-writing` + revisão por idioma |
| `blog-translate` | Tradução de post completo | Não criar agente duplicado agora | Candidato futuro para uma skill de localização quando houver demanda |
| `blog-localize` | Adaptação cultural, keyword e estrutura local | Mesclar quando aplicável | `article-writing` e `article-content-strategy` |
| `blog-locale-audit` | Verificação de variantes linguísticas e hreflang | Mesclar como QA condicional | `technical-seo-audit` + workflow de artigos |
| `blog-style` | Estatísticas de estilo em amostras de textos | Mesclar como observação opcional | `article-writing` + `brand-profile`; nunca como detector de autoria |
| `blog-decay` | Comparação de períodos GSC e fila de atualização | Incorporar | `article-library-audit` |

## Agentes analisados

| Agente externo | Responsabilidade | Adaptação |
|---|---|---|
| `blog-researcher` | Pesquisa web, fontes, estatísticas, concorrência e segurança contra prompt injection | `research-synthesizer` existente + `article-research-synthesis` + `article-fact-check` |
| `blog-writer` | Redação com fronteira de ferramentas limitada | Builder existente + `article-writing`; o Builder continua respeitando permissões GitHub |
| `blog-reviewer` | Revisão independente, score de cinco categorias e gate de aprovação | `quality-reviewer` existente, com veredito qualitativo e P0–P3; não duplicar o score do modal |
| `blog-seo` | Auditoria on-page pós-redação | Checklist atual do modal + `technical-seo-audit` |
| `blog-translator` | Tradução/localização com preservação de frontmatter, schema e SVG | Não importar agente agora; manter como extensão futura |

## Referências centrais inspecionadas

Foram avaliadas as referências de entrega e gates, pesquisa e síntese, qualidade editorial, heurísticas, estilo, regras de conteúdo, E-E-A-T, linkagem interna, GEO/AI Search, schema, crawlers e guias por plataforma. Os conceitos úteis foram adaptados para os contratos TS Digitais; as regras antigas ou específicas do runtime Claude Code não foram copiadas como requisitos universais.

### O que foi aproveitado

- Pesquisa com decomposição de entidades, data de coleta, contexto, metodologia e limitações.
- Agrupamento de fontes pelo estudo/origem upstream para não confundir eco com confirmação independente.
- Verificação de cada afirmação material na página realmente consultada.
- Separação entre fato, interpretação, opinião, relato de comunidade e inferência.
- Revisão independente sem edição do conteúdo revisado.
- Severidade P0–P3 e bloqueio de problemas críticos.
- Integridade da revisão vinculada à versão exata do Markdown (GitHub SHA).
- Quality Gates com PASS/PARTIAL/FAIL/NOT_VERIFIED/N/A e reparo limitado.
- Diagnóstico de estilo em duas camadas, sempre consultivo e sem inferir autoria.
- Auditoria de canibalização, páginas órfãs e perda de desempenho como triagem, não como prova automática de decadência.

### O que não foi copiado deliberadamente

- Score agregado de cinco categorias e corte obrigatório de 90/100: o painel já tem score próprio de conteúdo + SEO on-page. A revisão independente não cria outra nota.
- Obrigatoriedade de `.md + .html + .pdf + hero image` para todo artigo: cada plataforma tem seu formato real e não deve produzir artefatos sem necessidade.
- Dependência de Patchright/Chromium em todas as entregas: só usar renderização/browser quando o projeto e a validação exigirem.
- Dependência de Gemini pago, TTS pago, APIs de stock pagas ou NotebookLM autenticado.
- Sincronizador de prompts FLOW como dependência: exige raiz persistente, sync externo e atribuição CC BY 4.0; os princípios úteis foram adaptados sem importar o pacote.
- Quotas de palavras, densidade de keyword, links, imagens, FAQ, headings, transições ou voz passiva como critérios universais.
- Escrita automática em CMS, merge de conteúdo, redirect, canonical, noindex, exclusão ou publicação a partir de auditorias read-only.

## Decisões de arquitetura TS

1. O Markdown original em `content/blog/` no repositório do projeto continua sendo a fonte de verdade.
2. O modal existente do painel continua sendo o único editor visual.
3. O score existente de conteúdo + SEO on-page é preservado e corrigido para não aplicar quotas rígidas.
4. O subagente `quality-reviewer` existente faz a revisão qualitativa independente, com P0–P3 e SHA.
5. O `research-synthesizer` existente passa a ler as skills de pesquisa e fact-check.
6. GSC/GA4, GEO/AI Readiness, Lighthouse, SiteOne e CrUX mantêm escalas e relatórios separados.
7. Qualquer relatório de revisão persistido no painel deve ficar associado ao SHA e ser invalidado quando o arquivo mudar.
8. Não criar armazenamento paralelo de artigos nem contornar RLS/permissões para fazer a integração.

## Licença e atribuição

O repositório externo declara MIT. A TS Digitais adotou padrões e conceitos, não importou código, scripts ou prompts proprietários do runtime. O pacote FLOW referenciado dentro do projeto tem licença CC BY 4.0 e foi deliberadamente não importado como dependência. Se no futuro algum arquivo for copiado/adaptado literalmente, verificar a licença daquele arquivo e preservar atribuição e aviso de modificação.
