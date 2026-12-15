# Padrão de correção — Cloudflare Is It Agent Ready

**Status:** padrão permanente para auditorias GEO e Agent Readiness  
**Idioma operacional:** PT-BR, preservando nomes, caminhos, identificadores e termos técnicos oficiais  
**Snapshot das skills consultado:** 01/12/2026  
**Fonte primária:** índice oficial do Is It Agent Ready, não cópias antigas de prompts

Este documento complementa a skill mestre **ai-readiness-master**. Sempre que uma auditoria Cloudflare trouxer um finding, o agente deve consultar a receita oficial correspondente, verificar a documentação/especificação vigente e usar o prompt de correção aplicável abaixo. Não tratar a lista como uma ordem para instalar todos os protocolos.

## 1. Regra permanente

A correção deve melhorar a capacidade real do site de ser descoberto, lido, compreendido e utilizado por agentes. O objetivo não é fabricar endpoints para subir uma nota.

**Sequência obrigatória:**

1. Executar Is It Agent Ready em JSON e em formato agent quando necessário.
2. Preservar o JSON bruto, a resposta com instruções, o horário, a URL exata e o ambiente.
3. Consultar o índice oficial de Agent Skills e abrir a SKILL.md do finding específico.
4. Verificar a documentação e o estado atual da especificação. Um Internet-Draft não é RFC; uma especificação de Community Group não é um padrão W3C final.
5. Classificar o item como aplicável, condicional, informativo ou não aplicável.
6. Conferir o repositório, stack, DNS autoritativo, CDN/WAF, hospedagem, autenticação e funcionalidades existentes.
7. Escrever um plano com finding, evidência, mudança, risco, pré-requisito e teste de aceite.
8. Implementar um grupo pequeno de mudanças na branch GitHub apropriada.
9. Fazer build, validação local e teste HTTP/DNS real.
10. Repetir a auditoria no mesmo domínio, URL, ambiente e escopo; comparar cada finding por ID.
11. Só publicar em produção com autorização explícita. Nunca declarar sucesso antes do teste pós-deploy.

### Não negociáveis

- Não criar MCP, A2A, API, OAuth, checkout, pagamento ou ferramenta WebMCP fictícios.
- Não criar manifests que apontem para endpoints inexistentes, exemplos, placeholders ou respostas vazias.
- Não mudar robots.txt ou Content-Signal sem respeitar a política de conteúdo do proprietário.
- Diferenciar rastreamento de busca, treinamento, recuperação/entrada de IA e fetch iniciado pelo usuário. Não presumir que todos devem receber a mesma regra.
- Não tratar PASS, FAIL, NEUTRAL, NOT_CHECKED, BLOCKED e N/A como equivalentes.
- Não confundir a nota/nível Cloudflare com percentuais de outros avaliadores.
- Não instalar serviços pagos, comprar planos, gastar créditos ou criar contas sem autorização.
- Para qualquer alteração, ler AGENTS.md, as instruções do projeto e o código real antes de editar.
- Alterar projetos pelo GitHub, em branch própria; não usar edição local como fonte da verdade.
- Nunca afirmar que o recurso está em produção sem testar URL, status, Content-Type, headers e comportamento real.

## 2. Como obter os prompts e a evidência oficial

O índice oficial consultado em 01/12/2026 apresenta 25 skills. O scanner descreve 24 checks distribuídos por cinco categorias; número de skills e número de checks não são a mesma coisa.

### Varredura JSON

~~~http
POST https://isitagentready.com/api/scan
Content-Type: application/json

{"url":"https://{{DOMAIN}}","format":"json"}
~~~

Salvar a resposta completa. Ela contém nível, categorias, status de cada check e evidências.

### Varredura com instruções para agentes

~~~http
POST https://isitagentready.com/api/scan
Content-Type: application/json

{"url":"https://{{DOMAIN}}","format":"agent"}
~~~

O formato agent retorna instruções/fix recipes em Markdown para findings pontuados. Itens informativos, como Search for Agents, OAuth discovery, OAuth Protected Resource, Auth.md e Poppy, podem não aparecer nesse formato; consultar o JSON.

### MCP

Servidor: https://isitagentready.com/mcp  
Arquivo de descoberta: https://isitagentready.com/.well-known/mcp.json  
Índice das skills: https://isitagentready.com/.well-known/agent-skills/index.json

Conectar ao endpoint MCP, listar as ferramentas disponíveis e chamar a ferramenta realmente anunciada (no snapshot consultado, scan_site) com a URL exata. O endpoint MCP e a API POST são interfaces distintas.

### Escala Cloudflare

| Nível | Nome | Condição resumida |
|---|---|---|
| 0 | Not Ready | Menos de dois entre robots.txt, sitemap e Link headers |
| 1 | Basic Web Presence | Dois de três entre robots.txt, sitemap e Link headers |
| 2 | Bot-Aware | Nível 1 + regras específicas para bots de IA + Content Signals |
| 3 | Agent-Readable | Nível 2 + negociação Markdown |
| 4 | Agent-Integrated | Nível 3 + ao menos um entre MCP Server Card, A2A Agent Card, Agent Skills e API Catalog |
| 5 | Agent-Native | Nível 4 + ao menos dois de três critérios: Web Bot Auth, todas as integrações da camada anterior e metadados de autenticação (OAuth ou Auth.md) |

Não converter o nível 0–5 em percentual. Os checks informativos, o protocolo Poppy e a categoria de comércio são avaliados separadamente e não devem ser somados artificialmente ao nível principal. O Search for Agents é explicitamente informativo e não altera o nível/score principal.

## 3. Prompt mestre reutilizável

