# TS Digitais — Vector Studio (remote)

O Vector Studio executa remotamente no GitHub Actions. Nenhuma dependência de Python, Rust, Cairo, VTracer ou renderização SVG precisa ser instalada no computador do usuário.

## Prompt mestre de renderização

Antes de criar cenas fotorrealistas, retratos, vetorização de fotografia ou objetos 3D em SVG puro, consulte obrigatoriamente:

- [PROMPT-MESTRE-VECTOR-REALISM-SVG-ENGINE.md](./PROMPT-MESTRE-VECTOR-REALISM-SVG-ENGINE.md)

O prompt diferencia SVG híbrido, vetorização raster→SVG e síntese ótica 3D em SVG puro; define diagnóstico, camadas, critérios de qualidade, custos, direitos dos assets e validação visual. É a referência de direção técnica para novos fluxos — não substitui a revisão das skills de marca/social/design aplicáveis.

## O que o pipeline entrega

- SVG híbrido autocontido com fotografia JPEG incorporada em Base64.
- PNG renderizado a partir do SVG final.
- Adaptações para feed 4:5, story 9:16 e quadrado 1:1.
- Vetorização experimental da fotografia com VTracer, separada do master fotográfico.
- PNG renderizado da versão vetorizada.
- Foto de origem, legenda, alt text e relatório técnico/proveniência.
- Upload temporário para Cloudflare R2, usando GitHub Actions OIDC (sem token Cloudflare estático no GitHub). O job agora falha se o upload/verificação HEAD falhar; o artefato de fallback do GitHub fica retido por até 90 dias.
- Verificação HTTP HEAD de cada URL publicada: status, Content-Type e Content-Length são conferidos antes do job concluir.

**Regra de fidelidade:** para aparência fotográfica real, a fotografia original é preservada no SVG híbrido. A saída VTracer é uma interpretação por regiões/caminhos e não substitui a fotografia nem promete equivalência pixel a pixel.

## Como executar

1. Edite `vector-studio/requests/active.json` com a foto pública e os textos.
2. Faça commit do JSON na branch `main`. Isso inicia automaticamente o workflow.
3. Abra Actions → “Vector Studio — remote SVG pipeline”.
4. Baixe o artefato `vector-studio-N` ou use as URLs temporárias registradas em `remote-assets.json`.

Também é possível executar manualmente em Actions → workflow → Run workflow e selecionar outro JSON dentro de `vector-studio/requests/`.

## Infraestrutura e custos

- Runner: GitHub-hosted Ubuntu 24.04, 4 vCPU / 16 GB RAM.
- O repositório é público; runners padrão hospedados pelo GitHub são gratuitos em repositórios públicos, conforme as regras atuais do GitHub Actions.
- O job não usa GPU, HF Jobs, APIs de imagem pagas nem credenciais persistentes.
- Cloudflare Worker `ts-svg-assets` é apenas API de upload/download; vetorização continua no runner.
- Código do Worker versionado em `vector-studio/cloudflare-worker.js`; deployment atual: `ts-svg-assets.tiagocxs-tdb.workers.dev`.
- O Worker aceita uploads assinados com GitHub OIDC somente para o repositório `Tiagocxs1/tsagents-skills`, branch `main` e workflow `vector-studio.yml`. A assinatura RS256 é validada usando as chaves públicas do GitHub. A verificação usa o `sub` atual com IDs imutáveis de proprietário/repositório e mantém compatibilidade com o formato legado.
- Os arquivos publicados podem ser consultados por `GET` e testados por `HEAD` em `/file/{run_id}/{filename}`.
- O armazenamento é R2 privado servido pelo Worker em links temporários, sob `images/vector-studio/{run_id}/`.
- A regra de lifecycle existente para o prefixo `images/` remove os objetos após 7 dias (a exclusão do R2 é assíncrona).
- O artefato do GitHub Actions fica retido por até 90 dias; os links do Worker e objetos no R2 continuam temporários por 7 dias. Baixe/exporte antes do prazo. Para arquivo privado permanente será necessária uma camada dedicada de autenticação e retenção; não tratar esses links temporários como arquivo permanente.

## Segurança e direitos

- O script aceita imagens apenas de domínios Pexels, com redirecionamentos revalidados.
- A licença é registrada junto com a URL de origem e o fotógrafo. O usuário deve conferir direitos de terceiros retratados e não sugerir que o local/pessoas endossam a marca.
- Não inclua segredos em request JSON ou no repositório.
- Não publica nem agenda conteúdo em redes sociais.

## Desenvolvimento

- Runtime Python 3.12.
- VTracer pinado em 1.0.0-alpha.4 (API Python Config atual).
- Renderização PNG via CairoSVG.
- O job valida a estrutura XML, a imagem embutida, assinatura JPEG e dimensões finais dos PNGs.

## Carrossel contínuo com cortes matemáticos

O motor seamless-carousel-engine/SKILL.md especifica quando usar panorama de IA e quando construir um master SVG/HTML com coordenadas globais. Para a saída determinística em SVG, use vector-studio/seamless_carousel.py.

Exemplo com o master de demonstração versionado:

    python -m pip install "CairoSVG>=2.8,<3" "Pillow>=11,<13"
    python vector-studio/seamless_carousel.py --input vector-studio/examples/guardian-seamless-carousel-demo.svg --slides 5 --slide-width 1080 --slide-height 1350 --prefix guardian-seamless-demo --out-dir output/seamless-carousel
    python -m unittest discover -s vector-studio/tests -v

O resultado contém o master PNG, cinco SVGs/PNGs, a imagem reconstruída e um manifesto. O master é rasterizado uma única vez; cada PNG de slide é um recorte inteiro desse mesmo raster. O comando falha se a reconstrução horizontal não for pixel a pixel idêntica ao master. Isso comprova o corte, não substitui a revisão visual das emendas e de cada slide. O workflow GitHub Actions Seamless Carousel — math and render validation executa os testes e publica um artefato sem consumir APIs de geração de imagem ou credenciais pagas.

## Google Flow — panorama único para carrossel

Quando a direção de arte pedir continuidade entre slides e o destino for Google Flow/Nano Banana 2.1, gere uma única imagem panorâmica com a proporção calculada. O adapter está em `seamless-carousel-engine/adapters/google-flow-nano-banana-2.1.md`; o teste de prompt Guardian (cinco slides 4:5 em 4:1) está em `seamless-carousel-engine/examples/guardian-five-slide-flow-prompt.md`.

Depois de exportar a imagem no Flow, use `vector-studio/slice_panorama.py` para cortar a fonte em slides com dimensões iguais. O comando renderiza/normaliza o panorama uma vez, fatia em limites inteiros e valida a reconstrução pixel a pixel:

    python -m pip install "Pillow>=11,<13"
    python vector-studio/slice_panorama.py --input PANORAMA_DO_FLOW.png --slides 5 --slide-width 1080 --slide-height 1350 --prefix campanha --fit cover --out-dir output/carousel

O workflow manual `Google Flow Panorama — Carousel Slicer` aceita uma imagem de origem já presente no repositório e publica um artefato com as cinco imagens e o manifesto. Não commitar arte privada de clientes no repositório público; usar anexo de trabalho ou repositório privado. Para arte vetorial programática, o fluxo SVG existente continua disponível.
