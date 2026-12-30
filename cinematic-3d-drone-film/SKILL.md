---
name: cinematic-3d-drone-film
description: Produce cinematic 3D drone, FPV and aerial city flythroughs with storyboard, geographic blockout, physical camera motion, previs, lighting, sound and frame QA.
---
# Cinematic 3D Drone Film

Use for city flythroughs, FPV/drone shots, aerial reveals, architecture flyovers and map-to-city sequences.

## Route and representation
1. Define the visual story, bounds, origin, units, north, terrain source and scale.
2. Choose GIS/OSM/DEM for measured layout; COLMAP/photogrammetry/point cloud/LiDAR for reconstructed geometry; 3D Gaussian Splatting for captured view-dependent appearance; procedural blockout when exact geometry is not required.
3. Create map, storyboard and shot list before detailed modelling.
4. Use regional low detail and high detail only near the camera path.

## Camera contract
Every shot defines frame range, duration, camera position, target, lens/FOV, altitude, pitch, heading, roll, velocity, acceleration, subject, occlusion, clearance and transition. Use one dominant move per shot. Map-to-globe zoom and drone descent are separate deliberate beats.

## Physical flight
For FPV motion, derive velocity/acceleration from path; align thrust with acceleration plus gravity; orient nose along velocity; bank into turns; pitch during acceleration/braking; cap angular velocity and jerk; model gimbal separately. Validate terrain altitude, building clearance, speed, acceleration, jerk, turn radius and line of sight. A smooth spline is not proof of believable flight.

## Previs first
Build clay/greybox. Animate camera, target and blockers. Render contact sheet. Review from actual camera. Revise path, lens, timing and framing. Approve previs before detailed materials, long renders or paid generation. Separate motion references from appearance/identity references. Never promise generative models reproduce a route exactly.

## Realism and sound
Establish scale. Use coherent sun, sky, haze and exposure. Differentiate glass from walls. Add detail only where visible; use LOD/instancing for distant buildings. Derive sound from distance, radial velocity, thrust/RPM, ground clearance and acoustic zones. Use licensed/original recordings and document sources.

## Render QA
Render at least six representative stills before long sequences. Render image sequences for resumability. Validate missing/black frames, single-frame pops, flicker, camera jumps, intersections, lighting continuity, dimensions and audio. Review the final encoded video. Preserve editable scene, camera path, settings and asset ledger.

## Specialist routing
City/COLMAP/LiDAR/3DGS: geospatial-city-reconstruction. Interactive map/web: immersive-spatial-web. Real plate + CG: hybrid-vfx-matchmove. Cast consistency: character-continuity-multishot. Narrated illustration: narration-driven-motion-essay. Experimental engine: rust3d-agent-studio.

## References
- https://github.com/mromidev/claude-blender-skills
- https://github.com/vargHQ/skills/tree/main/code-to-video-previz
- https://github.com/vargHQ/skills/tree/main/threejs-animatic
- https://www.humanacademy.ai/skill-blender-camera
- https://github.com/eedali/Rust3D