Usar este prompt como instrução padrão de implementação sempre que uma auditoria encontrar problemas. Preencher os campos entre chaves com evidências reais.

~~~text
Atue como engenheiro responsável por GEO, AI Search e Agent Readiness deste projeto.

SITE: {{URL_CANONICA}}
REPOSITÓRIO: {{OWNER/REPO}}
BRANCH: {{BRANCH}}
AMBIENTE AUDITADO: {{PRODUÇÃO/STAGING/PREVIEW}}
AUDITORIA: Cloudflare Is It Agent Ready
DATA/HORA: {{UTC}}
FINDINGS: {{IDs, status e evidências}}
SKILLS OFICIAIS: {{URLs das SKILL.md relevantes}}

Antes de alterar qualquer coisa:
1. Leia AGENTS.md, README e as instruções do repositório.
2. Inspecione stack, rotas, templates, headers, DNS autoritativo, CDN/WAF,
   hospedagem, autenticação, integrações e deploy.
3. Leia a SKILL.md oficial do finding e valide a documentação/especificação atual.
4. Separe o que é aplicável, condicional, informativo e não aplicável.
5. Não implemente um endpoint, protocolo ou capacidade que o projeto não possua.

Para cada finding:
- Explique o problema com a evidência exata do scanner.
- Defina a mudança mínima que resolve o problema real.
- Identifique arquivos, rotas, DNS, headers ou serviços afetados.
- Registre pré-requisitos, dependências, custo, privacidade e risco de regressão.
- Preserve a política de bots e os dados aprovados pelo proprietário.
- Escreva testes de aceite antes da mudança.

Implemente no GitHub, em branch própria, em grupos pequenos.
Não publique em produção sem autorização expressa.

Valide:
- build e testes da stack;
- HTTP status, redirects, Content-Type, headers e corpo;
- digest/hash de documentos publicados;
- DNS, SVCB/HTTPS e DNSSEC quando aplicável;
- handshake/listagem/chamada segura de MCP quando aplicável;
- execução real no browser para WebMCP;
- coerência entre issuer, resource, API, ferramentas, schemas e documentos.

Depois repita o scan JSON e agent no mesmo ambiente e escopo.
Compare finding por finding: resolvido, persistente, regressão, N/A ou não verificado.
Não prometa nota futura nem declare melhoria sem evidência pós-implementação.
~~~

## 4. Catálogo de prompts e receitas oficiais

Cada seção contém a intenção da receita, pré-condições, prompt PT-BR para usar na correção, validação e URL da skill oficial. Os nomes técnicos e caminhos são mantidos exatamente para facilitar a implementação.

### 4.1 robots.txt — descoberta básica

**Quando aplicar:** todo site público precisa de um robots.txt válido, servido na raiz.

**Implementação:** responder GET /robots.txt com HTTP 200 e Content-Type text/plain; incluir grupos User-agent e regras Allow/Disallow coerentes; referenciar o sitemap existente por meio de Sitemap: URL absoluta.

**Prompt de correção:**

~~~text
Corrija o robots.txt deste site conforme RFC 9309.
Inspecione as rotas públicas, administrativas, privadas e os diretórios reais.
Mantenha o que já está correto. Não libere áreas administrativas, dados de clientes,
arquivos privados ou endpoints internos.
Garanta HTTP 200, text/plain, grupos User-agent válidos e referência ao sitemap
canônico quando existente. Não invente caminhos nem bloqueie conteúdo público.
Teste o arquivo publicado e mostre o corpo exato recebido por HTTP.
~~~

**Validação:** GET /robots.txt, status 200, text/plain, sintaxe, Sitemap e regras sem conflitos.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/robots-txt/SKILL.md  
**Referência:** RFC 9309 — https://www.rfc-editor.org/rfc/rfc9309

### 4.2 Regras de bots de IA — grupos distintos

**Quando aplicar:** todo site que deseja declarar políticas específicas para crawlers.

**Implementação:** criar grupos explícitos para crawlers de busca/recuperação (OAI-SearchBot, Claude-SearchBot, PerplexityBot), treinamento (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Bytespider, Amazonbot) e fetch iniciado por usuário (ChatGPT-User, Claude-User, Perplexity-User). A lista deve ser atualizada com as documentações dos provedores.

**Prompt de correção:**

~~~text
Revise as políticas de crawlers por finalidade.
Separe busca/recuperação, treinamento e fetch acionado por usuário.
Não assuma que permitir busca significa permitir treinamento, nem que bloquear
treinamento impede aparecer em respostas de busca.
Aplique somente a política aprovada pelo proprietário e mantenha as rotas privadas
bloqueadas. Não abra todos os bots automaticamente.
Valide o robots.txt publicado e documente cada grupo e sua finalidade.
~~~

**Validação:** confirmar os grupos específicos e comparar com a política aprovada. Alguns provedores podem não aplicar robots.txt a todos os fetchers.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/ai-rules/SKILL.md  
**Referência:** RFC 9309 — https://www.rfc-editor.org/rfc/rfc9309

### 4.3 Content Signals — preferência de uso do conteúdo

**Quando aplicar:** quando o proprietário tiver definido como permite busca, entrada/recuperação de IA e treinamento.

**Diretiva observada no Guardian:** search=yes, ai-input=yes, ai-train=no. Isso é a política específica do Guardian; não é valor universal para outros sites.

**Prompt de correção:**

~~~text
Publique Content-Signal no robots.txt sob os grupos User-agent relevantes.
Declare explicitamente ai-train, search e ai-input de acordo com a política
aprovada pelo proprietário.
Não copie valores de outro projeto sem autorização.
Aplique a diretiva ao grupo global e aos grupos específicos relevantes, sem deixar
linhas soltas ou atribuir uma regra ao grupo errado.
Teste o corpo de robots.txt em produção e registre a política final.
~~~

