---
name: vector-studio
description: Fatiar panoramas e masters vetoriais em slides com dimensões exatas, além de validar continuidade matemática e arquivos exportados.
---

# Vector Studio

Skill de apoio técnico para panoramas, carrosséis contínuos e masters SVG. Use os scripts somente em uma cópia de trabalho privada quando os arquivos de origem ou os resultados pertencerem a um cliente.

## Recursos

- `slice_panorama.py`: normaliza uma imagem panorâmica sem deformação e cria segmentos de dimensões exatas.
- `seamless_carousel.py`: renderiza um master SVG em coordenadas globais e recorta os slides a partir de um único raster.
- `tests/`: testes automatizados de geometria, renderização e reconstrução.
- `PROMPT-MESTRE-VECTOR-REALISM-SVG-ENGINE.md`: referência técnica genérica para composição e vetorização SVG.

## Fatiar um par 16:9 em dois slides 4:5

```bash
python -m pip install "Pillow>=11,<13"
python vector-studio/slice_panorama.py \
  --input panorama.png \
  --slides 2 \
  --slide-width 1080 \
  --slide-height 1350 \
  --fit cover \
  --out-dir output/pair-01
```

O script calcula o crop com base nas dimensões reais da imagem, normaliza a origem inteira uma única vez e só então divide o master. Nunca esticar cada slide separadamente.

## Renderizar um master vetorial

Instale as dependências listadas em `requirements.txt` e execute:

```bash
python vector-studio/seamless_carousel.py --help
python -m unittest discover -s vector-studio/tests -v
```

Consulte `--help` para os parâmetros disponíveis na versão atual do script. Revise os SVGs e PNGs exportados em tamanho real; o teste matemático não substitui a revisão visual.

## Privacidade

Não colocar imagens, prompts de produção, requests, dados de cliente, assets de marca ou entregáveis neste repositório. As origens e saídas devem permanecer no projeto privado que solicitou o trabalho.