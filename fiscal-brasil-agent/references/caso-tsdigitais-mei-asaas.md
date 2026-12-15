# Caso real anonimizado — NFS-e de MEI pelo Asaas em Florianópolis

**Registro do caso:** 15/12/2026  
**Status:** configuração fiscal gravada; emissão de produção ainda não realizada.  
**Escopo:** esclarecer a série DPS correta para uma conta MEI que usa o Portal Nacional através da API do Asaas.

## Contexto operacional

- Prestador: microempreendedor individual (MEI), prestador de serviços, estabelecido em Florianópolis/SC.
- Emissor contratado: Asaas, usando a integração própria da TS Digitais com a API Asaas.
- Método de autenticação retornado na configuração municipal: `USER_AND_PASSWORD`.
- Credencial de acesso: CNPJ da empresa + senha própria cadastrada no Portal Nacional. Não é senha do painel TS Digitais nem credencial Gov.br.
- Fluxo usado pelo painel: consultar configuração fiscal Asaas (`GET /v3/fiscalInfo`), cadastrar/atualizar (`POST /v3/fiscalInfo`) e agendar NFS-e avulsa (`POST /v3/invoices`).
- O Asaas confirmou na leitura de volta da configuração a série `80000` e o próximo DPS `1` depois do salvamento.
- Histórico anterior do prestador: uma nota anterior foi emitida diretamente no Emissor Nacional Web, em série `70000`, DPS `10`. Essa sequência pertence ao canal Web anterior; não deve ser automaticamente transportada para uma série nova do Asaas.
- A próxima emissão pretendida é uma NFS-e avulsa de serviço, competência de dezembro/2026, para um tomador pessoa jurídica. Os dados identificadores do prestador e do tomador, valores e credenciais ficam nos sistemas privados e não devem ser copiados para este repositório público.

## O que dizem as fontes primárias

### 1. Instrução específica do Asaas para Portal Nacional

O changelog do Asaas de 20/10/2026, relativo à migração para o Portal Nacional, informa explicitamente:

| Método de autenticação no Asaas | Série permitida segundo o Asaas |
|---|---:|
| Certificado digital | 1 a 49999 |
| CNPJ + usuário/senha do Portal Nacional | 80000 a 89999 |

O mesmo documento orienta:
- consultar o próximo número caso já existam emissões na mesma série;
- iniciar em `1` quando a série for nova e ainda não tiver emissões;
- utilizar credenciais próprias do Portal Nacional, não as credenciais Gov.br de CPF/e-mail.

Fonte: https://docs.asaas.com/changelog/nfs-e-migra%C3%A7%C3%A3o-obrigat%C3%B3ria-do-simples-nacional-para-o-portal-nacional-em-01112026

O artigo de suporte do Asaas de 06/11/2026 repete que, para emissão sem certificado digital (usuário e senha), a série deve estar entre 80000 e 89999; com certificado, entre 1 e 49999; e que uma série nova começa pelo número 1:

https://central.ajuda.asaas.com/hc/pt-br/articles/54535816716699-Como-preencher-as-informa%C3%A7%C3%B5es-da-empresa-para-emitir-notas-pelo-Portal-Nacional

A referência da API Asaas para `POST /v3/fiscalInfo` também descreve `rpsSerie` como:
- Portal Nacional + certificado: 00001 a 49999;
- Portal Nacional + usuário e senha: 80000 a 89999.

Fonte: https://docs.asaas.com/reference/criar-e-atualizar-informacoes-fiscais

**Conclusão específica do fornecedor:** para configurar o Portal Nacional no Asaas usando CNPJ e senha própria, a orientação publicada pelo próprio Asaas é `rpsSerie=80000`. Como a série está sendo iniciada no Asaas e a leitura de volta retornou próximo DPS `1`, a configuração atual `80000/1` é a que corresponde às instruções publicadas do fornecedor.

### 2. Regra geral do Portal Nacional por tipo de emissor

O FAQ oficial do Portal Nacional, versão 1.5, publicada em 23/11/2026 e modificada em 24/11/2026, tópico 18.1, define:

| Tipo de emissor/canal | Faixa de série DPS |
|---|---:|
| Aplicativo próprio / API (Web Service) | 00001 a 49999 |
| Emissor Móvel (App) | 50000 a 69999 |
| Emissor Web Nacional (Portal do Contribuinte) | 70000 a 79999 |
| Transcrição Manual via Web | 80000 a 89999 |

O tópico 18.2 explica que o erro E0010 ocorre quando a série enviada não pertence à faixa do canal efetivo de transmissão. O FAQ cita especificamente o erro de enviar pela API uma série da faixa 70000+ ou 80000+.

Fonte oficial: https://www.gov.br/nfse/pt-br/perguntas-frequentes

