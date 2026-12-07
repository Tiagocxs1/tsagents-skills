# Guardian Seg — Diretrizes de conteúdo social

Aplicar com `social-media-creative/SKILL.md`, `visual-design/SKILL.md` e `visual-quality-review/SKILL.md`. A identidade e os claims válidos estão em [BRAND-PROFILE.md](./BRAND-PROFILE.md).

## Pilares editoriais

1. **Educação e prevenção:** hábitos de segurança, uso correto de sistemas e importância de projeto/manutenção. Conteúdo útil, sem alarmismo.
2. **Soluções para condomínios:** portaria remota/autônoma, controle de acesso, visitantes, entregas, app e integração de sistemas.
3. **Empresas e residências:** monitoramento de alarme e imagem, câmeras, manutenção e projetos adaptados ao ambiente.
4. **Tecnologia e bastidores autorizados:** equipamentos Intelbras, integração, equipe, processos e central — sem revelar informação operacional sensível.
5. **Confiança e prova:** tempo de atuação, cobertura regional, indicadores internos validados, cases autorizados e certificações/parcerias confirmadas.
6. **Conversão local:** orçamento, vistoria técnica e conversa com especialista.

## Mistura inicial a calibrar no calendário

Não é uma obrigação matemática, apenas ponto de partida para distribuir os assuntos:
- 30% educação e prevenção;
- 25% condomínios/portaria;
- 20% soluções para residências e empresas;
- 15% prova e tecnologia;
- 10% conversão direta.

Ajustar à prioridade comercial da Guardian e ao desempenho do perfil. Não inventar datas comemorativas ou usar datas apenas para preencher o calendário.

## Formatos

- Post único para um benefício, alerta técnico ou comunicado.
- Carrossel para explicação passo a passo, diferenças entre soluções ou checklist.
- Reels para demonstração real, detalhe de equipamento, equipe ou procedimento aprovado.
- Stories para perguntas, enquete simples, bastidores autorizados e CTA para orçamento.
- Depoimento/case somente com autorização e dados verificáveis.

## Regras de execução

- Alternar conteúdos para síndicos/administradoras, empresas e residências.
- Não repetir a mesma composição em sequência; preservar a identidade sem deixar o feed monótono.
- Usar as cores Guardian e não usar verde.
- Um foco e um CTA principal por peça.
- Texto da arte curto; explicação complementar vai para a legenda.
- Checar números, telefone, nome de serviço, cobertura, data e claims antes de exportar.
- Verificar safe zones e especificações atuais do Instagram antes de produzir os arquivos.
- Não criar vagas, “trabalhe conosco” ou material de recrutamento.
- Não agendar nem publicar sem aprovação expressa.


## Direção de arte publicitária Guardian — obrigatória

