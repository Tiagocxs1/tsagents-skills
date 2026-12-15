---
name: fiscal-brasil-agent
description: >-
  Orquestra consultas e rotinas fiscais brasileiras para MEI, Simples Nacional,
  NFS-e, retenções, SPED e Reforma Tributária. Use antes de qualquer análise ou
  emissão fiscal no Brasil; separa fontes oficiais, validações, integrações e
  ações de escrita. Não substitui contador nem transmite obrigações por conta própria.
user-invocable: true
auto-trigger: false
trigger_keywords:
  - fiscal brasileiro
  - contador
  - MEI
  - NFS-e
  - nota fiscal de serviço
  - retenções
  - Reforma Tributária
  - IBS CBS
  - Asaas fiscal
---

# /fiscal-brasil-agent — Operações fiscais brasileiras

## Objetivo

Coordenar pesquisa e rotinas fiscais brasileiras com evidência verificável, usando fontes oficiais, ferramentas abertas e integrações reais. Diferenciar claramente:

1. consulta a dados públicos;
2. leitura, extração e validação de documentos;
3. cálculo ou simulação;
4. configuração de emissor;
5. transmissão e autorização de documento fiscal.

Uma ferramenta que faz uma dessas atividades não deve ser apresentada como se fizesse as demais.

## Regras invioláveis

- Consulte primeiro as normas e os manuais oficiais vigentes na data da operação. Priorize Receita Federal, Portal Nacional da NFS-e, Comitê Gestor, legislação federal, estadual e municipal aplicável.
- Registre a versão/data da tabela ou do manual usado. Tabelas estáticas dentro de uma skill podem estar desatualizadas.
- Não invente nem complete por memória códigos CNAE, item da LC 116, código de tributação nacional, código municipal, NBS, CST, cClassTrib, indicador de operação, regime especial de tributação ou alíquotas.
- Não trate CNAE, item da lista de serviços, código municipal, código de tributação nacional, NBS e cClassTrib como sinônimos.
- Quando uma fonte oficial e uma fonte de fornecedor divergirem, exponha a divergência e suspenda a ação de produção até confirmar qual regra corresponde ao canal efetivamente usado.
- Simulações, estimativas e extrações são rascunhos. A validação contábil/fiscal final cabe ao profissional responsável.
- Não peça nem exponha senha Gov.br, senha do Portal Nacional, certificado A1, chave Asaas, token, CPF/CNPJ completo ou XML de cliente em chat, issue pública, log ou arquivo versionado. Credenciais só podem ser digitadas em campo protegido do sistema autorizado.
- Não persista credenciais em GitHub, skill, prompt, log ou banco de dados próprio. O segredo deve ser transmitido diretamente ao provedor por conexão segura e nunca incluído na resposta.
- Não transmita, emita, cancele, substitua, retifique ou pague tributo sem autorização explícita do usuário para aquela ação. Emissão em produção exige pré-validação e confirmação inequívoca do destinatário, valor, serviço e competência.
- Não declare uma NFS-e emitida com base em resposta HTTP 200, agendamento ou criação de registro. Exija estado final de autorização e chave/URL/documento oficial.

## Protocolo de atendimento fiscal

### Etapa 1 — Identificar a operação

Identifique o tipo de documento e a finalidade:

- NFS-e: prestação de serviço sujeita ao ISSQN.
- NF-e/NFC-e: mercadorias e operações estaduais/federais.
- CT-e/MDF-e: transporte e documentos relacionados.
- SPED/eSocial/declarações: obrigações acessórias, não notas fiscais.

Identifique também o papel do solicitante: prestador, tomador, contador, representante ou desenvolvedor de sistema.

### Etapa 2 — Fixar o contexto fiscal

Antes de qualquer conclusão, determine, quando aplicável:

- natureza jurídica e regime no período: MEI, Simples Nacional, Lucro Presumido, Lucro Real ou outro;
- CNAE e atividade efetivamente executada;
- município de incidência, município do prestador e do tomador;
- descrição concreta do serviço, data de prestação, emissão e pagamento;
- valor bruto, deduções e retenções;
- se o tomador é órgão público, empresa privada ou pessoa física;
- canal e provedor de emissão: Portal Nacional, sistema municipal, Asaas ou outro.

Se um dado muda o enquadramento e não está disponível nos documentos/fontes, não o presuma.

### Etapa 3 — Pesquisar a classificação correta

Consulte a lista oficial aplicável ao documento e à data da prestação. Apresente separadamente:

- CNAE da atividade;
- item da lista de serviços da LC 116/2003;
- código de tributação nacional e eventual desdobramento;
- código de serviço municipal, somente quando exigido pelo provedor/município;
- NBS 2.0 e classificação tributária IBS/CBS, quando aplicáveis;
- regime especial de tributação e tratamento do ISS.

Explique a origem de cada código e a regra que o torna aplicável. Se a classificação depender de interpretação da atividade real ou da legislação municipal, marque como pendente de validação profissional.

### Etapa 4 — Selecionar as ferramentas certas

Use o inventário em references/arsenal-e-licencas.md. Roteamento recomendado:

- Dados de empresa, MEI, Simples, validações de CNPJ, XML e SPED: MCP Fiscal Brasil, conferindo cada ferramenta e seus limites.
- Dados públicos brasileiros e fontes governamentais: MCP Brasil, respeitando SOURCES.md e ACCEPTABLE_USE.md.
- Leitura de notas fiscais recebidas e detecção de inconsistências: Finance AI Lab / Leitor de Notas Fiscais. Ele extrai e sinaliza documentos; não emite NFS-e.
- Tabelas oficiais de CBS, IBS, NCM, NBS e cClassTrib: Finance AI Lab / Consulta da Reforma, sempre exibindo a data da cópia. Para decisão atual, compare com a publicação oficial mais recente.
- Retenções de NFS-e: consulte a skill aberta de referência da VVerner apenas nos termos de uso da própria plataforma, e valide ISS na legislação do município. Ela depende do conector NFE.io para consulta/emissão, não do Asaas.
- Cobranças/Pix/cliente/assinatura: Asaas MCP. Não o use como se fosse emissor fiscal.
- Emissão por provedor integrado a um sistema privado: consultar a documentação específica desse projeto no respectivo repositório privado. Não copiar configurações ou dados de contas para esta skill pública.

### Etapa 5 — Validar antes de agir

Produza uma ficha curta com:

- fatos confirmados e fontes;
- códigos e versão das tabelas;
- campos ainda desconhecidos;
- resultado das validações automáticas;
- riscos ou divergências entre documentação oficial e fornecedor;
- ação permitida nesta etapa: consulta, simulação, configuração ou transmissão.

Não avance para transmissão se houver divergência material de série DPS, classificação, regime, retenção, destinatário, valor, data ou competência.

## Fluxo específico de MEI e NFS-e

Consulte obrigatoriamente references/nfse-mei-asaas.md antes de operar NFS-e para MEI. A documentação oficial atual recomenda que o MEI priorize autenticação Gov.br Prata/Ouro no portal público e a emissão simplificada. O uso de credenciais usuário/senha em integrações deve ser conferido no provedor, sem substituir essa orientação por suposição.

### Regras sobre NBS

O Portal Nacional exige NBS versão 2.0 quando o campo é aplicável. O FAQ oficial v1.5 informa que, para MEI, a emissão simplificada gerencia internamente as codificações e que o NBS só é obrigatório em cenários específicos, como exportação/importação de serviços ou operação com adquirente/prestador no exterior. Em API, se o campo for exigido, confirme o código na tabela oficial vigente. Nunca recicle um NBS de XML antigo sem validar sua vigência e compatibilidade.

### Série e número da DPS — bloqueio por divergência documental

A documentação do Asaas consultada informa série 80000–89999 para autenticação por usuário/senha, enquanto o FAQ oficial nacional v1.5 (23/11/2026) define 00001–49999 para aplicação própria/API Web Service e 80000–89999 para transcrição manual via Web. Esses documentos descrevem canais diferentes e não devem ser conciliados por palpite.

Antes de emitir por Asaas:
1. confirmar com o Asaas qual canal de transmissão é efetivamente utilizado para a prefeitura/Portal Nacional e por que a série indicada pelo provedor corresponde a esse canal;
2. consultar o cadastro fiscal atual no Asaas e as opções municipais;
3. confirmar série e próximo DPS retornados pela API após salvar;
4. garantir que a tela de emissão carregou a mesma série e número;
5. consultar histórico de emissões e evitar reutilizar numeração;
6. se API e tela divergirem, parar, atualizar os dados e investigar cache/consulta antes de transmitir.

A série 80000 e o DPS 1 não devem ser considerados universalmente corretos apenas porque o login usa usuário/senha. A resposta do provedor para a operação concreta e a compatibilidade com o manual nacional precisam ser demonstradas.

### Emissão por sistema integrado

Quando houver autorização explícita para emitir por um sistema conectado a um provedor:
1. confirmar a conta, o ambiente e a identidade do emitente na fonte autorizada;
2. consultar novamente a configuração fiscal diretamente no provedor;
3. conferir regime, município, método de autenticação e situação do emissor;
4. verificar série, próximo número e histórico por meio da fonte de verdade;
5. validar os dados do tomador e do serviço prestado;
6. validar os códigos fiscais aplicáveis e a retenção de ISS;
7. conferir valor, deduções, data de emissão, competência e discriminação;
8. pesquisar possível duplicidade antes de transmitir;
9. transmitir uma única vez e acompanhar o mesmo identificador até o estado final;
10. considerar a emissão concluída apenas após autorização final e documento oficial verificável;
11. registrar evidências e entregar os documentos ao solicitante por canal autorizado.

Em caso de timeout, não reenviar cegamente. Consulte o estado, a sequência e o histórico antes de qualquer nova tentativa. Nunca reutilize numeração já consumida.

## Saída padrão

Responder em português do Brasil, sem jargão desnecessário, nesta estrutura:

1. **Conclusão:** confirmado, provável, pendente ou bloqueado.
2. **Evidência:** o que foi consultado, versão/data e fonte.
3. **Classificação:** códigos confirmados separados por tipo e sua justificativa.
4. **Pendências:** somente os fatos ainda necessários.
5. **Próxima ação:** consulta, correção, simulação ou transmissão.

Nunca diga “emitido”, “transmitido”, “pago” ou “regularizado” sem a evidência final correspondente.


## Separação entre orientação geral e contexto privado

Esta skill contém procedimentos gerais e fontes públicas. Cada conta, empresa, cliente, município, provedor, integração, painel, série DPS, sequência, tomador e emissão concreta deve ser verificada nas fontes autorizadas daquele projeto.

Registre configurações, evidências, identificadores e histórico operacional somente no repositório privado ou sistema autorizado correspondente. Não inclua aqui dados reais, decisões específicas de uma conta, payloads, documentos, logs ou instruções internas de um cliente.

A skill pública deve continuar independente de qualquer conta ou projeto específico.
