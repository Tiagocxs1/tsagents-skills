# Adapter — Google Flow / Nano Banana 2.1

Use when the user explicitly selects Google Flow with Nano Banana 2.1. This adapter generates one panoramic source image, not separate slide outputs.

## Interface setup

1. Open https://labs.google/fx/tools/flow.
2. Open a project and use the standard prompt box.
3. Select the model manually: Nano Banana 2.1.
4. Select Image.
5. Select the calculated aspect ratio and one output image.
6. Use the resolution suitable for the final crop. Start at 2K; use 4K only when available and the detail warrants it.
7. Paste the complete panorama prompt.

Do not use the Flow Agent when the model must be fixed: Flow documents that its Agent routes an image request to the model it considers best, while the standard prompt box lets the user pick the model and aspect ratio.

## Prompt adapter rules

- Ask for one continuous image at the selected supported ratio.
- Describe N equal vertical crop regions as percentage ranges; do not draw panel borders.
- Put each slide's complete copy in its own region.
- Keep essential objects, headlines and CTAs away from crop boundaries.
- Specify a recurring visual element that crosses the boundaries continuously, with consistent geometry, scale, direction, color and illumination.
- Each crop must work as a standalone portrait page and the full panorama must read as one connected composition.
- For five 4:5 slides, set 4:1. Each slide equals exactly 20% of the panorama width. Boundaries: 0%, 20%, 40%, 60%, 80%, 100%.
- Do not request separate image outputs, collages, contact sheets, grids, storyboards, frames, gutters, crop marks or slide numbers.
- Render approved Portuguese copy literally. Do not translate, paraphrase, omit, duplicate or add text.

## Limits

Nano Banana 2.1 documentation lists 4:1 and 8:1 among supported ratios, along with 21:9 and other standard ratios. The Google Flow selector may expose a different set depending on feature and session; the selector shown in Flow is authoritative. A precise pixel crop does not ensure the image model made a visually coherent seam. Always inspect the junctions after slicing.

## After generation

Download the source image without manually cropping or resizing it. Use `vector-studio/slice_panorama.py` to normalize the full panorama once, split equal crops, create individual PNGs and verify pixel-exact reconstruction. Keep the source image out of public repositories when it contains private client artwork.

## Official documentation

- Google Flow — create and edit images: https://support.google.com/flow/answer/16729550
- Google Flow — available image models: https://support.google.com/flow/answer/16352836
- Nano Banana 2.1 — technical specifications: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1
