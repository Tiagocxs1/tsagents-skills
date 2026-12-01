# Copywriting Registry — skills, agentes e squads

**Inventário e roteamento:** 01/12/2026  
**Objetivo:** localizar a especialidade certa, preservar os originais em inglês e oferecer adaptações próprias para português brasileiro.

Este documento é o índice operacional das skills locais, módulos upstream, perfis de agentes e squads de copy. Ele não instala agentes ou MCPs. A existência de um diretório, submódulo ou perfil não comprova que o runtime o carregou nem que suporta delegação.

## 1. Regra de idioma: inglês e PT-BR coexistem

A biblioteca é multilíngue. Não traduzir tudo para português nem limitar a produção ao inglês.

A escolha é determinada, nesta ordem:

1. Idioma explicitamente solicitado.
2. Idioma do público e mercado de destino.
3. Idioma dos materiais aprovados e da voz da marca.
4. Padrão registrado no Brand Profile.

Para conteúdo em inglês, manter os originais e módulos orientados ao inglês. Para conteúdo destinado ao Brasil, aplicar a camada PT-BR local. Quando houver necessidade das duas línguas, produzir versões independentes, não uma tradução literal nem uma mistura automática.

| Idioma de saída | Camada de idioma | Revisão de naturalidade |
|---|---|---|
| Português brasileiro | [copywriting-pt-br](../copywriting-pt-br/SKILL.md) | [humanizer-pt-br](../humanizer-pt-br/SKILL.md) + [prose-quality-pt-br](../prose-quality-pt-br/SKILL.md) |
| Inglês | Skills originais em inglês; selecionar o módulo upstream por formato | [humanizer original](../humanizer/SKILL.md) e módulos Hedgehog em inglês, respeitando o escopo de cada ferramenta |
| Outro idioma | Skill e revisor nativos/validados para o idioma; confirmar suporte antes de pontuar | Não aplicar automaticamente heurísticas PT-BR ou EN |

**Importante:** os adaptadores PT-BR são criações locais. Eles não substituem, editam ou apagam os repositórios originais.

## 2. Skills locais: fontes principais

| Skill | Papel | Quando selecionar | Idioma/limite |
|---|---|---|---|
| [copy-engineering](../copy-engineering/SKILL.md) | Copy geral, resposta direta, anúncios, vídeos curtos, VSL e CTAs | Copy comercial ou roteiro sem uma especialidade mais específica | O arquivo tem conteúdo e exemplos em PT-BR; adaptar ao inglês somente quando o briefing pedir e sem assumir que as heurísticas locais são universais |
| [copy-thief](../copy-thief/SKILL.md) | Página de vendas, advertorial, pré-venda e VSL para tráfego frio; exige diagnóstico e aprovação da estrutura | Landing page de conversão ou carta de vendas com oferta definida | Padrão PT-BR; pode escrever em inglês quando o público/briefing pedir. Regras particulares de pontuação do autor não são padrão global |
| [social-content-system](../social-content-system/SKILL.md) | Orquestra pesquisa, estratégia, calendário, copy, direção criativa e mensuração social | Qualquer planejamento ou produção de conteúdo social | Multi-marca e multilíngue; a língua é definida pelo mercado e briefing |
| [article-writing](../article-writing/SKILL.md) | Artigos, guias, newsletter editorial e conteúdo longo | Conteúdo editorial em que estrutura, voz e fontes importam | Multilíngue por amostras e público; manter o checklist editorial compartilhado |
| [design-driven-copywriter](../design-driven-copywriter/SKILL.md) | Microcopy e textos dimensionados para interfaces, peças gráficas e layouts | Texto precisa respeitar hierarquia, área e função visual | Neutro de marca; idioma definido por projeto |
| [content-engine](../content-engine/SKILL.md) | Reaproveitamento e distribuição de conteúdo entre canais | Transformar uma peça existente em variações por canal | Complementar; não executar junto do Social Content System sem necessidade |
| [social-media-creative](../social-media-creative/SKILL.md) | Execução visual de formatos sociais | Quando copy vai compor arte, carrossel, Story, Reel ou thumbnail | Complementa a redação; não substitui o copywriter |
| [humanizer](../humanizer/SKILL.md) | Revisão de padrões de escrita orientados ao inglês | Edição de textos em inglês | Não usar suas listas lexicais como detector de PT-BR |
| [copywriting-pt-br](../copywriting-pt-br/SKILL.md) | Adaptação de idioma, mercado e naturalidade para o Brasil | Toda copy com público brasileiro | Camada de idioma; combinar com uma skill de formato |
| [humanizer-pt-br](../humanizer-pt-br/SKILL.md) | Humanização e revisão de naturalidade em português brasileiro | Revisar copy ou artigo em PT-BR | Não é detector de autoria; não usa listas inglesas |
| [prose-quality-pt-br](../prose-quality-pt-br/SKILL.md) | Qualidade de prosa, gramática, legibilidade e factualidade em PT-BR | Revisão editorial independente | Não produz score numérico sem método validado para português |

