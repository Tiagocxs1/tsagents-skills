# Arsenal upstream — originais, skills e MCPs

**Inventário verificado em 23/11/2026.** Este documento separa projetos originais, adaptações TS Digitais, ferramentas conectadas e referências externas. A biblioteca guarda os projetos completos como **Git submodules**: os repositórios de origem não são copiados nem modificados. Cada submódulo fica fixado em um commit específico no repositório principal.

## Como obter os originais completos

Clone incluindo os submódulos:

```bash
git clone --recurse-submodules https://github.com/Tiagocxs1/tsagents-skills.git
```

Se o projeto já estiver clonado:

```bash
git submodule update --init --recursive
git submodule status
```

O arquivo `.gitmodules` lista os endereços originais. O commit gravado em cada submódulo fixa a versão consultada; atualizar o repositório de origem não muda silenciosamente a versão usada pelo projeto TS Digitais. Para atualizar, faça o avanço do submódulo conscientemente, avalie o diff/licença e registre a nova referência no repositório principal.

**Importante:** submódulo não é uma instalação de runtime. Ele disponibiliza os arquivos-fonte completos em um clone com `--recurse-submodules`, mas não executa programas, não instala dependências e não conecta contas. No ChatGPT, o conteúdo pode ser consultado abrindo os arquivos no GitHub Connector; a existência do link não faz a skill carregar automaticamente em toda conversa.

## 1. Originais completos adicionados como submódulos

