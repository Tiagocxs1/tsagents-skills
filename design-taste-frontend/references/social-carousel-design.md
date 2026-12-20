# Social Carousel Design

> Reusable composition rules for 1080×1350 social carousels. Validate typography and layout on the actual platform/device.

## Appendix C — Social Media Carrossel Design Rules (Instagram 1080×1350)

### C.1 Canvas & Grid
- **Canvas:** 1080×1350 (4:5 Instagram ratio)
- **Padding lateral:** 75px fixos (conteúdo = 930px útil)
- **Padding vertical:** 45px topo, 50px base
- **Linhas-guia verticais:** sutis (opacidade 0.03-0.04) a 75px das bordas

### C.2 Font Size Floor (mandatory for readability)
No carrossel 1080×1350, estes são os tamanhos MÍNIMOS:

| Elemento | Tamanho | Peso |
|---|---|---|
| Headline principal | 60-82px | 900 |
| Subheadline (body) | 22px | 400 |
| Eyebrow / label de motivo | 15px | 700 |
| Tags / chips | 17px | 600 |
| CTA button | 18-20px | 700-800 |
| Estatísticas (números) | 28-34px | 900 |
| Labels de métrica | 14px | 600 |
| Texto auxiliar (small print) | 14px | 400 |

**Regra de ouro:** se o texto parece pequeno no seu preview mental, aumente. 22px para corpo não é grande — é o mínimo legível em 1080px de largura.

### C.3 The Subheadline Width Rule (CRITICAL)
**O texto do corpo NUNCA pode ultrapassar a largura da headline acima dele.** Esta é a regra de design mais violada por IAs.

- Meça a largura aproximada da headline (chars × font-size × 0.55 + letter-spacing)
- Aplique `max-width` no `<p>` igual ou menor que esse valor
- Em layouts split (texto + imagem): `max-width: 420px` para corpo com headlines de 60-64px
- Em layouts full-width: `max-width: 520-580px`
- Em layouts centralizados: `max-width: 480px`

### C.4 Layout Diversification Per Slide
Em um carrossel de 7 slides, cada slide DEVE ter uma estrutura única:

1. **Full-bleed hero** — imagem ocupa 55% do topo, headline sobreposto, stats no rodapé
2. **Split 55/40** — texto à esquerda (55%), imagem retrato à direita (40%)
3. **Stack vertical** — imagem faixa no topo (380px), texto abaixo
4. **Split 40/55** — imagem retrato à esquerda (40%), texto à direita (55%) — espelho do slide 2
5. **Texto + imagem flutuante** — imagem pequena (240px) alinhada ao centro vertical à direita
6. **Background full com overlay** — imagem cobre 100%, overlay escuro gradiente, texto centralizado
7. **Background lifestyle + CTA** — imagem cobre 100%, CTA centralizado + métricas no rodapé

**Proibido:** repetir o mesmo layout em 2 slides consecutivos. Cada slide deve ter uma composição visual distinta.

### C.5 Image Orientation Variety
Não use todas as imagens na mesma orientação. Alterne:

| Slide | Orientação | Uso |
|---|---|---|
| 01 | Paisagem (hero) | 55% do topo, full-width |
| 02 | Retrato (vertical) | Coluna de 40% à direita |
| 03 | Paisagem | Faixa no topo (380px altura) |
| 04 | Retrato (vertical) | Coluna de 40% à esquerda |
| 05 | Retrato (phone) | Quadro pequeno 240px à direita |
| 06 | Paisagem (abstract) | Background full |
| 07 | Paisagem (lifestyle) | Background full |

### C.6 Ratios & Proporções
- **Split com imagem:** imagem = 40% da largura, texto = 55% (gap 5% = 45px)
- **Imagem retrato:** `w=500` no Unsplash, `object-fit: cover` no CSS
- **Imagem paisagem faixa:** `w=1080`, altura fixa 380px
- **Imagem flutuante (phone):** 240px largura, `w=400` no Unsplash
- **Background full:** `w=1080`, `object-fit: cover`

### C.7 Rendering via Pictify (HTML-to-Image)
Ao gerar imagens via Pictify API:
- **Sempre usar inline styles** (sem `<style>` tags externas, sem classes CSS)
- **NUNCA depender de @import** para fontes externas — use `font-family: sans-serif` (fallback do sistema)
- **Imagens:** URLs absolutas de Unsplash com parâmetros `?q=80&w=N&auto=format&fit=crop`
- **Canvas:** passar `width=1080, height=1350` no body da API
- **Evitar** `backdrop-filter`, `filter: blur()` excessivo (Pictify pode não renderizar)
- **Verificar** se todas as imagens carregaram comparando tamanho do arquivo: >80KB = OK, <40KB = imagens quebradas

### C.8 Hierarchy Lock
1. Eyebrow/label (15px, uppercase tracking 3px)
2. Headline (60-82px, weight 900, letter-spacing -2.5 a -3px)
3. Subheadline/body (22px, line-height 1.5, max-width constraint)
4. Tags (17px, rounded 10px, subtle border)
5. CTA button (18-20px, gradient bg, shadow)

Nenhum elemento visual deve competir com a headline. O CTA é o segundo elemento mais importante — deve ter contraste máximo.
## Appendix D — WCAG Contrast Rules for Carrossel & Visual Design