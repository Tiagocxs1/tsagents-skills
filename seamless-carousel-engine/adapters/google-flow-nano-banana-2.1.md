# Adapter — Google Flow / Nano Banana 2.1

Use when the user explicitly selects Google Flow with Nano Banana 2.1. The adapter supports both long panoramas and the preferred four-pair workflow for an eight-slide Instagram carousel.

## Choose the correct geometry first

Instagram portrait target: each final slide is 1080 × 1350 px (4:5).

### One generated image = two adjacent slides

- Target master: 2160 × 1350 px, ratio 8:5 (1.6).
- 8:5 is not in the currently documented Nano Banana 2.1 ratio list.
- Select **16:9 landscape** in Flow. Do not select 9:16 for a side-by-side pair.
- The raster slicer center-crops the actual source dimensions to exact 8:5 without stretching, then splits the normalized master at x = 50%.
- Each half becomes exactly 1080 × 1350 px.
- Reserve two invisible 4:5 artboards within the source: left x=5–50%, right x=50–95%; the outer 5% on either side is expendable bleed. Each artboard has its own complete copy block and safe zone. Do not put mandatory copy across x=50%.
- The entire panorama is ONE uninterrupted finished artwork and ONE coherent scene. The same image, background, global composition, camera view, lighting, colour grade, texture and graphic treatment continue naturally across x=50%. Only the copy assigned to the left and right crops changes. The center seam is a later crop coordinate, never a visible feature. Do NOT add a divider line, vertical stripe, red bar, border, frame, gutter, blank gap, panel, split-screen, second scene or visual marker at the seam. The 160-unit central corridor is copy-free only; the photograph/background/graphics must continue through it. Do not invent a bridge element; natural scene continuity is enough. Never split or duplicate a face, logo, app name or critical product detail.
- Do not hardcode the amount of pixels removed from the source. The slicer computes it from the actual downloaded dimensions.

A 9:16 image is a vertical asset for one slide or story. It cannot be divided into two adjacent 4:5 portrait slides without changing the geometry.

### Eight-slide campaign = four generated panoramas

Generate four independent 16:9 images, one per prompt. Each image creates two slides:
- Pair 1 → slides 1–2
- Pair 2 → slides 3–4
- Pair 3 → slides 5–6
- Pair 4 → slides 7–8

Four prompts produce four image masters and eight slides, but they all belong to **one single campaign art direction**. Do not assign a different visual style to each half. Maintain the same photographic/CGI language, lighting family, color grade, materials, contrast, visual texture and typography system across all eight slides. Vary only the scene, subject, action, camera distance/angle and narrative focus. Within each panorama, both halves must belong to one continuous environment and one coherent visual treatment. It is one scene with two separate 4:5 advertising compositions and two different copy blocks, not a diptych of unrelated photos.

## Interface setup

1. Open https://labs.google/fx/tools/flow.
2. Open a project and use the standard prompt box.
3. Select the model manually: Nano Banana 2.1.
4. Select Image.
5. For a two-slide pair, select **16:9** (landscape), not 9:16.
6. Select one output image per prompt.
7. Prefer 2K when available; use 4K only when available and the detail warrants it.
8. Paste one complete pair prompt.

Do not use the Flow Agent when the model must be fixed: Flow documents that its Agent routes an image request to the model it considers best, while the standard prompt box lets the user pick the model and image preferences.

## Reference workflow for campaign consistency

For four independent generations, do not rely on text-only repetition to preserve the art direction.

1. Generate pair 1 as a visual pilot using the complete campaign art-direction lock.
2. Review and approve that first master before generating pairs 2–4. Reject it if the cover is generic, industrial, visually weak, or unrelated to the real service.
3. Save the approved pair 1 master as the **Campaign Visual Master** in the same Flow project.
4. Attach this same Campaign Visual Master as a visual reference to prompts 2–4. It controls only photographic/CGI language, realism, light, materials, tonal treatment, contrast and palette. It must not force the same scene or layout.
5. If the same fictional human appears across pairs, attach that character's approved MASTER portrait as a separate reference. It controls only identity (face, age, anatomy, hair, wardrobe and signature accessory).
6. Never chain the last generated variation as the next reference. Keep the approved Campaign Visual Master and character MASTER fixed for the entire campaign.
7. Explicitly tell Flow what each reference controls and what must change in the new scene. The reference must not copy the pilot's composition, pose or exclusive objects.
8. If the Flow UI/model cannot accept the necessary references, stop before batch generation and report the limitation; do not claim that text-only prompts guarantee identity or style consistency.

## Prompt adapter rules

