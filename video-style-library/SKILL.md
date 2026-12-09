---
name: video-style-library
description: Consultar, comparar, aplicar e reutilizar estilos e prompts da biblioteca audiovisual TS Digitais V01–V30, com preview, origem e direitos separados.
---

# TS Digitais — Video Style & Prompt Library

## Objetivo

A biblioteca de estilos é a fonte canônica de direção visual audiovisual do ecossistema TS Digitais. Ela reúne o catálogo privado V01–V30, presets locais do painel, prompts reutilizáveis, referências visuais e estilos de motion. Não é um renderizador nem uma autorização para reutilizar assets de terceiros.

## Antes de escolher um estilo

1. Leia AGENTS.md e visual-design/SKILL.md.
2. Para vídeo, consulte motion-design/SKILL.md, motion-systems/SKILL.md e a Skill especializada do formato (por exemplo, google-flow-product-promo-video/SKILL.md).
3. Consulte get_video_style_catalog para obter o catálogo privado V01–V30.
4. Pesquise search_video_assets pelo código e nome do estilo para localizar prompt, preview, storyboard e material de referência.
5. Quando houver um caminho de arquivo retornado, use get_video_asset para recuperar o conteúdo exato. Preserve o nome e a URL completa da referência ao citá-la em prompts ou briefings.
6. Consulte search_project_prompts para verificar se o projeto atual já tem uma direção aprovada ou um prompt pertinente.

## Como aplicar

- Preserve o prompt-fonte do estilo. Não o reduza a um rótulo como "cinematográfico" ou "viral".
- Combine a gramática visual do estilo com o Brand Profile, o objetivo comercial, o público, o formato, os assets aprovados e os fatos verificados do projeto.
- Descreva o que fica fixo e o que pode variar: luz, paleta, lente, enquadramento, movimento, ritmo, tipografia, transições, textura, áudio e composição.
- Não copie a campanha, copy, identidade, logo, personagem ou composição distintiva de terceiros. Extraia princípios e produza uma execução original.
- Para produto, preserve modelo, forma, proporções, acabamento, marcações e acessórios reais.
- Para publicidade, use somente benefícios, métricas, certificações, clientes e claims confirmados.
- Quando o destino for Google Flow / TS Flow Bridge, siga prompt-batch-output-standard/SKILL.md e seu envelope de parsing. Não coloque legendas ou ALT dentro do prompt de imagem.
- Para vídeo, chame video_route_plan antes de selecionar a execução. Um estilo não comprova que existe um renderizador conectado.
- Não iniciar geração que consuma créditos sem estimativa e confirmação humana separada.

## Previews e direitos

- Um preview serve para reconhecer a linguagem visual; não é necessariamente um asset reutilizável.
- Assets importados da biblioteca privada podem estar marcados como not_verified. A presença no R2 não comprova licença, autoria, atribuição ou autorização comercial.
- Não baixar, editar ou republicar previews de terceiros automaticamente.
- Se não existir preview visual real, o painel pode apresentar uma amostra ilustrativa gerada a partir dos metadados. Identifique-a como amostra ilustrativa, não como render original do estilo.
- Preserve a origem, nome do arquivo, URL completa e estado de direitos em qualquer referência usada.

## Prompt reutilizável

Ao copiar ou adaptar um prompt, inclua:
- nome e código do estilo;
- direção visual completa;
- contexto e objetivo do projeto;
- formato e duração somente quando conhecidos e suportados;
- identidade de marca e assets oficiais;
- movimentos, luz, composição, tipografia, ritmo e áudio relevantes;
- restrições negativas específicas do produto/marca;
- instrução para não inventar fatos, assets, interfaces ou resultados.

## Fallback

Se o catálogo privado não estiver disponível:
1. Use os presets locais de creative-skill-router.ts e os oito estilos documentados em ia-config/skills/video-style-index/SKILL.md.
2. Informe que está usando o catálogo local de fallback.
3. Não invente os estilos privados V01–V30 nem seus previews.
4. Não interrompa o trabalho quando um prompt local for suficiente.

## Infraestrutura

Consulte video-production-engine para diferenciar:
- ComfyUI: runtime de workflow; exige host GPU real e endpoint autenticado.
- Kaggle / Colab: notebooks com sessão e GPU de disponibilidade/cota dinâmica; não são servidores permanentes por padrão.
- Hugging Face ZeroGPU: inferência compartilhada com cota limitada; não é um renderizador geral de vídeos longos.
- Hugging Face Jobs: computação paga; não iniciar sem autorização explícita.
- Tailscale: conectividade privada entre máquinas; não fornece GPU, VRAM ou computação.
- FFmpeg / Remotion: composição e edição determinística; só renderizam quando há runner real com acesso aos arquivos.
- Google Flow: geração manual via Bridge; conferir modelo, duração, resolução e créditos antes de confirmar.

Apenas um health check autenticado e um teste de arquivo/saída podem promover um executor de "manual-session" ou "not-connected" para "available".
