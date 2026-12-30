---
name: immersive-spatial-web
description: Design and implement cinematic interactive 3D websites using CesiumJS, MapLibre and Three.js for destination, property, architecture and product experiences.
---
# Immersive Spatial Web

## Engine choice
CesiumJS: globe, terrain, geospatial camera paths, 3D Tiles. MapLibre GL JS: 2D/2.5D vector maps, routes, labels, extruded buildings. Three.js: curated 3D environments, product/architecture scenes, real-time effects and scroll narratives. React Three Fiber: React-managed Three.js. Blender/GLB: offline scene authoring and baking.

Do not use a globe engine for a small art-directed room. Tile API keys are not data licenses.

## Experience sequence
1. First paint: designed hero with static image or lightweight map.
2. Orientation: region, marker, route and city label.
3. Transition: authored zoom, pitch, terrain reveal and descent.
4. Immersion: curated scene with credible scale, stable horizon and controlled speed.
5. Interaction: optional navigation, hotspots, chapters and reset.
6. Conversion: reveal page content and CTA without forcing the animation.
7. Fallback: retain information and CTA without WebGL.

## Map to city to drone
Start at globe/north-up map. Highlight coastline/island/district. Tilt and reveal terrain/building extrusions. Descend with controlled easing. Transition to drone perspective only when horizon, altitude and lens are believable. Fade labels before collision; prevent camera penetration. For Florianópolis use geospatial-city-reconstruction and replace the sample route with measured points.

## Accessibility and input
Prefer explicit Play/Explore for long flights. Do not hijack ordinary scroll. Motion must be reversible and not trap keyboard/touch users. Provide pause, restart, skip and reduced-motion states. Essential content remains available if animation is skipped. Touch must not depend on hover.

## Performance and SEO
Lazy-load after critical hero. Stream tiles/chunks by camera distance; use LOD/culling; compress GLB textures; instance/merge buildings; cap pixel ratio; keep mobile tier; pause off-screen and dispose GPU resources. Put location, labels and CTA in semantic HTML. Provide text alternatives, keyboard support, prefers-reduced-motion and crawlable links. 3D is never the only way to access essential business information.

## QA
Test desktop/mobile, slow network and WebGL disabled. Check load, fallback, reset, touch, keyboard, reduced motion, memory, frame pacing, tile errors, attribution and console. Verify domain and tile terms before release.
