---
name: procedural-animation-sound
description: Create procedural 3D animation, rhythmic loops, geometry-node systems and motion-driven sound design in Blender, with repeatable renders and audio QA.
---
# Procedural Animation and Sound

Use for looping animation, procedural object systems, motion graphics in 3D, abstract visuals, kinetic product scenes or sound that must respond to rendered movement.

## Design system
Define the subject, visual rule, repeat duration, beat grid, camera, palette, material system and motion constraints before building. Prefer a few controlled parameters over random animation. Use deterministic seeds so the same project renders identically.

## Procedural geometry
Use Geometry Nodes, instancing and reusable node groups for repeated structures. Keep geometry density proportional to camera distance. Use real dimensions and named parameters. Separate source geometry from instances and render-only details. Add a simple audit that reports object count, polygon count, memory-heavy textures and missing assets.

## Animation language
Choose a motion rule:
- phase-offset loops: same motion with timed offsets across instances;
- cycle-based motion: shared period with deliberate phase, amplitude and easing;
- physics or constraints: when weight, momentum or collision matters;
- hand-authored keys: for a clear hero performance or art-directed event.

For loops, make position, rotation and deformation continuous at the loop boundary. Validate first/middle/last frames and difference between frame 1 and final frame.

## Camera and rhythm
Define shot size, lens, target and camera move. Sync important events to beats, not every event. Use speed variation as an accent. Preserve negative space and readability. Generate a contact sheet before final animation.

## Motion-to-sound
Export object position, velocity, acceleration, contact, rotation and event markers per frame. Map them to sound parameters:
- speed -> pitch or brightness;
- distance -> gain and filtering;
- position -> stereo pan;
- impact/contact -> transient;
- rotation/period -> rhythmic pulse;
- scene zone -> reverb/ambience.

Use original or licensed SFX and retain provenance. Mix with the music bed without masking narration. Audition the full encoded video.

## Tool routing
Blender Geometry Nodes/animation/Video Sequence Editor; FFmpeg for mux and loudness; OpenDAW/Audacity/Ardour for audio editing. Use the vendored Blender animation and render modules under upstream/EL4CTEO and motion/film workflows under upstream/vargHQ.

## QA
Check deterministic rerender, loop continuity, temporal flicker, collisions, object count, camera framing, frame range, audio sync, clipping, loudness and full playback.

## References
- https://www.youtube.com/@Polyfjord
- https://robots.polyfjord.com/
- https://extensions.blender.org/add-ons/motion-sounds/
- https://opendaw.org/
