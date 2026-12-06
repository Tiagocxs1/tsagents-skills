# Website Build — Quality Gates and Acceptance Criteria

Os gates são verificações cumulativas. Um site só pode avançar quando os bloqueios críticos da etapa anterior forem resolvidos ou formalmente aceitos como risco pelo responsável. Não somar métricas que medem coisas diferentes.

## Estados padronizados

- `PASS`: evidência observada e critério atendido.
- `PARTIAL`: parte do escopo foi verificada, com lacunas explícitas.
- `FAIL`: critério obrigatório não atendido; bloqueia avanço.
- `NOT_VERIFIED`: ferramenta, acesso, ambiente, dado ou permissão indisponível.
- `N/A`: critério não se aplica ao perfil do site, com justificativa.

Nunca converter `NOT_VERIFIED` ou `PARTIAL` em `PASS`. Cada finding contém evidência, impacto, responsável, correção e reteste.

## Ciclo de remediação obrigatório

Toda auditoria executada deve resultar em trabalho de correção, não apenas em diagnóstico. A equipe/agente deve:
1. validar os achados e descartar falsos positivos apenas com evidência;
2. registrar cada finding com severidade, impacto, evidência, escopo e responsável;
3. corrigir na branch/ambiente autorizado todos os defeitos confirmados e as não conformidades aplicáveis, inclusive as de severidade média/baixa;
4. adicionar ou ajustar testes para evitar recorrência quando houver teste automatizável;
5. executar testes direcionados e regressões após a correção;
6. repetir a auditoria com condições equivalentes e registrar resultado, data e commit;
7. manter aberto apenas o que estiver bloqueado, fora do escopo, exigir aprovação/acesso externo ou tiver risco formalmente aceito.

Crítico/alto é bloqueador de lançamento até correção e reteste ou exceção formal aprovada pelo responsável competente. Achados médios/baixos também devem ser corrigidos quando confirmados, pertinentes ao escopo e seguros; não podem ser omitidos por serem de menor severidade. Uma recomendação deve ser avaliada e receber decisão fundamentada. Um falso positivo exige evidência. Uma limitação ou bloqueio exige motivo, impacto, mitigação, responsável e próximo passo.

**Critério de fechamento:** nenhum finding pode desaparecer da trilha. Cada um termina como FIXED_RETESTED, FALSE_POSITIVE_EVIDENCED, NOT_APPLICABLE_JUSTIFIED ou OPEN_BLOCKED (com justificativa). OPEN_BLOCKED não é correção nem aprovação. Pendências não críticas só podem ser adiadas com aceite explícito do proprietário/responsável e plano/mitigação documentados. NOT_VERIFIED e PARTIAL nunca equivalem a aprovação.

Não executar deploy, alteração de DNS ou teste ativo em produção como forma de corrigir ou verificar, sem autorização específica. Trabalhar em branch/PR e staging autorizado sempre que possível.

## Matriz de gates

