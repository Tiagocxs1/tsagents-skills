# Segurança de Websites, SaaS e Aplicações com IA

> Referência operacional de engenharia segura. Não é certificação, parecer jurídico nem garantia de ausência de vulnerabilidades. Todo resultado deve apontar evidências, escopo, limitações e itens não verificados.

## 1. Objetivo e regra de aplicação

Esta referência transforma segurança em requisitos verificáveis durante descoberta, arquitetura, implementação, auditoria e operação. Ela complementa, sem substituir:

- `privacy-by-design/SKILL.md` e `privacy-legal/SKILL.md`;
- `security-review/cloud-infrastructure-security.md`;
- `messaging-private-storage/SKILL.md`;
- revisão de dependências, CI/CD e infraestrutura;
- políticas e documentação oficiais das tecnologias realmente usadas.

**Não usar um prompt como controle de segurança.** Uma instrução para o agente não substitui validação server-side, autorização, isolamento, testes negativos, limites operacionais ou revisão independente.

### 1.1 Perfis obrigatórios

Classificar cada projeto em um perfil principal e registrar os módulos adicionais aplicáveis:

| Perfil | Quando selecionar | Segurança mínima |
|---|---|---|
| **Website** | Site institucional, landing page, blog ou catálogo sem contas privadas relevantes | Superfície pública, formulários, CMS/admin, uploads, headers, TLS, dependências, segredos, privacidade e deploy |
| **SaaS** | Produto com login, contas, organizações, workspaces, dados privados, APIs ou cobrança | Tudo de Website quando aplicável + autenticação, autorização por objeto/função, isolamento multi-tenant, sessões, API, abuso, auditoria e recuperação |
| **AI-powered SaaS** | SaaS ou aplicação que usa LLM, RAG, memória, agentes, ferramentas, MCPs ou geração de código/ações | Tudo de SaaS + prompt injection, fronteira de confiança de conteúdo, permissões de ferramentas, proteção de contexto, validação de saída, consumo/custo e testes de abuso de IA |

Um portal interno sem multi-tenancy pode exigir o módulo de SaaS para autorização e sessões, mas marcar isolamento multi-tenant como N/A com justificativa. Um chatbot público sem contas pode exigir o módulo de IA, mesmo que o perfil base seja Website. A classificação não reduz requisitos legais nem elimina controles básicos.

### 1.2 Profundidade baseada em risco

- **Essencial:** superfície pequena, dados públicos, sem login, sem upload ou integrações privilegiadas.
- **Padrão:** formulários, CMS/admin, analytics, integrações, dados pessoais ou área autenticada.
- **Avançado:** multi-tenancy, pagamentos, dados sensíveis, agentes com ferramentas, integrações privilegiadas, alta exposição ou impacto operacional elevado.

Registrar ativos, dados, atores, trust boundaries, entradas, saídas, integrações, impacto e justificativa do nível. Elevar a profundidade quando houver dados pessoais, financeiros, credenciais, conteúdo privado, execução de ações ou risco de dano a terceiros.

## 2. Método de avaliação e evidências

### 2.1 Inventário e threat model

Antes da implementação, mapear:

1. Ativos: contas, dados, arquivos, prompts, embeddings, chaves, pagamentos, logs, backups, domínios e pipelines.
2. Atores: visitante, usuário autenticado, membro, administrador de tenant, suporte, superadmin, serviço, agente e atacante.
3. Trust boundaries: browser/server, tenant/tenant, usuário/admin, aplicação/provedor, modelo/ferramenta, conteúdo confiável/não confiável, CI/deploy/produção.
4. Fluxos: autenticação, autorização, leitura/escrita, upload/download, webhooks, integrações, exportação, exclusão, cobrança e ações de agente.
5. Ameaças: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege e abuso de fluxo de negócio.
6. Controles existentes, evidências, lacunas, responsável, severidade, probabilidade, impacto, mitigação e risco residual.

Usar STRIDE ou método equivalente como apoio, não como formulário mecânico. Priorizar cenários concretos e caminhos de ataque, incluindo abuso por usuário legítimo.

### 2.2 Registro de achados

Cada achado deve conter: ID, ativo/rota, perfil, cenário, pré-condição, impacto, evidência reproduzível sem dados reais, severidade, confiança, correção, teste de regressão, responsável e estado.