### 3. Por que existe uma divergência aparente — e o que ainda não está provado

A integração da TS Digitais chama a **API do Asaas**. O próprio Asaas documenta:
- que a emissão de NFS-e é agendada pelo endpoint `POST /v3/invoices`;
- que a autorização final chega de forma assíncrona por `INVOICE_AUTHORIZED`;
- que a configuração do Portal Nacional é gravada com `POST /v3/fiscalInfo`.

Fontes:
- https://docs.asaas.com/docs/notas-fiscais
- https://docs.asaas.com/reference/agendar-nota-fiscal
- https://docs.asaas.com/reference/criar-e-atualizar-informacoes-fiscais

**Importante:** usar a API do Asaas não prova que o Asaas transmita a DPS diretamente pela API Web Service da Sefin Nacional. O Asaas pode intermediar a autenticação e a operação do Portal Nacional no seu próprio backend. A documentação pública do Asaas associa a série à forma de autenticação, mas não explicita, nos documentos consultados, qual canal técnico nacional ou valor de `tpEmis` o seu backend utiliza quando autentica com CNPJ e senha.

Portanto:
- A configuração `80000/1` está diretamente de acordo com as instruções específicas do Asaas para credenciais usuário/senha.
- O FAQ nacional classifica 80000–89999 como transcrição manual via Web, e não como API/Web Service próprio.
- Não se deve equiparar automaticamente a API REST do Asaas à API Web Service nacional.
- Não há base para alterar unilateralmente para 00001–49999 enquanto o método cadastrado no Asaas for usuário/senha.
- Ainda falta uma confirmação escrita do Asaas sobre o canal nacional utilizado internamente e sua compatibilidade com a série configurada.

## Decisão operacional para este caso

<badge>Configuração atual recomendada pelo Asaas: série 80000, DPS 1</badge>

1. Manter `rpsSerie=80000` e `rpsNumber=1` enquanto o método Asaas permanecer `USER_AND_PASSWORD`, pois essa é a instrução específica do Asaas para o Portal Nacional.
2. Não reutilizar a antiga série `70000` / DPS `10` do Emissor Nacional Web diretamente; ela pertence ao histórico de outro canal/série.
3. Antes da primeira transmissão de produção, obter resposta do Asaas confirmando que a autenticação CNPJ/senha usada por sua integração de Portal Nacional aceita série 80000 e identificando se a transmissão interna é feita por transcrição via Web ou outro canal.
4. Consultar o histórico Asaas e o Portal Nacional para garantir que a série 80000 não tenha DPS já consumido. A leitura da configuração não substitui a consulta ao histórico.
5. Não testar com uma emissão real descartável: uma DPS pode consumir numeração e criar obrigação fiscal. Usar sandbox quando ele reproduzir o método de autenticação/município; caso contrário, obter confirmação escrita do fornecedor antes de transmitir.
6. Depois de uma emissão autorizada, verificar `INVOICE_AUTHORIZED`, número, chave de acesso, XML e DANFSe. Nunca concluir a partir do simples `HTTP 200` ou estado `SCHEDULED`.

## Pergunta técnica pronta para o suporte Asaas

> Somos um MEI prestador de serviços estabelecido em Florianópolis/SC e utilizamos a API do Asaas para agendar NFS-e avulsa pelo endpoint `POST /v3/invoices`. A configuração municipal retorna `USER_AND_PASSWORD`; usamos o CNPJ e a senha própria cadastrada no Portal Nacional. O `GET /v3/fiscalInfo` retorna a série 80000 e próximo DPS 1.
>
> A documentação do Asaas orienta série 80000–89999 para CNPJ + senha. Porém o FAQ oficial do Portal Nacional v1.5, tópico 18.1, classifica 80000–89999 como transcrição manual via Web e 00001–49999 como aplicativo próprio/API Web Service.
>
> **Para uma conta MEI que emite pelo endpoint API do Asaas, autenticando no Portal Nacional por CNPJ + senha, qual é a série DPS correta: 80000 ou 00001–49999?** O backend do Asaas realiza a transmissão nacional como transcrição via Emissor Web ou como integração API/Web Service? Qual canal/tipo de emissão é utilizado na DPS encaminhada à Sefin Nacional? Confirmem também que uma série nova deve começar em DPS 1 para este método.
>
> Precisamos de confirmação técnica específica para Portal Nacional + MEI + Florianópolis/SC, não apenas da regra genérica por método de autenticação.

## Não incluir neste repositório

Nunca registrar senha do Portal Nacional, senha Gov.br, CNPJ completo, certificado A1, chave Asaas, identificador de subconta, XML real, chave de acesso de nota ou dados pessoais do tomador. O caso público deve permanecer anonimizado.
