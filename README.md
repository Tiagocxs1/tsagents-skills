# TS Agents Skills

Biblioteca pública de skills reutilizáveis para agentes de IA. Cada skill deve ter seu próprio diretório e um arquivo `SKILL.md`; referências, templates, scripts e testes só devem acompanhar a skill quando forem genéricos e reutilizáveis.

## Padrão de organização das skills

- Cada arquivo `SKILL.md` deve ter no máximo **500 linhas**.
- Preferência operacional: 100–250 linhas no arquivo principal, quando a complexidade permitir.
- O arquivo principal contém ativação, missão, fluxo, critérios e roteamento explícito.
- Conhecimento especializado deve ficar em `references/` e ser carregado sob demanda.
- Criar skills separadas quando houver responsabilidades autônomas; não fragmentar apenas para reduzir linhas.
- Manter exemplos sintéticos em `examples/`, quando realmente ajudarem a execução.
- Revisar links internos, instruções de carregamento e contagem de linhas antes do commit.

## Limite deste repositório

Este repositório é uma biblioteca de conhecimento reutilizável, não um espaço de trabalho de clientes ou projetos.

**Pode permanecer aqui:**
- instruções gerais de skills;
- referências a documentação e fontes públicas;
- templates neutros, sem dados reais;
- scripts e testes genéricos necessários às skills;
- exemplos sintéticos, identificados como fictícios.

**Não pode ser publicado aqui:**
- briefing, Brand Profile, estratégia, calendário editorial ou dados operacionais de clientes;
- posts, campanhas, prompts de produção ou quaisquer entregáveis criados para uma marca ou cliente;
- imagens, vídeos, artes, screenshots, exports ou arquivos gerados em trabalhos reais;
- dados comerciais, financeiros, fiscais, cadastrais, contratos, contatos, logs ou configurações de sistemas;
- requests, resultados de execução, relatórios temporários ou arquivos de projeto.

Briefings, fontes privadas e resultados de execução devem ficar no repositório privado do projeto correspondente ou em outro espaço privado autorizado. Uma skill pública pode explicar **como** executar o trabalho, mas nunca deve conter o trabalho real nem dados usados para produzi-lo. Não anexar outputs a GitHub Actions artifacts, releases, Pages, caches ou issues/PRs deste repositório.

## Revisão antes de cada commit

1. Revise o diff completo, não apenas os nomes dos arquivos.
2. Verifique nomes de clientes, domínios, marcas, pessoas, identificadores, URLs privadas, dados fiscais/financeiros e configurações de integrações.
3. Confirme que JSONs são exemplos sintéticos e que imagens/arquivos não são entregáveis reais.
4. Não use este repositório como destino padrão para salvar resultados de ferramentas ou agentes.
5. Em caso de dúvida, mantenha o material fora do repositório público e use o espaço privado do projeto.
6. Confirme que todo `SKILL.md` alterado respeita o teto de 500 linhas e que referências citadas existem.

A exclusão de um arquivo da versão atual não apaga automaticamente suas versões anteriores do histórico Git.

## Skills

