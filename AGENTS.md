# Regras de manutenção do repositório público de skills

Este repositório é público. Todo conteúdo versionado deve ser tratado como acessível a qualquer pessoa.

## 1. Finalidade

Manter somente skills reutilizáveis e seus suportes técnicos genéricos: `SKILL.md`, referências públicas, templates neutros, scripts reutilizáveis, testes e fixtures sintéticas.

Este repositório **não é** workspace de execução, armazenamento de projetos, arquivo de clientes nem destino de saída dos agentes.

## 2. Separação obrigatória entre skill e trabalho

Uma skill descreve um método reutilizável. O trabalho produzido ao aplicar essa skill pertence ao projeto que solicitou a execução.

Nunca gravar neste repositório:
- briefings, Brand Profiles, dados de negócio ou estratégias de clientes;
- calendários editoriais, posts, campanhas, roteiros ou prompts feitos para uma marca específica;
- imagens, vídeos, artes, sites, documentos, apresentações ou outros entregáveis de projetos reais;
- dados pessoais, comerciais, financeiros, fiscais, contratuais ou operacionais;
- requests de produção, resultados de execução, screenshots, exports, logs ou relatórios específicos de projeto;
- endpoints privados, identificadores de conta, IDs de recursos ou configuração interna de integrações.

Todo material específico deve permanecer no repositório privado do cliente/projeto ou em armazenamento privado autorizado. É permitido consultar esse contexto durante a execução, mas não copiá-lo para a biblioteca pública. Não publicar entregáveis como GitHub Actions artifacts, releases, Pages, caches ou anexos de issues/PRs deste repositório.

## 3. Exemplos e referências

- Usar apenas exemplos fictícios ou sintéticos, sem reutilizar nomes, textos, dados, paletas, imagens ou campanhas reais de clientes.
- Referências externas devem apontar para fontes públicas legítimas e manter autoria/licença quando aplicável.
- Templates devem conter placeholders claramente identificados, nunca valores reais.
- Não usar um cliente como exemplo permanente de uma skill genérica.

## 4. Uso das skills

Antes de executar um trabalho, ler o `SKILL.md` pertinente e somente as referências necessárias. Não presumir que um exemplo genérico represente o contexto do projeto atual.

Ao produzir arquivos ou resultados, gravá-los diretamente no workspace privado autorizado do projeto. Não salvar outputs na raiz, em pastas de exemplos, requests ou reports deste repositório público.

## 5. Verificação obrigatória antes do commit

Revisar todos os arquivos adicionados e modificados, incluindo diffs de texto e arquivos binários. Pesquisar por nomes/domínios de clientes, nomes de pessoas, dados de contato, identificadores, URLs de serviços privados, configurações e conteúdos de campanhas.

Manter o diff restrito a melhorias reutilizáveis da skill. Quando houver dúvida sobre a natureza pública de um dado, não o versionar.

## 6. Proteção contra reincidência

Respeitar as exclusões do `.gitignore` para pastas de projetos, clientes, briefings, requests e entregáveis. Não remover essas proteções para acomodar uma execução específica.