For every two-slide pair:
- Request one continuous horizontal 16:9 image, not two files.
- Define the two logical 4:5 artboards inside the 16:9 source: left frame x=5–50%, right frame x=50–95%; outer 5% on each side is expendable bleed.
- Crop the 16:9 source centrally to 8:5 FIRST, then split that retained canvas at 50%. Each half is exactly 4:5. Never split the un-cropped 16:9 source directly.
- Each frame gets its own complete literal copy, headline hierarchy and negative space. Text must stay within its own crop and never cross the central seam.
- The entire source is one continuous scene and one global composition, not two separate photos or two independently composed posters. Use one uninterrupted image/background across both crops; only the two copy blocks differ. Do not create an artificial bridge or any visual marker for x=50%. The center copy-exclusion corridor remains visually filled by the same scene. Do not split faces, logos or critical product details.
- Artboards are invisible. Never draw borders, gutters, dividers, crop marks, panels or slide numbers.
- For finished ad artwork, **hybrid/editable** is the general default when precision/brand quality requires it. Exception: the Guardian App Guardian v8 campaign explicitly requires **native-ad** in Flow: each 16:9 image is one uninterrupted panoramic advertising composition that will be sliced into two 4:5 posts. Both crops share the same continuous image and global design composition; only the copy block changes. No visible divider, gutter, panel or artificial bridge may mark the seam. The generated image must already contain exact Portuguese copy, bold display typography, Guardian-red slabs, navy cutouts, photo masks and one coherent advertising composition across the full panorama. Follow [Guardian App Guardian — campaign v6](../examples/guardian-app-guardian-ad-campaign-v6.md). Never accept a photo-only output. If a text glyph is wrong, repair only that typography layer in SVG; keep the entire graphic composition. Use native text in Flow only when the user explicitly asks for it or when the model has demonstrated reliable text rendering for that exact task.
- The left and right halves must belong to the same visual language and continuous environment. Vary narrative and framing, never the artistic style between halves.
- For the photo-generation stage, specify photographic colour and light only. Then execute the design-layer stage as part of the same production task: exact approved copy, oversized display type, Red Slab, Navy Cutout, angular architectural masks, layered image crops and original logo. Do not stop after generating the photograph; the photo is an ingredient, not the deliverable.
- Never invent or approximate the brand logo. Leave space for the official asset to be inserted later.
- Avoid fictional product interfaces, unsupported feature claims and imaginary model names.

## Ad copy and chromatic shader mode

When the requested output is a finished social ad:
- Default to **hybrid/editable** when legibility, brand precision or typography quality matters. Generate the photograph and build a complete, designed final composition in editable layers. The final output must never stop at an uncomposed photo.
- Use `native-ad` when the user explicitly requests finished copy and graphic elements rendered inside Flow, as in the Guardian App Guardian v6 campaign. In that case, the Flow output itself must contain two fully composed 4:5 ads inside one continuous 16:9 scene, not a photo-only image or unrelated diptych.
- Define display typography as a deliberate advertising composition: family, weight, scale, manual line breaks, optical balance, colour roles and safe zones. Avoid small interface labels, document-like headings and auto-fit.
- Set contrast by actual foreground/background pair. Prefer white on navy or white on Guardian-red solid blocks; do not use Guardian red on navy for essential text.
- Use colour treatments with photographic purpose, not a mandatory stack of decorative effects. Navy can shape a local readability gradient; slate can grade shadows; red can appear as a controlled reflected accent or solid text block; cyan is rare. Never add arbitrary waves, circles, target rings, grids or floating lines.
- Save the first approved complete ad pair as the **Campaign Visual Master**, then use it as a visual reference for the remaining pairs. It controls both the photo treatment and the graphic design language. If people recur, attach their approved character MASTER separately.
- Place the official logo later from the original asset, preserving its proportions and clear space.
- If text rendering inside Flow fails, do not regenerate the entire scene; compose or repair only the editable typography layer.

## Limits and QA

The raster crop is deterministic; the image model's visual continuity is not. A mathematically exact cut can still reveal a broken line, mismatched perspective, duplicated object or incoherent scene.

After generation:
1. Inspect the original 16:9 image and verify that it contains one composition, not a collage or two framed posters.
2. Run `vector-studio/slice_panorama.py` with `--slides 2 --slide-width 1080 --slide-height 1350 --fit cover`. The script crops 16:9 to 8:5 first, then creates the two 4:5 outputs.
3. Inspect each individual crop at feed size and inspect the center seam at enlarged scale.
4. Confirm copy, logo-safe areas, product details and outer crop boundaries.
5. Keep mathematical crop QA and visual continuity QA as separate results.

## Four-pair batch workflow

For an eight-slide campaign, put the four source images in a private working repository. Copy `.github/workflows/google-flow-eight-slide-pairs.yml` and `vector-studio/slice_panorama.py` into that private repository, then run the workflow there. It processes all four sources into eight numbered 1080 × 1350 PNGs and retains the individual pair masters and manifests. The workflow stored in the public `tsagents-skills` repository deliberately refuses to process client artwork there.

## Existing long-panorama route

For three or more slides that must form one continuous scene, use the supported panorama ratios in Flow and crop with `vector-studio/slice_panorama.py`. A five-slide 4:5 panorama uses a 4:1 source and five equal 20% crops.

## Official documentation

- Google Flow — create and edit images: https://support.google.com/flow/answer/16729550
- Google Flow — available image models: https://support.google.com/flow/answer/16352836
- Nano Banana 2.1 — technical specifications: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1