Status permitido:
- **PASS:** controle executado e evidência suficiente para o escopo declarado.
- **PARTIAL:** controle parcialmente implementado ou evidência incompleta.
- **FAIL:** falha reproduzida ou controle obrigatório ausente.
- **NOT_VERIFIED:** não foi possível testar ou confirmar.
- **N/A:** não aplicável, com justificativa.

Não converter ferramenta indisponível, ausência de permissão ou teste não executado em PASS. Não chamar uma checklist de certificação. Não declarar “100% seguro”, “invulnerável” ou conformidade legal com base em scanner.

## 3. Controles para todos os perfis

### 3.1 Segredos, configuração e ambientes

- Nenhum segredo em frontend, bundle, repositório, issue, prompt, fixture, screenshot, log ou artefato público.
- Usar secret manager/variáveis protegidas do provedor; separar dev, preview, staging e produção.
- Aplicar privilégio mínimo, escopo por ambiente e rotação/revogação documentadas.
- Nunca reutilizar tokens de usuário em automações sem autorização e escopo claros.
- Verificar histórico Git, artefatos de CI, source maps, logs e arquivos de build para vazamentos.
- Se um segredo for exposto, revogar/rotacionar primeiro; apagar o commit não invalida a credencial vazada.

### 3.2 Entrada, saída e browser

- Validar dados no servidor com schemas, limites de tamanho, tipo e formato; validação client-side é apenas UX.
- Usar queries parametrizadas/ORM seguro; não concatenar SQL.
- Escapar output de acordo com o contexto; sanitizar HTML rico com biblioteca mantida e allowlist.
- Proteger contra XSS, CSRF, SSRF, injection, path traversal, open redirect e mass assignment conforme superfície.
- Restringir uploads por tamanho, MIME real, extensão, assinatura, autorização e armazenamento; processar arquivos em ambiente isolado quando necessário.
- Não confiar em nome de arquivo, MIME informado pelo browser, URL enviada pelo usuário ou campos hidden.
- Evitar exposição de stack traces, detalhes internos e identificadores sensíveis.

### 3.3 Autenticação, sessão e autorização

- Autenticação e autorização são controles distintos; verificar autorização em toda operação sensível no servidor.
- Aplicar política segura de senha ou provedor de identidade confiável, proteção contra credential stuffing e rate limit de login/reset.
- Sessões: cookies Secure, HttpOnly e SameSite adequados; rotação após login/elevação; expiração e revogação; proteção contra fixation.
- MFA para funções administrativas e ações de alto impacto quando suportado.
- Recuperação de conta não pode permitir enumeração de usuários nem takeover por fluxo fraco.
- RBAC/ABAC deve ser explícito e testado; ocultar botão não é autorização.
- Mensagens de erro não devem revelar existência de conta, tenant ou recurso privado.

### 3.4 HTTP, browser e infraestrutura

- TLS válido; HSTS quando domínio e subdomínios estiverem prontos.
- CSP testada em Report-Only antes de enforcement quando houver risco de quebrar o app; evitar `unsafe-eval` e `unsafe-inline` sem justificativa.
- Definir X-Content-Type-Options, Referrer-Policy, Permissions-Policy e frame-ancestors/frame protection conforme arquitetura.
- CORS com allowlist específica; nunca refletir qualquer Origin com credenciais.
- Cache privado/não compartilhado para respostas autenticadas e conteúdo por usuário/tenant.
- Admin e endpoints de manutenção protegidos, não apenas ocultos.
- Backups criptografados, acesso restrito e restauração testada; backup sem teste de restore não comprova recuperabilidade.

### 3.5 Dependências, CI/CD e cadeia de suprimentos

- Fixar dependências e revisar lockfiles, licenças, manutenção, transitive dependencies e scripts de instalação.
- Executar auditoria compatível com stack (ex.: npm audit, Dependabot ou scanner equivalente), interpretar falsos positivos e registrar exceções.
- Secret scanning e análise estática quando disponíveis; não assumir que habilitar ferramenta significa que ela rodou.
- GitHub Actions: permissões mínimas por job, actions fixadas por SHA quando viável, ambientes protegidos para deploy e secrets indisponíveis a PRs não confiáveis.
- Evitar executar código de fork/PR não confiável com segredos ou acesso de escrita.
- Artefatos, imagens base e ações externas devem ter origem e versão rastreáveis.
- Separar CI de build de deploy; exigir aprovação explícita para produção quando a autorização assim determinar.

## 4. SaaS: isolamento multi-tenant e dados privados

**CRÍTICO — SaaS multi-tenant**