Antes de criar qualquer peça, ler [VISUAL-ART-DIRECTION.md](https://github.com/Tiagocxs1/tsagents-skills/blob/main/brands/guardianseg/VISUAL-ART-DIRECTION.md). A linguagem aprovada combina campos navy estruturais, fotografia integrada em janela/máscara assimétrica, bordas diagonais vermelhas, headline display condensada e blocos de copy desenhados como parte da composição. O par horizontal 16:9 deve parecer a referência larga: painel de copy navy à esquerda, fotografia arquitetônica contínua no centro e painel de copy navy à direita, com recortes diagonais vermelhos nos limites da foto. O post vertical 4:5 deve parecer a referência vertical: placa navy em camadas, fotografia recortada lateralmente, faixa vermelha inclinada para destacar uma palavra, apoio e CTA vermelho. A fotografia não é simplesmente um fundo para texto. Preservar a regra de logo/swipe/CTA apenas na capa e no último slide do carrossel completo.

## Carrossel panorâmico 4:1 — cinco slides 4:5

Quando a pauta comportar cinco slides 4:5 e a interface/modelo aceitar 4:1, criar uma única geração panorâmica e um único prompt CARROSSEL. Dividir a imagem em cinco faixas iguais de 20%; cortes em 20%, 40%, 60% e 80%; cada faixa gera um slide 1080 × 1350 depois da normalização do panorama inteiro para 5.400 × 1.350.

- Tratar as cinco faixas apenas como coordenadas matemáticas de recorte e áreas seguras para copy. A cena deve ser única e contínua, com foreground, midground e background coerentes, arquitetura, perspectiva, iluminação e materiais conectados pelas quatro emendas. Não criar cinco fundos, quadros, cards ou layouts.
- Narrativa-base: slide 1 capa/abertura; slide 2 problema/contexto; slide 3 solução/método; slide 4 benefícios/resultado; slide 5 CTA/fechamento. Ajustar à copy aprovada, sem forçar conteúdo.
- Slide 1: logo PNG original Guardian e “ARRASTE PARA O LADO →”. Slides 2–4: progressão sem logo, swipe ou CTA final. Slide 5: CTA aprovado e logo original.
- Reservar pelo menos 2,0% da largura de cada slide livre em cada lateral. Manter copy, rostos, mãos, produto, logo e CTA longe das quatro linhas de corte.
- Variar a posição dos blocos de copy sem alterar arbitrariamente a escala. Quando necessário, manter o mesmo cap-height de headlines e apoios em todos os cinco slides.
- Elementos de arquitetura, luz, superfícies e grafismos podem atravessar as emendas. Não desenhar linhas, divisores, gutters, molduras, painéis ou faixas vazias.
- Produtos Intelbras identificáveis exigem referência visual oficial exata. Integrar em foreground com escala e sombra plausíveis, sem inventar equipamentos ou sugerir instalação de cliente.
- Preservar a paleta Guardian `#CB3033`, `#04344C`, `#506A76`, `#00FFFF` e `#FFFFFF`; não usar verde em grafismos. Usar o logo PNG original, nunca redesenhar.
- Confirmar a proporção real antes de fatiar. Normalizar a imagem inteira para 5.400 × 1.350 e só então exportar cinco arquivos 1080 × 1350; nunca esticar nem redimensionar as faixas separadamente. Revisar o panorama inteiro, as quatro emendas e os cinco slides isolados.

Consultar `seamless-carousel-engine/SKILL.md` para geometria, composição contínua, processamento e QA.

## Carrossel panorâmico 8:1 — padrão de teste para dez slides

Quando a pauta justificar um carrossel de dez slides 4:5 e a interface/modelo aceitar 8:1, usar uma única geração panorâmica em vez de cinco gerações de pares. A imagem será dividida em dez faixas iguais de 10% da largura; cada faixa corresponde a um slide 4:5. **O panorama é uma cena publicitária única e contínua — não uma apresentação de dez quadros.** As dez faixas são apenas coordenadas de crop e áreas seguras de copy. Não criar fundos, cenários, molduras, cards, painéis ou pontos focais independentes por faixa.

- Slide 1: capa com gancho, logo original Guardian e sinalização “ARRASTE PARA O LADO →”.
- Slides 2–9: desenvolvimento progressivo, uma ideia principal por slide, sem repetir logo, swipe ou CTA final. A narrativa visual continua dentro do mesmo ambiente e da mesma composição panorâmica.
- Slide 10: fechamento comercial com CTA aprovado e logo original Guardian.
- Planejar uma cena com profundidade real: foreground, midground e background. Manter arquitetura, horizonte, perspectiva, iluminação, sombras e materialidade contínuos. A progressão deve surgir do deslocamento espacial e da revelação natural de detalhes, não da troca de uma cena por faixa.
- Quando o conceito comportar, colocar um produto Intelbras verdadeiro em foreground, usando a referência visual exata do modelo. Integrar escala, perspectiva, foco, oclusão, luz e sombra. Não inventar carcaça, botões, lentes, acessórios, modelos ou recursos; não sugerir que o produto está instalado em cliente Guardian nem que a cena é um case real. Sem referência exata anexada, não usar equipamento identificável.
- Variar a posição e o alinhamento dos blocos de copy dentro das zonas seguras, sem repetir dez vezes o mesmo título/subtítulo no mesmo lugar. Manter identidade tipográfica coerente, sem transformar a arte em cartões ou slides.
- Manter headline e frases dentro de sua própria faixa, com pelo menos 1,5% da largura de cada slide como respiro em cada lateral. Não posicionar rostos principais, produto protagonista, palavras importantes, logo ou CTA sobre as nove linhas de corte.
- Elementos de cenário, arquitetura, materiais e grafismos podem atravessar as emendas para criar continuidade, mas nunca desenhar linhas, divisores, gutters, molduras ou painéis para marcar cortes.
- Preferir tipografia legível em celular; não usar microtexto nem headlines gigantes que encostem às bordas laterais. Evitar dez faixas tipográficas com aparência de template.
- Preservar a identidade Guardian: `#CB3033`, `#04344C`, `#506A76`, `#00FFFF` e `#FFFFFF`; não usar verde em grafismos. Usar o logo PNG oficial sem redesenhar. Produtos identificáveis devem ter referência Intelbras autorizada.
- Confirmar a proporção real e a resolução do arquivo antes do fatiamento, não deformar a imagem e revisar os dez recortes isoladamente e em sequência. Para export final 1080 × 1350, priorizar 4K nativo em 8:1 (aprox. 1.229 × 1.536 px por faixa); 2K/1K servem como prévias, salvo super-resolução validada.

Consultar `seamless-carousel-engine/SKILL.md` para geometria, processamento e fallback técnico.

## Legendas, Social SEO e acessibilidade — padrão obrigatório

Aplicar em toda legenda da Guardian, especialmente em posts e carrosséis do Instagram:

- **100–150 palavras por legenda**, sem contar hashtags.
- **Até cinco hashtags** pertinentes à pauta, ao público e à região; usar menos quando bastarem.
- Aplicar Social SEO com termo principal de busca no início e variações semânticas naturais, considerando serviço/produto, público e localização quando relevantes (por exemplo: App Guardian, aplicativo para condomínio, gestão condominial, monitoramento de alarme, Florianópolis e Grande Florianópolis).
- Não repetir palavras-chave artificialmente nem tratar a seleção editorial como pesquisa de volume. Para alegar volume/tendência, pesquisar e documentar fonte e data.
- Entregar **alt text individual para cada slide/imagem**. Descrever o que realmente aparece e o texto essencial da arte; acessibilidade tem prioridade sobre SEO.
- Alt text escrito antes dos arquivos finais é provisório. Conferir cada descrição com o respectivo render antes da aprovação e publicação.
- Se uma plataforma tiver limite rígido de caracteres incompatível com 100–150 palavras, adaptar apenas o necessário e registrar a exceção.

## Indicadores para avaliação

Quando a equipe compartilhar dados do Instagram, analisar por formato e pilar: alcance, visualizações, retenção de vídeo, salvamentos, compartilhamentos, visitas ao perfil, cliques e contatos. Não atribuir leads a uma publicação sem evidência de origem.

## Pacote de preparação para o calendário

Antes de datar e escrever posts, confirmar apenas o que ainda não está na ficha: prioridade comercial do mês, número de publicações por semana, datas/ações internas, disponibilidade de fotos/vídeos reais e ofertas autorizadas. O restante deve ser reaproveitado do Brand Profile sem reentrevistar a equipe.


## Datas sazonais e comemorativas — biblioteca global

Para Natal, Ano-Novo e futuras datas recorrentes, partir da biblioteca global `seasonal-campaign-library/` do repositório TS Agents Skills. Selecionar conceitos neutros de marca e transcriá-los para Guardian; nunca importar outra paleta, copy comercial, personagem, produto ou claim de cliente diferente. Respeitar integralmente a paleta Guardian (`#CB3033`, `#04344C`, `#506A76`, `#00FFFF`, `#FFFFFF`) e a proibição de verde em grafismos. A versão natalina pode ser vermelho/navy/branco ou outra variação compatível, mas não usar automaticamente o código clássico vermelho/verde. Human Forge aplica-se apenas a pessoas humanas; personagens/animais Guardian seguem seus MASTERs. Produtos Intelbras só com referência visual oficial exata e direitos de uso confirmados. Avisos de recesso, funcionamento, datas, condições e CTAs exigem validação. A adaptação sazonal não deve interromper os pilares editoriais, repetir posts já previstos nem transformar toda data em oferta.
