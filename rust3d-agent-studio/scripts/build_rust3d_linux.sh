#!/usr/bin/env bash
# Opt-in, user-local source build. No sudo/system package install.
set -euo pipefail
ROOT="$HOME/src/Rust3D"
REPO="https://github.com/eedali/Rust3D.git"
if ! command -v git >/dev/null 2>&1 || ! command -v cargo >/dev/null 2>&1; then echo "git and Rust/Cargo required; no system packages installed."; exit 2; fi
if [[ ! -d "$ROOT/.git" ]]; then mkdir -p "$(dirname "$ROOT")"; git clone --filter=blob:none "$REPO" "$ROOT"; fi
cd "$ROOT"
git fetch --tags origin
git checkout 4d1583d75d834fe842a7d1d9bf8a49eb28dc4b0b
cargo build --release
BIN="$ROOT/target/release/r3d"
[[ -x "$BIN" ]] || { echo "Expected binary not found: $BIN"; exit 3; }
"$BIN" --version || true
echo "Native MCP command: $BIN mcp"
echo "No client config modified."