### Regra de seleção

Escolher **uma skill principal de formato** e adicionar somente as camadas complementares necessárias. Exemplo: carrossel PT-BR = Social Content System + copywriting-pt-br + social-copywriter; revisão final PT-BR = humanizer-pt-br ou prose-quality-pt-br. Não carregar todos os módulos de copy para toda peça.

## 3. Skills upstream preservadas

Os seguintes repositórios ficam em submódulos. Não editar os diretórios upstream para criar adaptações. Consultar o arquivo original de cada módulo necessário.

### 3.1 Social Media Skills

Caminho local: upstream/social-media-skills/skills/  
Origem: [social-media-skills/skills](https://github.com/social-media-skills/skills)  
Commit fixado: f28cef2b7067ec64e79c9d85421c022c06659e03.

**Skills diretamente ligadas a redação e formato:**

- hook-writer
- caption-writer
- carousel-writer
- story-writer
- storytelling-and-narrative
- linkedin-post-writer
- thread-writer
- text-post-and-microblog
- threads-post
- reels-script
- tiktok-script
- short-form-video-script
- scripting-and-storyboarding
- email-and-newsletter
- educational-content-and-how-to
- social-proof-and-testimonials
- reply-and-comment-writer
- writing-style-and-tone

Módulos complementares de pesquisa, estratégia, pilares, calendário e distribuição estão roteados em [social-content-system](../social-content-system/SKILL.md).

### 3.2 Corey Haines — Marketing Skills

Caminho: upstream/marketing-skills-corey/skills/  
Origem: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)  
Commit fixado: 2bf95edb4ebd37198ab7fd18b99ba95c2145ec64.

Módulos úteis:
- copywriting
- copy-editing
- ad-creative
- cold-email
- emails
- content-strategy
- social
- marketing-psychology

As skills têm nomes iguais aos de outras coleções. Usar aliases explícitos no contexto e nos registros: corey-copywriting, corey-copy-editing, corey-ad-creative. Não referenciar apenas copywriting quando houver ambiguidade.

### 3.3 Kostja94 — Marketing Skills

