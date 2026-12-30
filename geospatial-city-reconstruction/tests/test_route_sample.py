import json
import unittest
from pathlib import Path


class RouteSampleTests(unittest.TestCase):
    def test_floripa_metric_path_is_ordered(self):
        path = Path(__file__).parents[2] / "cinematic-3d-drone-film" / "examples" / "floripa-drone-path.sample.json"
        route = json.loads(path.read_text(encoding="utf-8"))
        self.assertIn("local metres", route["units"])
        points = route["waypoints"]
        self.assertGreaterEqual(len(points), 5)
        frames = [item["frame"] for item in points]
        self.assertEqual(frames, sorted(frames))
        self.assertEqual(len(frames), len(set(frames)))
        for item in points:
            self.assertEqual(len(item["position_m"]), 3)
            self.assertEqual(len(item["target_m"]), 3)
            self.assertNotEqual(item["position_m"], item["target_m"])

    def test_floripa_gps_route_has_valid_position_and_target(self):
        path = Path(__file__).parents[1] / "examples" / "floripa-route-gps.sample.json"
        route = json.loads(path.read_text(encoding="utf-8"))
        points = route["waypoints"]
        self.assertGreaterEqual(len(points), 5)
        frames = [item["frame"] for item in points]
        self.assertEqual(frames, sorted(frames))
        self.assertEqual(len(frames), len(set(frames)))
        for item in points:
            for key in ("position", "target"):
                self.assertTrue(-90 <= item[key]["latitude"] <= 90)
                self.assertTrue(-180 <= item[key]["longitude"] <= 180)
                self.assertGreaterEqual(item[key]["height_m"], 0)


if __name__ == "__main__":
    unittest.main()