**Validação:** confirmar Content-Signal nos grupos aplicáveis e revisar a política efetiva para cada crawler. A diretiva é uma preferência publicada pelo site; não é autenticação nem garantia técnica de comportamento de terceiros.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/content-signals/SKILL.md  
**Documentação:** https://contentsignals.org/  
**Internet-Draft:** https://datatracker.ietf.org/doc/draft-romm-aipref-contentsignals/

### 4.4 sitemap.xml — inventário canônico

**Quando aplicar:** todo site público com páginas indexáveis.

**Prompt de correção:**

~~~text
Revise o sitemap XML e liste apenas URLs públicas, canônicas, indexáveis e
retornando o status correto. Remova redirects, duplicatas, páginas noindex,
rotas privadas e URLs inexistentes.
Atualize lastmod somente com datas reais de alteração do conteúdo; não use a data
do build para todas as páginas.
Garanta XML válido, HTTP 200, referência no robots.txt e atualização após publicação
ou remoção de páginas.
~~~

**Validação:** XML parseável, 200, todas as URLs canônicas, status esperado e lastmod factual.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/sitemap/SKILL.md  
**Documentação:** https://www.sitemaps.org/protocol.html

### 4.5 Link response headers — descoberta por relações

**Quando aplicar:** para anunciar recursos machine-readable que realmente existem.

**Implementação:** retornar Link headers na homepage usando relações registradas e semântica correta. Relações utilizadas pelo scanner: api-catalog, service-desc, service-doc e describedby. Múltiplos Link headers ou uma linha com valores separados por vírgula são válidos.

Exemplos de uso:
- describedby: índice ou documento que descreve o recurso.
- service-doc: documentação pública de um serviço real.
- service-desc: descrição técnica/schema de um serviço real.
- api-catalog: catálogo API existente, conforme RFC 9727.

**Prompt de correção:**

~~~text
Inspecione os recursos machine-readable existentes antes de adicionar Link headers.
Anuncie somente endpoints reais e publicados.
Use as relações registradas corretamente: describedby para o documento descritivo,
service-doc para documentação, service-desc para descrição técnica e api-catalog
somente quando existir um catálogo API conforme RFC 9727.
Preserve Link headers anteriores, inclusive sitemap, sem sobrescrevê-los.
Retorne os headers na resposta da homepage e teste com uma requisição HTTP real.
Não use um arquivo vazio apenas para satisfazer o scanner.
~~~

**Validação:** inspecionar Link diretamente na resposta HTTP da homepage; verificar target e relação, não apenas procurar texto no HTML.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/link-headers/SKILL.md  
**Referências:** RFC 8288 — https://www.rfc-editor.org/rfc/rfc8288 ; RFC 9727 — https://www.rfc-editor.org/rfc/rfc9727

### 4.6 Markdown negotiation — Markdown for Agents

**Quando aplicar:** conteúdo público que pode ser representado fielmente em Markdown.

**Implementação:** quando Accept incluir text/markdown, responder Markdown com Content-Type text/markdown; HTML continua sendo o padrão sem esse Accept. x-markdown-tokens pode ser enviado quando disponível.

**Prompt de correção:**

~~~text
Implemente ou corrija a negociação Accept: text/markdown sem quebrar HTML.
Cada URL pública deve retornar uma versão Markdown fiel ao conteúdo daquela página,
com headings, links, listas, tabelas e datas preservados.
Defina Content-Type text/markdown somente na resposta Markdown e mantenha HTML como
resposta padrão. Não devolva o shell de uma SPA como se fosse Markdown.
Teste URLs representativas e páginas inexistentes, além de headers e cache/Vary.
~~~

**Validação:** mesmo URL com Accept: text/markdown e Accept: text/html; conferir status, Content-Type, conteúdo e Vary: Accept quando necessário.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/markdown-negotiation/SKILL.md  
**Cloudflare:** https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/

### 4.7 llms.txt — guia opcional do conteúdo

**Quando aplicar:** quando um resumo estruturado do site ajudar agentes e houver manutenção para mantê-lo correto.

**Prompt de correção:**

~~~text
Crie ou revise /llms.txt em UTF-8, começando com H1 e uma descrição objetiva do site.
Liste as seções e URLs canônicas mais importantes, com rótulos claros e sem duplicatas.
Não substitua sitemap, robots.txt ou Markdown negotiation por llms.txt.
Não invente serviços, políticas, preços ou páginas.
Valide HTTP 200, tipo de conteúdo, links resolvidos e coerência com o site real.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/llms-txt/SKILL.md  
**Documentação:** https://llmstxt.org/

### 4.8 llms-full.txt — expansão opcional

**Quando aplicar:** somente quando houver material extenso, estruturado, atualizado e autorizado para redistribuição.

**Prompt de correção:**

~~~text
Avalie se o site realmente precisa de /llms-full.txt.
Se for aplicável, publique conteúdo ampliado e estruturado, com links para fontes
canônicas, sem copiar conteúdo privado, obsoleto ou protegido sem autorização.
Referencie o arquivo em /llms.txt e mantenha sincronização com a fonte editorial.
Se a manutenção não for viável, não publique um arquivo vazio.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/llms-full-txt/SKILL.md

### 4.9 Search for Agents — busca de site

**Quando aplicar:** sites com conteúdo suficiente para justificar busca global e um índice que possa ser mantido. O check é informativo e não altera o nível/score principal.