| Gate | Domínio | Evidência mínima | Bloqueio típico |
|---|---|---|---|
| G0 | Briefing e autorização | Project Brief, origem, fatos, permissões e lacunas | Objetivo principal, conteúdo sensível ou autorização de uso desconhecidos |
| G1 | Reconhecimento | Stack, branch/commit, páginas, deploy, integrações e baseline | Stack não entendida; URLs/dados existentes em risco |
| G2 | Pesquisa e posicionamento | Creative Brief, evidências do público, 3–7 concorrentes/alternativas, matriz de diferenciação e claims | Público/objetivo indefinidos; diferenciais sem prova; pesquisa alegada sem ter sido feita |
| G3 | Estratégia e arquitetura | Sitemap, matriz página × público × intenção × CTA × prova, jornada e redirects | Página sem tarefa/intenção própria; jornada sem saída; páginas locais/editoriais sem valor distinto |
| G4 | Marca e direção | Brand Strategy Snapshot, sistema verbal, Reference Log, tokens, conceito, assets/licenças e direção mobile | Identidade/claims incorretos; referências sem inspeção; assets sem autorização; solução genérica sem racional |
| G5 | UX, prototipação e acessibilidade | Jornadas, duas direções comparadas em projetos Padrão/Avançado, protótipo dos fluxos críticos, teclado/foco/contraste/estados responsivos | Fluxo principal inacessível; conceito não comunica oferta; protótipo crítico não validado; CTA/inputs inutilizáveis |
| G6 | Arquitetura | Stack, dados, runtime, segurança, custo, deploy e rollback | Segredo client-side, dependência paga não autorizada, sem rollback |
| G7 | Conteúdo e direção de assets | Content brief/copy deck, claims rastreáveis, provas, microcopy, asset register/licenças e alt validado após render | Fato/depoimento inventado; copy genérica; claim sem prova; imagem sem origem; texto incompatível com layout |
| G8 | Código | Build, lint/typecheck/testes aplicáveis, branch e revisão; guias Modern Web Guidance consultados para decisões relevantes de plataforma | Build quebrado, segredos em Git, fluxo crítico sem teste ou uso de API incompatível sem fallback |
| G9 | Performance | Lighthouse/CrUX disponíveis, imagem, fontes, scripts, CWV, mobile e inspeção de runtime/trace quando disponível | Regressão grave, CLS persistente, carregamento que impede uso |
| G10 | Segurança e privacidade | Threat/risk review, secrets, access control, logs, dados e testes | Falha de autenticação/autorização, exposição de dados ou segredo |
| G11 | SEO e AI readiness | Indexabilidade, conteúdo, schema, links, crawl e evidências de cada auditor | Página bloqueada, canonical/robots incorretos, schema falso |
| G12 | QA | Playwright, inspeção visual, Chrome DevTools em navegador real quando disponível, WCAG manual/automático, crawler e logs | Erro crítico, fluxo crítico não exercitado ou resultado visual não inspecionado |
| G13 | Aceite | Aprovação de conteúdo, materiais, comportamento e pendências | Cliente/proprietário ainda não confirmou informação crítica |
| G14 | Lançamento | Autorização, backup, deploy, smoke tests e rollback | Sem autorização ou sem validação da URL publicada |
| G15 | Operação | Responsáveis, observabilidade, Search Console/GA4 e cadência | Sem responsável ou sem rotina para dados que o site coleta |

## Critérios técnicos orientativos

### Modern Web platform e navegador real

- Consultar os guias Modern Web Guidance relevantes para APIs, CSS, HTML, JavaScript e comportamentos que influenciem compatibilidade, acessibilidade ou performance.
- Em modernizações amplas, usar `legacy-scan` somente com verificação contextual de cada finding; a cobertura parcial do scanner não permite aprovar a modernidade do projeto por si só.
- Exercitar rotas e interações críticas em Chrome DevTools for agents quando a integração segura estiver disponível; registrar browser, viewport, ambiente e evidências.
- Se DevTools não estiver instalado/conectado ou não puder ser usado com segurança, registrar `NOT_VERIFIED` para essa verificação e usar Playwright/Lighthouse ou outra alternativa adequada; não transformar ausência de execução em PASS.
- Toda falha confirmada deve seguir o ciclo de remediação obrigatório: corrigir, testar e reauditar.

### Performance

Medir mobile e desktop e guardar versão do browser, Lighthouse, URL e ambiente. Quando houver dados de campo CrUX/Search Console, avaliar o percentil 75. Referências de "good" Core Web Vitals:
- LCP até 2,5 s;
- INP até 200 ms;
- CLS até 0,1.

Lighthouse é uma medição de laboratório, não substitui dados de campo. Não prometer estes resultados em todos os dispositivos/rede nem inferir ranking diretamente de um score Lighthouse.

### Acessibilidade e UX

- Navegação por teclado e foco visível;
- semântica e landmarks corretos;
- labels persistentes, mensagens de erro acionáveis e estados de loading;
- contraste WCAG AA como baseline;
- texto legível/zoom suportado, alvos de toque confortáveis;
- dialogs/focus management corretos;
- mobile sem overflow horizontal involuntário;
- `prefers-reduced-motion` respeitado;
- verificar com ferramenta automática e inspeção manual. Score automático não é certificado WCAG.

