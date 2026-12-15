from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seamless_carousel import split_master_svg


class SeamlessCarouselTests(unittest.TestCase):
    def write_svg(self, path: Path, view_box: str = "0 0 300 80", external: bool = False) -> None:
        image = '<image href="https://example.com/not-allowed.png" />' if external else ''
        path.write_text(
            f'''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="80" viewBox="{view_box}">
  <rect x="0" y="0" width="300" height="80" fill="#04344C"/>
  <path d="M 8 42 C 48 4, 82 80, 112 40 S 184 4, 216 42 S 270 78, 294 20" fill="none" stroke="#00FFFF" stroke-width="5"/>
  <circle cx="100" cy="40" r="18" fill="#CB3033"/>
  <circle cx="200" cy="40" r="18" fill="#CB3033"/>
  {image}
</svg>''',
            encoding="utf-8",
        )

    def test_three_slices_rebuild_master_pixel_exactly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "master.svg"
            self.write_svg(source)
            out = root / "out"
            manifest = split_master_svg(source, out, slides=3, slide_width=100, slide_height=80, prefix="test", render=True)
            self.assertTrue(manifest["reconstruction"]["pixel_exact"])
            self.assertEqual(manifest["master"]["width"], 300)
            self.assertEqual([s["offset_x"] for s in manifest["slides"]], [0, 100, 200])
            self.assertEqual(len(list(out.glob("test-slide-*.png"))), 3)
            saved = json.loads((out / "test-manifest.json").read_text(encoding="utf-8"))
            self.assertTrue(saved["reconstruction"]["pixel_exact"])

    def test_rejects_incorrect_master_width(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "bad.svg"
            self.write_svg(source, "0 0 299 80")
            with self.assertRaisesRegex(ValueError, "expected 300"):
                split_master_svg(source, root / "out", slides=3, slide_width=100, slide_height=80, prefix="bad", render=False)

    def test_rejects_external_asset(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "unsafe.svg"
            self.write_svg(source, external=True)
            with self.assertRaisesRegex(ValueError, "External SVG references"):
                split_master_svg(source, root / "out", slides=3, slide_width=100, slide_height=80, prefix="unsafe", render=False)

    def test_rejects_single_slide(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "single.svg"
            self.write_svg(source)
            with self.assertRaisesRegex(ValueError, "at least two slides"):
                split_master_svg(source, root / "out", slides=1, slide_width=100, slide_height=80, prefix="single", render=False)


if __name__ == "__main__":
    unittest.main()
