#!/usr/bin/env python3
"""Normalize one Google Flow panorama and split it into equal carousel slides."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def centered_crop_to_ratio(image: Image.Image, target_ratio: float) -> tuple[Image.Image, tuple[int, int, int, int]]:
    width, height = image.size
    source_ratio = width / height
    if math.isclose(source_ratio, target_ratio, rel_tol=1e-9, abs_tol=1e-9):
        return image.copy(), (0, 0, width, height)
    if source_ratio > target_ratio:
        crop_width = max(1, min(width, int(round(height * target_ratio))))
        left = (width - crop_width) // 2
        box = (left, 0, left + crop_width, height)
    else:
        crop_height = max(1, min(height, int(round(width / target_ratio))))
        top = (height - crop_height) // 2
        box = (0, top, width, top + crop_height)
    return image.crop(box), box


def process_panorama(input_path: Path, out_dir: Path, *, slides: int, slide_width: int, slide_height: int, prefix: str = "carousel", fit: str = "cover", ratio_tolerance: float = 0.01) -> dict:
    if slides < 2:
        raise ValueError("A panorama carousel requires at least two slides.")
    if slide_width <= 0 or slide_height <= 0:
        raise ValueError("Slide dimensions must be positive integers.")
    if ratio_tolerance < 0 or ratio_tolerance > 0.1:
        raise ValueError("Ratio tolerance must be between 0 and 0.1.")
    safe_prefix = re.sub(r"[^A-Za-z0-9_-]+", "-", prefix).strip("-_")
    if not safe_prefix:
        raise ValueError("Prefix must contain letters or numbers.")
    target_width = slides * slide_width
    target_height = slide_height
    target_ratio = target_width / target_height

    try:
        with Image.open(input_path) as opened:
            source = ImageOps.exif_transpose(opened).convert("RGBA")
    except Exception as exc:
        raise ValueError(f"Could not open input image: {exc}") from exc
    source_width, source_height = source.size
    source_ratio = source_width / source_height
    relative_ratio_error = abs(source_ratio / target_ratio - 1)
    if fit == "strict" and relative_ratio_error > ratio_tolerance:
        raise ValueError(
            f"Source ratio {source_ratio:.6f} differs from target {target_ratio:.6f} "
            f"by {relative_ratio_error:.2%}; strict tolerance is {ratio_tolerance:.2%}. "
            "Choose the matching Flow ratio or use --fit cover to crop without distortion."
        )
    if fit not in {"strict", "cover"}:
        raise ValueError("fit must be strict or cover")

    cropped, crop_box = centered_crop_to_ratio(source, target_ratio)
    if cropped.size != (target_width, target_height):
        master = cropped.resize((target_width, target_height), Image.Resampling.LANCZOS)
    else:
        master = cropped.copy()

    out_dir.mkdir(parents=True, exist_ok=True)
    master_name = f"{safe_prefix}-master.png"
    master_path = out_dir / master_name
    master.save(master_path, format="PNG", optimize=True)
    master_bytes = master_path.read_bytes()

    records = []
    slices = []
    for index in range(slides):
        x0 = index * slide_width
        x1 = (index + 1) * slide_width
        slide = master.crop((x0, 0, x1, slide_height))
        name = f"{safe_prefix}-slide-{index + 1:02d}.png"
        path = out_dir / name
        slide.save(path, format="PNG", optimize=True)
        payload = path.read_bytes()
        slices.append(slide)
        records.append({
            "index": index + 1,
            "source_x_pixels": [x0, x1],
            "source_x_percent": [round(index * 100 / slides, 6), round((index + 1) * 100 / slides, 6)],
            "file": name,
            "dimensions": [slide_width, slide_height],
            "sha256": sha256(payload),
        })

    rebuilt = Image.new("RGBA", (target_width, target_height))
    for index, slide in enumerate(slices):
        rebuilt.paste(slide, (index * slide_width, 0))
    if rebuilt.tobytes() != master.tobytes():
        raise RuntimeError("Pixel reconstruction failed: joining the slides does not reproduce the normalized master.")
    rebuilt_name = f"{safe_prefix}-reconstructed.png"
    rebuilt_path = out_dir / rebuilt_name
    rebuilt.save(rebuilt_path, format="PNG", optimize=True)

    manifest = {
        "schema_version": 1,
        "source_file": input_path.name,
        "source_dimensions": [source_width, source_height],
        "source_aspect_ratio": round(source_ratio, 8),
        "target_aspect_ratio": round(target_ratio, 8),
        "fit_mode": fit,
        "crop_box_source_pixels": list(crop_box),
        "normalized_master": {"file": master_name, "dimensions": [target_width, target_height], "sha256": sha256(master_bytes)},
        "slides": {"count": slides, "width": slide_width, "height": slide_height, "files": records},
        "reconstruction": {"performed": True, "pixel_exact": True, "file": rebuilt_name, "sha256": sha256(rebuilt_path.read_bytes())},
    }
    manifest_path = out_dir / f"{safe_prefix}-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Split one Google Flow panorama into equal carousel slides.")
    parser.add_argument("--input", required=True, type=Path, help="Downloaded panorama image from Google Flow")
    parser.add_argument("--slides", required=True, type=int)
    parser.add_argument("--slide-width", type=int, default=1080)
    parser.add_argument("--slide-height", type=int, default=1350)
    parser.add_argument("--prefix", default="carousel")
    parser.add_argument("--fit", choices=("strict", "cover"), default="cover")
    parser.add_argument("--ratio-tolerance", type=float, default=0.01)
    parser.add_argument("--out-dir", required=True, type=Path)
    args = parser.parse_args()
    try:
        manifest = process_panorama(args.input, args.out_dir, slides=args.slides, slide_width=args.slide_width, slide_height=args.slide_height, prefix=args.prefix, fit=args.fit, ratio_tolerance=args.ratio_tolerance)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({
        "status": "passed",
        "slides": manifest["slides"]["count"],
        "master_dimensions": manifest["normalized_master"]["dimensions"],
        "target_aspect_ratio": manifest["target_aspect_ratio"],
        "crop_box_source_pixels": manifest["crop_box_source_pixels"],
        "pixel_exact": manifest["reconstruction"]["pixel_exact"],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