**Implementação:** GET /.well-known/search?q={query}, resposta relevante em Markdown, Content-Type text/markdown, Accept-Query e/ou heading inicial # Search results for: "<query>". Retornar status claro durante indisponibilidade; por exemplo, 503 com Retry-After, não HTML genérico. Anunciar em meta tags HTML agent:instructions, agent:endpoint, agent:method e agent:documentation; replicar bloco agent no front matter das respostas Markdown.

**Prompt de correção:**

~~~text
Avalie se o site tem conteúdo público suficiente e um mecanismo de indexação sustentável
para oferecer busca a agentes.
Se aplicável, implemente GET /.well-known/search?q={query} com busca real sobre o conteúdo
público, resultados Markdown, links canônicos e fontes identificáveis.
Inclua Content-Type text/markdown, Accept-Query e/ou o heading exigido pela skill.
Anuncie endpoint, método, instruções e documentação no HTML e no front matter Markdown.
Respeite WAF, robots, privacidade, rate limits e estados de erro.
Não devolva uma lista estática inventada nem conteúdo privado.
~~~

**Alternativa Cloudflare:** Search for Agents provisiona AI Search, índice e endpoint automaticamente; está em beta e o uso está sujeito a preços/limites de ingestão, armazenamento e consultas. Não ativar sem estimar custo e verificar se existe cota gratuita adequada.

**Validação:** consulta com termos existentes, termos sem resultado, texto longo, caracteres especiais, erros e rate limits; conferir as duas formas de descoberta.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/search-for-agents/SKILL.md  
**Documentação:** https://developers.cloudflare.com/ai-search/how-to/search-for-agents/

### 4.10 Agent Skills Discovery Index

**Quando aplicar:** quando o projeto tiver skills públicas reais que possam ser descobertas e usadas por agentes.

**Implementação:** /.well-known/agent-skills/index.json, application/json, schema v0.2.0, array skills. Cada entrada precisa de name, type (skill-md ou archive), description, URL e digest SHA-256 do artefato.

**Prompt de correção:**

~~~text
Inventarie somente skills públicas existentes, versionadas e utilizáveis.
Publique /.well-known/agent-skills/index.json usando o schema oficial 0.2.0.
Cada entrada deve ter identificador, tipo correto, descrição clara, URL acessível e
digest SHA-256 calculado sobre os bytes exatos do artefato.
Não liste skills privadas, skills não instaladas, MCPs não conectados ou capacidades
que sejam apenas ideias.
Crie validação automática do schema, HTTP status, Content-Type, front matter e digest.
~~~

**Validação:** JSON válido, $schema correto, cada artefato 200, Content-Type apropriado, digest refeito e igual ao indexado.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/agent-skills/SKILL.md  
**Schema:** https://schemas.agentskills.io/discovery/0.2.0/schema.json  
**RFC:** https://github.com/cloudflare/agent-skills-discovery-rfc

### 4.11 DNS-AID — descoberta no DNS

**Quando aplicar:** somente se o domínio realmente hospedar um endpoint de agente MCP/A2A ou um índice de agentes. Não publicar SVCB apontando para um servidor inexistente.

**Importante sobre a versão:** em 01/12/2026 o link anterior draft-mozleywilliams-dnsop-dnsaid redireciona para uma revisão nova publicada em 02/11/2026, com nome draft-mozleywilliams-dawn-dnsaid-00, que substitui a revisão anterior. Continua sendo Internet-Draft; não é RFC aprovado nem padrão final.

A convenção atual usa nomes como _index._agents.example.com e endpoints por protocolo. O draft atual descreve SVCB ServiceMode e parâmetros como alpn (transporte HTTP), proto (por exemplo mcp ou a2a), proto-ver, path/well-known e referências/digests de descritores conforme a especificação de descoberta comum. Use apenas parâmetros definidos/compatíveis; para parâmetros experimentais ainda não registrados, siga o uso de chaves numéricas keyNNNNN indicado pela skill. HTTPS RR pode ser utilizado para endpoints HTTPS conforme a especificação. TXT aparece como fallback quando o provedor DNS não consegue publicar/servir SVCB ou parâmetros.

**DNSSEC:** a skill Cloudflare recomenda assinar a zona de descoberta. O draft atual diz que DNS-AID pode ser publicado sem DNSSEC, mas as garantias de autenticidade dependem de caminho validado; consumidores SHOULD validar DNSSEC. Para descoberta autenticada, habilitar e testar DNSSEC é a opção recomendada.

**Prompt de correção:**

~~~text
Antes de publicar DNS-AID, confirme o DNS autoritativo e prove que há um endpoint MCP/A2A
ou índice de agentes realmente operacional.
Leia a revisão atual do draft DNS-AID, RFC 9460 e as skills oficiais.
Desenhe registros SVCB ServiceMode por serviço, com ALPN de transporte e parâmetros
de protocolo/versão/path/descriptor compatíveis com a revisão vigente.
Use _index._agents somente se houver índice público real; anuncie _mcp ou _a2a somente
para serviços que concluam handshake.
Não invente hostname, porta, ALPN, proto, caminho, digest nem TargetName.
Verifique se o DNS provider suporta SVCB/HTTPS e os parâmetros necessários.
Configure DNSSEC e valide cadeia de confiança em resolvers públicos quando possível.
Teste registros positivos, negativos, TTL, CNAME/AliasMode e DNSSEC.
Não altere a zona sem autorização explícita do proprietário.
~~~

