# NFS-e do MEI pelo Asaas — checklist de pré-emissão

**Última conferência documental:** 15/12/2026. Este roteiro não substitui validação contábil. As referências abaixo são as fontes vigentes consultadas nesta data; conferir atualização antes de cada emissão.

## Fontes primárias

1. Portal Nacional — FAQ, versão 1.5 de 23/11/2026: https://www.gov.br/nfse/pt-br/perguntas-frequentes
2. Documentação técnica atualizada do Sistema Nacional NFS-e: https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/documentacao-atual
3. MEI prestador e obrigação de usar NFS-e nacional: https://www.gov.br/nfse/pt-br/mei-prestadores-de-servico-de-todo-o-pais-estao-obrigados-a-emitir-nfs-e
4. Asaas — migração do Simples Nacional para o Portal Nacional em 01/11/2026: https://docs.asaas.com/changelog/nfs-e-migra%C3%A7%C3%A3o-obrigat%C3%B3ria-do-simples-nacional-para-o-portal-nacional-em-01112026
5. Skills Finance AI Lab: https://github.com/financeailab/skills-financas-br
6. MCP Fiscal Brasil: https://github.com/DeHor-Labs/mcp-fiscal-brasil

## Atenção: existe uma divergência documentada sobre a série DPS

A documentação do Asaas consultada informa:
- para autenticação usuário/senha, usar série 80000 a 89999;
- para uma série nova, iniciar o DPS em 1;
- se a série já tiver emissões, usar a próxima numeração aplicável;
- autenticação usuário/senha utiliza CNPJ e senha cadastrada diretamente no Portal Nacional.

Referência: seção “Série e número DPS” no changelog do Asaas, publicado em 20/10/2026.

O FAQ oficial do Portal Nacional, versão 1.5 (23/11/2026), por outro lado informa:
- 00001 a 49999: aplicativo próprio/API Web Service;
- 50000 a 69999: emissor móvel;
- 70000 a 79999: emissor Web Nacional;
- 80000 a 89999: transcrição manual via Web;
- a faixa 80000–89999 não é a faixa padrão de integração técnica por API.

Isso é uma divergência real entre a documentação de canal do fornecedor e a documentação nacional. A autenticação por usuário/senha não prova, por si só, qual canal técnico o Asaas usa em cada município. Não adivinhar a faixa. Antes de transmitir em produção, obter confirmação do Asaas sobre o canal efetivo usado para aquela conta/município e conferir a série que a API realmente utiliza. Se não houver evidência, bloquear a emissão.

## MEI: credenciais e emissão simplificada

O FAQ oficial versão 1.5 orienta MEI a priorizar entrada pelo GOV.BR Prata/Ouro, que vincula CPF do representante ao CNPJ. A documentação do Asaas descreve opção de autenticação com CNPJ e senha do Portal Nacional, além de certificado A1. Portanto, não presumir que toda conta MEI usa o mesmo método: confirmar método disponível no cadastro fiscal do Asaas e com o suporte do fornecedor.

O FAQ oficial recomenda a Emissão Simplificada do Portal Nacional para MEI porque ela gerencia as codificações internamente. Em sistema integrado/API, validar os dados e o canal técnico sem reaproveitar campos de outra rota de emissão.

## NBS — não usar código presumido

O FAQ oficial 1.5, tópico 27.1 (erro E0316), determina NBS versão 2.0 e informa que, para MEI, a emissão simplificada administra as codificações; NBS é obrigatório apenas em cenários específicos, como exportação/importação de serviços ou operação com adquirente/prestador no exterior. Se o provedor exigir NBS, pesquisar na tabela NBS 2.0 oficial e validar a compatibilidade com o serviço real e as regras IBS/CBS. Não reutilizar automaticamente códigos presentes em XML antigo.

A tabela da skill Consulta da Reforma é uma cópia com data de referência. Confirmar a data e atualizar com a versão oficial antes de decidir código.

## Pré-flight do Asaas

Antes de emitir, consultar a API de configuração fiscal do Asaas e registrar evidências sem revelar segredo:

- ambiente de produção correto;
- Portal Nacional selecionado e habilitado para o emitente;
- autenticação informada e correspondente à exigida pelo município;
- usuário correspondente ao CNPJ emitente, quando esse for o método suportado;
- série e próximo DPS lidos de volta após salvar;
- item municipal e tributação do serviço;
- código de tributação nacional e NBS, somente quando exigidos e validados;
- regime especial de tributação (RET), quando aplicável;
- regime Simples/MEI e tratamento de ISS;
- email fiscal e dados cadastrais;
- histórico de notas emitidas, inclusive notas anteriores do próprio Portal Nacional.

**Regra de consistência:** os valores lidos pela API após salvar, a configuração fiscal exibida e o bloco de sequência da tela de emissão precisam concordar. Divergência significa bloqueio e nova consulta; não corrigir “no chute” pela interface.

