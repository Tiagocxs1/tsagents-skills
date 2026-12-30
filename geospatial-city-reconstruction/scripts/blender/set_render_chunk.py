#!/usr/bin/env python3
"""Set the active Blender scene to one deterministic frame chunk for cloud rendering."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import bpy


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True)
    parser.add_argument("--start-frame", type=int, required=True)
    parser.add_argument("--end-frame", type=int, required=True)
    parser.add_argument("--threads", type=int, default=4)
    return parser.parse_args(argv)


def main():
    args = parse_args()
    if args.start_frame < 1 or args.end_frame < args.start_frame:
        raise SystemExit("Invalid frame range.")
    if not 1 <= args.threads <= 32:
        raise SystemExit("Threads must be between 1 and 32.")
    scene = bpy.context.scene
    if scene.camera is None:
        raise SystemExit("The prepared scene has no active camera.")
    if scene.render.engine != "CYCLES" or scene.cycles.device != "CPU":
        raise SystemExit("Expected the prepared Cycles CPU render scene.")
    scene.frame_start = args.start_frame
    scene.frame_end = args.end_frame
    scene.render.threads_mode = "FIXED"
    scene.render.threads = args.threads
    scene.render.filepath = str(Path(args.output_prefix).expanduser().resolve())
    Path(args.output_prefix).expanduser().resolve().parent.mkdir(parents=True, exist_ok=True)
    scene.frame_set(args.start_frame)
    bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
    print(
        "FLORIPA_RENDER_CHUNK_READY",
        f"frames={args.start_frame}-{args.end_frame}",
        f"output={scene.render.filepath}",
        f"threads={scene.render.threads}",
    )


if __name__ == "__main__":
    main()