Caminho: upstream/marketing-skills-kostja/  
Origem: [kostja94/marketing-skills](https://github.com/kostja94/marketing-skills)  
Módulos relevantes:
- content/copywriting
- content/article
- channels/owned/email-marketing
- pages/marketing/landing-page
- pages/marketing/services
- pages/brand/home
- pages/brand/about

Aliases: kostja-copywriting, kostja-article, kostja-landing-page, kostja-email-marketing. Algumas skills são modelos especializados de páginas, não redatores universais.

### 3.4 Alireza Rezvani — Claude Skills

Caminho: upstream/alireza-claude-skills/  
Origem: [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)  
Módulos identificados no pacote:
- copywriting
- copy-editing
- ad-creative
- cold-email
- email-sequence
- content-production
- content-strategy
- social-content
- content-humanizer
- social-media-manager
- social-media-analyzer
- content-creator (marcado como deprecated no inventário consultado)

Aliases: alireza-copywriting, alireza-copy-editing, alireza-ad-creative, alireza-content-humanizer. Verificar scripts e escopo de idioma antes de usar as notas automatizadas.

### 3.5 Hedgehog — Prose Engineering

Caminho: upstream/hedgehog-prose-engineering/  
Origem: [skyf0xx/hedgehog-core-copywriting-prose-engineering](https://github.com/skyf0xx/hedgehog-core-copywriting-prose-engineering)

Módulos:
- ad-copy
- direct-response-copy
- hedgehog-copywriting-loop
- landing-page-copy
- prose-quality
- tells-detector
- tweet-copy

Os verificadores e scripts avaliados usam listas, padrões e métricas focados em inglês, inclusive análise de sílabas/readability, regex de vocabulário e heurísticas de frase. São complementos para inglês, não árbitros de português. Para PT-BR, usar os adaptadores locais humanizer-pt-br e prose-quality-pt-br.

O pacote pode exigir Node.js recente, pnpm e instalação de dependências. Não executar instaladores ou scripts sem verificar versão, permissões, dependências e efeitos.

### 3.6 Skills Marketing BR

Caminho: upstream/skills-marketing-br/  
Origem: [tiago1002bravy/skills-marketing](https://github.com/tiago1002bravy/skills-marketing)

O módulo creative-meta-ads é útil para produção de criativos Meta Ads em português. É complementar à estratégia e à copy, não substitui pesquisa de público, validação de claims ou revisão de política.

## 4. Agentes locais

Os perfis abaixo são briefs para subagentes ou etapas sequenciais. Não são processos autônomos nem provam que o runtime suporta paralelismo.

| Agente | Função | Acionar quando |
|---|---|---|
| [Copy Chief](../agents/copy-chief.md) | Roteia, escolhe um especialista e coordena QA | Tarefa de copy com mais de uma especialidade ou risco de sobreposição |
| [Social Copywriter](../agents/social-copywriter.md) | Escreve hooks, legendas, carrosséis, Stories e roteiros completos | Conteúdo social |
| [Social Content Strategist](../agents/social-content-strategist.md) | Objetivos, posicionamento editorial, pilares, mix e calendário | Estratégia e planejamento social |
| [Social Intelligence Researcher](../agents/social-intelligence-researcher.md) | Pesquisa de público, perguntas, linguagem, concorrência e fontes | A copy depende de descoberta/evidência |
| [Social Performance Analyst](../agents/social-performance-analyst.md) | Mede resultados e registra aprendizados | Revisão de desempenho com dados disponíveis |
| [Ad Creative Strategist](../agents/ad-creative-strategist.md) | Hipóteses de mensagem, ângulos e conceitos para anúncios | Campanha e criativo de performance |
| Creative Director | Direção criativa, narrativa visual e integração com copy | Quando o texto precisa nascer junto da direção visual |

Quando a plataforma não permitir delegação real, executar em sequência e declarar somente o que de fato foi feito.

## 5. Squads no repositório TS Agents

Origem: [Tiagocxs1/tsagents](https://github.com/Tiagocxs1/tsagents/tree/main/squads). São coleções de perfis e manifests separados deste repositório.

| Squad | Volume identificado | Papel no fluxo | Link |
|---|---:|---|---|
| Copy Squad | 23 agentes | Especialistas de resposta direta, anúncios, headlines, e-mail, VSL, consciência e narrativa | [squads/copy-squad](https://github.com/Tiagocxs1/tsagents/tree/main/squads/copy-squad) |
| Hormozi Squad | 15 agentes | Oferta, valor, aquisição, leads, conteúdo, anúncios e retenção | [squads/hormozi-squad](https://github.com/Tiagocxs1/tsagents/tree/main/squads/hormozi-squad) |
| Storytelling | 12 agentes | Narrativa, histórias, tensão, estrutura e storytelling | [squads/storytelling](https://github.com/Tiagocxs1/tsagents/tree/main/squads/storytelling) |
| Brand Squad | 15 agentes | Posicionamento, voz e estratégia de marca | [squads/brand-squad](https://github.com/Tiagocxs1/tsagents/tree/main/squads/brand-squad) |
| Content Marketing | 2 agentes | Conteúdo e busca | [squads/content-marketing](https://github.com/Tiagocxs1/tsagents/tree/main/squads/content-marketing) |
| SEO Content Creation | 3 agentes | Planejamento, redação e auditoria SEO | [squads/seo-content-creation](https://github.com/Tiagocxs1/tsagents/tree/main/squads/seo-content-creation) |
| Traffic Masters | 16 agentes | Mídia, tráfego, anúncios e performance | [squads/traffic-masters](https://github.com/Tiagocxs1/tsagents/tree/main/squads/traffic-masters) |

**Uso recomendado:** selecionar um especialista ou um pequeno grupo de funções complementares. Não executar os 22 especialistas do Copy Squad em toda copy. O Copy Chief local faz o roteamento; o squad é uma fonte opcional de papéis especializados.

**Limites de runtime identificados na auditoria:** os arquivos do Copy Squad estavam configurados como subagentes, com whenToUse vazio e modelo anthropic/claude-sonnet-4-6 fixo. Isso não comprova compatibilidade automática com todos os runtimes. Antes de depender de delegação, testar no Team Builder e confirmar suporte ao modelo/ID configurado. Os arquivos de persona devem ser usados como referência de técnicas e metodologias, não para fingir ser ou imitar diretamente uma pessoa real, viva ou falecida.

O README do repositório TS Agents anuncia números globais de skills e comandos que não estavam representados em diretórios correspondentes na árvore principal examinada. Para integração, confiar nos arquivos e manifests efetivamente presentes, não apenas nas contagens anunciadas.

## 6. Matriz de roteamento por tarefa

| Pedido | Fluxo primário | Complementos |
|---|---|---|
| Post, Story, carrossel ou Reel | Social Content System + Social Copywriter | Pesquisa se faltar contexto; PT-BR layer quando o público for brasileiro; visual skills quando houver arte |
| Landing page ou carta para tráfego frio | Copy Thief | Pesquisa/Brand Profile, referência de oferta e QA de compliance |
| Anúncio de conversão | Ad Creative Strategist + copy-engineering ou skill upstream de ads | Copywriting PT-BR ou inglês; revisão de política atual e prova |
| Oferta e proposta de valor | Hormozi Squad como método + pesquisa da oferta | Copy Chief; não aceitar números ou promessas sem evidência |
| E-mail de venda ou sequência | Corey/Kostja/Alireza conforme o objetivo; escolher um | Copy Chief; revisão de voz, entregabilidade e compliance |
| Artigo, guia ou newsletter editorial | Article Writing | SEO/research quando necessário; prose-quality no idioma final |
| UX, interface, banner ou arte | Design-Driven Copywriter | Visual Design, Typography Master e revisão visual |
| Edição de texto existente | Copy Editing apropriado ao idioma | Humanizer e Prose Quality na língua de publicação |
| Copy em inglês | Skills upstream originais em inglês | Humanizer original e Hedgehog em inglês, se compatível com o formato |
| Copy em PT-BR | Skill especialista + copywriting-pt-br | humanizer-pt-br e/ou prose-quality-pt-br |

## 7. Regras globais de qualidade

- Não inventar provas, avaliações, depoimentos, contagens, resultados, garantias, preços, autoridade ou escassez.
- Não usar dois gatilhos psicológicos como exigência mecânica. A mensagem precisa de um motivo real para existir, não de uma lista de vieses.
- Não declarar que uma fórmula, palavra, comprimento, estrutura ou pontuação garante conversão.
- Não aplicar regras específicas de um autor, marca ou cliente como padrão universal.
- Não imitar diretamente pessoas reais; converter a referência em princípios e técnicas gerais.
- Não aplicar regras de inglês a PT-BR nem regras de PT-BR a inglês.
- Não forçar 155 caracteres em meta description. O Google pode truncar snippets conforme dispositivo e consulta; priorizar clareza e alinhamento com a página.
- Não adicionar FAQ schema universalmente. Usar dados estruturados somente quando representarem conteúdo visível, útil e elegível ao tipo de resultado.
- Não repetir palavras-chave em locais fixos por checklist. Cobrir intenção e tópicos com naturalidade.
- Conferir políticas de anúncios diretamente nas fontes atuais da plataforma, sobretudo em saúde, finanças, atributos pessoais e categorias restritas.
- Não publicar, agendar, impulsionar nem gastar verba sem autorização explícita.

## 8. Como usar submódulos com segurança

Inicializar somente o submódulo necessário. Não usar git submodule update --init --recursive como padrão, pois há projetos grandes no repositório.

Exemplo para inicializar somente Social Media Skills:

~~~bash
git submodule update --init upstream/social-media-skills
~~~

Exemplo para a coleção de copy do Corey:

~~~bash
git submodule update --init upstream/marketing-skills-corey
~~~

A pasta e o arquivo-fonte disponíveis não significam que todas as skills estejam carregadas no contexto de execução.

## 9. Pendências de validação operacional

- Testar a descoberta das skills locais no runtime que será usado e confirmar o caminho esperado pelo loader.
- Testar o Copy Chief com exemplos reais em PT-BR e inglês, sem delegação fictícia.
- Validar separadamente os módulos de Copy Squad no Team Builder; não presumir que o modelo fixo e o campo whenToUse vazio sejam aceitos.
- Se futuramente for criado score numérico de PT-BR, documentar método, corpus, licença, cobertura regional e validação com revisores brasileiros antes de integrá-lo como gate.