**Validação:** DoH, consultas SVCB/HTTPS/TXT corretas, TargetName/porta/ALPN/proto reais, TTL e DNSSEC validado. Não confundir resposta DNS encontrada com endpoint funcional.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/dns-aid/SKILL.md  
**Draft atual (substitui o anterior):** https://datatracker.ietf.org/doc/draft-mozleywilliams-dawn-dnsaid/  
**RFC SVCB/HTTPS:** https://www.rfc-editor.org/rfc/rfc9460

### 4.12 Web Bot Auth — assinatura das requisições que o site envia

**Quando aplicar:** quando a organização opera bots/agentes próprios que enviam requisições HTTP a outros sites e precisa provar criptograficamente sua identidade. Não é requisito para simplesmente receber visitas de crawlers. A skill scan-site atual inclui Web Bot Auth entre os três critérios avançados considerados no nível 5; em um scan específico, preserve o status/evidência retornado (inclusive neutral ou não verificado) em vez de presumir pontuação.

**Implementação:** publicar JWKS em /.well-known/http-message-signatures-directory com chave pública verificável e assinar as requisições do bot/agent, incluindo Signature-Agent e Signature-Input conforme a especificação vigente.

**Prompt de correção:**

~~~text
Confirme primeiro se este site opera bots ou agentes que enviam requisições a terceiros.
Se não opera, classifique Web Bot Auth como N/A/informativo e não publique chaves sem uso.
Se opera, implemente ciclo de vida das chaves, publicação JWKS, assinatura HTTP e rotação.
Nunca exponha chave privada. Teste assinatura válida, assinatura inválida, chave expirada
e rotação em ambiente controlado.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/web-bot-auth/SKILL.md  
**IETF WG:** https://datatracker.ietf.org/wg/webbotauth/about/  
**Cloudflare:** https://developers.cloudflare.com/bots/reference/bot-verification/web-bot-auth/

### 4.13 API Catalog — catálogo de APIs públicas

**Quando aplicar:** apenas quando há APIs públicas reais para descoberta automatizada.

**Implementação:** /.well-known/api-catalog com Content-Type application/linkset+json; Linkset com array linkset. Cada entrada contém anchor e links service-desc (OpenAPI), service-doc e opcionalmente status.

**Prompt de correção:**

~~~text
Inventarie as APIs públicas e operacionais deste projeto.
Se nenhuma API pública existir, marque N/A e não crie um catálogo fictício.
Se houver API, publique /.well-known/api-catalog em Linkset application/linkset+json,
com anchor por API, service-desc para OpenAPI, service-doc para documentação e status
quando houver health endpoint real.
Adicione relações Link corretas na homepage. Verifique destinos, media types, versões
e health sem expor rotas internas, tokens ou dados de clientes.
~~~

**Validação:** GET /.well-known/api-catalog, MIME application/linkset+json, parse Linkset, anchors e URLs de destino, OpenAPI válido e endpoints publicamente acessíveis.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/api-catalog/SKILL.md  
**RFC:** https://www.rfc-editor.org/rfc/rfc9727  
**Linkset:** https://www.rfc-editor.org/rfc/rfc9264

### 4.14 OAuth/OIDC Discovery — servidor de autorização

**Quando aplicar:** quando APIs protegidas usam OAuth 2.0 ou OpenID Connect com servidor de autorização real.

**Implementação:** OIDC em /.well-known/openid-configuration ou OAuth AS Metadata em /.well-known/oauth-authorization-server. Informar issuer, authorization_endpoint, token_endpoint, jwks_uri e grant_types_supported; listar também response_types_supported conforme aplicável.

**Prompt de correção:**

~~~text
Confirme se existem APIs protegidas e um Authorization Server OAuth/OIDC real.
Se não existe, marque N/A; não invente issuer, token endpoint, JWKS ou grant types.
Se existe, publique o documento de discovery compatível com o protocolo usado.
Valide issuer exato, endpoints HTTPS, JWKS, grants e response types contra o servidor
real. Faça testes de metadata sem emitir tokens nem criar usuários.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/oauth-discovery/SKILL.md  
**OIDC:** http://openid.net/specs/openid-connect-discovery-1_0.html  
**RFC OAuth AS Metadata:** https://www.rfc-editor.org/rfc/rfc8414

### 4.15 OAuth Protected Resource Metadata

**Quando aplicar:** quando há um recurso/API protegida por OAuth e um Authorization Server real.

**Implementação:** /.well-known/oauth-protected-resource conforme RFC 9728; informar resource e authorization_servers, além de scopes_supported e bearer_methods_supported quando aplicáveis. Um 401 pode incluir WWW-Authenticate com resource_metadata.

**Prompt de correção:**

~~~text
Mapeie os recursos OAuth protegidos e seus Authorization Servers reais.
Publique OAuth Protected Resource Metadata por recurso com identificador canônico,
authorization_servers e scopes realmente aceitos.
Inclua bearer_methods_supported e WWW-Authenticate com resource_metadata quando
suportado. Confirme correspondência com issuer, scopes, audience e comportamento 401.
Não anuncie servidores ou escopos que não existam.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/oauth-protected-resource/SKILL.md  
**RFC:** https://www.rfc-editor.org/rfc/rfc9728

### 4.16 Auth.md — registro de agentes

**Quando aplicar:** APIs ou serviços que oferecem registro/provisionamento de agentes. Não usar em um site institucional sem fluxo de registro.

**Implementação:** /auth.md em Markdown com H1 contendo auth.md. Preferir PRM e metadados de Authorization Server reais. Se houver, bloco agent_auth com skill, register_uri e métodos de registro completos. Para autenticação sem OAuth, documentar público-alvo, endpoints, métodos e uso de credenciais.

**Prompt de correção:**