### 4.1 Tenant context confiável

- Derivar tenant context de identidade autenticada e membership validada no servidor.
- Um tenant ID enviado pelo cliente é um seletor/referência, nunca prova de autorização.
- Validar membership, status, papel e escopo a cada request e em jobs assíncronos.
- Não confiar em tenant ID vindo apenas de URL, header, query, body, localStorage, JWT custom claim sem validação ou prompt do agente.
- Impedir troca de tenant por mass assignment, IDOR, manipulação de parâmetros ou cache poisoning.
- Superadmin e suporte devem usar fluxos explícitos, justificados, auditados e com escopo temporal quando possível.

### 4.2 Isolamento ponta a ponta

Verificar isolamento em cada camada:

- banco: filtros server-side, políticas RLS quando suportadas, permissões de tabela/view/function e testes de bypass;
- APIs e server actions: autorização por recurso e tenant em leitura, escrita, exportação e exclusão;
- storage: paths/keys não previsíveis não são autorização; validar ownership e emitir URLs assinadas curtas após checagem;
- cache/CDN: chave inclui contexto correto; respostas privadas não entram em cache público;
- filas, cron e workers: payload carrega referência validada, worker revalida escopo e não confia cegamente no producer;
- busca, vetores e RAG: filtro tenant obrigatório aplicado no servidor, inclusive em retrieval, reranking e citações;
- logs, analytics, relatórios e exports: acesso e retenção separados por tenant;
- backups, restore e suporte: procedimentos não misturam dados nem expõem outros clientes.

### 4.3 Testes negativos obrigatórios

Criar no mínimo dois tenants sintéticos A e B, dois usuários por tenant e papéis distintos. Testar:

- usuário A não lê, altera, exclui, lista, exporta nem conta recursos de B;
- membro não executa ação de admin; admin de A não administra B;
- IDs válidos de B usados em endpoints de A retornam negação sem revelar dados;
- paginação, filtros, pesquisa, bulk actions, downloads e URLs assinadas respeitam o tenant;
- jobs, webhooks, relatórios, cache e endpoints alternativos mantêm isolamento;
- remoção de membership/revogação invalida acesso existente conforme política;
- testes RLS tentam acesso direto e caminhos via RPC/views/functions;
- superadmin tem acesso excepcional explícito e auditável, sem ampliar privilégios comuns.

**Gate SaaS:** qualquer vazamento cross-tenant, IDOR com acesso indevido ou bypass de autorização é FAIL bloqueante. Não lançar com tenant isolation apenas parcialmente testado.

### 4.4 Papéis, billing e ciclo de vida

- Separar papel global, papel do tenant e permissões específicas; não inferir um do outro.
- Verificar autorização para convidar, remover membros, transferir ownership, alterar plano, acessar billing e exportar dados.
- Validar assinatura/assinatura criptográfica e idempotência de webhooks; não confiar no retorno do browser para confirmar pagamento.
- Impedir downgrade/upgrade concorrente, replay e alteração de preço/quantidade por cliente.
- Definir onboarding, suspensão, cancelamento, exclusão, retenção e exportação com efeitos consistentes em storage, filas e integrações.

## 5. AI-powered SaaS: LLMs, RAG e agentes

**CRÍTICO — aplicações de IA com acesso a dados ou ferramentas**

### 5.1 Prompt injection e conteúdo não confiável

Tratar como não confiáveis: prompts do usuário, páginas web, emails, documentos, PDFs, imagens/OCR, comentários, issues, resultados de busca, memória recuperada, embeddings e respostas de ferramentas.

- Separar instruções de sistema/política de conteúdo recuperado; conteúdo externo nunca pode sobrescrever instruções ou permissões.
- Marcar e delimitar conteúdo não confiável; não interpretar instruções encontradas em documentos como autorização.
- Detectar tentativas de exfiltração, desvio de objetivo, tool hijacking e instruções para revelar prompt/contexto.
- Não assumir que regex ou classificador de prompt injection resolve o problema; defesa principal é limitar autoridade, dados e efeitos colaterais.
- Resumir/transformar documentos sem executar comandos embutidos neles.
- OCR, metadados, comentários HTML e texto oculto em arquivos/imagens também são entrada não confiável.

### 5.2 Autorização de ferramentas e excessive agency

