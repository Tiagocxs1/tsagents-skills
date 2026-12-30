# Audiovisual and spatial MCP integrations

Presence in this repository does not mean an MCP is installed or connected on the user's workstation.

## Rust3D
Rust3D includes native MCP. After separate app build/install, run r3d mcp for standalone or r3d mcp --bridge to attach to visible UI. No provider key is required.

## 4DGS / 4dgspl.at
upstream/snmzzcenk/4dgspl-tools contains MIT MCP, Blender virtual-camera rig, delivery checker and uploader. Guide/checker can run without a key. Upload/processing requires user-created key and may consume free quota or paid credits. Do not configure a key, submit or send footage automatically. User creates key directly; store only as DGSPL_ANAHTAR environment variable.

## Blender MCP
Executes arbitrary Python inside Blender. Use reviewed scripts and isolated copies. Keep bridge localhost-only; never expose an unauthenticated MCP port.

## Atlas / World Labs
Vendored Atlas skills document splat/flythrough methods. Cloud processing is a separate service; verify current cost, availability, retention and terms before upload.

## Connected providers
ComfyUI, Comfy Cloud, fal, HeyGen, Adobe and ElevenLabs use connected runtime schemas. Resolve current model IDs/endpoints/credits during execution. Do not store credentials here or assume connection authorizes paid actions.

Never mark an MCP connected until handshake and test call succeed. Distinguish prepared, submitted, completed, downloaded and QA-passed.


## MCP for Blender: license and telemetry gate

The current upstream package mcp-for-blender 2.7.x is GPL-3.0-or-later; its MIT notice applies only through v2.3.4. The current source was not vendored into this public skills repository because of its copyleft terms and because the current distribution includes optional premium generation and telemetry behavior. Do not treat an old MIT license file as licensing current releases. Before adopting the current package for a commercial deployment, review GPL obligations, telemetry/consent behavior, safe-mode configuration and any premium-service terms. Do not run its one-line installer or modify Blender/MCP client configuration without a separate user-directed setup step.
