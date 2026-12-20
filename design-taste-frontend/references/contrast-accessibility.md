# Contrast and Accessibility Reference

## WCAG contrast ratios

| Level | Normal text | Large text |
|---|---:|---:|
| AA | 4.5:1 | 3:1 |
| AAA | 7:1 | 4.5:1 |

Large text means at least 24 CSS px regular or approximately 18.66 CSS px bold. UI controls and meaningful graphical objects have their own non-text contrast requirements; check the current WCAG criterion for the element.

## Text over photography

- Test contrast against the brightest and most visually complex area behind the text, not the image's average luminance.
- Prefer a solid or sufficiently opaque scrim beneath long text. A gradient alone can leave low-contrast gaps.
- Recalculate for every image, crop, overlay color and breakpoint. A fixed opacity is not a universal guarantee.
- Do not rely on text shadows as the only contrast treatment.
- Keep text and CTA contrast valid when the image fails to load or motion is disabled.

## Contrast calculation

~~~text
contrast_ratio = (L1 + 0.05) / (L2 + 0.05)
~~~

L is relative luminance from 0 (black) to 1 (white). Convert sRGB channels to linear light before applying the WCAG luminance weights.

For a black overlay with opacity o over a pixel of luminance Limage, a useful approximation is:

~~~text
Lresult = Limage * (1 - o)
ratio = (1.0 + 0.05) / (Lresult + 0.05)
~~~

For colored overlays, calculate the composited RGB color first and then its relative luminance. Do not assume an overlay passes based only on its opacity.

## Pre-delivery checklist

- [ ] Normal text meets at least 4.5:1; large text meets at least 3:1.
- [ ] Focus indicators, icons and meaningful control boundaries remain perceivable.
- [ ] Text on images passes against the worst-case area under each crop.
- [ ] Buttons pass in default, hover, focus, pressed, disabled and error states.
- [ ] Contrast is checked in every supported theme and relevant responsive layout.
- [ ] Color is not the only means of communicating status or meaning.
- [ ] Project-specific brand colors are evaluated independently; never copy another brand's palette into this generic reference.

Use a contrast analyzer and inspect the rendered interface. Manual estimates are a screening aid, not final evidence.