| Projeto original | Licença verificada | Especialidade e como usar |
|---|---|---|
| [Social Media Skills](https://github.com/social-media-skills/skills) | MIT | Coleção modular para estratégia social, identidade de marca, templates, carrosséis, thumbnails, infográficos, prompts e conteúdo. Consultar os módulos relevantes antes de criar peças sociais. |
| [Corey Haines — Marketing Skills](https://github.com/coreyhaines31/marketingskills) | MIT | Coleção com 53 skills (snapshot 29/11/2026), incluindo `analytics` (tracking GA4/GTM, plano de eventos, UTMs e qualidade de métricas), SEO, CRO, copywriting, social e conversão. O submódulo `upstream/marketing-skills-corey` foi atualizado para o commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64`. |
| [Corey Haines — Maker Skills](https://github.com/coreyhaines31/makerskills) | MIT | Coleção de 26 skills para operação e construção de produtos: `skillify`, `toolify`, `loopify`, pesquisa, decisão, segundo cérebro, CFO e gestão de projetos. Adicionada como submódulo `upstream/makerskills`, fixada no commit `402942cc80d7cf8d51b500e431f9177e4b7160bc`. |
| [Kostja94 — Marketing Skills](https://github.com/kostja94/marketing-skills) | MIT | Catálogo de 160+ skills divulgado pelo próprio projeto, cobrindo SEO, conteúdo, páginas, anúncios, canais e analytics. Escolher apenas skills pertinentes; não carregar todo o catálogo em cada tarefa. |
| [Hedgehog — Prose Engineering](https://github.com/skyf0xx/hedgehog-core-copywriting-prose-engineering) | MIT | Verificação programática de vícios de texto, legibilidade, variedade de frases, voz passiva e critérios por formato, com ciclos de revisão. A compatibilidade linguística deve ser testada em PT-BR; não presumir que regras/NLP em inglês funcionem igualmente em português. |
| [Alireza Rezvani — Claude Skills](https://github.com/alirezarezvani/claude-skills) | MIT | Biblioteca ampla: o README atual anuncia 428 skills, 136 agentes, 824 scripts Python e 931 documentos de referência, com suporte a vários agentes. Priorizar os bundles de marketing, produto, SEO, CRO e pesquisa; é uma coleção multidomínio, não uma única skill. |
| [Superpowers](https://github.com/obra/superpowers) | MIT | Metodologia de desenvolvimento: brainstorming, especificação, planos, TDD, subagentes, revisão e fechamento. Usar em projetos de engenharia com várias etapas; não aplicar ao fluxo de posts simples ou peças de rotina. |
| [UI/UX Agent Skill System](https://github.com/sergekostenchuk/ui-ux-agent-skill-system) | Apache-2.0 | Orquestrador e skills especialistas de UX/UI, com adaptadores para múltiplos agentes e integração opcional com ferramentas como Figma. Consultar para fluxos completos de descoberta, arquitetura e handoff. |
| [UX/UI Agent Skills (XIAS)](https://github.com/plugin87/ux-ui-agent-skills) | MIT | Sistema extenso de design e revisão: tokens, componentes, acessibilidade WCAG e gates de qualidade. O README anuncia 26 skills, 2.144 sistemas de design e 52 gates; verificar quais gates realmente se aplicam ao stack e ao navegador disponível. |
| [Jakub Krehel — Interface Review Skills](https://github.com/jakubkrehel/skills) | MIT | Skills de avaliação e melhoria da interface, incluindo hierarquia, layout, tipografia, cores e acessibilidade. Boa etapa de crítica independente após implementação. |
| [Google Analytics MCP](https://github.com/googleanalytics/google-analytics-mcp) | Apache-2.0 | Servidor MCP documentado pelo Google para consultar relatórios e inspecionar configurações GA4. A integração documentada é somente leitura; requer Python 3.10+, ADC com `analytics.readonly`, APIs Data/Admin habilitadas e acesso de leitor à propriedade. |
| [Google Analytics Agent Skills — Google](https://github.com/google/skills/tree/main/skills/analytics) | Apache-2.0 | Duas skills oficiais: `google-analytics-data-api-basics` (relatórios, metadados e compatibilidade de métricas/dimensões) e `google-analytics-admin-api-basics` (contas, propriedades, streams, configurações e eventos). Complementam o MCP; não fazem instalação de tags front-end. Snapshot `google/skills` commit `f2e883f30550262efce371c9b7ce5dd700ab4426` (29/11/2026). |
| [Skills Marketing BR](https://github.com/tiago1002bravy/skills-marketing) | MIT | Projeto em português com skills para carrossel, landing pages e criativos Meta Ads; inclui renderização HTML/JSON e validação de fatos. A publicação via Instagram Graph API exige credenciais e autorização explícita; nunca publicar automaticamente. |
| [MCP Brasil](https://github.com/Mcp-Brasil/mcp-brasil) | MIT para o código | MCP comunitário que declara 70 fontes públicas brasileiras, com APIs de economia, IBGE, legislativo, transparência, dados eleitorais, educação, ambiente e outros temas. As fontes de dados têm termos próprios; ler sempre `ACCEPTABLE_USE.md` e `SOURCES.md` antes de uso. Há regras estritas para dados pessoais/sensíveis, saúde, eleições e judiciário. Não usar para perfilamento, reidentificação ou marketing com dados sensíveis. |
| [Ruben Marcus — Agent Skills](https://github.com/rubenmarcus/agent-skills) | MIT | 11 workflows para pesquisa com fontes, AEO, revisão adversarial, debugging, quality gates, planejamento e coordenação. O próprio projeto declara que sua avaliação comportamental ainda é limitada; usar como método e validar os resultados, não como prova de eficácia. |
| [MCP Dev LATAM](https://github.com/codespar/mcp-dev-latam) | MIT | Catálogo de conectores MCP de comércio e operação na América Latina, incluindo serviços brasileiros. O README informa que cerca de um terço dos pacotes está em alpha e que algumas rotas são estimadas; instalar somente pacotes marcados como estáveis e confirmar endpoints na documentação oficial do provedor. |
| [Asaas MCP](https://github.com/theYahia/asaas-mcp) | MIT | Integração independente para cobranças, Pix, clientes, assinaturas e estorno. Exige chave Asaas. Como inclui ações financeiras e irreversíveis, testar em sandbox e exigir confirmação explícita antes de qualquer escrita. |
| [Hotmart MCP](https://github.com/thaleslaray/hotmart-mcp) | MIT | Integra vendas, assinaturas, produtos, área de membros, cupons e eventos. Algumas ferramentas cancelam, estornam ou alteram dados; usar leitura primeiro, proteger credenciais e pedir confirmação explícita antes de toda ação de escrita. |

### Critérios de roteamento

- **Post, carrossel, story e calendário editorial:** social-media-skills + skills-marketing-br quando o texto/destino for PT-BR + Corey/Kostja para estratégia e copy + visual-design/social-media-creative + visual-quality-review.
- **Copy de landing page, e-mail e oferta:** Corey + Kostja ou Alireza (selecionar uma skill adequada) + Hedgehog como verificador complementar, com regras PT-BR revistas manualmente.
- **Anúncios:** advertising-creative + ad-creative/skill relevante; comparar as regras das plataformas e nunca inventar alegações, provas ou métricas.
- **UX/UI e site/app:** XIAS para sistema/tokens/controles, UI/UX Agent Skill System para orquestração e Jakub Krehel para crítica; combinar com ui-ux-pro-max e as ferramentas Figma/MagicPath já conectadas.
- **Pesquisa de mercado brasileira:** MCP Brasil para dados públicos agregados e fontes permitidas, junto com source-backed-research e validação na fonte primária. Nunca tratar resultado de IA como dado oficial sem checagem.
- **GA4:** Google Analytics MCP em modo de leitura primeiro; conferir propriedade, escopos e credenciais antes da configuração.
- **Implementação GA4:** usar `google-analytics-implementation/SKILL.md`; `marketingskills:analytics` para tracking e mensuração, skills oficiais Google Data/Admin API para relatórios e gestão de propriedades. Não confundir IDs nem confundir skill disponível com tag ou MCP conectado.
- **Cobrança e vendas:** MCP Dev LATAM / Asaas / Hotmart somente para o sistema/conta que o usuário identificar e autorizar; leitura antes de escrita, sandbox antes de produção.

### Skills sociais ativadas pelo Social Content System

O submódulo Social Media Skills já estava presente no repositório e está fixado no commit `f28cef2b7067ec64e79c9d85421c022c06659e03`. O submódulo Corey Haines Marketingskills foi atualizado e está fixado no commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64`; Makerskills foi adicionado e está fixado no commit `402942cc80d7cf8d51b500e431f9177e4b7160bc`. A alteração de 23/11/2026 não duplicou esses originais: adicionou um roteador local e agentes multi-marca que convocam os módulos corretos.

Módulos selecionados para o fluxo social:

- Social Media Skills: `audience-research`, `competitor-analysis`, `content-research-and-sourcing`, `social-strategy`, `content-pillars`, `content-calendar`, `batch-content-plan`, `seasonal-and-moment-marketing`, `educational-content-and-how-to`, `storytelling-and-narrative`, `hook-writer`, `caption-writer`, `carousel-writer` e `story-writer`.
- Social Media Skills — imagem: `image-prompt/SKILL.md` e `image-prompt/references/prompt-anatomy.md`, roteadas por `layered-image-prompting/SKILL.md` para copy literal, camadas de profundidade e hierarquia tipográfica.
- Corey Haines Marketing Skills: `content-strategy`, `customer-research`, `copywriting`, `social` e `analytics` (roteado para tarefas GA4/GTM, eventos e UTMs).

Os caminhos completos são listados em `social-content-system/SKILL.md`. Para carregá-los em outro clone, inicializar os submódulos. A existência do submódulo não significa que todas as skills estejam permanentemente carregadas em todo runtime; o roteador instrui o agente a abrir cada arquivo no momento da tarefa.

## 2. Referências avaliadas — não copiadas como submódulos

| Projeto / link | Motivo para não copiar integralmente | Como aproveitar |
|---|---|---|
| [Kursku — Skills em PT-BR](https://github.com/kursku/skills) | Repositório declara milhares de skills e conteúdo em português, mas não apresenta licença de reuso identificável no metadado/arquivo consultado. | Consultar apenas como diretório de descoberta; não copiar nem redistribuir os arquivos até existir licença clara. Também avaliar origem e qualidade de cada skill. |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) | Coleção oficial útil para React/Next.js e performance, mas não foi encontrada licença no caminho `LICENSE` do repositório durante a verificação. | Link externo para consulta; não duplicar arquivos no nosso repositório sem esclarecer os termos. |
| [AdKit Ads Skills](https://github.com/adkit/ads-skills) | O README declara MIT para o repositório, mas duas skills (`meta-ads-strategy` e `google-ads-strategy`) usam licença própria, sem redistribuição e sem uso em produto concorrente. O MCP de execução é um serviço externo. | Consultar apenas os módulos permitidos no upstream; não copiar as duas skills de licença especial. Estratégia pode ser lida sem o MCP; publicar campanhas exige autorização e pode depender de serviço pago. |
| [AI Marketing Suite for Claude Code — repositório localizado](https://github.com/7711222/AI-Marketing-Suite-for-Claude-Code) | O README anuncia 14 skills e 5 subagentes, mas seus comandos de instalação apontam para outro repositório (`zubair-trabzada/ai-marketing-claude`). Inconsistência de procedência/instalador. | Manter em observação; não executar o instalador nem presumir que o repositório anunciado e o código localizado sejam a mesma origem. |
| [Claude UX Designer Agent — Awesome Copilot](https://github.com/github/awesome-copilot/blob/main/agents/se-ux-ui-designer.agent.md) | É um arquivo específico dentro de um repositório muito grande, não uma coleção de UX para importar inteira. O arquivo original e a licença MIT do projeto foram consultados. | Link para o agente JTBD/jornada do usuário; consultar quando a tarefa exigir descoberta e jornada antes do Figma. |
| [Awesome MCP Servers — PT-BR](https://github.com/punkpeye/awesome-mcp-servers/blob/main/README-pt_BR.md) | Diretório curado e muito grande, não um servidor MCP único. | Usar para descobrir candidatos; avaliar cada servidor individualmente. |
| [GitHub Topic: SEO Agent MCP](https://github.com/topics/seo-agent-mcp) | Página de tópico, não um servidor específico. | Usar para encontrar novos candidatos de SEO e verificar cada licença, manutenção e escopo. |
| [Hotmart CLI](https://github.com/murilloimparavel/hotmart-cli) | Embora o repositório tenha licença MIT, seu README declara o projeto em construção e marca módulos centrais/servidor MCP como planejados; algumas funções são descritas como reverse-engineered. | Não usar como integração operacional até que o status de implementação e os endpoints estejam validados. Preferir avaliar o Hotmart MCP separado. |

### Links incompletos corrigidos

- O link do MCP Brasil aponta para `Mcp-Brasil/mcp-brasil` (maiúsculas do proprietário conforme GitHub).
- O projeto de Alireza Rezvani foi identificado como `alirezarezvani/claude-skills`.
- O nome Hedgehog foi associado ao projeto `skyf0xx/hedgehog-core-copywriting-prose-engineering`; a URL original no material recebido estava incompleta.
- O AI Marketing Suite identificado tem divergência entre a URL do repositório e a URL do instalador, por isso continua em observação.

## 3. Política de integração e segurança

1. **Original preservado:** submódulos são mantidos sem edição; nossas regras e adaptações permanecem fora deles, no restante do repositório TS Digitais.
2. **Licença por projeto:** MIT ou Apache-2.0 do código não substitui os termos das APIs/datasets utilizados pelo projeto. Guardar LICENSE, NOTICE, AUP e termos das fontes de dados.
3. **Sem credenciais no Git:** nunca inserir tokens, client secrets, chaves Asaas/Hotmart, credenciais Google ou arquivos ADC em commits, skills, exemplos preenchidos ou screenshots.
4. **Leitura primeiro:** qualquer MCP conectado a contas começa com operações de consulta, quando disponíveis. Ações de escrita, cancelamento, estorno, cobrança, publicação ou alteração exigem autorização explícita, confirmação contextual e preferencialmente sandbox.
5. **Sem falsa instalação:** submódulos disponíveis não significam MCP conectado, API autenticada, programa executando ou skill automaticamente carregada no ChatGPT.
6. **Sem custo presumido:** verificar planos, limites, créditos e custo de API antes de executar integrações; priorizar ferramentas existentes e modos gratuitos.
7. **Sem confiar em afirmações de marketing:** contagens, pontuações, métricas de desempenho e claims dos READMEs são declarações dos autores até serem reproduzidas em avaliação independente.

## 3.1 Google Trends — Trendspyg

- Repositório: https://github.com/flack0x/trendspyg
- Licença: MIT; versão adotada no coletor compartilhado: `1.9.0`.
- Uso: tendências atuais por RSS, interesse relativo no tempo, comparação de 2–5 termos na mesma escala, consultas relacionadas e interesse por região.
- Compatibilidade: inclui `trendspyg.compat.request.TrendReq` para migrar fluxos comuns do Pytrends 4.9.2; não é uma substituição integral. Conferir `docs/MIGRATING_FROM_PYTRENDS.md`.
- Limite dos dados: o índice de 0–100 é relativo ao termo/conjunto, país e janela escolhida; não representa volume absoluto mensal, CPC ou concorrência de anúncios.
- Runtime adotado: GitHub Actions reutilizável em `.github/workflows/google-trends-collect.yml`, com uma coleta mensal/manual no repositório privado chamador. O runner é efêmero; nenhum cookie Google ou credencial é persistido. Os relatórios vão para a branch privada `seo-reports`, não para a branch de produção, e também ficam disponíveis como artifact de 30 dias.
- Rate limit: no máximo uma chamada Explore/comparação por execução, `engine="auto"`, `max_retries=1`, sem retry loop para 403/429. Parar a coleta quando o Google bloquear.
- **Status:** skill, coletor e workflow compartilhado foram integrados à biblioteca TS Agents Skills; primeira configuração privada da Guardian está em PR separado, sem merge porque o repositório dispara deploy HostGator em qualquer push para `main`.
- O extra `trendspyg[mcp]` disponibiliza MCP local por stdio. Não é serviço remoto HTTP, não foi instalado no computador do usuário e não fica conectado automaticamente ao ChatGPT.

## 3.2 Google Lighthouse — auditoria técnica por GitHub Actions

- Repositório: https://github.com/GoogleChrome/lighthouse
- Licença: Apache-2.0.
- Versão fixada: 13.6.0; Node.js 24 no runner.
- Uso: auditoria lab de Performance, Accessibility, Best Practices e SEO; exporta relatórios HTML/JSON e resumo de métricas.
- Runtime: workflow reutilizável `.github/workflows/lighthouse-collect.yml`, máximo de cinco URLs públicas HTTPS por execução, manual/mensal.
- Relatórios: artifact de 30 dias e branch separada `seo-reports` no repositório chamador. Nunca fazer commit no ramo de produção que dispara deploy.
- Segurança: rejeita HTTP, localhost, nomes locais, IPs não globais, credenciais embutidas, query strings e fragmentos. Não autentica em páginas privadas nem usa cookies.
- Limitação: são medições de laboratório. Para Core Web Vitals de campo, usar CrUX/PageSpeed Insights e Search Console quando disponíveis.
- **Status:** skill e runner implementados; CI de sintaxe/configuração/testes será validado antes do merge. O primeiro caller privado da Guardian será separado e não será integrado à main enquanto o deploy de produção for acionado por push nessa branch.

## 3.3 SiteOne Crawler — auditoria técnica por GitHub Actions

- Repositório: https://github.com/janreges/siteone-crawler
- Licença: MIT; aproximadamente 1.017 estrelas no inventário de 20/11/2026.
- Versão usada pelo workflow: v2.5.1 (Linux x64 musl).
- SHA-256 do archive fixado: `bd96b9502563aea2581fc248625871e69b60d7f1bb68a484f226c551c73706fd`.
- Runtime: GitHub Actions reutilizável `.github/workflows/siteone-crawler-audit.yml`; runner baixa release, valida checksum, executa binário e exporta HTML/JSON. Não requer banco ou servidor persistente.
- Limites padrão: 300 URLs visitadas (incluindo assets), profundidade 4, dois workers, duas requisições/s e timeout de 10 s. A configuração valida até 500 URLs, profundidade 6, três workers e 2 req/s.
- O crawler respeita robots.txt por padrão; o workflow não ativa stress/load testing, não usa proxy e não envia relatórios para serviços externos.
- Relatórios: artifact de 30 dias e branch privada `seo-reports` do projeto chamador, nunca a branch de produção.
- **Status:** runner, workflow e testes adicionados ao branch de feature; a CI valida configuração e construção do comando, sem fazer crawls externos. O resultado real só será confirmado após execução manual/mensal num projeto chamador.
- SiteOne apresenta score próprio de qualidade 0–10; não comparar com os scores Lighthouse 0–100 nem com ranking Google.

## 4. Histórico de versões

- 2026-11-18 — primeira curadoria dos projetos de copywriting, estratégia, UX/UI, GA4, marketing brasileiro, dados públicos e comércio LATAM; submódulos fixados a commits específicos.
- 2026-11-20 — adoção de Trendspyg 1.9.0 para Google Trends e Lighthouse 13.6.0 para auditoria técnica; workflows de baixa frequência em GitHub Actions e guardrails de relatório privado.

## 5. Runtime remoto MCP Brasil — Render Free

O runtime recomendado para executar o pacote upstream completo é o [Render Free Docker](../runtimes/render-mcp-brasil/README.md). O [checklist de implantação](./RENDER-DEPLOY-CHECKLIST.md) descreve a única etapa ainda dependente do proprietário da conta.

**Estado:** CI aprovado em 18/11/2026 (execução #44231297710): build Docker, container com limite de 512 MiB, endpoint saudável, handshake MCP autenticado, descoberta BM25 e chamada read-only `listar_features`. O servidor carregou 42 features ativas e registrou 307 ferramentas internas; sete ferramentas meta/discovery ficam visíveis inicialmente. O teste não consultou APIs externas.

O serviço não foi implantado. Falta conectar o GitHub ao Render, criar o Blueprint da raiz e definir `MCP_BRASIL_API_TOKEN` como segredo privado no painel. O código força autenticação estática Bearer, BM25 e datasets locais desligados.

O experimento Cloudflare Python Worker permanece em `runtimes/cloudflare-mcp-brasil/`, mas não está apto ao deploy: o extra `fastmcp[code-mode]` puxa `pydantic-monty` e `pydantic-monty-client`, que não possuem wheels compatíveis com o build Pyodide usado pelos Python Workers. O workflow do Worker é manual e experimental; seu deploy automático foi removido para evitar publicar um servidor não validado.

**Disponibilidade no ChatGPT:** a documentação OpenAI atual não permite que uma conta Free adicione MCP personalizado. Business e Enterprise/Edu suportam conexões personalizadas; Pro tem permissões limitadas a read/fetch. O endpoint remoto poderá ser usado em outros clientes compatíveis com Streamable HTTP. Para tarefas deste chat, usar os conectores já disponibilizados (GitHub, Canva, Adobe, MagicPath/Figma etc.).

## 6. Roteiro de integração dos demais MCPs

- **Google Analytics MCP:** código original presente como submódulo, ainda não configurado; faltam projeto Google Cloud, OAuth/ADC e autorização sobre a propriedade GA4. Começar somente leitura.
- **MCP Dev LATAM:** catálogo presente como submódulo; não publicar o pacote inteiro como um servidor único. Selecionar somente conector estável, com provedor e rota documentados.
- **Asaas MCP:** presente como submódulo, não conectado; precisa de credencial própria, sandbox e política de confirmação para cobranças, assinaturas e estornos.
- **Hotmart MCP:** presente como submódulo, não conectado; precisa de credenciais OAuth e política de confirmação para cancelamento, estorno, cupons e alterações.
- **Skills de social/marketing/UX e Superpowers:** são fontes de instruções e não exigem servidor MCP permanente. Devem ser carregadas seletivamente no runtime que executa o trabalho.


## 7. GEO / AI Readiness — auditorias e MCPs

**Integração de referência:** `ai-readiness-master/SKILL.md`, com crosswalk em `ai-readiness-master/references/audit-crosswalk.md` e setup em `ai-readiness-master/references/mcp-setup.md`.

| Fonte | Interface integrada | Escopo e limites | Estado no repositório |
|---|---|---|---|
| [Cloudflare Is It Agent Ready](https://isitagentready.com/) | MCP Streamable HTTP `https://isitagentready.com/mcp`; descoberta em `/.well-known/mcp.json` | Scanner com níveis 0–5, 24 padrões e quatro dimensões pontuadas; padrões comerciais são verificados fora do score principal. A API também oferece prompts/fix recipes. | Registrado em `opencode.json`; handshake ainda precisa ser verificado no OpenCode. |
| [Website AI Score](https://www.websiteaiscore.com/) | UI web pública | 61 verificações anunciadas: 16 site-wide, 36 page-level e 9 avaliações editoriais por modelo. A página pública gratuita audita uma página sem JS/cookies; as 9 avaliações de modelo são pagas. | Execução manual pela interface; não foi identificado MCP/API oficial documentado. |
| [Convertlyft Agent Readiness](https://convertlyft.com/agent-readiness) | MCP read-only `https://mcp.convertlyft.com/mcp?read_only=true` | Scan público até 16 páginas e 103 critérios; estados não executados são mantidos como tal. O scan público sem Chrome cobre L0–L3; L4/WebMCP em runtime exige crawl autenticado com navegador. | Registrado em `opencode.json` com `read_only=true`; handshake e catálogo de ferramentas ainda precisam ser verificados. |
| [Geeks Accelerator Agent and Search Readiness](https://github.com/geeks-accelerator/agent-and-search-readiness) | CLI npm `readiness-audit` | Scorecard read-only Required / Recommended / Next; não é a mesma escala das outras ferramentas. Pacote correto: `npx readiness-audit@2 <dominio> --json`; exige Node compatível com `engines` publicado. | Documentado na skill; não requer MCP nem serviço persistente. |

### Configuração e segurança

- O arquivo `opencode.json` no root registra somente os dois servidores MCP remotos. Não cria contas, não ativa um serviço nosso, não concede acesso ao repositório do site auditado e não prova conexão até o handshake ser realizado.
- Cloudflare usa o endpoint Streamable HTTP `/mcp`; o endereço `/.well-known/mcp.json` é o manifesto de descoberta e não deve ser usado como URL de conexão.
- Convertlyft usa obrigatoriamente o endpoint com `?read_only=true` para esse fluxo. Não remover o parâmetro e não executar o instalador geral do provedor sem revisão de permissões.
- Website AI Score fica na UI gratuita; não presumir API/MCP nem consumir créditos ou assinar plano.
- Geeks Accelerator é CLI read-only e não precisa de chave ou servidor permanente. Antes de rodar, verificar versão do pacote, requisito Node e usar major pinada.
- Após abrir o repositório no OpenCode, validar com `opencode mcp list`. Só registrar como conectado quando o cliente confirmar o status e a descoberta de ferramentas. Não guardar tokens, cookies ou relatórios com dados sensíveis no Git.
- Essas integrações são dependências externas e podem ter rate limits/indisponibilidade. Preferir os caminhos gratuitos, interromper em 429 e não criar conta, comprar créditos ou ativar serviços pagos sem autorização.

## 7.1 Google Developer Knowledge — documentação oficial para agentes

- Skill oficial: [google/skills — retrieving-developer-knowledge](https://github.com/google/skills/tree/main/skills/developers/retrieving-developer-knowledge/SKILL.md).
- MCP oficial: [Google Developer Knowledge](https://developers.google.com/knowledge/mcp), com `search_documents`, `get_documents` e `answer_query`; autenticação via API key ou OAuth/ADC conforme o cliente.
- Escopo: recuperar documentação oficial do Google para desenvolvimento (Google Cloud, Gemini/AI, Firebase, Android, Chrome, Web, Flutter e outros produtos). É um recurso de referência técnica para implementar integrações e padrões Google; não rastreia o site do cliente, não audita SEO e não é um MCP do Search Console.
- Estado TS Digitais: link/skill catalogado como fonte oficial a usar quando a ferramenta estiver conectada ou autenticada no runtime. Não afirmar MCP conectado apenas porque a skill ou URL existe. Nenhuma credencial deve ser guardada no Git.
- As skills oficiais Google Analytics Data API e Admin API e o Google Analytics MCP continuam sendo recursos distintos: relatórios/configuração da propriedade GA4 não substituem instalação de tags, consentimento ou tracking no front-end.

### Atualização Google Search Console — 01/12/2026

O Google anunciou quatro capacidades de relatório ligadas a experiências generativas e propriedades:
- grupos de consultas de IA e faixa de impression share;
- cliques e CTR média nos relatórios de performance generativa de Search e Discover;
- relatórios para propriedades de plataformas verificadas (YouTube, Instagram, TikTok e X);
- visão consolidada por grupos de propriedades associadas.

A disponibilização dos grupos de consultas/impression share e dos grupos de propriedades é gradual. Verificar cada propriedade na interface do Search Console antes de declarar que o recurso está disponível. Não presumir que todos os novos campos estão expostos pela Search Analytics API; confirmar a documentação e o schema da API no momento da integração. Fonte primária: https://developers.google.com/search/blog/2026/12/search-generative-ai-insights.

### Orientação oficial de Search para recursos generativos

Consultar o [guia oficial de otimização para recursos generativos do Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). A orientação mantém SEO técnico e conteúdo people-first como base e desaconselha táticas artificiais, como chunking sem necessidade, menções inautênticas e tratar `llms.txt` como requisito. `llms.txt` pode ser mantido para consumidores específicos que realmente o leiam, mas não deve ser apresentado como fator de ranking do Google. Conteúdo e schema devem servir ao usuário e refletir fatos reais.

## 7.2 Cloudflare Security Audit — auditoria source-first de código

- Skill upstream oficial: [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/tree/main/skills/security-audit).
- Complemento para aplicações com IA/agentes: [AI-AND-LLM.md](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/AI-AND-LLM.md).
- Escopo: revisão defensiva de código, APIs, serviços e limites de confiança; distingue candidatos, findings confirmados e itens que precisam de validação. A skill tem modo de orientação por padrão e fluxo completo de seis fases somente quando uma auditoria abrangente for explicitamente solicitada.
- **Não confundir:** Cloudflare Security Audit revisa código-fonte; `security-review/cloud-infrastructure-security.md` orienta segurança de infraestrutura/Cloudflare; `ai-readiness-master/SKILL.md` audita Agent Readiness e capacidade de descoberta/interação por IA. São camadas diferentes.
- Restrição crítica: a execução de builds, testes e processos controlados pelo alvo exige sandbox com isolamento de sistema operacional, sem rede externa, ambiente allowlisted, fonte/toolchain somente leitura e escrita isolada. Se o ambiente não oferece essas garantias, não executar código do alvo; registrar `needs_validation` e planejar validação segura. Não usar a skill para probing da produção.
- Estado TS Digitais: referência externa avaliada, não copiada para dentro do repositório como submódulo nem conectada como MCP. Consultar o original e a licença vigente antes de incorporar/redistribuir arquivos.

## 7.3 Matriz de auditorias independentes e provas de entrega

A seleção oficial de até três verificadores externos por especialidade, os limites gratuitos e os requisitos de arquivamento estão em [Website Build — Independent Audit Matrix](../website-build-workflow/references/audit-tool-matrix.md). O modelo de registro é [Audit Evidence Manifest](../website-build-workflow/templates/audit-evidence-manifest.example.yaml).

Trio inicial por especialidade:
- Performance: PageSpeed Insights, WebPageTest e GTmetrix.
- SEO: Google Search Console, Bing Webmaster Site Scan e Ahrefs Free Site Audit.
- Segurança externa: ImmuniWeb Community Edition, Qualys SSL Labs e MDN HTTP Observatory; complementar com ZAP passivo em staging e revisão source-first Cloudflare.
- Acessibilidade: WAVE, Microsoft Accessibility Insights e axe/axe-core.
- UX: Microsoft Clarity, Lyssna e Useberry; os dois últimos são ferramentas de pesquisa com limites gratuitos, não scanners automáticos universais.
- AI Readiness: Cloudflare Is It Agent Ready, Convertlyft e Website AI Score.
- Dados estruturados/HTML: Google Rich Results Test, Schema Markup Validator e Nu HTML Checker.

Os trios são seleções recomendadas, não certificações. Ferramentas com motores/medidas sobrepostos não têm suas notas somadas. Uma ferramenta listada não significa que já foi executada ou conectada. A evidência do projeto deve distinguir interface gratuita, plano gratuito limitado, API paga, CLI local, skill e MCP autenticado.

## 7.4 APIs gratuitas e limites relevantes para projetos web

- Google Search Console API: uso sem custo financeiro, com quotas e autorização sobre a propriedade; ver [pricing](https://developers.google.com/webmaster-tools/pricing) e [limits](https://developers.google.com/webmaster-tools/limits).
- CrUX API: 150 consultas/minuto por projeto sem custo; ver [API quotas](https://developer.chrome.com/docs/crux/api).
- Cloudflare Turnstile: plano gratuito com até 20 widgets e desafios ilimitados; o backend deve validar cada token; ver [plans](https://developers.cloudflare.com/turnstile/plans/) e [get started](https://developers.cloudflare.com/turnstile/get-started/).
- Google Developer Knowledge API: quotas padrão documentadas (AnswerQuery 50/dia/projeto; busca/retrieval 100 RPM combinadas); é documentação para engenharia, não auditor de site. Ver [quotas](https://developers.google.com/knowledge/quota).
- Google Indexing API: mesmo gratuita, somente para `JobPosting` e `BroadcastEvent` embutido em `VideoObject`; nunca usar em páginas institucionais, artigos ou landing pages genéricas. Ver [escopo oficial](https://developers.google.com/search/apis/indexing-api/v3/using-api).

Todos os serviços e quotas devem ser revalidados antes de cada projeto. Não declarar plano pago ou API conectada sem evidência e aprovação.

## Catálogos específicos de fornecedores de skills

- [Corey Haines — inventário completo de repositórios e skills](./COREY-HAINES-REPOSITORY-CATALOG.md): 38 repositórios visíveis no perfil em 29/11/2026, distinção entre as duas coleções mantidas, catálogos de terceiros, fork e projetos independentes.
- [Google Analytics Implementation](../google-analytics-implementation/SKILL.md): roteador transversal para uso das skills oficiais do Google e da coleção Marketingskills em todos os projetos.
## Copywriting e transcriação cultural PT-BR — auditoria complementar (01/12/2026)

A camada copy-transcreation-br foi criada como orquestradora regional, não como substituta das skills existentes.

| Fonte | Situação | Decisão |
|---|---|---|
| CopyMaster (MIT) | Adicionado como submódulo upstream/copymaster | Base padrão de diagnóstico, consciência, desejo, oferta, voz e copy por formato. |
| Copy Thief | Já existe em copy-thief/ | Mantido para tráfego frio, advertorial, presell e VSL. |
| Copy Hooks / PWDev (Apache-2.0) | Nove padrões incorporados em copy-transcreation-br/references/hook-patterns.md, com atribuição | Não criar outra skill autônoma de hooks; a biblioteca hook-writer já existe no Social Media Skills. |
| Copy Logic Peer Review | Auditado; licença não identificada | Não copiar. Revisão original por lentes distintas do Copy Squad existente. |
| VVerner Copywriting (página declara MIT, v1.1.0, 23/11/2026) | Referência consultada | Extrair checklist de claims, CDC, CONAR, preço e urgência; não duplicar CopyMaster/Corey. https://vverner.com/skills/copywriting/ |
| Humanizer PT-BR (MIT) | Adicionado como submódulo upstream/humanizer-pt-br | Revisor padrão para textos em português; humanizer original permanece para inglês. |
| Humanizer genérico | Mantido | Não executar dois humanizers completos sobre os mesmos vícios. |
| Leandro Ladeira / VTSD | Referência opcional, sem licença do material específico confirmada | Não incorporar conteúdo; Hormozi Squad já cobre ofertas, precificação, funis e lançamentos. |
| [Tons of Skills — Transcreation](https://tonsofskills.com/skills/transcreation/) (MIT, v0.2.1) | Mesclado como referência complementar, sem instalar o content-multiplier inteiro | Incorporar profile/locale overrides, glossário do-not-translate, escolha de registro, formatos locais, limite por canal e compliance por praça. O método de opções criativas e back-translation de PM Transcreation permanece complementar; um só fluxo em copy-transcreation-br. |
| PM Claude Transcreation / Localization Brief (MIT) | Referência metodológica, sem importar catálogo inteiro | Intenção antes da literalidade, 2–3 rotas criativas e back-translation; mesclar com os controles de locale do Tons of Skills, sem duplicar uma segunda skill. |
| Kostja94 Translation / Localization Strategy | Já existe em upstream/marketing-skills-kostja | Translation cuida do ciclo linguístico; Localization Strategy, do escopo e rollout. Não duplicar. |

### Roteamento
1. Copy geral: upstream/copymaster → copy-transcreation-br → skill de formato.
2. Tráfego frio/advertorial/VSL: copy-thief; chamar CopyMaster apenas se o formato estiver fora do escopo de Copy Thief.
3. Social orgânico: social-content-system + módulos de formato; camada regional apenas para linguagem/cultura.
4. Hooks: hook-writer existente ou biblioteca consolidada; não ativar dois motores de hook.
5. Humanização: PT-BR para português; humanizer genérico em inglês.
6. Oferta/perpétuo: Hormozi Squad. VTSD apenas consulta opcional.


## Catálogos de referência e materiais não incorporados — auditoria (01/12/2026)

| Recurso | Tipo | Decisão |
|---|---|---|
| [Claude Melhores Skills (PT-BR)](https://github.com/aliborhothamud/claude-melhores-skills) | Catálogo curado com links para projetos e autores originais; não é uma skill única | Consultar para descoberta pontual. Não copiar/reempacotar o catálogo. |
| [Kursku Skills](https://github.com/kursku/skills) | Catálogo com milhares de skills e múltiplas áreas, incluindo marketing/copy | Não adicionar inteiro como submódulo: sobrepõe o inventário atual e aumenta custo de contexto. Buscar apenas uma skill específica se faltar capacidade. |
| [Awesome Anti-Slop](https://github.com/s04/awesome-anti-slop) | Lista curada de referências, ferramentas, pesquisas e práticas de anti-slop | Não é skill executável. Usar como diretório de descoberta; a revisão PT-BR fica no Humanizer PT-BR já pinado e nas regras de copy atuais. |
| [Leandro Ladeira / VTSD](https://github.com/ReadyToGo-Education/fluxo_criativo/tree/main/.agents/skills/vtsd-completo) | Skill de oferta/perpétuo encontrada no repositório; não foi localizada licença raiz ou licença específica para redistribuição | Não copiar nem instalar conteúdo. Para o fluxo atual, Hormozi Squad já cobre oferta, funil, preço e lançamento; consultar o original somente se houver permissão e uma necessidade específica de infoproduto/perpétuo. |

Catálogos não são sinônimo de skills instaláveis. A regra é adicionar ao ecossistema apenas um módulo concreto, com licença identificada, escopo complementar e utilidade distinta. Não duplicar um catálogo porque ele lista a mesma skill que já está no arsenal.

## Atribuições e licença dos padrões de hook

A adaptação resumida de nove padrões em `copy-transcreation-br/references/hook-patterns.md` foi feita com base em [Copy Hooks, PWDev Soluções](https://github.com/pwdev-solucoes/pwdev-claude-marketplace/tree/main/plugins/pwdev-copy/skills/copy-hooks), distribuída sob Apache-2.0. O projeto PWDev atribui `hook-writer-sms` ao [Social Media Skills](https://github.com/blacktwist/social-media-skills), MIT. A nossa referência foi reescrita e contextualizada para a camada PT-BR, e não substitui a skill original. Os arquivos de atribuição e licença acompanham a referência em `copy-transcreation-br/references/`.


A transcreation do Tons of Skills foi examinada em conjunto com a PM Transcreation. A primeira oferece perfil-base/overrides por locale, glossário imutável, conversão de formatos locais, readequação de limite por canal e compliance por praça; a segunda explicita a intenção original, alternativas criativas e retrotradução para aprovação. Esses elementos estão consolidados em uma única skill brasileira, sem instalar duas skills com o mesmo gatilho.


## 7.5 Chrome Modern Web Guidance e Chrome DevTools for agents

**Referências oficiais adotadas no Website Build Workflow:**

- [Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance) — skills de orientação para agentes sobre plataforma web, boas práticas e compatibilidade; catálogo de mais de 200 guias conforme a documentação upstream consultada em 06/12/2026.
- [Repositório Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) — CLI e conteúdo de skills; instalação recomendada: `npx modern-web-guidance@latest install`. Consultas sem instalação: `search` e `retrieve`.
- [Modernization workflow](https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow) — scanner `legacy-scan` para modernizações amplas. A cobertura é parcial (aproximadamente 20% do catálogo, segundo upstream), findings exigem revisão contextual e a integração oficial CI/CD ainda está em desenvolvimento na data da consulta.
- [Chrome DevTools for agents](https://developer.chrome.com/docs/devtools/agents) e [repositório MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) — interação com Chrome real, emulação, inspeção, debugging, Lighthouse, performance e memória.

**Roteamento TS Digitais:** Modern Web Guidance é consultado durante decisões de implementação e modernização; DevTools é usado durante QA de preview/staging quando MCP/CLI estiver disponível e for seguro. São recursos de engenharia, não notas de auditoria independentes nem substitutos de Playwright, Lighthouse/CrUX, axe/WCAG, auditorias externas ou revisão humana.

**Segurança:** DevTools expõe conteúdo do navegador ao agente e permite interação com páginas. Usar perfil/browser isolado e dados sintéticos; nunca conectar o perfil Chrome cotidiano do usuário, cookies/senhas ou sessões comerciais/pessoais autenticadas. Restringir a domínios de preview/staging e às ações autorizadas. Não executar operações de escrita em produção sem autorização específica.

**Limites de execução:** instalação, conexão MCP, handshake e inspeção real são fatos separados. Não declarar ferramenta conectada ou teste executado apenas porque o pacote ou a referência está listado. Sem ambiente seguro, registrar `NOT_VERIFIED` e recorrer a Playwright/Lighthouse ou alternativa adequada. Guia operacional e comandos: `website-build-workflow/references/chrome-modern-web-tooling.md`.


## Fiscal e contabilidade brasileira — curadoria de 15/12/2026

A skill independente da TS Digitais está em `fiscal-brasil-agent/SKILL.md`; a análise de licenças, ferramentas comerciais e limites de cada conector está em `fiscal-brasil-agent/references/arsenal-e-licencas.md`. O checklist específico para MEI/NFS-e/Asaas está em `fiscal-brasil-agent/references/nfse-mei-asaas.md`.

### Projetos open-source registrados

| Projeto | Licença | Uso validado e limitações |
|---|---|---|
| [Finance AI Lab — skills-financas-br](https://github.com/financeailab/skills-financas-br) | Apache-2.0 | Submodule `upstream/financeailab-skills-financas-br`. Leitor de NFS-e/NF-e recebidas e consulta de tabelas da Reforma. Não transmite NFS-e. Manter LICENSE e NOTICE. |
| [MCP Fiscal Brasil](https://github.com/DeHor-Labs/mcp-fiscal-brasil) | MIT | Submodule `upstream/mcp-fiscal-brasil`. Consultas fiscais, parser/validador, MEI/Simples, SPED e consulta de NFS-e. Cliente ADN usa consulta GET e exige certificado ICP-Brasil/mTLS; não há tool de emissão. |
| [Awesome IA Contabilidade](https://github.com/ciro-maciel/awesome-ia-contabilidade) | CC0-1.0 | Submodule `upstream/awesome-ia-contabilidade`. Curadoria de assistentes, privacidade, CFC, LGPD e fontes oficiais; não é agente executável. |
| [Awesome MCP Brasil](https://github.com/ciro-maciel/awesome-mcp-brasil) | CC0-1.0 | Submodule `upstream/awesome-mcp-brasil-ciro`. Catálogo de MCPs comunitários; validar projeto, licença e manutenção de cada entrada. |
| [MCP Brasil](https://github.com/Mcp-Brasil/mcp-brasil) | MIT | Submodule existente `upstream/mcp-brasil`. Fontes públicas gerais; respeitar `SOURCES.md` e `ACCEPTABLE_USE.md`. |
| [Asaas MCP](https://github.com/theYahia/asaas-mcp) | MIT | Submodule existente `upstream/asaas-mcp`. Nove ferramentas listadas para pagamentos, Pix, clientes e assinaturas; não emite nota fiscal. |

### Fontes não redistribuídas

- [ASV Digital — skills-contadores](https://github.com/asv-digital/skills-contadores): catálogo de 57 skills. O README restringe o uso a clientes ASV Digital/Bravy e proíbe redistribuição sem autorização. Não adicionar como submodule nem copiar arquivos.
- [VVerner — nove skills grátis](https://vverner.com/conteudo/melhores-skills-claude-contadores/): artigo de 09/12/2026 apresenta nove skills gratuitas para download individual. O repositório TS Digitais só mantém a referência, sem espelhar ZIPs. A skill de retenções NFS-e é https://vverner.com/skills/nfse-retencoes/ e a página descreve emissão opcional pelo conector NFE.io após aprovação explícita — não usa o Asaas MCP.
- Produtos comerciais [e-Auditoria](https://www.e-auditoria.com.br/), [SIEG](https://www.sieg.com/precos/), [IA Cont](https://iacont.com.br/) e [Ottimizza](https://docs.ottimizza.com.br/docs/ia-ottimizza/funcionalidades-mar-ia/) permanecem na matriz comparativa; nenhuma conta, licença ou serviço foi contratado. SIEG publica emissão de NFS-e e integração API em seus planos; e-Auditoria foca auditoria fiscal/SPED; Ottimizza documenta conciliação MAR.IA/LUZ.IA; IA Cont comercializa packs de skills/agentes.

### Divergência relevante para emissão NFS-e via Asaas

A documentação do Asaas sobre a migração de 01/11/2026 associa autenticação usuário/senha à série 80000–89999 e diz para conferir o próximo DPS. O FAQ oficial do Portal Nacional v1.5 (23/11/2026) informa 00001–49999 para aplicativo próprio/API Web Service, 70000–79999 para emissor Web Nacional e 80000–89999 para transcrição manual via Web. Como as fontes descrevem canais diferentes, não fixar uma série universal apenas pelo tipo de credencial. Confirmar com o Asaas o canal efetivamente usado para o município/conta e exigir leitura de volta da API antes da emissão. Ver `fiscal-brasil-agent/references/nfse-mei-asaas.md`.
