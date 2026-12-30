# Vendored audiovisual skills, MCPs and workflows

The upstream directories contain actual public source files redistributed under their stated licenses. Source packages retain upstream notices.

| Upstream | License | Included contents |
|---|---|---|
| mromidev/claude-blender-skills | MIT | Blender FPV drone skill, path/attitude, camera, night lighting, SFX-from-motion, resumable render and bridge scripts |
| vargHQ/skills | MIT | Map/data motion, satellite/globe flyovers, route animation demo, Three.js animatic, camera solver and previs scripts |
| worldlabsai/skills | Apache-2.0 | Atlas splats, flythrough and Blender/CLI skills with references |
| Kotohibi/ai-wide-area-modeling | MIT | City reconstruction, COLMAP/3DGS/Blender workflows, coordinate tools, point-cloud comparison and QA |
| EL4CTEO/blender-skills | MIT | Blender core, camera, animation, compositing, environment kits, Gaussian splats, lighting, rendering, VSE and weather modules |
| snmzzcenk/4dgspl-tools | MIT | 4DGS skill, MCP server, multi-camera Blender rig, delivery checker and uploader |
| eedali/Rust3D | MIT / Apache-2.0 | Agent skill, upstream README and license texts |

## Not copied
Brabo Space paid course files and proprietary skills were not copied; public descriptions informed independently authored TS Digitais methods. Human Academy downloadable skill files had no redistribution license identified, so camera-previs techniques were reimplemented. Remotion official skills were not copied because no standalone redistribution license was identified in the inspected repository.

## Operational caveats
- Vendoring code does not install dependencies, Blender addons, providers or MCP servers.
- World Labs/Atlas and 4dgspl.at are external services; check current terms, retention and costs before submitting assets.
- Blender scripts execute Python inside Blender. Review code, use isolated copies and keep bridges on localhost.
- Rust3D Linux is a source build; do not assume hardware compatibility.
- 3DGS/capture data can be large; keep project outputs and source media in private workspaces.

Refresh by checking the license, pinning upstream commit, reviewing diffs/security, running source-specific tests and retaining every notice.


## Additional license review
The current ahujasid/mcp-for-blender 2.7.x distribution was inspected but not copied: releases from v2.4.0 onward are GPL-3.0-or-later; the separate MIT notice only covers versions through v2.3.4. Its current package also includes opt-in telemetry/premium integrations and an installer that edits local configuration, so it is not bundled or auto-installed here.
