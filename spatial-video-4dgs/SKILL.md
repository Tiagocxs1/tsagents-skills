---
name: spatial-video-4dgs
description: Plan multi-camera capture and reconstruction of volumetric 4D Gaussian Splatting scenes that can be viewed from changing viewpoints, with synchronized camera rigs, COLMAP calibration, Blender previews and playback QA.
---
# Spatial Video and 4D Gaussian Splatting

Use when the user needs a dynamic 3D capture that can be inspected from viewpoints other than the original camera, or when converting a 3D animation into a volumetric video.

## Choose correct representation
- 3DGS: static captured scene with view-dependent appearance.
- 4DGS: dynamic scene representation over time.
- Photogrammetry/mesh: geometry that can be edited, collided with, relit or baked more predictably.
- Conventional video: best when the viewer only needs the original camera view.

Do not substitute a single generated video for calibrated synchronized multi-camera capture and claim it is 4DGS.

## Capture planning
The vendored 4dgspl workflow describes 4–16 cameras (8 recommended), synchronized, fixed during capture, same resolution/FPS/frame count, plus COLMAP calibration. Plan overlap, focus, exposure, white balance, shutter and subject movement. Minimize occlusion between cameras. Keep the subject large in frame and background textured. For generated scenes, use matte materials and a clean background if required by the processor.

## Calibration
Use known camera intrinsics/extrinsics or calibrated COLMAP output. Verify camera count, image dimensions, frame count, synchronization, overlap, pose consistency and scene bounds before upload. Reprojection errors and inconsistent camera conventions must be fixed before processing.

## Blender virtual camera rig
The vendored upstream script can render a scene from a ring of virtual cameras and produce calibration data. Review the script and scene first, use a fresh project copy and render a short proof. Confirm camera naming, black/transparent background expectations, frame rate and resolution.

## Processing and privacy
The vendored MCP has guide/checker operations without a key. Project upload/submit requires the user's own API key and may consume a free quota or paid credits. Never submit media or store credentials without explicit user approval. Keep key only in environment variable. Treat footage as sensitive and use only authorized material.

## Playback and QA
Inspect the browser player from multiple viewpoints and across time. Check motion continuity, floaters, holes, color drift, edge quality, temporal stability and frame alignment. Compare with original footage. Export per-frame splat data and preview only to a private project workspace.

## Source
- https://github.com/snmzzcenk/4dgspl-tools
- https://docs.gsplat.studio/main/