## Conferência do serviço e tomador

- Confirmar que o serviço descrito corresponde ao serviço realmente prestado e ao contrato.
- Confirmar competência, data de emissão e período de referência separadamente.
- Validar o item da LC 116, código de tributação nacional e eventual complemento municipal com a tabela oficial e a configuração de Florianópolis/SC ou do município aplicável.
- Não inferir código municipal a partir do CNAE.
- Confirmar se o ISS deve ou não ser retido, conforme legislação aplicável e perfil do tomador. Não preencher retenção como padrão.
- Conferir razão social, CNPJ/CPF, e-mail, endereço e município do tomador com o cadastro oficial/Asaas.
- Conferir valor bruto, deduções, desconto, retenções e valor líquido; divergência deve ser explicada antes de transmitir.

## Transmissão e confirmação

1. Consultar histórico antes de criar a emissão para evitar duplicidade.
2. Criar a nota uma única vez, com payload registrado sem credenciais.
3. Se a resposta for assíncrona, acompanhar o mesmo identificador até o estado final.
4. Em timeout, consultar estado e histórico antes de nova tentativa.
5. A nota somente está emitida se o Asaas retornar estado final INVOICE_AUTHORIZED e houver chave de acesso/URL/PDF oficial.
6. Validar a nota no Portal Nacional pela chave de acesso e guardar XML e DANFSe.
7. Nunca reutilizar numeração já usada, mesmo se a nota anterior tiver sido cancelada.

O Portal Nacional FAQ 1.5 explica que, se o número NFS-e já tiver sido reservado antes de uma falha posterior, ele pode ser descartado para preservar unicidade. Isso não autoriza repetir cegamente a transmissão ou reaproveitar número.

## Modelo de registro da operação

- Empresa emitente:
- Regime:
- Tomador:
- Serviço prestado:
- Competência:
- Data de emissão:
- Valor bruto:
- Deduções:
- ISS retido:
- Item LC 116:
- Código tributário nacional:
- Código municipal:
- NBS 2.0 (ou justificativa documentada de não aplicação):
- RET:
- Método de autenticação:
- Canal técnico confirmado pelo fornecedor:
- Série DPS retornada pela API:
- Próximo DPS retornado pela API:
- Identificador da solicitação:
- Status final:
- Chave de acesso:
- URL/PDF:
- XML arquivado:
- Fontes e versões consultadas:
- Profissional responsável pela validação:

Não registrar senha, token, certificado ou chave privada neste documento.


## Decisão aplicada ao caso TS Digitais — 15/12/2026

O caso anonimizado está detalhado em [caso-tsdigitais-mei-asaas.md](./caso-tsdigitais-mei-asaas.md); os limites de cada MCP estão em [mcp-capabilities-for-this-case.md](./mcp-capabilities-for-this-case.md).

**Resposta específica do Asaas:** para o Portal Nacional autenticado por CNPJ + senha própria, sua documentação atual manda utilizar série 80000–89999. Para uma série nova, iniciar o DPS em 1. O artigo de suporte e a documentação da API confirmam essa instrução:
- https://central.ajuda.asaas.com/hc/pt-br/articles/54535816716699-Como-preencher-as-informa%C3%A7%C3%B5es-da-empresa-para-emitir-notas-pelo-Portal-Nacional
- https://docs.asaas.com/reference/criar-e-atualizar-informacoes-fiscais
- https://docs.asaas.com/changelog/nfs-e-migra%C3%A7%C3%A3o-obrigat%C3%B3ria-do-simples-nacional-para-o-portal-nacional-em-01112026

Portanto, a configuração Asaas `80000/1` é a configuração documentada para o método de autenticação que o painel recebeu. A série antiga `70000/10` pertence à emissão anterior feita pelo Emissor Nacional Web e não deve ser reutilizada automaticamente após a mudança de série/canal.

**Ressalva que exige confirmação do fornecedor:** o FAQ Nacional v1.5 (tópicos 18.1 e 18.2) reserva 80000–89999 para transcrição manual via Web e 00001–49999 para aplicação própria/API Web Service. O Asaas documenta a sua API REST `POST /v3/invoices`, mas não explica publicamente qual canal nacional interno usa ao autenticar por CNPJ e senha. O uso da API do Asaas, por si só, não prova que a transmissão final seja feita pelo Web Service nacional.

**Ação:** manter 80000/1 como configuração prescrita pelo Asaas, não trocar para 00001 por inferência, e obter confirmação técnica do Asaas sobre o canal nacional antes da primeira emissão real. A pergunta pronta ao suporte está no caso anonimizado. Consultar também o histórico antes de transmitir para assegurar que a série 80000 e DPS 1 não foram consumidos.
