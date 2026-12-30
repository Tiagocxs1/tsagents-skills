import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from collect_kartaview_imagery import (
    collect,
    normalize_photo,
    route_ground_points,
    sample_route,
    select_photos,
)


class RouteSamplingTests(unittest.TestCase):
    def test_route_uses_ground_targets_by_default(self):
        route = {
            "waypoints": [
                {"target": {"latitude": -27.595, "longitude": -48.548},
                 "position": {"latitude": -27.59, "longitude": -48.54}},
                {"target": {"latitude": -27.590, "longitude": -48.545},
                 "position": {"latitude": -27.58, "longitude": -48.53}},
            ]
        }
        self.assertEqual(
            route_ground_points(route),
            [(-27.595, -48.548), (-27.590, -48.545)],
        )
        self.assertEqual(
            route_ground_points(route, use_camera_positions=True),
            [(-27.59, -48.54), (-27.58, -48.53)],
        )

    def test_samples_are_spaced_along_route(self):
        points = [(-27.595, -48.548), (-27.590, -48.545)]
        samples = sample_route(points, spacing_m=100)
        self.assertEqual(samples[0], points[0])
        self.assertEqual(samples[-1], points[-1])
        for first, second in zip(samples, samples[1:]):
            from collect_kartaview_imagery import haversine_m
            self.assertLessEqual(haversine_m(first, second), 100.5)


class KartaViewMetadataTests(unittest.TestCase):
    def test_normalizes_processed_image_and_attribution_fields(self):
        item = normalize_photo({
            "id": 123,
            "sequenceId": 99,
            "sequenceIndex": 8,
            "lat": -27.595,
            "lng": -48.548,
            "heading": 180,
            "shotDate": "2025-01-02",
            "width": 2048,
            "height": 1536,
            "username": "contributor",
            "autoImgProcessingResult": "OK",
            "qualityStatus": "NEW",
            "fileurlProc": "https://images.example.org/photo.jpg",
        })
        self.assertEqual(item["id"], "123")
        self.assertEqual(item["sequence_id"], "99")
        self.assertEqual(item["width"], 2048)
        self.assertEqual(item["contributor"], "contributor")
        self.assertEqual(item["license"], "CC BY-SA 4.0")
        self.assertEqual(item["quality_status"], "OK")
        self.assertEqual(item["platform_quality_status"], "NEW")
        self.assertTrue(item["attribution_required"])

    def test_prefers_auto_processing_blur_flag_over_generic_new_status(self):
        candidates = [{
            "id": 9, "width": 2048, "height": 1536,
            "autoImgProcessingResult": "BLURRED", "qualityStatus": "NEW",
            "fileurlProc": "https://images.example/9.jpg",
        }]
        selected, rejected = select_photos(candidates, max_photos=5, max_per_sequence=5, min_width=640)
        self.assertEqual(selected, [])
        self.assertEqual(rejected, [{"id": "9", "reason": "quality status: BLURRED"}])

    def test_rejects_non_https_image_urls(self):
        item = normalize_photo({"id": 1, "fileurlProc": "http://unsafe.example/photo.jpg"})
        self.assertIsNone(item["image_url"])

    def test_filters_low_resolution_blurred_and_duplicate_sequence_frames(self):
        candidates = [
            {"id": 1, "sequenceId": 10, "width": 1600, "height": 900,
             "fileurlProc": "https://images.example/1.jpg"},
            {"id": 2, "sequenceId": 10, "width": 1920, "height": 1080,
             "fileurlProc": "https://images.example/2.jpg"},
            {"id": 3, "sequenceId": 10, "width": 1280, "height": 720,
             "fileurlProc": "https://images.example/3.jpg"},
            {"id": 4, "width": 400, "height": 300,
             "fileurlProc": "https://images.example/4.jpg"},
            {"id": 5, "width": 2048, "height": 1536, "qualityStatus": "BLURRED",
             "fileurlProc": "https://images.example/5.jpg"},
        ]
        selected, rejected = select_photos(
            candidates, max_photos=10, max_per_sequence=2, min_width=640
        )
        self.assertEqual({photo["id"] for photo in selected}, {"1", "2"})
        self.assertEqual(len(rejected), 3)


class CollectionTests(unittest.TestCase):
    def test_collect_writes_license_manifest_and_download_paths(self):
        route = {
            "title": "synthetic test route",
            "waypoints": [
                {"target": {"latitude": -27.595, "longitude": -48.548}},
                {"target": {"latitude": -27.594, "longitude": -48.547}},
            ],
        }
        candidates = [{
            "id": 42,
            "sequenceId": 7,
            "width": 1600,
            "height": 1200,
            "username": "test_contributor",
            "fileurlProc": "https://images.example/42.jpg",
        }]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            route_path = root / "route.json"
            route_path.write_text(json.dumps(route), encoding="utf-8")
            with (
                patch("collect_kartaview_imagery.nearby_photos", return_value=candidates),
                patch("collect_kartaview_imagery.download_image", return_value=1234),
                patch("collect_kartaview_imagery.time.sleep", return_value=None),
            ):
                manifest = collect(
                    route_path, root / "out", spacing_m=1000, max_photos=10,
                    max_per_sequence=4, min_width=640, delay_seconds=36.1,
                )
            saved = json.loads((root / "out" / "imagery-manifest.json").read_text())
            self.assertEqual(manifest["summary"]["selected"], 1)
            self.assertEqual(saved["license"], "CC BY-SA 4.0")
            self.assertEqual(saved["summary"]["downloaded"], 1)
            self.assertIn("local_path", saved["images"][0])


if __name__ == "__main__":
    unittest.main()
