#!/usr/bin/env bash
set -euo pipefail
BIN="r3d"
echo "== Rust3D =="
if ! command -v "$BIN" >/dev/null 2>&1; then echo "r3d not found; no software installed."; exit 2; fi
"$BIN" --version || true
echo "== FFmpeg =="
if command -v ffmpeg >/dev/null 2>&1; then ffmpeg -version | head -n 1; else echo "FFmpeg >= 5.1 needed for film I/O."; fi
echo "== CPU AVX2 =="
grep -m1 -o avx2 /proc/cpuinfo 2>/dev/null || echo "AVX2 not detected"
echo "== Vulkan =="
if command -v vulkaninfo >/dev/null 2>&1; then vulkaninfo --summary 2>&1 | sed -n '1,35p'; else echo "vulkaninfo unavailable; GPU not verified."; fi
echo "== MCP help =="
"$BIN" mcp --help 2>&1 | sed -n '1,60p' || true
echo "Read-only check complete. No services/packages changed."