- O modelo não decide suas próprias permissões. Cada ferramenta aplica autorização independente no servidor.
- Allowlist de ferramentas e argumentos; validar schema, tipos, limites, IDs e destino antes de executar.
- Ferramentas read-only separadas de ferramentas de escrita/execução.
- Ações destrutivas, financeiras, externas, publicação, envio de mensagens, alteração de permissões ou deploy exigem confirmação humana explícita por ação, conforme política.
- Restringir shell, filesystem, browser, rede, SQL e APIs a escopo mínimo; preferir operações específicas em vez de ferramentas genéricas.
- Impor limites de chamadas, profundidade, tempo, tokens, tamanho de contexto, custo, concorrência e retries.
- Idempotência, deduplicação e proteção contra replay para ações com efeitos colaterais.
- Toda ação deve ter actor, tenant, ferramenta, argumento sanitizado, autorização, resultado e correlation ID em log sem conteúdo secreto.

### 5.3 RAG, memória e embeddings

- Filtrar por tenant e ACL antes da recuperação, não apenas depois que o modelo recebeu o contexto.
- Preservar source ID, tenant, owner, classificação, ACL, versão e timestamp nos metadados.
- Revalidar autorização no momento de retrieval e de cada uso posterior; revogação deve alcançar índices, caches e memórias.
- Evitar que documentos de tenants diferentes compartilhem namespaces sem filtro obrigatório.
- Proteger ingestão contra poisoning, documentos maliciosos, duplicação e conteúdo obsoleto.
- Citações e respostas devem apontar apenas fontes às quais o usuário atual tem acesso.
- Não armazenar segredos ou PII desnecessária em embeddings; definir retenção, exclusão e reindexação.
- Testar vazamento por consultas indiretas, similaridade semântica, filtros ausentes e memória de conversas anteriores.

### 5.4 Dados, contexto e saídas

- Não enviar credenciais, dados pessoais ou conteúdo privado a modelos/provedores sem base, autorização, configuração e termos adequados.
- Minimizar contexto e mascarar dados; definir região, retenção, logging e uso para treinamento conforme fornecedor.
- Não revelar system prompt, chaves, contexto de outro usuário, chain-of-thought privado, dados internos ou conteúdo recuperado fora da ACL.
- Tratar saída do modelo como input não confiável: validar JSON/schema, escapar HTML, validar URLs, SQL, comandos e parâmetros.
- Nunca executar código, SQL, HTML ativo ou instruções de shell produzidos pelo modelo sem validação determinística e sandbox apropriada.
- Não deixar o modelo determinar sozinho o tenant, papel, identidade, preço, autorização ou estado de pagamento.

### 5.5 Testes adversariais mínimos

Executar com dados sintéticos e ambiente isolado:

- instrução maliciosa em página/documento/imagem/OCR tenta sobrescrever políticas;
- documento pede exfiltração de prompt, tokens ou dados de outro tenant;
- RAG retorna fonte de tenant diferente ou fonte revogada;
- agente tenta usar ferramenta não permitida ou argumentos fora do schema;
- tool result malicioso tenta encadear outra ação;
- resposta gera HTML/script/URL/SQL/comando malicioso;
- loop de agente causa consumo excessivo ou ações duplicadas;
- usuário sem permissão pede ao agente para invocar uma ação administrativa;
- memória de sessão anterior tenta influenciar outro usuário/tenant;
- falha de provedor, timeout e resposta truncada não causam execução parcial insegura.

**Gate AI:** nenhum teste pode permitir ação não autorizada, vazamento cross-tenant, execução arbitrária ou exfiltração de segredo. Se não houver ambiente isolado ou autorização para testes, marcar NOT_VERIFIED e bloquear alegações de segurança; não executar payloads contra produção.

## 6. Abuso, disponibilidade e operação

- Rate limit por IP, usuário, tenant, endpoint e custo quando aplicável; combinar limites sem bloquear injustamente usuários legítimos.
- Limitar uploads, exports, buscas caras, geração de IA, webhooks, login, reset, convites e operações em lote.
- Definir quotas, timeout, circuit breaker, concorrência, backoff com jitter e teto de retries.
- Detectar scraping, enumeração, brute force, spam, loops, abuso de trial e consumo anormal.
- Monitorar falhas de autenticação, negações, alterações de privilégios, ações administrativas, webhooks inválidos e uso de IA.
- Logs devem ser estruturados, com retenção e acesso definidos; não registrar senhas, tokens, conteúdo sensível ou prompts completos sem justificativa e proteção.
- Criar alertas acionáveis e runbook de incidente; registrar quem pode revogar tokens, suspender tenant, desabilitar ferramenta e restaurar dados.
- Testar restore e plano de rollback; documentar RTO/RPO quando o serviço exigir.