### SEO e conteúdo

- status HTTP, canonical, redirects, sitemap, robots, hreflang e indexabilidade;
- title/description/H1/headings e links;
- páginas sem duplicidade ou conteúdo em massa sem valor;
- imagens reais/licenciadas, dimensões, alt e formatos;
- schema correto para conteúdo visível e facts verificáveis;
- HTML principal acessível e renderização testada;
- fontes, autor, revisor, datas e política editorial quando aplicável;
- Search Console e GA4 validados separadamente.

### Segurança e privacidade

### Segurança por perfil: Website / SaaS / AI-powered SaaS

Consultar `saas-and-ai-security.md`; selecionar perfil e profundidade antes de implementar.

- **Website:** segredo ausente do cliente/Git/logs; autenticação/admin protegidos; entradas validadas no servidor; uploads restritos; headers/TLS revisados; dependências e CI avaliados; privacidade e formulários revisados.
- **SaaS:** além dos controles aplicáveis de Website, autorização server-side por função e objeto; tenant context derivado de identidade/membership verificada; RLS e escopo de banco/API/storage/cache/jobs/exports; testes negativos com tenants sintéticos A e B.
- **AI-powered SaaS:** além dos controles SaaS aplicáveis, conteúdo recuperado tratado como não confiável; ACL aplicada antes do retrieval; ferramentas com allowlist e autorização independente; ações sensíveis com confirmação humana; saídas validadas; limites de chamadas/tokens/custo/tempo; testes adversariais em ambiente isolado.
- Testar revogação de acesso, sessão, webhooks, filas e caminhos alternativos, não apenas a tela principal.
- Guardar threat model, evidências, findings, correções e retestes em local privado.
- Quando houver API/área autenticada, executar regressões HTTP em staging com o runner reutilizável, manifesto allowlisted, credenciais sintéticas em secret e aprovação manual explícita; anexar relatório sem tokens.
- Usar PASS/PARTIAL/FAIL/NOT_VERIFIED/N/A; ausência de teste não é PASS.

**Bloqueios:** cross-tenant leakage, IDOR, bypass de autorização, segredo exposto, takeover, execução arbitrária, ação não autorizada de agente ou exfiltração bloqueiam lançamento. Achados críticos/altos exigem correção e reteste ou exceção formal aprovada por responsável humano.

- nenhum segredo em Git/browser/log/fixture;
- autenticação e autorização server-side, por recurso/tenant quando aplicável;
- entradas validadas, saída escapada, CSRF/XSS/SSRF conforme arquitetura;
- cookies/consentimento e analytics minimizados;
- rate limiting e proteção anti-spam em endpoints públicos;
- dependências/lockfile e workflows revisados;
- backup/restore e rollback definidos;
- testar acesso negado para usuário sem permissão;
- auditoria de código Cloudflare exige os controles de sandbox descritos pela própria skill; se não houver sandbox, não executar alvo.

### Auditorias que nunca devem ser confundidas

| Ferramenta | Mede | Não comprova |
|---|---|---|
| Lighthouse | Métricas de laboratório, acessibilidade automatizada, boas práticas e SEO técnico numa amostra | Segurança, CWV de campo, qualidade editorial ou ranking |
| SiteOne | Crawl de páginas, links, metadados e sinais técnicos; escala própria | Métricas de laboratório/field ou ranking |
| Cloudflare Is It Agent Ready | Padrões declarados de agent-readiness | Segurança total ou citação por IA |
| Website AI Score | Checks próprios por site/página e avaliações disponíveis | Uma escala comparável às demais ou sucesso futuro |
| Convertlyft | Critérios próprios de readiness; execução depende do nível/crawler | Ferramentas de site realmente executáveis em todos os níveis |
| Geeks Accelerator | Scorecard próprio Required/Recommended/Next | Equivalência com outros scores |
| Cloudflare Security Audit skill | Revisão source-first do código em limites de confiança | Postura da zone/WAF ou ausência universal de vulnerabilidades |
| Search Console | Dados de busca e relatórios de performance disponíveis à propriedade | Garantia de indexação, ranking ou tráfego futuro |
| GA4 | Eventos/sessões/conversões efetivamente coletados | Aquisição orgânica completa ou Search Console |