- [Frontend Design Intelligence](./design-taste-frontend/SKILL.md) — direção de arte e engenharia de frontend com módulos especializados sob demanda.
- [Browser Visual QA](./browser-visual-qa/SKILL.md) — testes reais de navegador, screenshots, regressão visual e fluxos de interação com Playwright.
- [Global Cultural Intelligence](./global-cultural-intelligence/SKILL.md) — pesquisa e adaptação de contexto cultural, lifestyle, território, sazonalidade e referências locais para campanhas e experiências globais.
- [Copy & Transcreation BR](./copy-transcreation-br/SKILL.md) — transcriação em português brasileiro, variação regional, sotaques escritos responsáveis e adaptação por praça.
- [Atlas Cultural e de Lifestyle do Brasil](./global-cultural-intelligence/references/brazil-cultural-atlas.md) — índice nacional, dados do Censo 2022 e acesso aos 27 perfis por UF.
- [Índice dos 27 perfis brasileiros](./global-cultural-intelligence/references/brazil/README.md) — Norte, Nordeste, Centro-Oeste, Sudeste e Sul.
- [Editorial Collage & Cinematic Scroll Motion](./editorial-collage-cinematic-motion/SKILL.md) — direção de arte e engenharia de cenas fotográficas com colagem, câmera vinculada ao scroll, zoom, espaço negativo, parallax em múltiplos planos e QA visual.
- [Website Reconstruction Cloner](./website-reconstruction-cloner/SKILL.md) — reconstrução autorizada de sites com Playwright, medição de CSS/DOM, inventário de assets, responsividade, comparação visual e opções gratuitas.
- [Creative Art Direction](./creative-art-direction/SKILL.md) — desenvolvimento de conceitos publicitários, visual hooks, metáforas, surrealismo, humor, ilusão de ótica e espaço negativo.
- [Graphic Illusionism](./graphic-illusionism/SKILL.md) — pesquisa e criação de ilusões gráficas autorais; inclui taxonomia de 18 famílias perceptivas, mecanismos, técnicas, referências e laboratório de experimentação.
- [Visual Composition Library](./visual-composition-library/SKILL.md) — catálogo e método para selecionar, combinar e aplicar técnicas de composição em design, publicidade, fotografia, colagem, tipografia, profundidade e motion.
- [Graphic Design Layout Systems](./graphic-design-layout-systems/SKILL.md) — arquitetura de layouts profissionais, tipografia integrada, colagem, hierarquia, produção híbrida/editável e gates de aprovação gráfica.
- [TS Photography Director](./ts-photography-director/SKILL.md) — direção fotográfica, composição, iluminação, câmera, fotografia espontânea, análise de referências e engenharia de prompts.
- [Human Forge](./human-forge/SKILL.md) — plausibilidade humana, anatomia, expressão, pele, olhos, cabelo, comportamento e continuidade visual.


## Audiovisual, 3D and spatial production

### Direction and film production
- [Cinematic 3D Drone Film](./cinematic-3d-drone-film/SKILL.md) — mapa → cidade 3D → voo FPV/drone, previs, câmera, som e render.
- [Hybrid VFX Matchmove](./hybrid-vfx-matchmove/SKILL.md) — câmera rastreada, chroma, clean plate, composição e speed ramps.
- [Character Continuity Multi-shot](./character-continuity-multishot/SKILL.md) — character bible, shot bible, referências e consistência de planos.
- [Generative Animation Pipeline](./generative-animation-pipeline/SKILL.md) — storyboard, animatic, 2D→3D e interpolação generativa.
- [Optical Illusion VFX](./optical-illusion-vfx/SKILL.md) — perspectiva forçada, miniaturas, truques práticos e loops.
- [Narration-driven Motion Essay](./narration-driven-motion-essay/SKILL.md) — narração, imagens pesquisadas, pontilhismo, câmera 3D e legendas.
- [Procedural Animation & Sound](./procedural-animation-sound/SKILL.md) — Geometry Nodes, loops rítmicos e áudio derivado do movimento.
- [AI Film Production Governance](./ai-film-production-governance/SKILL.md) — ledger de assets, prompts/modelos, aprovações, custos e direitos.

### Cidades, captura e web imersiva
- [Geospatial City Reconstruction](./geospatial-city-reconstruction/SKILL.md) — OSM, DEM, COLMAP, LiDAR, fotogrametria e 3DGS.
- [Spatial Video / 4DGS](./spatial-video-4dgs/SKILL.md) — captura volumétrica multicâmera, calibração, Blender rig e QA.
- [Immersive Spatial Web](./immersive-spatial-web/SKILL.md) — CesiumJS, MapLibre, Three.js, LOD, performance e acessibilidade.
- [Rust3D Agent Studio](./rust3d-agent-studio/SKILL.md) — MCP/CLI experimental e preflight Linux.

### Agentes e execução
- [TS Video Producer](./agents/ts-video-producer/AGENT.md) — diretor audiovisual e produtor técnico.
- [TS Spatial Experience Director](./agents/ts-spatial-experience-director/AGENT.md) — direção de experiências 3D para sites.
- [MCP registry](./mcps/README.md) — integrações MCP, condições de uso e segurança.
- [Workflow recipes](./workflows/README.md) — sequências executáveis de vídeo, cidades e VFX.
- [Vendored licensed source](./upstream/README.md) — skills, scripts, referências e MCPs realmente incluídos com suas licenças.