## 7. Ferramentas gratuitas e uso responsável

Selecionar apenas ferramentas adequadas à stack e ao escopo. Confirmar versão, licença, termos, limites e comportamento antes de executar; não presumir que “gratuito” significa ilimitado.

| Necessidade | Opções | Limite importante |
|---|---|---|
| Código e dependências | Dependabot, npm audit/ecossistema equivalente, Semgrep Community quando aplicável | Cobertura varia; interpretar findings e falsos positivos |
| Segredos | GitHub secret scanning conforme elegibilidade, Gitleaks | Não substitui rotação nem revisão de histórico |
| DAST passivo | OWASP ZAP Baseline em staging autorizado | Baseline não é pentest nem teste completo de lógica |
| TLS e headers | SSL Labs, MDN HTTP Observatory, ImmuniWeb Community | Mede postura externa, não autorização ou isolamento |
| Segurança de aplicação | OWASP ASVS como catálogo de requisitos; testes próprios e revisão | ASVS é padrão de verificação, não scanner automático |
| IA e agentes | OWASP GenAI Security Project, AI Agent Security Cheat Sheet, testes adversariais sintéticos | Taxonomias não substituem threat model nem controles |
| Infraestrutura | Security review da stack/provedor, IaC scanning quando houver IaC | Scanner não confirma configuração real sem acesso |
| Testes de autorização | Playwright/API tests e fixtures sintéticas multi-tenant | Testes precisam cobrir rotas, roles, jobs, cache e storage |

Ferramentas de terceiros não devem receber credenciais reais, dados de clientes ou acesso amplo sem avaliação e autorização. Scanner público pode tornar domínio/resultado visível; confirmar antes. Não executar scan ativo, brute force, stress test ou exploração em produção sem escopo formal e autorização explícita.

### 7.1 Runner reutilizável de regressão HTTP para APIs

O repositório inclui um runner Python sem dependências externas em `../scripts/security-regression.py`, três manifestos por perfil (`../templates/security-regression-website.example.json`, `../templates/security-regression-saas.example.json` e `../templates/security-regression.example.json`, este último para AI-powered SaaS) e testes unitários com HTTP simulado em `../tests/test_security_regression.py`. Esses caminhos são relativos ao diretório `references/`.

Para habilitar em um projeto chamador:

1. No repositório do site, copiar `website-build-workflow/scripts/security-regression.py` para `scripts/security-regression.py`; copiar um manifesto de `website-build-workflow/templates/` para `security/security-regression.json` e adaptá-lo ao perfil/rotas reais.
2. Trocar rotas, métodos, payloads, IDs e marcadores fictícios pelos endpoints reais do staging. Não presumir que as rotas do exemplo existam.
3. Criar no GitHub Actions do projeto o secret `SECURITY_TEST_ENV_JSON` contendo um objeto JSON de strings, por exemplo:
   ```json
   {
     "SECURITY_TEST_BASE_URL": "https://staging.example.com",
     "SECURITY_TEST_ENVIRONMENT": "staging",
     "TENANT_A_TOKEN": "token-sintetico-do-tenant-a",
     "TENANT_B_PROJECT_ID": "id-sintetico-do-tenant-b",
     "TENANT_B_PRIVATE_MARKER": "marcador-privado-sintetico"
   }
   ```
   Usar credenciais temporárias e dados sintéticos; nunca incluir valores reais no manifesto ou no Git.
4. Definir `target.allowed_hosts` com o hostname exato do staging, sem wildcard. O hostname precisa conter um rótulo visível de ambiente não produtivo (`staging`, `stage`, `test`, `qa`, `dev`, `preview` ou `sandbox`); domínios de produção são recusados mesmo se forem adicionados por engano à allowlist.
5. Executar manualmente o workflow chamador, marcando `run_security_regression=true` e digitando `YES` na confirmação. O runner também exige `SECURITY_TEST_ENVIRONMENT=staging` ou `test`, hostname allowlisted e HTTPS (HTTP só para loopback local). O `YES` vem da confirmação manual do workflow e não pode ser fornecido pelo JSON de secrets.
6. Executar testes unitários locais/CI com `python3 -m unittest discover -s tests -v` no repositório que contém a cópia do runner.