~~~text
Confirme se o serviço permite registrar ou provisionar agentes de forma documentada.
Se não permite, classifique N/A e não invente POST de registro.
Se permite, publique /auth.md com instruções completas, pré-requisitos, método,
endpoint, tipos de identidade/credencial e revogação/claim quando suportados.
Alinhe tudo ao PRM e ao Authorization Server. Não chame endpoints de registro durante
uma auditoria passiva: podem criar contas, emitir credenciais ou enviar e-mail.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/auth-md/SKILL.md  
**Referências:** https://workos.com/auth-md ; https://github.com/workos/auth.md

### 4.17 MCP Server Card

**Quando aplicar:** quando existe servidor MCP hospedado e funcional.

**Implementação:** /.well-known/mcp/server-card.json; incluir serverInfo com name/version, endpoint de transporte e capabilities reais (tools, resources, prompts). O SEP-2127 aparece como Final / Extensions Track; consultar a especificação e schema do repositório de extensão atual, não apenas o pull request original.

**Prompt de correção:**

~~~text
Confirme que existe servidor MCP remoto real e que aceita initialize, tools/list e
as chamadas anunciadas. Se não existe, não publique Server Card.
Se existe, publique a Server Card no caminho oficial, com nome, versão, endpoint HTTPS,
transporte e capabilities que correspondem exatamente ao servidor.
Teste handshake MCP, listagem, ferramentas read-only e schemas. Verifique auth,
rate limit, erros e saída estruturada; não anuncie ferramentas ainda não implementadas.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/mcp-server-card/SKILL.md  
**SEP-2127:** https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/seps/2127-mcp-server-cards.md  
**Repositório de extensão/schema:** https://github.com/modelcontextprotocol/experimental-ext-server-card

### 4.18 A2A Agent Card

**Quando aplicar:** quando há agente servidor que conversa com outros agentes pelo protocolo A2A.

**Implementação:** /.well-known/agent-card.json com name, version, description, supportedInterfaces, serviço/URL e protocolo de transporte, capabilities e skills reais.

**Prompt de correção:**

~~~text
Confirme que o sistema implementa um agente servidor A2A de verdade.
Se é apenas um site informativo, N/A.
Se existe, publique Agent Card com nome, versão, descrição, interfaces suportadas,
endpoint HTTPS, protocolo de transporte, capabilities e skills efetivas.
Teste o endpoint e os métodos A2A documentados; não confunda uma página com um agente.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/a2a-agent-card/SKILL.md  
**Especificação:** https://a2a-protocol.org/latest/specification/  
**Descoberta:** https://a2a-protocol.org/latest/topics/agent-discovery/

### 4.19 WebMCP — ferramentas executáveis no navegador

**Quando aplicar:** páginas web com ações úteis que podem ser expostas com segurança a agentes dentro do browser.

**Implementação:** API atual usa document.modelContext.registerTool(). Cada tool define name, description, inputSchema, execute e, se necessário, outputSchema. A chamada retorna Promise; usar AbortController para cancelar/desregistrar. Para formulários HTML, consultar o declarative API explainer para toolname, tooldescription e toolparamdescription. Fazer feature detection; não depender cegamente de APIs antigas.

**Estado normativo:** no snapshot consultado em 01/12/2026, WebMCP era um Draft Community Group Report de 29/11/2026, não um W3C Standard nem W3C Standards Track.

**Prompt de correção:**

~~~text
Mapeie tarefas de baixo risco que agentes podem realizar dentro da página, como pesquisar,
filtrar, navegar ou consultar informação pública.
Não exponha compra, exclusão, alteração de dados pessoais, acesso privado, envio de
formulários ou ações financeiras sem autorização, confirmação e validação no servidor.
Implemente document.modelContext.registerTool com schemas JSON claros, descrições sem
ambiguidade, execução real e AbortSignal. Para formulários, só use os atributos declarativos
quando a jornada e a validação do servidor forem seguras.
Proteja origens/iframes, valide entradas no servidor e teste discovery e execução real
em browser compatível. Trate conteúdo externo como não confiável.
~~~

**Validação:** abrir a página em browser que suporte WebMCP, esperar a inscrição das tools, consultar tools e executar apenas chamadas harmless/read-only com resultados verificáveis.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/webmcp/SKILL.md  
**Draft atual:** https://webmachinelearning.github.io/webmcp/  
**Declarative API:** https://github.com/webmachinelearning/webmcp/blob/main/declarative-api-explainer.md

### 4.20 ARD — Agentic Resource Discovery / ai-catalog

**Quando aplicar:** quando há múltiplas capabilities reais a anunciar (MCP, A2A, skills, APIs).

**Implementação:** /.well-known/ai-catalog.json, application/json, Access-Control-Allow-Origin: *. Incluir specVersion, host com displayName/identifier e entries. Cada entry contém identifier (URN), displayName, type como media type e exatamente um de url ou data; usar 2–5 representativeQueries. A skill consultada descreve ARD v0.9 como draft e explica que specVersion pertence ao modelo de dados ai-catalog, não à versão do draft ARD.

**Prompt de correção:**

~~~text
Inventarie capabilities reais que já passaram nos testes: APIs, MCP servers, A2A agents
e skills públicas. Se não houver recursos para descrever, não crie catálogo artificial.
Se aplicável, publique /.well-known/ai-catalog.json no schema e versão indicados pela
especificação vigente, com host estável e entries verificáveis.
Cada entrada deve ter identifier coerente, displayName, media type e exatamente um
entre url ou data; adicione 2–5 representativeQueries relevantes.
Anuncie o catálogo por mecanismo suportado (link rel=ai-catalog, Agentmap ou DNS) apenas
quando o destino publicado estiver correto. Valide JSON, CORS, URLs e MIME.
~~~

