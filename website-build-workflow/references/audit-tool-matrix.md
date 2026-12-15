# Independent Audit & Evidence Matrix — TS Digitais

**Verificação inicial:** 05/12/2026  
**Política:** até três fontes externas prioritárias por especialidade, com ferramentas internas e revisão humana como camadas complementares.  
**Objetivo:** auditar, corrigir, repetir e guardar evidências verificáveis para o dossiê de entrega de cada website.

## 1. Princípios de auditoria

A TS Digitais não apresentará uma única nota sintética como se comprovasse a qualidade integral de um site. Cada ferramenta mede uma superfície específica. Notas de mecanismos diferentes não são somadas, convertidas ou comparadas como se tivessem a mesma escala.

### Regra das três fontes

Por especialidade, escolher até três ferramentas externas prioritárias. O trio deve ser complementar:
- fonte primária ou padrão reconhecido;
- verificador independente com outro método ou perspectiva;
- terceira fonte para cobrir uma lacuna real, não apenas repetir o primeiro teste.

As três fontes não precisam ser executadas em todos os projetos. O perfil do site, o risco e a aplicabilidade definem quais avaliações são obrigatórias.

### Estados de execução

- `PASS`: teste executado, evidência guardada e critério cumprido.
- `PARTIAL`: escopo testado parcialmente; lacunas explicitadas.
- `FAIL`: problema confirmado que exige correção ou aceite formal de risco.
- `NOT_VERIFIED`: acesso, ferramenta, ambiente, dado ou permissão indisponível.
- `N/A`: não aplicável, com justificativa.

Não converter `NOT_VERIFIED` em aprovado. Não registrar uma auditoria que não foi realmente executada.

## 2. Matriz de ferramentas externas

## 2.1 Performance, velocidade e Core Web Vitals

