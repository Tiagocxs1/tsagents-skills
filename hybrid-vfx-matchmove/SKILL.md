---
name: hybrid-vfx-matchmove
description: Plan and composite real footage with CGI, Blender or generative video; covers matchmove, camera solving, chroma, clean plates, rotoscoping, lighting integration and speed ramps.
---
# Hybrid VFX and Matchmove

## Before filming
Record camera/lens/focal length/focus/sensor crop/stabilization, FPS/shutter/exposure/white balance, camera height/position/movement, subject marks, prop scale, floor plane, clean plate, lighting reference and sync sound. Use tracking markers where required. Keep chroma spill away from hair, skin and reflective props.

## Matchmove
1. Preserve original footage and inspect metadata/lens distortion/rolling shutter.
2. Track stable points; reject moving objects and reflections.
3. Solve camera and scale with a measured dimension.
4. Set ground plane and world orientation.
5. Reproject tracks and validate error.
6. Add proxy geometry and render greybox.
7. Match light direction, softness, contrast, temperature, shadow and reflections.
8. Add holdouts, occlusion, masks and roto only where needed.
9. Match grain, defocus, motion blur and color response.
10. Render clean CG and comp-ready passes; review at 100% and normal playback.

## Chroma and interaction
Use clean plate, garbage matte and controlled key. Light wrap must follow real plate lighting. Track true camera perspective. Contact needs shadow, reflection, ambient occlusion and correct occlusion order. Track foreground masks when subject crosses CG.

## Speed ramps
For real footage, track hero subject and design intentional time-remap; preserve motion blur and avoid strobing. For generative transition, define compatible first/last frames and stable identity/product reference. Inspect geometry and timing frame by frame. Do not interpolate major pose/viewpoint discontinuity expecting identity to persist.

## AI repair and rights
Generate only a specific insert/repair by default. State what may change and what must remain fixed. Version takes and restore original sound if damaged. Only process footage/likenesses the user owns or is authorized to use; public availability is not consent.

Handoff: Blender video-editing source under upstream/EL4CTEO; route and spatial scenes use cinematic-3d-drone-film and geospatial-city-reconstruction.
