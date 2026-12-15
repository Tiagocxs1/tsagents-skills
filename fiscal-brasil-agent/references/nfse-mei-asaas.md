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
- Validar o item da LC 116, código de tributação nacional e eventual complemento municipal com a tabela oficial e a configuração do município aplicável.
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


## Como tratar divergências entre provedor e Portal Nacional

A documentação pública do Asaas descreve faixas de série DPS diferentes conforme o método de autenticação. O FAQ do Portal Nacional também separa faixas por canal de emissão. Antes de qualquer operação concreta:

1. consultar as instruções públicas vigentes do provedor;
2. confirmar com o provedor qual canal nacional é efetivamente usado para aquela integração e município;
3. ler a configuração atual diretamente pela API e conferir a tela de emissão;
4. comparar a série e a sequência com o histórico da conta;
5. bloquear a transmissão enquanto houver divergência não explicada.

Não deduzir o canal nacional a partir da existência de uma API REST do intermediário. Não copiar para esta referência pública a série, sequência, identificadores ou decisão operacional de uma conta específica. Esses dados pertencem exclusivamente ao registro privado do projeto.
