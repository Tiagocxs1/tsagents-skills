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
- Keep the central seam free of mandatory text, logo, faces and critical product details. A decorative object, light trail, architectural line or other visual motif may cross the seam.
- Do not hardcode the amount of pixels removed from the source. The slicer computes it from the actual downloaded dimensions.

A 9:16 image is a vertical asset for one slide or story. It cannot be divided into two adjacent 4:5 portrait slides without changing the geometry.

### Eight-slide campaign = four generated panoramas

Generate four independent 16:9 images, one per prompt. Each image creates two slides:
- Pair 1 → slides 1–2
- Pair 2 → slides 3–4
- Pair 3 → slides 5–6
- Pair 4 → slides 7–8

Four prompts produce four image masters and eight slides, but they all belong to **one single campaign art direction**. Do not assign a different visual style to each half. Maintain the same photographic/CGI language, lighting family, color grade, materials, contrast, visual texture and typography system across all eight slides. Vary only the scene, subject, action, camera distance/angle and narrative focus. Within each panorama, both halves must belong to one continuous environment and one coherent visual treatment.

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
- Describe two equal logical crop zones: left half = first slide; right half = second slide.
- The zones are invisible crop regions, not framed posters. Do not draw panel borders, gutters, dividers, crop marks or slide numbers.
- The image will be center-cropped after generation to ratio 8:5, then split exactly in half. Keep critical content away from the outer crop edges and from the central seam.
- Reserve a deliberate negative-space area for the copy on each half. Do not draw text or placeholder panels; insert the approved copy later using the campaign-wide typography lock.
- The left and right halves must belong to the same visual language and continuous environment. Vary narrative and framing, never the artistic style between halves.
- Specify the shared brand palette, contrast, photographic treatment and a clean copy-safe area. Do not render typography, labels, logos, interfaces or signs; copy and the official logo will be added after cropping in one consistent editable layout.
- Never invent or approximate the brand logo. Leave space for the official asset to be inserted later.
- Avoid fictional product interfaces, unsupported feature claims and imaginary model names.

## Limits and QA

The raster crop is deterministic; the image model's visual continuity is not. A mathematically exact cut can still reveal a broken line, mismatched perspective, duplicated object or incoherent scene.

After generation:
1. Inspect the original 16:9 image and verify that it contains one composition, not a collage or two framed posters.
2. Run `vector-studio/slice_panorama.py` with `--slides 2 --slide-width 1080 --slide-height 1350 --fit cover`.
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
