#!/usr/bin/env python3
"""Slice one panoramic SVG master into deterministic carousel viewports."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image


def local_name(name: str) -> str:
    return name.rsplit("}", 1)[-1]


def parse_viewbox(root: ET.Element) -> tuple[float, float, float, float]:
    value = root.attrib.get("viewBox")
    if not value:
        raise ValueError("The master SVG must declare an explicit viewBox.")
    try:
        parts = [float(v) for v in re.split(r"[\s,]+", value.strip()) if v]
    except ValueError as exc:
        raise ValueError(f"Invalid SVG viewBox: {value}") from exc
    if len(parts) != 4 or not all(math.isfinite(v) for v in parts):
        raise ValueError(f"Invalid SVG viewBox: {value}")
    x, y, width, height = parts
    if width <= 0 or height <= 0:
        raise ValueError("SVG viewBox width and height must be positive.")
    return x, y, width, height


def validate_svg(root: ET.Element) -> None:
    if local_name(root.tag) != "svg":
        raise ValueError("Input root element must be <svg>.")
    for element in root.iter():
        name = local_name(element.tag)
        if name in {"script", "foreignObject"}:
            raise ValueError(f"Unsupported SVG element: {name}")
        for key, value in element.attrib.items():
            if local_name(key) == "href":
                ref = value.strip()
                if ref and not ref.startswith("#") and not ref.lower().startswith("data:"):
                    raise ValueError("External SVG references are blocked; use data URIs or internal references.")
            if key == "style" and re.search(r"url\(\s*(?!['\"]?(?:#|data:))", value, re.I):
                raise ValueError("External CSS url() references are blocked.")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def render_png(svg_bytes: bytes, width: int, height: int) -> tuple[bytes, Image.Image]:
    png = cairosvg.svg2png(bytestring=svg_bytes, output_width=width, output_height=height)
    with Image.open(BytesIO(png)) as opened:
        image = opened.convert("RGBA")
        if image.size != (width, height):
            raise RuntimeError(f"Renderer produced {image.size}; expected {(width, height)}.")
        return png, image.copy()


def split_master_svg(input_svg: Path, out_dir: Path, *, slides: int, slide_width: int, slide_height: int, prefix: str, render: bool = True) -> dict:
    if slides < 2:
        raise ValueError("A continuous carousel requires at least two slides.")
    if slide_width <= 0 or slide_height <= 0:
        raise ValueError("Slide dimensions must be positive integers.")
    total_width = slides * slide_width
    if total_width > 32000:
        raise ValueError("Master width exceeds the 32000 px safety limit.")
    safe_prefix = re.sub(r"[^A-Za-z0-9_-]+", "-", prefix).strip("-_")
    if not safe_prefix:
        raise ValueError("Prefix must contain letters or numbers.")
    try:
        root = ET.parse(input_svg).getroot()
    except ET.ParseError as exc:
        raise ValueError(f"Invalid SVG/XML: {exc}") from exc
    validate_svg(root)
    min_x, min_y, master_width, master_height = parse_viewbox(root)
    if not math.isclose(master_width, total_width, abs_tol=1e-7):
        raise ValueError(f"Master width is {master_width:g}; expected {total_width} ({slides} × {slide_width}).")
    if not math.isclose(master_height, slide_height, abs_tol=1e-7):
        raise ValueError(f"Master height is {master_height:g}; expected {slide_height}.")

    out_dir.mkdir(parents=True, exist_ok=True)
    source_bytes = input_svg.read_bytes()
    master_hash = digest(source_bytes)
    records: list[dict] = []
    images: list[Image.Image] = []
    master_png = None
    master_image = None
    if render:
        master_png, master_image = render_png(source_bytes, total_width, slide_height)
        (out_dir / f"{safe_prefix}-master.png").write_bytes(master_png)

    for index in range(slides):
        viewport_root = copy.deepcopy(root)
        offset_x = min_x + index * slide_width
        viewport_root.attrib["width"] = f"{slide_width}px"
        viewport_root.attrib["height"] = f"{slide_height}px"
        viewport_root.attrib["viewBox"] = f"{offset_x:g} {min_y:g} {slide_width} {slide_height}"
        viewport_root.attrib["data-carousel-slide"] = str(index + 1)
        svg_bytes = ET.tostring(viewport_root, encoding="utf-8", xml_declaration=True)
        svg_name = f"{safe_prefix}-slide-{index + 1:02d}.svg"
        (out_dir / svg_name).write_bytes(svg_bytes)
        item = {"index": index + 1, "offset_x": offset_x, "viewBox": [offset_x, min_y, slide_width, slide_height], "svg": svg_name, "svg_sha256": digest(svg_bytes)}
        if render and master_image is not None:
            # Crop every PNG from the same master raster. This avoids renderer-specific
            # anti-aliasing changes at independently rendered SVG viewport boundaries.
            left = index * slide_width
            image = master_image.crop((left, 0, left + slide_width, slide_height))
            png_name = f"{safe_prefix}-slide-{index + 1:02d}.png"
            image.save(out_dir / png_name, format="PNG", optimize=True)
            png_bytes = (out_dir / png_name).read_bytes()
            images.append(image)
            item.update({"png": png_name, "png_sha256": digest(png_bytes), "png_dimensions": [slide_width, slide_height]})
        records.append(item)

    reconstruction = {"performed": False, "pixel_exact": None}
    if render and master_image is not None and master_png is not None:
        rebuilt = Image.new("RGBA", (total_width, slide_height))
        for index, image in enumerate(images):
            rebuilt.paste(image, (index * slide_width, 0))
        if master_image.tobytes() != rebuilt.tobytes():
            raise RuntimeError("Pixel reconstruction differs from the single master raster.")
        rebuilt_name = f"{safe_prefix}-reconstructed.png"
        rebuilt.save(out_dir / rebuilt_name, format="PNG", optimize=True)
        reconstruction = {"performed": True, "pixel_exact": True, "method": "single-master-render-then-integer-pixel-crops", "master_png": f"{safe_prefix}-master.png", "reconstructed_png": rebuilt_name, "master_render_sha256": digest(master_png), "reconstructed_png_sha256": digest((out_dir / rebuilt_name).read_bytes())}

    manifest = {
        "schema_version": 1,
        "source": input_svg.name,
        "source_sha256": master_hash,
        "master": {"width": total_width, "height": slide_height, "viewBox": [min_x, min_y, master_width, master_height], "aspect_ratio": round(total_width / slide_height, 6)},
        "slide": {"count": slides, "width": slide_width, "height": slide_height, "aspect_ratio": round(slide_width / slide_height, 6)},
        "reconstruction": reconstruction,
        "slides": records,
    }
    manifest_path = out_dir / f"{safe_prefix}-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Slice a panoramic SVG master into pixel-aligned carousel slides.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--slides", required=True, type=int)
    parser.add_argument("--slide-width", required=True, type=int)
    parser.add_argument("--slide-height", required=True, type=int)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--prefix", default="carousel")
    parser.add_argument("--svg-only", action="store_true")
    args = parser.parse_args()
    try:
        manifest = split_master_svg(args.input, args.out_dir, slides=args.slides, slide_width=args.slide_width, slide_height=args.slide_height, prefix=args.prefix, render=not args.svg_only)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"status": "passed", "slides": manifest["slide"]["count"], "master": manifest["master"], "pixel_exact": manifest["reconstruction"]["pixel_exact"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
