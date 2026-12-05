# Website Project Intake Contract

Este documento define a ponte entre o briefing recebido pelo formulário TS Digitais e as instruções iniciadas diretamente no ChatGPT. Ambos precisam produzir a mesma estrutura interna.

## Fontes

### Formulário do site

No repositório privado `Tiagocxs1/tsdigitaisportfolio`, o formulário está em `src/app/[locale]/briefing/page.tsx`. O código atual define nove etapas e 63 perguntas e envia a submissão ao endpoint de formulários público da Central TS Digitais; também tenta enviar uma notificação pelo endpoint `/api/contact`.

O código comprova a intenção de envio, não a entrega ponta a ponta. Antes de afirmar que a integração funciona em produção, testar uma submissão sintética autorizada, verificar o registro no CRM e confirmar a notificação sem expor dados reais.

### Instrução direta no ChatGPT

Usar as mensagens do proprietário e os arquivos/repositórios que ele indicou. Reaproveitar apenas informações que possam ser consultadas e que pertençam ao projeto. Não exigir o preenchimento manual das 63 perguntas quando a conversa já fornece os dados.

## Mapeamento das 9 etapas atuais

| Etapa | Campos de domínio |
|---|---|
| 1. Sobre o negócio | Nome comercial, responsável, tipo de atividade, tempo de atuação, registro, contatos, endereço, horário, idiomas |
| 2. Serviços | Catálogo, prioridades comerciais, descrições, rentabilidade, emergências, serviços não oferecidos, preço e processo |
| 3. Localização | Cidade, bairros/regiões, distância, endereço aberto ao público, áreas não atendidas, Google Business Profile e áreas de expansão |
| 4. Clientes e diferenciais | Público desejado, problemas, diferenciais, objeções, perguntas recorrentes, objetivo do site |
| 5. Experiência e confiança | Formação, licenças, seguro/garantias, projetos, fotos, avaliações, depoimentos e evidências |
| 6. Identidade e conteúdo | Logo, cores, fontes, materiais visuais, referências, estilos rejeitados/preferidos, textos e catálogos |
| 7. Site e funcionalidades | Site/domínio atual, hospedagem, recursos, autonomia editorial, integrações, GA4 e Search Console |
| 8. Privacidade e autorizações | Responsável pela informação, permissão de uso de materiais, consentimentos de terceiros, informações proibidas e exigências de privacidade |
| 9. Observações finais | Informações faltantes, definição de sucesso, calendário/campanha, responsável/data e observações |

O formulário atual contém também campos de confirmação. Preservar sua semântica e não transformar o aceite geral em autorização irrestrita para publicar tudo.

## Estrutura normalizada

O objeto lógico abaixo é uma especificação de dados. Implementações devem validar tipos, limites e conteúdo no servidor; não presumir que os dados do formulário sejam confiáveis.

```yaml
schema_version: "1.0"
project:
  id: "internal-project-id"
  source: "website_form | chat | existing_repo | maintenance"
  received_at: "ISO-8601"
  status: "intake | discovery | approved | in_build | qa | delivered | blocked"
  type:
    - "landing_page | institutional | editorial | ecommerce | portal | web_app | multilingual"
  name: ""
  public_business_name: ""
  market:
    countries: []
    regions: []
    languages: []
    currencies: []
  goals:
    primary: ""
    secondary: []
    success_events: []
  audience:
    primary: ""
    segments: []
    pains: []
    objections: []
  offering:
    services_or_products: []
    priorities: []
    exclusions: []
    pricing_model: "unknown"
    service_process: ""
  positioning:
    verified_differentiators: []
    supporting_evidence_refs: []
    claims_to_avoid: []
  brand:
    profile_ref: ""
    logo_asset_ref: ""
    colors: []
    typography: []
    visual_references: []
    disliked_styles: []
  content:
    existing_site_url: ""
    existing_content_refs: []
    article_strategy: "none | planned | active"
    author_refs: []
    reviewer_refs: []
  experience:
    features: []
    primary_cta: ""
    integrations: []
    cms_autonomy: "unknown"
  technical:
    repository: ""
    framework: "unknown"
    hosting: "unknown"
    domain: ""
    analytics_property_ref: ""
    search_console_property_ref: ""
  privacy:
    data_categories: []
    prohibited_public_data: []
    asset_permissions: []
    third_party_release_refs: []
    cookie_privacy_requirements: []
  operations:
    deadline: ""
    campaign_context: ""
    maintenance_owner: ""
  evidence:
    facts: []
    assumptions: []
    open_questions: []
  permissions:
    read_repo: false
    create_branch: false
    create_pull_request: false
    deploy: false
    change_dns: false
    change_cloudflare_security: false
    connect_analytics: false
    publish_content: false
```

## Regras de normalização

- `unknown` é diferente de vazio, falso ou não aplicável. Não preencher por suposição.
- Cada fato comercial importante deve apontar para sua origem: cliente, site, documento, catálogo, registro público ou evidência autorizada.
- Separar fatos confirmados, hipóteses, recomendações e decisões pendentes.
- Atributos pessoais (nome, e-mail, telefone, endereço privado, documentos, dados de cliente) não entram no Project Brief versionado, salvo necessidade demonstrada e autorização específica; prefira referências opacas ao CRM.
- Respostas longas ou arquivos não devem ser copiados por inteiro no YAML. Guardar referências privadas, hashes e metadados mínimos.
- URLs públicas de concorrentes ou referências podem ficar no briefing. URLs com tokens, sessões, parâmetros privados ou prévias protegidas não podem.
- A origem ChatGPT deve preservar as instruções explícitas do proprietário sem inventar que o cliente autorizou materiais ou publicação.
- O aceite do formulário comprova o aceite descrito no formulário; não comprova cessões ou autorizações que ele não tenha especificado.
- Não enviar o briefing bruto para provedores externos de IA quando contiver dados pessoais, segredos ou material confidencial. Minimizar e redigir antes do encaminhamento.

## Qualificação e perguntas de retorno

Só bloquear a próxima etapa quando a lacuna impactar materialmente:
1. quem o site precisa atender;
2. qual ação principal precisa gerar;
3. qual oferta/prova pode ser publicada;
4. quais materiais podem ser usados;
5. qual funcionalidade depende de serviço ou credencial externa;
6. qual o ambiente e as permissões para alterar/publicar.

Não fazer as 63 perguntas novamente. Perguntar uma lacuna por vez ou consolidar apenas se forem várias decisões realmente independentes e inevitáveis.
