---
name: seamless-carousel-engine
description: Planejar, compor, fatiar e validar carrosséis contínuos usando panoramas raster ou masters vetoriais com coordenadas globais.
---

# Seamless Carousel Engine

Use esta skill quando a continuidade visual ou espacial entre slides for parte do conceito. Nem todo carrossel precisa de panorama: consistência de marca, por si só, não exige uma imagem contínua.

## 1. Classificar a necessidade

- **Continuidade de sistema:** slides independentes com identidade comum; não exige panorama.
- **Continuidade de borda:** um ou mais elementos atravessam os limites; exige uma origem espacial comum.
- **Panorama raster:** uma imagem horizontal será dividida em segmentos.
- **Master vetorial/código:** uma cena SVG/HTML/CSS é composta em coordenadas globais e recortada em viewports.
- **Híbrido:** uma única imagem-base recebe texto e grafismos editáveis antes do corte.

Não usar panorama quando a solicitação pede apenas consistência visual entre slides.

## 2. Escolher a geometria

O tamanho de cada slide final é (W \times H). Para (N) slides, o master panorâmico final deve ter (N \times W) de largura por (H) de altura. Normalizar a imagem inteira proporcionalmente e depois dividir em (N) segmentos iguais. Nunca esticar cada segmento separadamente.

### Dois slides por origem

Para dois slides 4:5:
1. Gerar uma única imagem horizontal contínua.
2. Quando a origem disponível for 16:9, fazer primeiro o crop central para a proporção 8:5, calculado a partir das dimensões reais.
3. Dividir o master normalizado ao meio, produzindo dois slides 4:5.
4. Não cortar diretamente a origem 16:9 ao meio antes da normalização.

As zonas de copy de cada metade são independentes. Não posicionar texto, logotipo, rosto principal ou informação indispensável sobre a emenda.

### Panorama único

Usar uma origem única para (N) slides somente quando o usuário ou o conceito exigir continuidade ao longo de toda a sequência. Calcular as faixas a partir do número de slides e das dimensões reais. Conferir se o modelo de imagem aceita a proporção de origem; se não aceitar, escolher uma geometria suportada ou retornar ao método por pares. Não forçar proporções por deformação.

## 3. Construir uma composição verdadeiramente contínua

- Uma origem panorâmica deve parecer uma única cena, com perspectiva, ambiente, iluminação, materiais e tratamento coerentes.
- As linhas de corte são coordenadas invisíveis, nunca divisores desenhados.
- Não criar cartões, molduras, gutters, bordas, faixas vazias ou painéis para marcar a emenda.
- A região sem texto ao redor do corte continua preenchida pela mesma imagem.
- Não duplicar, espelhar ou repetir objetos para simular continuidade.
- Cada recorte precisa funcionar isoladamente e, em sequência, a imagem inteira deve formar uma composição conectada.

## 4. Identidade, marca e pessoas

Consultar a identidade, os ativos autorizados, o público e as restrições no contexto privado do projeto. Nunca usar exemplos ou dados de outra marca como substitutos.

Aplicar o logotipo original apenas a partir do asset aprovado, preservando proporção e área de proteção. A capa pode receber logo e indicação de navegação; o último slide pode receber logo e CTA aprovados. Slides intermediários não devem repetir esses elementos, salvo orientação expressa do briefing privado.

Para pessoas ou personagens recorrentes, usar uma referência MASTER aprovada e mantida no projeto privado. A referência controla somente a identidade; o prompt controla cena, ação, enquadramento e narrativa. Não armazenar retratos, fichas ou imagens MASTER de clientes neste repositório público.

## 5. Método de geração e composição

Escolher o método conforme a saída exigida:
- **Hybrid/editable:** preferir quando copy exata, legibilidade ou precisão de marca forem importantes. Gerar a imagem-base e concluir a peça com camadas editáveis.
- **Native text/ad:** usar quando o usuário pedir texto dentro do gerador ou quando um piloto demonstrar confiabilidade tipográfica para aquela tarefa.
- **Image-only:** usar somente para fotografia-base ou asset sem texto, não como entrega final de um anúncio completo.

Definir antes da geração: função narrativa de cada slide, protagonista, ação, enquadramento, copy literal, zonas seguras, hierarquia tipográfica e elementos que atravessam o corte. Travar a direção de arte da campanha e variar a narrativa, não estilos contraditórios.

Quando forem necessárias várias gerações, aprovar um piloto primeiro. Usar o master visual aprovado como referência constante; não encadear cada nova geração como referência da seguinte. Se a interface não permitir as referências necessárias, registrar a limitação e não prometer consistência garantida.

## 6. Fatiamento e QA

Usar o script reutilizável da skill Vector Studio:

```bash
python vector-studio/slice_panorama.py --input panorama.png --slides 2 --slide-width 1080 --slide-height 1350 --fit cover --out-dir output/pair-01
```

Para SVG com coordenadas globais, usar o motor `vector-studio/seamless_carousel.py`. Executar os testes disponíveis antes de alterar o algoritmo.

Revisar separadamente:
1. a origem completa;
2. cada recorte isolado em tamanho final;
3. todas as emendas ampliadas;
4. copy, acentos, contraste, logo, CTA e margens;
5. a sequência completa em escala de celular.

A reconstrução pixel a pixel comprova a matemática do corte, não a continuidade semântica da imagem. A revisão visual continua obrigatória.

## 7. Privacidade e armazenamento

Briefings, perfis de marca, assets, prompts específicos, imagens MASTER, arquivos de origem e entregáveis pertencem ao repositório ou workspace privado do projeto. Este repositório público contém somente a skill, scripts genéricos, testes e documentação pública.

Nunca commitar aqui campanhas, imagens, vídeos, prompts de produção, outputs ou dados de clientes.