## Relatório de aceite

Usar um resumo assim por release:

```yaml
release:
  project: ""
  commit: ""
  environment: "preview | staging | production"
  gates:
    G0: "PASS | PARTIAL | FAIL | NOT_VERIFIED | N/A"
    G1: "..."
    G2: "..."
    G3: "..."
    G4: "..."
    G5: "..."
    G6: "..."
    G7: "..."
    G8: "..."
    G9: "..."
    G10: "..."
    G11: "..."
    G12: "..."
    G13: "..."
    G14: "..."
    G15: "..."
  blockers: []
  accepted_risks: []
  not_verified: []
  evidence_urls: []
  approved_by: ""
  deployed_at: ""
```

O relatório deve dizer exatamente o que foi testado, onde, em qual commit e quando. Não usar "site 100% otimizado", "100% seguro" ou "garantido para IA".


## Gate criativo — evidências obrigatórias

Os gates G2–G7 devem ser avaliados também pela qualidade da criação, não apenas pela presença de arquivos.

### Pesquisa e estratégia
- [ ] Creative Brief define problema, público, oferta, CTA, métrica e restrições.
- [ ] Fatos, hipóteses e recomendações estão separados.
- [ ] Pesquisa primária foi realizada ou sua ausência foi declarada.
- [ ] Concorrentes/alternativas foram inspecionados em URLs reais; nenhuma métrica de performance foi inferida pela aparência.
- [ ] Diferenciais e claims têm evidências rastreáveis.
- [ ] Sistema verbal define promessa, mensagens, tom e vocabulário.

### Arquitetura e UX
- [ ] Cada página tem público, intenção, conteúdo próprio, prova e CTA.
- [ ] Sitemap, jornada principal, rotas alternativas e links internos estão definidos.
- [ ] Conteúdo não está organizado apenas pelo organograma interno.
- [ ] Fluxos críticos incluem loading, vazio, erro, sucesso, permissão negada e recuperação quando aplicável.
- [ ] Em projetos Padrão/Avançado, pelo menos duas direções criativas compactas foram comparadas; a decisão tem justificativa estratégica.
- [ ] Protótipo cobre os fluxos críticos e os breakpoints necessários; testes com usuários são identificados como reais ou não realizados.

### Direção visual, conteúdo e assets
- [ ] Reference Log registra inspeção real, URL, data, seção, princípio adaptável e o que não copiar.
- [ ] A linguagem visual é distinta da identidade de outros clientes e dos concorrentes.
- [ ] A copy está integrada ao layout e foi revisada com conteúdo de comprimento realista.
- [ ] Promessas, números, depoimentos, certificações e casos têm fonte/autorização.
- [ ] Assets têm origem, licença, consentimento, crop e uso definidos.
- [ ] Stock ou imagem gerada não é apresentada como evidência de pessoa, produto, equipe ou instalação real.
- [ ] O alt text final descreve o asset efetivamente renderizado.

### Acabamento
- [ ] Revisão inclui todas as páginas, não apenas a homepage.
- [ ] Composição, tipografia, grid, ritmo, imagens, transições e CTAs foram inspecionados.
- [ ] Desktop, tablet, mobile, zoom, teclado, touch e reduced-motion foram considerados.
- [ ] Estados funcionais reais foram testados; nenhum botão visual é inerte.
- [ ] Não há seção repetitiva sem função, conteúdo placeholder ou efeito que prejudique clareza.
- [ ] Limitações e itens não verificados estão declarados.

Se um item não se aplica, registrar N/A com justificativa. Se a evidência não existe, usar NOT_VERIFIED/PARTIAL, nunca PASS por intenção.
