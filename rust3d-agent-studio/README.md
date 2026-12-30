# Rust3D agent studio

Rust3D is dual-licensed MIT / Apache-2.0 and exposes commands over its native MCP. This folder contains TS Digitais guidance and user-local Linux preflight/build helpers; it does not bundle the application.

- v0.3.0 release is Windows x64.
- Linux is a source build with limited upstream hardware validation.
- Preflight is read-only; build helper is opt-in and never invokes sudo.
- Run scripts/rust3d_preflight.sh after install/build.
- Add MCP only after machine test and approval.

Upstream: https://github.com/eedali/Rust3D
Pinned commit: 4d1583d75d834fe842a7d1d9bf8a49eb28dc4b0b
Licenses: upstream/eedali/Rust3D/LICENSE-MIT and LICENSE-APACHE.
