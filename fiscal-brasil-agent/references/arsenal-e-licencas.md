# Arsenal fiscal brasileiro — fontes, licenças e uso

Inventário de curadoria TS Digitais. Verificação inicial: 15/12/2026. Este documento distingue código open-source, submódulos, diretórios de descoberta, ferramentas comerciais e integrações efetivamente conectadas.

## Repositórios adicionados como submódulos

| Fonte | Licença declarada | O que oferece | Uso e limite |
|---|---|---|---|
| [Finance AI Lab — skills-financas-br](https://github.com/financeailab/skills-financas-br) | Apache-2.0; conservar LICENSE e NOTICE | Skills/scripts para leitor de notas fiscais, conciliação, fluxo de caixa e consulta da Reforma. | Importado como submódulo. Leitor de notas é para documentos recebidos, extração e conferência; não emite notas. Consulta da Reforma usa cópia datada das tabelas da Receita; comparar com a fonte oficial atual. |
| [MCP Fiscal Brasil](https://github.com/DeHor-Labs/mcp-fiscal-brasil) | MIT | MCP/CLI/API para CNPJ, MEI, Simples, XML NF-e, consulta NFS-e, SPED e outras rotinas. | Importado como submódulo. O módulo NFS-e faz consulta por chave e retorna orientações de portal municipal. O cliente ADN mostrado no código usa GET de consulta e exige certificado ICP-Brasil/mTLS. Não existe ferramenta de emissão NFS-e. A quantidade de tools diverge entre README e metadados do pacote; não fixar contagem. |
| [Awesome IA na Contabilidade](https://github.com/ciro-maciel/awesome-ia-contabilidade) | CC0-1.0 | Diretório de assistentes, privacidade, normas CFC, LGPD e fontes oficiais. | Importado como submódulo. É catálogo, não agente executável. |
| [Awesome MCP Brasil](https://github.com/ciro-maciel/awesome-mcp-brasil) | CC0-1.0 | Diretório comunitário de MCPs brasileiros, incluindo fiscal, CNPJ, dados públicos, jurídico, finanças e pagamentos. | Importado como submódulo. É catálogo, não servidor MCP. Cada entrada deve ser auditada individualmente. |
| [MCP Brasil](https://github.com/Mcp-Brasil/mcp-brasil) | MIT | Conectores para fontes públicas brasileiras, econômicas, legislativas, empresariais e outras. | Já existe como submódulo em upstream/mcp-brasil. Ler SOURCES.md e ACCEPTABLE_USE.md. Não presumir que toda fonte é oficial, gratuita ou livre de chave. |
| [Asaas MCP — theYahia](https://github.com/theYahia/asaas-mcp) | MIT | Nove ferramentas listadas para clientes, cobranças, Pix, pagamentos, assinaturas e estornos. | Já existe como submódulo em upstream/asaas-mcp. Não contém ferramenta de emissão NFS-e; escrita financeira requer sandbox e confirmação. |

## Referências não copiadas

| Fonte | Situação | Como aproveitar |
|---|---|---|
| [ASV Digital — 57 skills contadores](https://github.com/asv-digital/skills-contadores) | README limita o uso a clientes ASV Digital/Bravy e proíbe redistribuição sem autorização. Não copiar, espelhar nem incluir como submódulo sem autorização expressa do titular. | Usar o catálogo como referência de temas; criar protocolo próprio e independente para MEI, ISS, retenções e fechamento. |
| [VVerner — artigo com 9 skills grátis](https://vverner.com/conteudo/melhores-skills-claude-contadores/) | Artigo publicado em 09/12/2026, apresenta nove skills disponibilizadas individualmente para download gratuito. Não é um repositório open-source com licença pública de redistribuição. | Referenciar as páginas individuais; não copiar os ZIPs nem publicar mirror. A skill de retenções na NFS-e é descrita em https://vverner.com/skills/nfse-retencoes/ e menciona integração via NFE.io, com emissão somente após aprovação explícita; não confundir com o conector Asaas. |
| [VVerner — skills para contadores](https://vverner.com/conteudo/melhores-skills-claude-contadores/) | Referência externa para reforma IBS/CBS, conciliação, DRE, Fator R, retenções na NFS-e, checklist, fechamento, pró-labore e abertura de empresa. | Estudar o escopo descrito e reproduzir apenas processos próprios, sem copiar conteúdo proprietário. |
| [31 ferramentas de IA para contadores — Anderson Hernandes](https://andersonhernandes.com.br/ferramentas-de-ia-para-contadores/) | Artigo de curadoria, não um SDK/MCP. | Fonte de descoberta; validar cada produto no site do fornecedor. |

## Produtos comerciais — não instalar nem contratar automaticamente

| Produto | Evidência pública consultada | Papel potencial / limite |
|---|---|---|
| [e-Auditoria](https://www.e-auditoria.com.br/) | Plataforma comercial de inteligência fiscal, auditoria SPED, Simples, correções e planejamento tributário; o site convida a agendar demonstração. | Pode ser útil em auditoria de carteira e SPED, mas não é uma skill/MCP aberto que possamos versionar. Não integrar sem preço, contrato, API e autorização. |
| [SIEG](https://www.sieg.com/precos/) | Página oficial de planos apresenta emissão NF-e, MDF-e e NFS-e, captura de documentos e integrações via API. A página conduz a demonstração/contato em vez de apresentar preço público completo. | Possível alternativa comercial para emissão/captura fiscal. Não contratar ou integrar sem avaliação de custo e escopo. |
| [IA Cont](https://iacont.com.br/) | Plataforma comercial de packs de skills/agentes para DP, fiscal e BPO. | Não é repositório open-source nem servidor MCP autohospedado identificado. Usar somente após avaliação de custos/termos. |
| [Ottimizza — MAR.IA / LUZ.IA](https://docs.ottimizza.com.br/docs/ia-ottimizza/funcionalidades-mar-ia/) | Documentação descreve MAR.IA para conciliação bancária e LUZ.IA para conciliação de clientes/fornecedores. | Não é emissor NFS-e. Alternativa paga para conciliação, não para corrigir a integração fiscal do Asaas. |

## Orientação de instalação e integridade

- Os diretórios upstream permanecem como git submodules, com commit fixado. Eles não executam por estarem listados no Git.
- Para obter os códigos-fonte completos: clonar o repositório com --recurse-submodules; ver upstream/README.md.
- MCP Fiscal Brasil: o README do fornecedor documenta Python 3.11+ e inicialização por uvx mcp-fiscal-brasil.
- MCP Brasil: o README documenta inicialização por uvx --from mcp-brasil python -m mcp_brasil.server. Chaves de algumas fontes são opcionais; não gravar tokens no exemplo ou no Git.
- Os MCPs ainda não estão habilitados no runtime TS Digitais por esta curadoria. A configuração de exemplo está em templates/mcp-config.example.json. Ativação, instalação, handshake, permissões e teste são etapas separadas.
- Não habilitar em bloco centenas de ferramentas num workspace. Conectar o MCP fiscal específico primeiro; ativar MCP Brasil somente quando a consulta pública justificar.
- Antes de qualquer atualização de submódulo, conferir diff, licença, dependências, releases, testes e data das fontes.


## Prova documental adicional — série DPS para Portal Nacional via Asaas (15/12/2026)

A documentação do Asaas consultada para o caso MEI/USER_AND_PASSWORD é específica: o changelog de migração e o artigo de suporte indicam 80000–89999 para CNPJ + senha própria, e série nova pode iniciar em DPS 1. O endpoint API `POST /v3/fiscalInfo` repete essa regra no campo `rpsSerie`.
- https://docs.asaas.com/changelog/nfs-e-migra%C3%A7%C3%A3o-obrigat%C3%B3ria-do-simples-nacional-para-o-portal-nacional-em-01112026
- https://central.ajuda.asaas.com/hc/pt-br/articles/54535816716699-Como-preencher-as-informa%C3%A7%C3%B5es-da-empresa-para-emitir-notas-pelo-Portal-Nacional
- https://docs.asaas.com/reference/criar-e-atualizar-informacoes-fiscais

O FAQ Nacional v1.5, tópico 18.1, reserva 80000–89999 para transcrição manual via Web e 00001–49999 para aplicação própria/API Web Service. O Asaas documenta `POST /v3/invoices`, mas não revela publicamente qual canal nacional é usado no backend quando autentica por CNPJ/senha. A API REST Asaas não deve ser confundida automaticamente com a API Web Service nacional. A série 80000/1 é a configuração específica documentada pelo Asaas, mas a compatibilidade com o canal interno final deve ser confirmada pelo suporte antes de transmissão. Caso detalhado: `fiscal-brasil-agent/references/caso-tsdigitais-mei-asaas.md`.