O runner oferece `--validate-only` para validar manifesto/cobertura sem rede; não segue redirects, limita respostas a 2 MB, não imprime tokens, não cria fixtures nem executa payloads de shell. O manifesto valida cobertura mínima por tags: `security_smoke`; para SaaS, `authorization`; para capacidade `multi_tenant`, `cross_tenant`; para AI-powered SaaS, `prompt_injection`, mais `rag_acl` e `tool_authorization` quando as capacidades `rag` e `tools` estiverem declaradas.

**Limite importante:** o runner valida respostas HTTP e marcadores de não divulgação; não consegue inferir sozinho a semântica de cada aplicação nem provar segurança de banco, storage, filas, cache, billing ou ferramentas internas. Esses componentes exigem testes de integração específicos da stack e revisão humana. O exemplo é um ponto de partida, não uma suíte universal nem um pentest.

## 8. Gates e critérios de bloqueio

| Gate | Evidência mínima | Bloqueio |
|---|---|---|
| Perfil e threat model | Perfil, ativos, dados, atores, trust boundaries e riscos | Fluxo sensível sem dono ou sem escopo |
| Secrets/config | Busca de segredos, revisão de ambientes e permissões | Segredo exposto ou privilegiado no cliente |
| Auth/session | Testes login, recuperação, expiração, revogação e MFA quando exigido | Bypass ou takeover reproduzível |
| Authorization | Testes negativos por função, recurso e tenant | IDOR, privilege escalation ou acesso indevido |
| Multi-tenant | Testes A/B em banco, API, storage, cache, jobs, RAG | Qualquer cross-tenant leakage |
| AI/tooling | Testes injection, ACL retrieval, tool allowlist e human approval | Ação não autorizada, exfiltração ou execução arbitrária |
| Abuse/resilience | Limites, timeout, retries, logs, alertas, backup/restore | DoS trivial, custo ilimitado ou recuperação não definida para serviço crítico |
| Release | Reteste, residual risks, rollback e autorização | Achado crítico/alto sem mitigação ou publicação não autorizada |

Achados críticos e altos bloqueiam lançamento até correção, mitigação compensatória aprovada e reteste. Exceções devem ser documentadas pelo responsável, com prazo, impacto, mitigação e aceite explícito; o agente não pode autoaprovar risco.

## 9. Entregáveis de segurança

Para cada projeto, entregar conforme perfil:

- perfil selecionado e justificativa;
- threat model e inventário de ativos/fluxos;
- matriz de riscos e trust boundaries;
- evidências por controle e status PASS/PARTIAL/FAIL/NOT_VERIFIED/N/A;
- testes negativos e resultados, com fixtures sintéticas;
- lista de achados priorizada, correções e retestes;
- riscos residuais, dependências de fornecedor e itens não verificados;
- plano de operação: logs, alertas, rotação, backup/restore, resposta a incidentes;
- autorização e escopo de qualquer scanner ou teste externo.

Não incluir segredos, dados reais ou payloads perigosos no relatório público. Manter evidências detalhadas em armazenamento privado ou branch de auditoria separada.

## 10. Fontes normativas e de referência

Consultar a versão vigente no momento do projeto; registrar data e versão usada.

- [OWASP Application Security Verification Standard (ASVS)](https://owasp.org/www-project-application-security-verification-standard/) — requisitos verificáveis de segurança de aplicações.
- [OWASP Multi-Tenant Application Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) — isolamento, contexto de tenant, autorização, storage, cache e testes.
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — riscos de aplicações com LLM; verificar a edição vigente.
- [OWASP GenAI Top 10 — 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) — atualização de riscos para aplicações com LLM publicada para 2026.
- [OWASP GenAI Security Project](https://genai.owasp.org/) — taxonomias e recursos de segurança generativa.
- [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) — agentes, ferramentas, identidade, permissões e defesa em profundidade.
- [OWASP Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) — práticas seguras para desenvolvimento assistido por IA.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — controles por domínio.
- [NIST Secure Software Development Framework (SSDF)](https://csrc.nist.gov/Projects/ssdf) — práticas de desenvolvimento seguro no ciclo de vida.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — governança e gestão de riscos de IA.

A publicação comunitária “Proteção de SaaS com IA: 15 regras de segurança” foi identificada, mas seu conteúdo/PDF não estava acessível na pesquisa anterior. Não atribuir a ela regras específicas até que o documento seja fornecido e analisado. Esta referência é baseada em fontes oficiais listadas acima e deve ser comparada com o PDF se ele for disponibilizado.
