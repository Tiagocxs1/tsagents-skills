# Website Build — Quality Gates and Acceptance Criteria

Os gates são verificações cumulativas. Um site só pode avançar quando os bloqueios críticos da etapa anterior forem resolvidos ou formalmente aceitos como risco pelo responsável. Não somar métricas que medem coisas diferentes.

## Estados padronizados

- `PASS`: evidência observada e critério atendido.
- `PARTIAL`: parte do escopo foi verificada, com lacunas explícitas.
- `FAIL`: critério obrigatório não atendido; bloqueia avanço.
- `NOT_VERIFIED`: ferramenta, acesso, ambiente, dado ou permissão indisponível.
- `N/A`: critério não se aplica ao perfil do site, com justificativa.

Nunca converter `NOT_VERIFIED` ou `PARTIAL` em `PASS`. Cada finding contém evidência, impacto, responsável, correção e reteste.

## Matriz de gates

| Gate | Domínio | Evidência mínima | Bloqueio típico |
|---|---|---|---|
| G0 | Briefing e autorização | Project Brief, origem, fatos, permissões e lacunas | Objetivo principal, conteúdo sensível ou autorização de uso desconhecidos |
| G1 | Reconhecimento | Stack, branch/commit, páginas, deploy, integrações e baseline | Stack não entendida; URLs/dados existentes em risco |
| G2 | Pesquisa | Fontes, intenção, público, concorrentes e diferenciais comprováveis | Claims sem fonte ou público não definido |
| G3 | Estratégia | Sitemap, jornada, CTA e eventos de sucesso | Página sem propósito ou caminho de conversão |
| G4 | Marca e direção | Brand Profile, tokens, conceito, assets/licenças e direção mobile | Logo/claims/cores incorretos ou assets sem autorização |
| G5 | UX e acessibilidade | Jornadas, protótipo/estrutura, keyboard/focus/contrast/responsive states | Fluxo principal inacessível ou CTA/inputs inutilizáveis |
| G6 | Arquitetura | Stack, dados, runtime, segurança, custo, deploy e rollback | Segredo client-side, dependência paga não autorizada, sem rollback |
| G7 | Conteúdo | Fontes, autoria, artigo/SEO checklist, imagens e prova | Fato inventado, autoria fictícia, conteúdo essencial ausente |
| G8 | Código | Build, lint/typecheck/testes aplicáveis, branch e revisão | Build quebrado, segredos em Git, fluxo crítico sem teste |
| G9 | Performance | Lighthouse/CrUX disponíveis, imagem, fontes, scripts, CWV e mobile | Regressão grave, CLS persistente, carregamento que impede uso |
| G10 | Segurança e privacidade | Threat/risk review, secrets, access control, logs, dados e testes | Falha de autenticação/autorização, exposição de dados ou segredo |
| G11 | SEO e AI readiness | Indexabilidade, conteúdo, schema, links, crawl e evidências de cada auditor | Página bloqueada, canonical/robots incorretos, schema falso |
| G12 | QA | Playwright, visual inspection, WCAG manual/automático, crawler, logs | Erro crítico ou resultado visual não inspecionado |
| G13 | Aceite | Aprovação de conteúdo, materiais, comportamento e pendências | Cliente/proprietário ainda não confirmou informação crítica |
| G14 | Lançamento | Autorização, backup, deploy, smoke tests e rollback | Sem autorização ou sem validação da URL publicada |
| G15 | Operação | Responsáveis, observabilidade, Search Console/GA4 e cadência | Sem responsável ou sem rotina para dados que o site coleta |

## Critérios técnicos orientativos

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
