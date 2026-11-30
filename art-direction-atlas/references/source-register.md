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


## Fontes adicionais — memória gráfica, lettering e arquivos regionais

| Fonte | Escopo confirmado | Uso no Atlas | Direitos / limite |
|---|---|---|---|
| TipoMap Latam | Produção tipográfica latino-americana; nós por país; registros de tipos, designers, foundries e contexto | Descoberta de famílias e autores, reconciliação de metadados e pesquisa de cobertura | Não importar famílias/arquivos de fonte sem licença específica. Verificar termos de uso e direitos de cada registro. |
| Gráfica Latina | Cartazes de mais de 13 países, técnicas de impressão, idiomas vernaculares, tipografia, lettering e contexto | Curadoria e descoberta de cartazes por país/região | Ponteiro para obra e autor. Não espelhar imagens nem assumir que a coleção autoriza uso comercial. |
| People’s Graphic Design Archive | Arquivo colaborativo de design gráfico, murais, cartazes e letterings | Descoberta de peças e coleções subdocumentadas | Confirmar a página original, autoria, fonte e direitos de cada item; conteúdo enviado por comunidade não equivale a licença uniforme. |
| Modern Graphic Design Archive | História do design com proveniência, reconciliação e gates de publicação | Descoberta de registros e contexto histórico | Usar registros públicos de acordo com as condições individuais; não extrair registros retidos nem inferir licença de imagens. |
| Central Lettering Record / UAL | Fotografias e slides de lettering vernacular, incluindo Reino Unido e partes da Europa | Pesquisa de lettering cotidiano, fachadas, pubs e sinalização | Acervo institucional; imagens e digitalizações requerem licença/condições próprias. |
| Jamrock Museum | Imagens, flyers, poster ephemera, moda e música jamaicana | Pesquisar visualidade de sound systems, dancehall e cultura impressa | Verificar estado de cada coleção e direitos do titular da peça. |
| Dancehall Museum Journal | Pesquisa curatorial de flyers e cultura impressa de dancehall | Fonte secundária para contexto e características de flyers | Citar artigo; não copiar fotografias/arte final sem autorização. |
| Museu Fowler / UCLA | Arte Maroon, incluindo tembe do Suriname | Contextualização cultural e material de tradições Maroon | Direitos de objetos, fotos e comunidade devem ser verificados separadamente. |
| Metropolitan Museum / Smithsonian / Cleveland Museum / UConn | Objetos e estudos de Aymara awayu, molas Guna, TGP e outros materiais | Registro de proveniência, técnica e contexto de objetos | Direitos de metadados e direitos de imagem são distintos; cada obra precisa de checagem própria. |
| UNESCO | Patrimônio cultural imaterial e documentação de tradições como carretas da Costa Rica | Verificar status e contexto histórico de práticas culturais | Citar a ficha; não presumir que fotos ou expressões culturais estejam liberadas para reprodução comercial. |
| Biblioteca Nacional de España / Library of Congress / V&A | Cartazes e história visual da Espanha, Rússia, Cuba e outros países | Fonte institucional para história do cartaz e circulação de influências | Verificar o rights statement de cada objeto antes de baixar ou reutilizar imagem. |

### Regra de dados e imagens por fonte

- Metadados factuais e síntese histórica são itens distintos de imagens digitalizadas, scans de revistas, pôsteres, espécimes tipográficos e fotografias.
- A ficha pode armazenar título, instituição, autor, ano, número de inventário, contexto e URL, quando permitido; não incorporar o bitmap do objeto sem licença.
- O status `publicly_viewable` nunca deve ser convertido em `commercially_reusable`.
- Para comunidades vivas, a licença legal não elimina a necessidade de contextualização, atribuição e respeito ao patrimônio cultural.
