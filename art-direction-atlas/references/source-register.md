# Registro de fontes, licenças e proveniência

Última revisão: 30/11/2026. Este registro é operacional; não substitui aconselhamento jurídico nem a leitura dos termos atualizados de cada fornecedor.

| Fonte | Conteúdo útil | Regime verificado | O que armazenar localmente | O que não fazer |
|---|---|---|---|---|
| Getty AAT | Vocabulário, IDs, labels, relações, notas de escopo e fontes | ODC-By 1.0 para dados dos vocabulários | Dados permitidos com URIs, atribuição, contribuidores, versão e proveniência | Não presumir que imagens/obras citadas estejam sob ODC-By |
| When Design | 37 movimentos e relações de descoberta | Site credita conteúdo histórico a Wikipedia/Wikidata CC BY-SA; imagens de referência declaradas como AI-generated; não foi identificada uma licença geral que libere cópia do site | Nomes e links como índice; fatos obtidos diretamente de fontes abertas, com atribuição adequada | Não copiar painel, descrição, design 3D, código ou imagens do site |
| The Art Story | Índice de 183 movimentos, textos educativos, artistas e fotografias | Termos: uso pessoal e não comercial; permissão escrita para outros usos; conteúdo protegido | Ponteiros bibliográficos (nome do movimento e URL pública) e notas autorais produzidas a partir de outras fontes | Não copiar descrições, artigos, imagens, estrutura editorial ou banco para agentes comerciais |
| The Graphic Design School | Índice de 103 registros, filtros por tipo/era/cluster/nacionalidade | Conteúdo protegido por copyright; reprodução depende de permissão; imagens referidas sob licença educacional estatutária | Link para pesquisa externa e categorias observadas como metadado contextual | Não raspar lista completa, snippets, descrições, imagens, currículo ou layouts; não reutilizar imagens em campanha |
| ICAA/MFAH | Mais de 10 mil documentos e metadados de arte latino-americana | Termos restringem a usos pessoais, educacionais e não comerciais; proíbem data mining/crawlers, cópia e uso comercial sem autorização específica | Referência bibliográfica mínima e link, sem copiar o conteúdo | Não baixar em massa, raspar, copiar, redistribuir, criar derivados ou inserir conteúdo do arquivo na base comercial |

## Getty — atribuição

Usar a linha exigida pelo Getty quando houver dados derivados da base:

> Contains information from the J. Paul Getty Trust, Getty Research Institute, Art & Architecture Thesaurus, which is made available under the ODC Attribution License.

Citar também contribuidores e fontes quando apropriado. Preservar URI do conceito e link direto ao registro.

## Creative Commons BY-SA — materiais de Wikipedia/Wikidata

When Design identifica Wikipedia/Wikidata como fontes do conteúdo histórico. Para dados efetivamente recolhidos diretamente dessas fontes:
- preservar a atribuição exigida;
- indicar fonte e URL;
- identificar alterações/adaptações;
- manter a licença share-alike aplicável ao material adaptado;
- não atribuir a licença CC BY-SA ao site When Design inteiro ou às imagens do projeto.

## Fonte primária vs. referência secundária

Preferir manifestos, publicações históricas, catálogos de museus, instituições culturais, arquivos, coleções universitárias e dados de vocabulário aberto para escrever nossas próprias fichas. Uma fonte secundária pode indicar caminhos, mas não se torna automaticamente uma licença para republicar seu texto ou imagens.

## Imagens

Toda imagem usada como referência visual local deve ter ficha de asset separada com:
- URL direta e página de origem;
- autor, instituição ou fotógrafo;
- licença exata e versão;
- uso comercial permitido? (sim/não/pendente);
- atribuição exigida;
- restrições, modificações autorizadas e data da verificação.

Status possíveis: `verified`, `pending_confirmation`, `unknown`, `not_allowed`. Apenas `verified` pode ir para um fluxo comercial, respeitando o escopo da licença.

## Política de atualização

Rever os termos antes de cada rotina de ingestão e, no mínimo, a cada 6 meses. Não executar scraping ou automação em uma fonte cujos termos o proíbam. Qualquer novo dado importado deve conservar `source_id`, `source_url`, `retrieved_at`, `license_id`, `attribution` e `transformation_notes`.
