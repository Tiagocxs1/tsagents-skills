# O que os MCPs conseguem responder neste caso NFS-e

**Caso:** MEI de Florianópolis/SC usando a API Asaas, autenticação Portal Nacional `USER_AND_PASSWORD`, série atual 80000 e DPS 1. Ver também [caso TS Digitais](./caso-tsdigitais-mei-asaas.md).

## MCP Fiscal Brasil — consulta, não emissão

Repositório: https://github.com/DeHor-Labs/mcp-fiscal-brasil

O módulo `nfse` oferece a ferramenta `consultar_nfse`, que:
- recebe número, município, UF e CNPJ opcional do prestador;
- tenta consultar uma NFS-e pela chave de acesso na API nacional de dados;
- usa GET `/nfse/{chaveAcesso}`;
- depende de certificado ICP-Brasil + mTLS para o cliente ADN;
- em caso de falha, retorna orientações para consultar o portal municipal.

O código consultado em `src/mcp_fiscal_brasil/nfse/tools.py` e `src/mcp_fiscal_brasil/nfse/client.py` não contém operação de emissão, configuração de série DPS ou leitura da configuração privada do Asaas. Logo, este MCP **não consegue determinar o canal interno do Asaas nem autorizar a série desta conta**.

## Finance AI Lab — validação documental, não emissor

Repositório: https://github.com/financeailab/skills-financas-br

- `leitor-de-notas-fiscais`: lê e valida NFS-e/NF-e recebidas e gera carga para contas a pagar.
- `consulta-da-reforma`: consulta tabelas versionadas de CBS, IBS, NBS, CST e cClassTrib.

Nenhuma dessas duas ferramentas configura conta Asaas, escolhe série DPS ou emite NFS-e de saída. A skill pode ajudar a validar os códigos tributários depois de definida a operação, mas não resolve o protocolo de transmissão.

## Asaas MCP existente — pagamentos, não emissão fiscal

Repositório: https://github.com/theYahia/asaas-mcp

O MCP registrado no arsenal oferece ferramentas de clientes, pagamentos, Pix e assinaturas. Não inclui as rotas fiscais `/v3/fiscalInfo` ou `/v3/invoices`. Não deve ser apresentado como emissor NFS-e.

## MCP Brasil e diretórios Awesome

- https://github.com/Mcp-Brasil/mcp-brasil: consulta fontes públicas brasileiras; não acessa a conta Asaas nem a implementação privada de emissão do fornecedor.
- https://github.com/ciro-maciel/awesome-mcp-brasil: catálogo de servidores MCP; não é um servidor de consulta em tempo real.
- https://github.com/ciro-maciel/awesome-ia-contabilidade: catálogo de ferramentas e fontes; não é agente fiscal conectado.

## Rota correta para fechar a dúvida

1. Usar a documentação específica do Asaas para definir a configuração inicial de `rpsSerie` e `rpsNumber`.
2. Usar o FAQ oficial Nacional para identificar a exigência por canal e a regra de rejeição E0010.
3. Pedir ao Asaas a identificação do canal nacional utilizado internamente pela API quando a conta usa CNPJ + senha.
4. Só então validar a configuração já salva e transmitir.

Não fabricar uma resposta de MCP: nenhum dos MCPs públicos examinados expõe o canal interno do Asaas ou o cadastro privado da conta.
