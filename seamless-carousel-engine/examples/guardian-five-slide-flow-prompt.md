# Guardian — referência de carrossel panorâmico 4:1 (cinco slides)

Este exemplo antigo foi consolidado no padrão 4:1 atualizado. Use a documentação canônica e o prompt de campanha abaixo para não reutilizar instruções anteriores que tratavam os cinco recortes como composições independentes ou deixavam a aplicação do logo para depois.

## Regra geométrica

- Uma única imagem panorâmica 4:1.
- Cinco zonas matemáticas de 20% cada.
- Cortes em 20%, 40%, 60% e 80%.
- Master normalizado: 5.400 × 1.350 px.
- Cinco saídas finais: 1.080 × 1.350 px cada.
- Margem lateral mínima: 2,0% da largura de cada slide.
- Uma cena contínua com perspectiva, câmera, arquitetura, luz, materiais e fundo coerentes através das quatro emendas.
- Nenhum cartão, painel, moldura, fundo separado, storyboard ou reinício de cena a cada 20%.
- Escala tipográfica consistente; não ampliar títulos curtos nem encolher títulos longos.
- Slide 1: logo original + “ARRASTE PARA O LADO →”. Slides 2–4: sem logo, swipe ou CTA final. Slide 5: logo original + CTA aprovado.

## Fontes canônicas

- [Padrão Guardian 4:1 — cinco slides 4:5](https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/guardian-social-prompts-2026-2027/PADRAO-CARROSSEL-4X1.md)
- [Prompt Guardian 031 — Planejamento de segurança desde a obra, 4:1 / cinco slides](https://github.com/guardianmonitoramento24h/guardianseg/blob/main/docs/guardian-social-prompts-2026-2027/guardian-carrossel-031-planejamento-seguranca-4x1-5-slides.md)

## Fatiamento

Executar a partir da imagem original baixada do Flow:

```bash
python vector-studio/slice_panorama.py \
  --input panorama-4x1.png \
  --slides 5 \
  --slide-width 1080 \
  --slide-height 1350 \
  --fit strict \
  --prefix guardian-4x1 \
  --out-dir output/guardian-4x1
```

O slicer normaliza o panorama inteiro para 5.400 × 1.350 e depois corta cinco faixas. Não esticar nem redimensionar cada slide separadamente.

O teste `test_five_slides_4_to_1_panorama_rebuild_exactly` em `vector-studio/tests/test_flow_panorama_slicer.py` verifica os cinco intervalos de 20% e a reconstrução pixel-exact.

**Nota:** o Google Flow precisa gerar a imagem na interface, com a proporção 4:1 selecionada manualmente. Este documento não afirma que a imagem foi gerada.