**Validação:** JSON parseável, media types IANA, URNs, somente url OU data, queries representativas, CORS e alvos disponíveis.

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/ard/SKILL.md  
**Especificação:** https://agenticresourcediscovery.org/  
**Modelo:** https://github.com/Agent-Card/ai-catalog

### 4.21 Personal Agent Protocol (Poppy)

**Quando aplicar:** opcional para descoberta website-only ou interfaces Poppy reais. O check é informativo e não altera o nível/score principal.

**Implementação website-only:** /.well-known/poppy.json com protocol_version "0.1", organization.name/domain e web: {}. O domain deve corresponder ao host solicitado ignorando www. Para agent/API/session support, auth.issuer e metadata RFC 8414 devem corresponder exatamente; endpoints e domínios adicionais conforme o protocolo.

**Prompt de correção:**

~~~text
Decida explicitamente se o site quer apenas declarar sua presença web ou se realmente
implementa sessões, APIs ou agentes no Personal Agent Protocol.
Para website-only, considere apenas a declaração web: {} se o proprietário quiser
participar. Não adicione auth quando não existe.
Para agent/API, publique somente interfaces operacionais e issuer RFC 8414 com domínio,
token/revocation e authorization/device endpoints compatíveis.
Valide domain-host, redirects HTTPS e correspondência exata de issuer.
Não confunda descoberta pública com sessão, login ou API funcional.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/personal-agent-protocol/SKILL.md  
**Especificação:** https://personalagentprotocol.org/docs/spec#3-discovery

### 4.22 x402 — pagamentos HTTP

**Quando aplicar:** APIs pagáveis com preço, carteira, facilitador e middleware de pagamento efetivo. Não aplicar a site de serviços que apenas recebe pedidos de orçamento.

**Implementação:** middleware x402 nas rotas protegidas, pacote apropriado ao framework, facilitator URL, wallet/address e HTTP 402 com PAYMENT-REQUIRED e fluxo de assinatura/pagamento compatível com a versão.

**Prompt de correção:**

~~~text
Só implemente x402 se houver endpoint digital que será vendido por HTTP e um modelo
de preço/pagamento aprovado.
Mapeie rotas, valores, currency, facilitator, wallet, risco de charge e política de reembolso.
Instale middleware oficial para o framework e proteja as rotas reais com HTTP 402.
Teste sandbox, pagamento válido, inválido, expirado e idempotência.
Não transforme formulário de orçamento em endpoint pagável nem exponha carteira sem aprovação.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/x402/SKILL.md  
**Docs:** https://x402.org ; https://docs.x402.org ; https://github.com/coinbase/x402

### 4.23 MPP — Machine Payment Protocol

**Quando aplicar:** APIs com operações pagáveis e metadados de pagamento por operação.

**Implementação:** OpenAPI em /openapi.json, extensões x-payment-info em operações pagáveis, com intent (charge/session), method (tempo, stripe, lightning, card), amount e, quando necessário, currency/description. Somente métodos implementados.

**Prompt de correção:**

~~~text
Confirme quais operações de API são efetivamente pagáveis.
Se não existir API/checkout, N/A.
Se existir, publique OpenAPI com x-payment-info em cada operação pagável, incluindo intent,
method e amount; currency e description quando aplicáveis.
Implemente o SDK/middleware real e teste challenge, autorização, sessão/cobrança, expiração
e erros. Não anuncie amount ou método de pagamento que o backend não aceite.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/mpp/SKILL.md  
**Docs:** https://mpp.dev ; https://paymentauth.org/draft-payment-discovery-00.txt

### 4.24 Universal Commerce Protocol (UCP)

**Quando aplicar:** comércio/checkout de conteúdo ou produtos que realmente implementa UCP.

**Implementação:** /.well-known/ucp com protocol_version, services, capabilities e endpoints; schemas e spec URLs devem ser acessíveis.

**Prompt de correção:**

~~~text
Verifique se há comércio, catálogo/checkout transacional e uma implementação UCP real.
Se for apenas site institucional ou de prestação de serviços sem checkout compatível, N/A.
Se houver UCP, publique /.well-known/ucp com protocol_version, services, capabilities e
endpoints implementados. Valide cada referência, schema e endpoint sem iniciar compras.
Não simule checkout para satisfazer scanner.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/ucp/SKILL.md  
**Especificação:** https://ucp.dev/specification/overview/

### 4.25 Agentic Commerce Protocol (ACP)

**Quando aplicar:** comércio agêntico que realmente implementa ACP.

**Implementação:** /.well-known/acp.json com protocol.name="acp", protocol.version, api_base_url absoluta, transports e capabilities.services não vazios.

**Prompt de correção:**

~~~text
Confirme se há API de comércio ACP operacional, catálogo e transações compatíveis.
Sem implementação comercial real, N/A.
Se houver, publique /.well-known/acp.json com protocol, versão, api_base_url, transports
e services suportados. Teste os endpoints e schemas em sandbox, sem finalizar pedidos.
Não anuncie serviços ou transports apenas planejados.
~~~

**Skill oficial:** https://isitagentready.com/.well-known/agent-skills/acp/SKILL.md  
**Docs:** https://agenticcommerce.dev ; https://github.com/agentic-commerce-protocol/agentic-commerce-protocol

## 5. Matriz de aplicabilidade por tipo de site

