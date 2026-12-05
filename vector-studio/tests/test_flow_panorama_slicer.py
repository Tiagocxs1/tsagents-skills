from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from slice_panorama import process_panorama  # noqa: E402


class FlowPanoramaSlicerTests(unittest.TestCase):
    def make_panorama(self, path: Path, size: tuple[int, int]) -> None:
        image = Image.new("RGB", size, "#04344C")
        draw = ImageDraw.Draw(image)
        width, height = size
        # One continuous line crosses all four internal cuts.
        draw.line((0, height // 2, width, height // 2), fill="#00FFFF", width=max(2, height // 40))
        for x in range(1, 5):
            draw.ellipse((x * width // 5 - 10, height // 2 - 10, x * width // 5 + 10, height // 2 + 10), fill="#CB3033")
        image.save(path, format="PNG")

    def test_five_slides_4_to_1_panorama_rebuild_exactly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "flow-panorama.png"
            self.make_panorama(source, (800, 200))
            out = root / "out"
            manifest = process_panorama(source, out, slides=5, slide_width=160, slide_height=200, prefix="flow-test", fit="strict")
            self.assertEqual(manifest["target_aspect_ratio"], 4.0)
            self.assertEqual(manifest["normalized_master"]["dimensions"], [800, 200])
            self.assertTrue(manifest["reconstruction"]["pixel_exact"])
            self.assertEqual([s["source_x_percent"] for s in manifest["slides"]["files"]], [[0, 20], [20, 40], [40, 60], [60, 80], [80, 100]])
            self.assertEqual(len(list(out.glob("flow-test-slide-*.png"))), 5)
            saved = json.loads((out / "flow-test-manifest.json").read_text(encoding="utf-8"))
            self.assertTrue(saved["reconstruction"]["pixel_exact"])

    def test_ten_slides_8_to_1_panorama_rebuild_exactly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "flow-8-1-ten-slide.png"
            self.make_panorama(source, (1600, 200))
            out = root / "out"
            manifest = process_panorama(
                source,
                out,
                slides=10,
                slide_width=160,
                slide_height=200,
                prefix="ten-slide-test",
                fit="strict",
            )
            self.assertEqual(manifest["target_aspect_ratio"], 8.0)
            self.assertEqual(manifest["source_dimensions"], [1600, 200])
            self.assertEqual(manifest["crop_box_source_pixels"], [0, 0, 1600, 200])
            self.assertEqual(manifest["normalized_master"]["dimensions"], [1600, 200])
            self.assertTrue(manifest["reconstruction"]["pixel_exact"])
            self.assertEqual(
                [slide["source_x_percent"] for slide in manifest["slides"]["files"]],
                [[0, 10], [10, 20], [20, 30], [30, 40], [40, 50], [50, 60], [60, 70], [70, 80], [80, 90], [90, 100]],
            )
            slides = sorted(out.glob("ten-slide-test-slide-*.png"))
            self.assertEqual(len(slides), 10)
            for slide_path in slides:
                with Image.open(slide_path) as slide:
                    self.assertEqual(slide.size, (160, 200))
            saved = json.loads((out / "ten-slide-test-manifest.json").read_text(encoding="utf-8"))
            self.assertTrue(saved["reconstruction"]["pixel_exact"])

    def test_cover_crops_without_distortion_to_target_ratio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "flow-21-9.png"
            self.make_panorama(source, (840, 360))
            manifest = process_panorama(source, root / "out", slides=3, slide_width=160, slide_height=200, prefix="crop-test", fit="cover")
            self.assertAlmostEqual(manifest["target_aspect_ratio"], 2.4)
            self.assertNotEqual(manifest["crop_box_source_pixels"], [0, 0, 840, 360])
            self.assertTrue(manifest["reconstruction"]["pixel_exact"])

    def test_two_slide_pair_crops_16_to_9_to_exact_8_to_5(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "flow-16-9-pair.png"
            self.make_panorama(source, (1600, 900))
            out = root / "out"
            manifest = process_panorama(
                source,
                out,
                slides=2,
                slide_width=160,
                slide_height=200,
                prefix="pair-test",
                fit="cover",
            )
            self.assertEqual(manifest["target_aspect_ratio"], 1.6)
            self.assertEqual(manifest["normalized_master"]["dimensions"], [320, 200])
            self.assertEqual(manifest["crop_box_source_pixels"], [80, 0, 1520, 900])
            self.assertTrue(manifest["reconstruction"]["pixel_exact"])
            self.assertEqual(
                [slide["source_x_percent"] for slide in manifest["slides"]["files"]],
                [[0, 50], [50, 100]],
            )
            for slide_path in sorted(out.glob("pair-test-slide-*.png")):
                with Image.open(slide_path) as slide:
                    self.assertEqual(slide.size, (160, 200))

    def test_strict_mode_rejects_wrong_flow_ratio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "wrong-ratio.png"
            self.make_panorama(source, (840, 360))
            with self.assertRaisesRegex(ValueError, "strict tolerance"):
                process_panorama(source, root / "out", slides=3, slide_width=160, slide_height=200, prefix="strict-test", fit="strict")


if __name__ == "__main__":
    unittest.main()
