# Referência cruzada — auditorias GEO e Agent Readiness

**Snapshot de documentação verificado em 30/11/2026.** Antes de cada execução, confirme URLs, releases, parâmetros, custos e limites nas fontes oficiais.

## Matriz dos quatro provedores

| Provedor | Interface real | Escopo divulgado | Limitações importantes |
|---|---|---|---|
| Cloudflare Is It Agent Ready | MCP Streamable HTTP `https://isitagentready.com/mcp`; API POST `https://isitagentready.com/api/scan` | 24 padrões, nível 0–5, status por check e instruções de correção. Quatro dimensões pontuadas; comércio é verificado à parte. | O endpoint `/.well-known/mcp.json` é descoberta, não o endpoint de conexão. Não converter Level em percentagem. |
| Website AI Score | UI pública em `https://www.websiteaiscore.com/` | 61 itens: 16 site-wide, 36 page-level e 9 de julgamento editorial por modelo. | Uma página e checks básicos no caminho gratuito sem conta. Os 9 itens de julgamento são pagos; não presumir MCP/API pública. |
| Convertlyft Agent Readiness | UI `https://convertlyft.com/agent-readiness`; MCP read-only `https://mcp.convertlyft.com/mcp?read_only=true` | Até 16 páginas no scan público; catálogo com 103 critérios e seus estados, incluindo os não executados. | Scan público sem browser classifica L0–L3. L4/WebMCP ativo no Chrome requer crawl autenticado com navegador. O MCP não chama ferramentas do site auditado nem envia formulários. |
| Geeks Accelerator | CLI npm `readiness-audit`; repositório `https://github.com/geeks-accelerator/agent-and-search-readiness` | Scorecard Required / Recommended / Next para descoberta, busca, APIs, MCP, skills e A2A. Aproximadamente 30 checks no CLI atual. | O pacote correto é `readiness-audit`, não `@geeks-accelerator/agent-and-search-readiness`. Read-only, sem conta/API key; verificar versão e Node `engines`. |

## Endpoints e comandos verificados

### Cloudflare

MCP remoto:
```text
https://isitagentready.com/mcp
```

Arquivo de descoberta e índice de recipes:
```text
https://isitagentready.com/.well-known/mcp.json
https://isitagentready.com/.well-known/agent-skills/index.json
```

A skill oficial `scan-site` documenta `scan_site(url)` e a alternativa POST:
```bash
curl -sS https://isitagentready.com/api/scan \
  -H 'content-type: application/json' \
  -d '{"url":"https://example.com","format":"agent"}'
```

O formato `agent` devolve Markdown com instruções de correção; `json` devolve os estados estruturados. A API não deve ser confundida com o endpoint MCP.

### Website AI Score

UI:
```text
https://www.websiteaiscore.com/
https://websiteaiscore.com/scoring
https://websiteaiscore.com/how-it-works
```

O rubric publica penalidades de 15/8/4/2 pontos por severidade. O score 0–100 é próprio do produto; não representa citação, posição ou visibilidade de cada modelo.

### Convertlyft

MCP read-only:
```text
https://mcp.convertlyft.com/mcp?read_only=true
```

UI:
```text
https://convertlyft.com/agent-readiness
https://convertlyft.com/webmcp
```

O MCP tem alguns recursos de scan público sem login. Depois de conectar, sempre execute `tools/list` e escolha a ferramenta pelo nome/descrição realmente anunciados. Não deduza nomes de ferramentas a partir deste documento.

### Geeks Accelerator

Comando:
```bash
npx readiness-audit@2 example.com --json
```

O snapshot consultado é v2.9.0 (19/11/2026). A documentação exige Node 22.23.4, 24.22.1 ou 26.12.1, ou releases de segurança posteriores das mesmas linhas. Verificar o pacote antes de executar:
```text
https://www.npmjs.com/package/readiness-audit
https://github.com/geeks-accelerator/agent-and-search-readiness
```

Opções documentadas incluem `--base <url>` para preview/local e `--compare <arquivo>` para comparar relatórios. Preferir pin de major para receber correções sem adotar falhas novas de uma major futura.

## Biblioteca padrão de correções Cloudflare

Os prompts completos em PT-BR, com requisitos, aplicabilidade, pré-condições e validação de cada recipe do índice oficial, estão em [`cloudflare-agent-readiness-fix-recipes.md`](cloudflare-agent-readiness-fix-recipes.md). Consultar essa biblioteca sempre que uma correção partir de finding do Cloudflare Is It Agent Ready. O índice oficial e as SKILL.md individuais continuam sendo a fonte mais atual e prevalecem sobre este snapshot.

## Crosswalk por tema

| Tema normalizado | Cloudflare | Website AI Score | Convertlyft | Geeks Accelerator |
|---|---|---|---|---|
| Crawl / robots / acesso de bots | robots e Content Signals | crawler access e robots | robots por agente e respostas reais | regras AI crawler em robots |
| Sitemap / descoberta | sitemap e Link headers | sitemap freshness | sitemap e well-known | sitemap e discovery files |
| Markdown para agentes | Accept: text/markdown | extração sem JS / HTML inicial | Markdown de página | conteúdo para agentes e llms.txt |
| llms.txt | Não é requisito padrão universal da pontuação | site-wide check | check específico | discovery check |
| Renderização e HTML | leitura do conteúdo | CSR, extração, estrutura e proporção texto/código | HTML sem browser; Chrome crawl em outro nível | páginas estáticas/templates e busca |
| Schema / entidades / confiança | capacidades conforme padrões verificados | Organization, WebSite, Article, Product, FAQ e autor linked | structured data e labels | schema e search readiness quando aplicável |
| Protocolos | Agent Skills, API Catalog, OAuth discovery, MCP Server Card, WebMCP | não tratar como principal alvo de pontuação | catálogo MCP/A2A, WebMCP HTML e card | OpenAPI, MCP, skills, A2A |
| Comércio agêntico | x402/UCP/ACP informativos, fora do score principal | termos/atributos de produto e oferta quando aplicáveis | dados estruturados de produto e tarefas | API/checkout conforme padrão e aplicação |

## Como resolver divergências

- Um crawler que não executou JavaScript e outro que abriu Chrome medem superfícies diferentes. Não registrar isso como contradição.
- "MCP descoberto" não significa handshake, autenticação ou chamada de ferramenta bem-sucedida.
- "WebMCP declarado no HTML" não significa que o navegador carregou e expôs as ferramentas.
- "Schema JSON-LD válido" não garante que os fatos sejam verdadeiros nem que a entidade esteja ligada corretamente.
- Ausência de `llms.txt` não deve virar bloqueio automático. Priorize sinais de acesso real e consumidores comprovados.
- Se uma ferramenta chama um critério de required e outra o classifica como recommended, preserve as duas classificações. A prioridade do projeto usa impacto, aplicabilidade e evidência, não o rótulo isolado do scanner.

## Referências oficiais

- Cloudflare Blog — Agent Readiness: https://blog.cloudflare.com/agent-readiness/
- Cloudflare scan-site skill: https://isitagentready.com/.well-known/agent-skills/scan-site/SKILL.md
- Cloudflare Agent Skills index: https://isitagentready.com/.well-known/agent-skills/index.json
- Website AI Score — rubric: https://websiteaiscore.com/scoring
- Website AI Score — how it works: https://websiteaiscore.com/how-it-works
- Convertlyft — Agent Readiness: https://convertlyft.com/agent-readiness
- Convertlyft — MCP setup/docs: https://convertlyft.com/developers
- Geeks Accelerator — Standard and CLI: https://github.com/geeks-accelerator/agent-and-search-readiness