| Tipo de site | Normalmente prioritário | Condicional | Normalmente N/A |
|---|---|---|---|
| Institucional/serviços | robots, regras de bots, Content Signals, sitemap, Link headers, Markdown | Agent Skills, Search for Agents, WebMCP, Poppy website-only | x402, MPP, UCP, ACP; OAuth se não há API protegida; MCP/A2A sem agente |
| Conteúdo/editorial | núcleo acima, Markdown, llms.txt e busca | Agent Skills, Search for Agents, ARD se houver integrações | OAuth, API Catalog, pagamentos agênticos sem produto/checkout |
| SaaS/app | núcleo, Markdown/docs, API Catalog, OAuth/PRM | MCP, Agent Skills, WebMCP, A2A, ARD, Web Bot Auth | Protocolos de commerce sem fluxo pagável |
| API/documentação | robots, sitemap, OpenAPI, API Catalog, OAuth/PRM | MCP, A2A, ARD, Agent Skills, Web Bot Auth | UCP/ACP/x402 sem compra/pagamento |
| E-commerce/marketplace | núcleo, catálogo/feeds, APIs e autenticação real | ACP, UCP, x402, MPP, WebMCP, MCP | Protocolos não implementados no backend |

N/A deve conter justificativa. “Não executado” é NOT_CHECKED, não N/A nem PASS.

## 6. Validação por camada

### HTTP e conteúdo
- Homepage retorna 200 e canonical correto.
- robots.txt retorna 200 text/plain; sitemap retorna 200 XML.
- Link headers inspecionados na resposta HTTP, não apenas no HTML.
- Accept: text/markdown retorna Markdown verdadeiro; HTML continua padrão.
- .well-known retorna o JSON/Markdown correto e não a página HTML fallback da SPA nem uma página genérica de erro.
- Content-Type, redirects, Vary, cache e CORS são adequados ao protocolo.

### Integridade de artefatos
- Fazer digest SHA-256 dos bytes servidos e comparar com o índice.
- Validar schema e campos obrigatórios.
- Confirmar permissões e Content-Type na hospedagem.
- Não adicionar CORS indiscriminadamente: só se houver consumidor cross-origin que precise dele.

### DNS
- Confirmar nameservers autoritativos antes de editar.
- Consultar SVCB/HTTPS e TXT fallback via DNS-over-HTTPS.
- Conferir TargetName, ALPN, proto, versão, path, porta, descriptor e digest.
- Validar DNSSEC com resolvers validadores; verificar DS e cadeia DNSSEC.
- Considerar TTL/cache e aguardar propagação antes da reauditoria.
- Não anunciar endpoints que não aceitam a conexão anunciada.

### OAuth/API/MCP/A2A
- API Catalog deve apontar para OpenAPI e documentação reais.
- OAuth issuer deve ser idêntico em todos os metadados.
- PRM deve apontar para authorization_servers reais.
- MCP: initialize, tools/list e uma chamada read-only segura.
- A2A: Agent Card e endpoint/transport funcionando.
- Server Card só depois do handshake MCP verificado.

### WebMCP
- Testar em browser compatível; inspeção de HTML não prova execução.
- Confirmar registro, toolchange, getTools e execução harmless.
- Testar schema inválido, abort/unregister, permissões e origens.
- Não usar ferramenta de teste para comprar, excluir, enviar dados ou alterar conta.

### Pós-deploy
- Repetir o teste na URL real e no host real.
- Conferir cada endpoint, Content-Type, Link, robots, DNS e digest.
- Fazer uma captura externa independente quando possível.
- Não confiar apenas em build verde ou em arquivo presente no GitHub.

## 7. Aprendizados práticos do Guardian — manter como regressão evitável

1. O header Link deve ser testado com HTTP real. Um arquivo .htaccess correto no GitHub não garante que a hospedagem o aplicou.
2. Preservar múltiplos Link headers. Não sobrescrever sitemap ao adicionar describedby/service-doc.
3. O deploy do Guardian apresentou HTTP 500 depois de uma alteração .htaccess com bloco FilesMatch/CORS; a remoção do bloco e a configuração simples com diretivas Header independentes restauraram HTTP 200. Não repetir bloco CORS sem necessidade; validar sintaxe Apache e hospedagem.
4. No Guardian, robots.txt, homepage, index JSON e SKILL.md tiveram HTTP 200 depois da correção. Essa evidência pertence ao Guardian e não vira garantia para outros projetos.
5. O digest da Agent Skill deve corresponder aos bytes exatos servidos; newline, encoding ou transformação de conteúdo alteram o hash.
6. Search for Agents, Poppy e outras verificações informativas não devem ser apresentadas como pontos do nível principal.
7. Um site não precisa implementar todos os protocolos da lista. O Guardian, por exemplo, não deve anunciar MCP/A2A/OAuth/API/commerce até que os serviços correspondentes estejam funcionando.

## 8. Fontes oficiais para revalidação

**Índice completo de recipes:** https://isitagentready.com/.well-known/agent-skills/index.json  
**Skill scan-site:** https://isitagentready.com/.well-known/agent-skills/scan-site/SKILL.md

**Cloudflare Search for Agents:** https://developers.cloudflare.com/ai-search/how-to/search-for-agents/  
**Cloudflare Markdown for Agents:** https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/  
**Cloudflare AI Crawl Control:** https://developers.cloudflare.com/ai-crawl-control/

**Standards:** RFC 9309, RFC 8288, RFC 9460, RFC 9727, RFC 9728, RFC 8414, RFC 9264.  
**Drafts/specs emergentes:** DNS-AID, WebMCP, ARD, Poppy, MPP, ACP e UCP — verificar versão, status e mudanças antes de cada implementação.

**Regra de manutenção:** revisar este documento quando o índice oficial mudar, quando uma skill mudar de digest, quando um draft virar RFC/standard ou quando um endpoint/schema mudar. A data do snapshot não substitui a consulta à fonte atual.
