# Collage Art Direction — fotografia como matéria-prima

## Objetivo

Construir composições editoriais em camadas, com fotografia autêntica, recortes precisos, planos de profundidade e unidade tonal. A colagem precisa parecer uma obra dirigida, não um mural de imagens ou uma montagem de stickers.

## Inventário de assets

Para cada cena, listar:

1. **Imagem-mãe:** fotografia que estabelece o ambiente, a luz e a escala.
2. **Protagonista/recorte:** pessoa, objeto ou detalhe que carrega a narrativa.
3. **Ambiente de apoio:** arquitetura, território, textura, água, vegetação, superfícies ou contexto real.
4. **Fragmentos editoriais:** detalhes ampliados, recortes, mapas, linhas, tipografia ou material gráfico.
5. **Camada atmosférica:** sombra, granulação, luz, névoa ou campo tonal, usada com moderação.
6. **Variações responsivas:** crop alternativo e posição focal para telas estreitas.

Nem toda composição precisa dos seis grupos. Cada asset deve cumprir uma função identificável.

## Gramática de composição

- Escolher um protagonista dominante e uma hierarquia de leitura.
- Trabalhar com planos de fundo, meio e frente; não colocar todos os elementos na mesma profundidade.
- Variar escala e crop de forma deliberada: detalhe extremo, plano médio e contexto amplo podem coexistir se houver continuidade visual.
- Usar oclusão, máscara e sobreposição para sugerir que um recorte pertence ao espaço, em vez de parecer colado por cima.
- Unificar a colagem por luz, temperatura, contraste, grão, densidade tonal e perspectiva.
- Preservar bordas naturais e detalhes do recorte; halos, cabelo recortado artificialmente e contornos brancos involuntários denunciam a montagem.
- Usar mapas, topografia, linhas, tipografia e texturas como informação espacial ou narrativa, não como decoração.
- Reservar espaço negativo antes de inserir o texto. A tipografia deve completar a composição, não disputar com o protagonista.
- Evitar excesso de recortes pequenos, sombras de sticker, bordas aleatórias, molduras repetidas e efeitos de scrapbook sem vínculo com a marca.

## Fotografia e recortes humanos

- Preferir fotografia fornecida, autorizada ou licenciada; registrar a origem e as condições de uso.
- Não apresentar imagem de banco como retrato de um profissional, aluno, cliente, instalação ou local real.
- Para pessoas, seguir `human-forge/SKILL.md` e `ts-photography-director/SKILL.md`: anatomia, expressão, textura, luz, escala e interação plausíveis.
- Se o usuário pedir imagem gerada, manter coerência de identidade entre variações e conferir o resultado visual. Não gerar imagem como etapa automática quando uma fotografia real ou asset fornecido for melhor.
- Recortes fotográficos humanos devem ser imagens raster com transparência quando apropriado; SVG pode definir máscaras, clipping e grafismos, mas não deve substituir a fotografia por uma silhueta vetorial quando a direção pede imagem real.

## Pesquisa territorial e proveniência

Quando a narrativa depende de um lugar:
- pesquisar paisagem, arquitetura, relevo, vegetação, infraestrutura, clima, materiais e cultura visual local;
- distinguir imagens de referência de imagens autorizadas para publicação;
- confirmar que o local representado é realmente o local mencionado;
- evitar cartões-postais genéricos, pontos turísticos sem função e fotografias de outra cidade usadas como atalho;
- registrar URL completa, autor/fonte, licença, atribuição obrigatória, data de consulta e arquivo usado;
- não remover metadados de crédito ou avisos de licença exigidos.

## Pipeline de produção

1. Criar um contact sheet privado dos assets candidatos.
2. Validar resolução, proporção, foco, ruído, iluminação, cor e licença.
3. Selecionar a imagem-mãe e desenhar a composição em miniatura.
4. Produzir recortes e máscaras; revisar bordas em 100% e no tamanho final.
5. Harmonizar tonalidade e perspectiva entre os fragmentos.
6. Testar a composição estática antes de animar.
7. Preparar crops e posições focais por breakpoint.
8. Integrar cada asset ao plano correto da cena e à coreografia.
9. Conferir carregamento, dimensões, fallback, alt text e atribuição.
10. Revisar a cena no navegador em movimento e parada.

## Tratamentos possíveis

- Monocromia: usar quando a forma, textura e gesto são mais importantes que a informação de cor.
- Duotone: limitar a paleta para unir fontes fotográficas diferentes; manter contraste e detalhe.
- Halftone: usar como material editorial em áreas selecionadas, não como filtro universal.
- Fragmentação: separar partes da imagem para criar ritmo e profundidade; manter reconhecível o assunto.
- Papel/rasgo: usar apenas quando a materialidade reforçar o conceito e não transformar a peça em scrapbook genérico.
- Campo de cor: extrair da fotografia ou da identidade da cena; não inserir neon ou gradientes por padrão.

## Aprovação

A colagem passa quando o protagonista é reconhecível, a hierarquia é clara, os planos têm profundidade, a luz parece coerente, os recortes estão limpos, a tipografia respeita o espaço negativo, as fontes/licenças estão documentadas e a composição funciona antes de receber motion.