| Prioridade | Ferramenta | O que fornece | Acesso gratuito / limite |
|---|---|---|---|
| 1 | [Google PageSpeed Insights](https://pagespeed.web.dev/) | Lighthouse de laboratório e dados de campo CrUX quando disponíveis; Mobile/Desktop; diagnósticos de Performance, Accessibility, Best Practices e SEO | Interface pública gratuita |
| 2 | [WebPageTest](https://www.webpagetest.org/) | Waterfall, filmstrip, visualização de carregamento, repetição de visitas, métricas por recurso e localização | Plano Starter gratuito; documentação do produto informa 30 locais e histórico de 13 meses |
| 3 | [GTmetrix](https://gtmetrix.com/) | Diagnósticos de carregamento, Web Vitals, waterfall, relatórios e monitoramento conforme plano | Acesso gratuito limitado; limites e recursos atuais devem ser conferidos na conta antes de prometer volume |

**Como usar:** PageSpeed será a referência inicial; WebPageTest será a ferramenta principal de investigação; GTmetrix será o terceiro parecer independente de apresentação/diagnóstico. Há sobreposição entre as métricas Lighthouse de algumas ferramentas: não calcular média das notas.

**Evidência a guardar:** relatório HTML/JSON quando disponível, URL, data/hora, dispositivo, local de teste, perfil de rede, versão da ferramenta e screenshot. Em WebPageTest registrar o run ID e a repetição selecionada.

**Dados de campo versus laboratório:** notas Lighthouse são medições de laboratório; Core Web Vitals de campo devem ser avaliadas no percentil 75 quando houver dados suficientes. Referências de bom desempenho: LCP ≤ 2,5 s, INP ≤ 200 ms e CLS ≤ 0,1. Uma página nova ou de pouco tráfego pode não possuir dados CrUX; isso significa ausência de amostra, não reprovação.

**API gratuita relevante:** a [CrUX API](https://developer.chrome.com/docs/crux/api) disponibiliza dados de experiência real e oferece 150 consultas por minuto por projeto Google Cloud sem custo. Para novas integrações programáticas de dados de campo, preferir CrUX; a documentação do PageSpeed Insights API informa que a inclusão de dados CrUX nessa API será descontinuada. A interface PageSpeed continua útil como avaliação independente.

**Ferramenta interna:** workflow reutilizável Lighthouse já existente em `.github/workflows/lighthouse-collect.yml`, com relatórios HTML/JSON e armazenamento em branch separada.

## 2.2 SEO técnico, rastreamento e visibilidade nos buscadores

| Prioridade | Ferramenta | O que fornece | Acesso gratuito / limite |
|---|---|---|---|
| 1 | [Google Search Console](https://search.google.com/search-console/) | Dados reais do Google, indexação, sitemap, inspeção de URL, desempenho de pesquisa, Core Web Vitals e relatórios generativos quando disponibilizados à propriedade | Gratuito; exige verificação/propriedade autorizada |
| 2 | [Bing Webmaster Tools — Site Scan](https://www.bing.com/webmasters/) | Crawl técnico, problemas comuns, indexação e dados do Bing | Gratuito; exige cadastro e verificação |
| 3 | [Ahrefs Site Audit / Ahrefs Free](https://ahrefs.com/site-audit) | Crawl de SEO técnico e on-page, indexabilidade, metadados, links, conteúdo, imagens e problemas relacionados à descoberta por IA | Conta gratuita para sites verificados; 5.000 créditos de crawl/mês por projeto |

**Como usar:** Search Console responde o que o Google efetivamente reporta sobre a propriedade; Bing oferece uma segunda perspectiva de crawler e buscador; Ahrefs fornece auditoria técnica com priorização e histórico. Nenhum desses resultados garante ranking.

**Ferramentas internas complementares:**
- [SiteOne Crawler](../../.github/workflows/siteone-crawler-audit.yml): crawler open-source com HTML/JSON, limites de URLs, profundidade e taxa de requisições.
- [Screaming Frog SEO Spider](https://www.screamingfrog.co.uk/seo-spider/): crawler desktop; versão gratuita até 500 URLs por crawl, com limites de recursos avançados.
- Google Rich Results Test e Schema Markup Validator para dados estruturados (ver seção 2.7).

**Google Search Console e AI Search:** os novos relatórios de performance generativa e os grupos de consultas/propriedades devem ser consultados na interface da propriedade. Não presumir que todo campo apresentado na interface esteja disponível na Search Console API. A API é gratuita, mas tem quotas e exige permissões de acesso à propriedade.

## 2.3 Segurança do website e do transporte

| Prioridade | Ferramenta | O que fornece | Acesso gratuito / limite |
|---|---|---|---|
| 1 | [ImmuniWeb Community Edition — Website Security Test](https://www.immuniweb.com/websec/) | Verificação web, cabeçalhos, CSP, DNSSEC, proteção de bots, privacidade e outros indicadores; pode gerar PDF | Scanner gratuito; monitoramento comunitário até 3 sites com verificação semanal. APIs/relatórios técnicos ampliados possuem limites ou são pagos |
| 2 | [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) | Análise profunda da configuração TLS/SSL do servidor público, certificados, protocolos e cifras | Gratuito |
| 3 | [MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory) | Avaliação de headers e configurações HTTP de segurança, cookies, CSP, HSTS, CORS, Referrer Policy, SRI e outras medidas | Gratuito; histórico de verificações do domínio é público |

**Ferramenta complementar:** [SecurityHeaders.com](https://securityheaders.com/) é um verificador rápido de headers com classificação de A+ a F. Usar quando for útil conferir a resposta HTTP por uma segunda interface, sem tratá-lo como substituto do MDN Observatory.

**Segurança da aplicação:** um resultado TLS ou de headers não prova que login, autorização, APIs, formulários, banco de dados, plugins ou dependências são seguros.

Complementar com:
- Cloudflare Security Audit upstream para revisão defensiva source-first do código, usando o sandbox obrigatório da skill;
- `security-review/cloud-infrastructure-security.md` para Cloudflare/CDN/WAF, segredos, IAM, CI/CD, backups e logging;
- [OWASP ZAP Baseline Scan](https://www.zaproxy.org/docs/docker/baseline-scan/) em staging isolado, com scan passivo e relatório HTML/JSON;
- análise de dependências e segredos no CI (por exemplo, `npm audit`, Dependabot e scanners compatíveis com o stack).

Nunca executar pentest, brute force, stress/load test ou scan ativo em produção sem escopo e autorização específicos. O baseline ZAP deve apontar para ambiente efêmero/staging controlado, não para um domínio de terceiro.

**Nota de manutenção:** o antigo Mozilla Observatory foi descontinuado e sucedido pelo MDN HTTP Observatory. Não usar o endpoint/repositório antigo como ferramenta atual.

## 2.4 Acessibilidade digital

| Prioridade | Ferramenta | O que fornece | Acesso gratuito / limite |
|---|---|---|---|
| 1 | [WAVE — WebAIM](https://wave.webaim.org/) | Avaliação de páginas com erros, alertas, estrutura e suporte à inspeção humana; extensões para conteúdo dinâmico/privado | Ferramenta web e extensões gratuitas; API em escala é paga |
| 2 | [Microsoft Accessibility Insights for Web](https://accessibilityinsights.io/) | FastPass automatizado e avaliação guiada; processo completo orientado a WCAG 2.2 AA com etapas automatizadas, assistidas e manuais | Gratuito |
| 3 | [axe DevTools / axe-core](https://www.deque.com/axe/devtools/) | Engine de regras de acessibilidade, extensão de navegador e testes automatizados de desenvolvimento | axe-core é open-source; extensão DevTools tem recursos gratuitos e recursos pagos |

**Como usar:** executar ao menos WAVE e axe em páginas/telas críticas; aplicar Accessibility Insights para o percurso manual de teclado, foco e critérios aplicáveis. Complementar com leitor de tela real e inspeção de zoom/contraste.

**Limite:** ferramentas automatizadas detectam apenas uma parte das barreiras. Não emitir certificado WCAG nem declarar conformidade legal com base em uma nota automática.

**Referência:** a [W3C WAI lista de ferramentas de avaliação](https://www.w3.org/WAI/test-evaluate/tools/list/) explica diferenças entre avaliação automatizada e manual. A W3C não endossa comercialmente os produtos listados.

## 2.5 UX, usabilidade e qualidade da interface

Não existe um verificador universal que atribua uma nota objetiva e confiável para "UX excelente". Esta disciplina precisa de evidência comportamental e tarefas executadas por pessoas reais.

| Prioridade | Ferramenta | O que fornece | Acesso gratuito / limite |
|---|---|---|---|
| 1 | [Microsoft Clarity](https://clarity.microsoft.com/) | Heatmaps, recordings, rage/dead clicks, scroll, filtros e comportamento de visitantes reais após a instalação | Plano gratuito declarado sem limite de tráfego; coleta só começa após instalação |
| 2 | [Lyssna](https://www.lyssna.com/pricing/) | Estudos rápidos, protótipos, first click, card sorting, tree testing e preferência; respostas de participantes recrutados pela própria equipe | Plano Free: 3 assentos e até 15 respostas próprias visíveis. Live Website Testing está no Growth, não presumir acesso gratuito |
| 3 | [Useberry](https://www.useberry.com/pricing/) | Testes de protótipo e estudos de website/staging, conclusão de tarefas, tempo e desistências conforme método/plano | Plano Free: 10 respostas/mês, 1 assento, 1 projeto e 5 blocos; confirmar se o método desejado está liberado no Free antes de planejar o teste |

**Como usar:** Clarity é a avaliação de comportamento real pós-lançamento; Lyssna/Useberry ajudam em pesquisa e teste de protótipos com participantes recrutados por nós. Não comprar painel de participantes sem autorização.

**Protocolo humano obrigatório:** selecionar 3–5 tarefas que representem objetivos reais do público (por exemplo, encontrar serviço, compreender oferta, pedir orçamento, localizar contato). Registrar taxa de conclusão, tempo, erros, hesitação, observações e perfil do participante, anonimizando dados pessoais. Amostras pequenas são testes qualitativos/formativos, não inferência estatística da população.

**Privacidade:** não gravar senhas, dados financeiros, informações pessoais, mensagens ou formulários sensíveis. Configurar máscaras/exclusões, consentimento e política de privacidade antes de instalar Clarity. Não usar Clarity em sites/apps que tenham como público-alvo menores de 18 anos, conforme orientação do fornecedor.

**Inspeção interna:** screenshots em viewports definidos, navegação por teclado, inspeção visual independente, Playwright e os critérios de `visual-quality-review/SKILL.md`. Uma estética forte não substitui tarefa concluída, conteúdo compreendido e CTA funcional.

## 2.6 AI Readiness, Agent Search e compatibilidade com agentes

| Prioridade | Ferramenta | O que fornece | Acesso gratuito / limite |
|---|---|---|---|
| 1 | [Cloudflare Is It Agent Ready](https://isitagentready.com/) | Quatro dimensões: discoverability, content, bot access control e capabilities; checks e sugestões de correção para agentes | Scan público e MCP; limites/escopo devem ser verificados por execução |
| 2 | [Convertlyft Agent Readiness](https://convertlyft.com/agent-readiness) | Crawl de páginas, leitura como agentes, robots, acesso, MCP e WebMCP conforme nível de execução | Scanner público gratuito sem conta; documentação exibida informa até 16 páginas no scan público atual |
| 3 | [Website AI Score](https://www.websiteaiscore.com/) | 61 verificações determinísticas na leitura sem JavaScript/cookies, focando o que crawlers conseguem recuperar | Uma página, sem conta, gratuito; não equivale a auditoria completa do site |

**Complemento:** Geeks Accelerator `readiness-audit` é uma CLI read-only que pode ser rodada no CI. É uma quarta fonte técnica opcional, não um site auditor do trio.

**Como usar:** executar os três scanners no mesmo domínio público e registrar separadamente escopo, páginas rastreadas, critérios e itens não executados. Repetir depois das correções. Não somar níveis/score dos provedores.

**Interpretação:** AI Readiness mede condições técnicas observáveis de descoberta/consumo por agentes; não prevê citações do ChatGPT, Perplexity, Google AI ou Claude. Os relatórios recentes do Search Console devem ser acompanhados separadamente.

**Não fazer:** desbloquear bot indiscriminadamente, enfraquecer WAF, remover autenticação, publicar dados privados, inserir menções artificiais, produzir páginas em massa ou criar `llms.txt` como promessa de ranking.

## 2.7 Dados estruturados, HTML e metadados

Esta especialidade tem três validadores complementares:

1. [Google Rich Results Test](https://search.google.com/test/rich-results): valida os tipos de dados estruturados que podem gerar rich results do Google.
2. [Schema Markup Validator](https://validator.schema.org/): valida vocabulários Schema.org de forma geral, sem regras específicas do Google.
3. [Nu HTML Checker](https://validator.w3.org/nu/): encontra problemas de conformidade do HTML.

O Google recomenda expressamente o Rich Results Test para recursos próprios e o Schema Markup Validator para validação geral. Validade sintática não prova que os dados são verdadeiros, que o conteúdo está indexado ou que um rich result será mostrado.

## 2.8 Disponibilidade, uptime e operação

[UptimeRobot](https://uptimerobot.com/) é a opção gratuita inicial: até 50 monitors, verificação a cada cinco minutos, alertas e uma status page. O plano Free permite uso comercial segundo a documentação do fornecedor.

Monitorar homepage, páginas de conversão, endpoint de saúde, formulários críticos e SSL/domínio quando o plano suportar. Uptime é uma medição de disponibilidade observada, não prova ausência de erros funcionais.

## 2.9 Privacidade, cookies, DNS e e-mail

- [ImmuniWeb Privacy Test](https://www.immuniweb.com/privacy/): scanner gratuito de cookies, trackers, pixels, conteúdo de terceiros e aspectos de privacidade, com as limitações da edição Community.
- [MXToolbox](https://mxtoolbox.com/): verificações de DNS e e-mail, incluindo MX, SPF, DKIM, DMARC e reputação/blacklists.
- Revisão humana de LGPD/GDPR: finalidade, minimização, retenção, consentimento quando aplicável, política de privacidade, compartilhamento e exercício de direitos.

Nenhum desses testes certifica conformidade legal. A avaliação jurídica deve ser proporcional ao dado coletado e ao risco do cliente; não declarar "site em conformidade com a LGPD" por causa de uma pontuação de scanner.

## 2.10 Segurança de SaaS e aplicações com IA

A matriz externa de Website Security (TLS/headers/scanners) não valida autorização, isolamento multi-tenant, lógica de negócio, RAG ou permissões de agentes. Para esses casos, usar a referência operacional [SaaS and AI Security](./saas-and-ai-security.md) e as fontes abaixo:

| Fonte | Aplicação | Limite |
|---|---|---|
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | Catálogo de requisitos verificáveis para aplicações web; selecionar nível e requisitos por risco | Não é scanner automático nem certificação emitida pelo workflow |
| [OWASP Multi-Tenant Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) | Tenant context, isolamento, autorização, storage/cache e testes cross-tenant | Deve ser traduzido em testes reais para a stack e arquitetura |
| [OWASP GenAI Security Project](https://genai.owasp.org/) | Riscos de LLM, RAG, prompt injection, dados, consumo e agentes | Taxonomia de riscos não substitui controles nem testes |
| [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) | Identidade, ferramentas, privilégios e defesa em profundidade para agentes | Não concede segurança automática ao runtime |
| [OWASP Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) | Desenvolvimento seguro assistido por IA | Revisão e testes independentes continuam necessários |
| [NIST SSDF](https://csrc.nist.gov/Projects/ssdf) | Práticas seguras no ciclo de vida de software | Adaptar ao tamanho e risco do projeto |
| [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | Governança e gestão de riscos de IA | Framework de gestão, não teste técnico |

Para SaaS, criar testes sintéticos com pelo menos dois tenants e verificar banco/RLS, APIs, storage, cache, jobs, exports e revogação. Para AI-powered SaaS, incluir prompt injection em documentos/imagens/OCR, RAG com ACL, tool allowlist, validação de saídas, human approval e limites de consumo. Executar somente em staging/ambiente isolado autorizado. Não inserir credenciais ou dados reais em scanners externos.

Ferramentas comunitárias de terceiros devem ter o conteúdo efetivamente lido antes de incorporar recomendações. A página “Proteção de SaaS com IA: 15 regras de segurança” foi identificada, mas o conteúdo/PDF não estava acessível; não atribuir regras específicas a ela até análise do documento.

## 3. APIs, MCPs e serviços gratuitos para construir os sites

O workflow deve preferir APIs já existentes, gratuitas ou com quotas gratuitas claramente documentadas. "Sem custo por chamada" não significa ilimitado; cotas, autenticação, privacidade e termos são parte da arquitetura.

| Recurso | Uso no processo | Custo/limites e cuidado |
|---|---|---|
| [Google Search Console API](https://developers.google.com/webmaster-tools/pricing) | Dados orgânicos, sitemaps, inspeção de URLs, diagnóstico de indexação de propriedades autorizadas | API sem custo de uso, mas quotas e OAuth/permissão são obrigatórios |
| [CrUX API](https://developer.chrome.com/docs/crux/api) | CWV de campo e histórico para dashboards e relatórios técnicos | 150 consultas/minuto por projeto Google Cloud, sem custo |
| [PageSpeed Insights API](https://developers.google.com/speed/docs/insights/v5/get-started) | Testes programáticos Lighthouse e diagnósticos por URL | Pode ser chamada sem key; key recomendada para consultas frequentes; observar quotas e mudança planejada da inclusão CrUX na API |
| [Google Analytics Data API](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas) | Relatórios de aquisição, eventos, conversões e comportamento, para propriedade autorizada | Quotas por projeto/propriedade, consumo em tokens e concorrência; requer projeto Cloud e permissões |
| [Bing Webmaster API](https://www.bing.com/webmasters/) | Consultar dados e propriedades do Bing quando API/conta estiver disponível | Verificar cotas e permissões do proprietário; começar pelo Site Scan da interface |
| [Cloudflare Turnstile](https://developers.cloudflare.com/turnstile/plans/) | Antispam de formulários e proteção de fluxos públicos | Plano Free: até 20 widgets por conta e desafios/verificações ilimitados; cada token precisa ser validado server-side |
| [Cloudflare API / MCP](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/) | Ler configurações de DNS, Workers, segurança, cache e serviços; ações somente quando autorizadas | Requer autenticação, escopo mínimo de token e revisão da ação; não confundir MCP documentado com conta conectada |
| [Google Developer Knowledge MCP](https://developers.google.com/knowledge/mcp) | Consultar documentação oficial do Google (Gemini, Cloud, Firebase, Chrome, Web e APIs) durante a engenharia | Quotas documentadas: AnswerQuery 50/dia por projeto e limites de pesquisa/retrieval; exige credencial e não é auditor de website |
| [GitHub REST API / Actions](https://docs.github.com/en/rest) | Criar branches/PRs, CI, auditorias, artefatos e relatórios versionados | Regras e cotas dependem do plano e do tipo de runner/repositório; não presumir execução ilimitada |
| [Microsoft Clarity](https://clarity.microsoft.com/pricing) | Heatmaps e comportamento de utilização após publicação | Gratuito segundo o fornecedor, mas requer instalação de script, política de privacidade e tratamento seguro de dados |

### APIs e atalhos que não devemos usar indevidamente

- **Google Indexing API:** apesar de gratuita, só se aplica a páginas com `JobPosting` ou `BroadcastEvent` dentro de `VideoObject`. Não usar para solicitar indexação de páginas institucionais, artigos ou landing pages genéricas.
- **Google Trends / Trendspyg:** a coleta existente é uma ferramenta comunitária baseada em sinais públicos, não uma API oficial do Google Trends. Os índices 0–100 são relativos e não representam volume de pesquisa/CPC. Respeitar rate limits e não insistir em 403/429.
- **Google Developer Knowledge:** é documentação de engenharia para a equipe; não é API de ranking, Search Console ou auditoria de site.
- **Google Rich Results Test:** valida dados estruturados elegíveis para recursos próprios do Google; não promete exibição na SERP.
- **MCP declarado:** não significa que o servidor foi autenticado, conectado ou que a chamada funcionou. Guardar o resultado de handshake e da operação.
- **APIs de mapas, imagens, e-mail, LLM e hospedagem:** checar preço, cota, licença, política de cache e direito de uso antes de selecionar. Se há risco de cobrança por cartão ou de upgrade automático, não ativar sem aprovação.

## 4. Ferramentas gratuitas de apoio à construção

Estas ferramentas apoiam engenharia e verificação em navegador; não devem ser apresentadas como auditorias independentes externas nem como serviços já conectados.

| Etapa | Recurso | Uso |
|---|---|---|
| Web platform guidance | [Google Chrome Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance) | Guias especializados para APIs web, CSS, HTML, JavaScript, acessibilidade, Core Web Vitals, segurança e Web AI; CLI para pesquisar/recuperar guias e verificar padrões legados em modernizações amplas |
| QA em navegador real | [Chrome DevTools for agents](https://developer.chrome.com/docs/devtools/agents) | MCP/CLI para inspecionar e interagir com Chrome, emular viewports/experiências, depurar console/rede, executar Lighthouse e investigar performance/memória em preview ou staging autorizado |
Não são "auditorias externas", mas devem compor a caixa de ferramentas do workflow:

| Etapa | Recurso | Uso |
|---|---|---|
| Interface/protótipo | [Penpot](https://penpot.app/) | Design/prototipagem open-source, quando útil |
| Desenvolvimento visual | Playwright + screenshots | Testes de viewport, rotas, formulários e regressão visual |
| Acessibilidade em CI | axe-core / Pa11y | Checks automatizados repetíveis |
| HTML | Nu HTML Checker | Validação sintática e semântica do HTML |
| Imagens | Squoosh / Sharp | Compressão, WebP/AVIF, dimensões e variantes responsivas |
| Fontes | Fontsource / self-host de fontes licenciadas | Evitar requisições externas desnecessárias quando viável |
| Dependências | Dependabot / npm audit / OSV-Scanner conforme o stack | Alertas de vulnerabilidade e supply chain |
| Crawler | SiteOne / Screaming Frog Free | Links, URLs, redirects, metadados e cobertura |
| Monitoramento | UptimeRobot | Uptime após lançamento |

## 5. Protocolo de auditoria e comprovação para o cliente

A auditoria passa a fazer parte do escopo técnico de cada projeto, não é uma atividade opcional que só acontece no final.

### Quando auditar

1. **Baseline:** site existente antes do redesign/migração, quando existe acesso seguro e autorização.
2. **Pré-lançamento:** site no ambiente de staging ou preview público controlado; ferramentas que só aceitam site público serão executadas apenas quando a exposição for aprovada.
3. **Pós-correção:** repetir os mesmos testes relevantes, com configuração idêntica.
4. **Pós-publicação:** smoke tests em domínio real e auditorias que dependem de DNS/CDN/produção.
5. **Pós-lançamento:** Search Console, GA4, Clarity e uptime após tempo suficiente para coletar dados.

### Repetibilidade

Guardar:
- URL exata e tipo de ambiente;
- commit/versão do site;
- data/hora e ferramenta;
- dispositivo, viewport, navegador, localização e rede quando disponíveis;
- páginas e caminhos testados;
- identificador da execução e configuração;
- relatório original HTML/JSON/PDF ou link verificável;
- screenshot da tela de resultado quando permitido;
- findings, prioridade, correção e resultado do reteste;
- itens não testados, erros de ferramenta e limitações.

Para testes variáveis de performance, repetir execuções e registrar a série/mediana quando a ferramenta permitir. Não comparar uma execução mobile com uma execução desktop ou dados de campo com laboratório.

### Dossiê de entrega ao cliente

O dossiê final deve ter:
1. resumo executivo por especialidade;
2. tabela antes/depois, apenas onde a comparação for equivalente;
3. links externos de relatórios que sejam públicos e seguros;
4. cópias HTML/JSON/PDF e screenshots no armazenamento privado;
5. lista de achados corrigidos;
6. limitações e itens não verificados;
7. plano de monitoramento e manutenção.

Relatórios externos podem expor o domínio, tecnologia, configuração e findings publicamente. Antes de escanear staging, domínios não lançados ou aplicações com dados reais, verificar se o resultado será público e obter a autorização necessária. Relatórios privados devem ficar na branch privada `seo-reports` ou em artefatos com retenção limitada, nunca na branch de deploy.

### Como apresentar comercialmente

Podemos afirmar:
- "Testado no Google PageSpeed Insights em [data], mobile, resultado [X]."
- "Avaliado pelo Qualys SSL Labs em [data], classificação [Y]."
- "Verificado com WAVE e Accessibility Insights; [N] achados críticos corrigidos; avaliação manual documentada."

Não podemos afirmar:
- "Certificado pelo Google/Cloudflare/W3C" quando só usamos ferramentas de teste.
- "100% seguro", "100% acessível" ou "garantia de posição/citação em IA".
- "A melhor nota do mercado" sem benchmark metodologicamente equivalente.

## 6. Manifesto mínimo de evidências

Copiar o modelo em `templates/audit-evidence-manifest.example.yaml` para cada projeto. Um registro por execução e por ferramenta. Não armazenar dados pessoais, tokens, URLs autenticadas ou segredos nos relatórios.

## 7. Revisão do catálogo

Planos, quotas, limites, endpoints e funcionalidades mudam. Revalidar cada fornecedor na sua documentação oficial antes da execução e registrar a data de verificação. Um site listado nesta matriz não significa conta criada, API conectada, MCP autenticado ou execução já realizada.

## 8. Referências oficiais

- [Cloudflare — Agent Readiness](https://blog.cloudflare.com/agent-readiness/)
- [MDN — HTTP Observatory](https://developer.mozilla.org/en-US/observatory)
- [W3C WAI — Evaluation Tools](https://www.w3.org/WAI/test-evaluate/tools/list/)
- [Google — Structured Data Testing](https://developers.google.com/search/docs/appearance/structured-data)
- [Google — Search API pricing](https://developers.google.com/webmaster-tools/pricing)
- [Google — CrUX API](https://developer.chrome.com/docs/crux/api)
- [Cloudflare — Turnstile plans](https://developers.cloudflare.com/turnstile/plans/)
- [Chrome for Developers — Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance)
- [GoogleChrome — Modern Web Guidance repository](https://github.com/GoogleChrome/modern-web-guidance)
- [Chrome for Developers — DevTools for agents](https://developer.chrome.com/docs/devtools/agents)
- [ChromeDevTools — DevTools MCP repository](https://github.com/ChromeDevTools/chrome-devtools-mcp)
