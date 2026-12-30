---
name: rust3d-agent-studio
description: Use Rust3D as an experimental command-driven 2D/3D production engine via native MCP, CLI and Python. Preflight Linux and benchmark against Blender before production.
---
# Rust3D Agent Studio

Rust3D is a young 2D/3D studio with command interface, MCP, CLI and Python API. Upstream describes modelling, sculpting, materials, rigging, animation, simulation, compositing and video editing.

## Status
The v0.3.0 release from 29 December 2026 is Windows x64. Linux is a source build with limited upstream hardware validation; film I/O requires FFmpeg 5.1+. Do not assume prebuilt Linux binary or compatible GPU.

The upstream speed comparison is its author's test: a 48-frame 1080p path-traced scene reported 111s in Rust3D vs 337s in Blender Cycles. Treat as hypothesis, not general independent benchmark.

## Linux preflight
Inspect CPU/AVX2, Vulkan GPU/driver, disk space, Rust/Cargo and FFmpeg. Prefer user-local path and no root install. Build pinned source and run tests/benchmark before MCP connection. Helpers must not invoke sudo or alter services.

## MCP
Rust3D provides native MCP: r3d mcp for standalone; r3d mcp --bridge for open UI. Discover commands; use command_list, command_describe, property_describe and command_batch. Inspect with viewport_image/render_still. Save a new .r3d. Lengths use scene units, angles radians, Z up and front -Y.

## Production
Benchmark exact task against Blender. Use Rust3D for blockout/batch/render only when required features are verified. Keep Blender for mature addon ecosystem, unsupported modifiers, splat handling and unverified integrations. Record version, commit, GPU, renderer, dimensions, frames, samples, timing and QA.

Sources: https://github.com/eedali/Rust3D
