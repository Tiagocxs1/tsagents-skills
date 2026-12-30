import json
import unittest
from pathlib import Path

class RouteSampleTests(unittest.TestCase):
    def test_floripa_route_has_metric_ordered_waypoints(self):
        p=Path(__file__).parents[2]/"cinematic-3d-drone-film"/"examples"/"floripa-drone-path.sample.json"
        route=json.loads(p.read_text(encoding="utf-8"))
        self.assertIn("local metres",route["units"])
        points=route["waypoints"]
        self.assertGreaterEqual(len(points),5)
        frames=[x["frame"] for x in points]
        self.assertEqual(frames,sorted(frames))
        self.assertEqual(len(frames),len(set(frames)))
        for item in points:
            self.assertEqual(len(item["position_m"]),3)
            self.assertEqual(len(item["target_m"]),3)
            self.assertNotEqual(item["position_m"],item["target_m"])

if __name__=="__main__":unittest.main()
