import unittest

from terrain_grid import sample_height


class TerrainGridTests(unittest.TestCase):
    def setUp(self):
        self.grid = {
            "rows": 2,
            "cols": 2,
            "resolution_m": 10,
            "origin_x_local_m": 100,
            "origin_y_local_m": 200,
            "values_m": [[10, 20], [30, 40]],
        }

    def test_samples_grid_corners(self):
        self.assertEqual(sample_height(self.grid, 100, 200), 10)
        self.assertEqual(sample_height(self.grid, 110, 200), 20)
        self.assertEqual(sample_height(self.grid, 100, 190), 30)
        self.assertEqual(sample_height(self.grid, 110, 190), 40)

    def test_bilinear_center(self):
        self.assertEqual(sample_height(self.grid, 105, 195), 25)

    def test_returns_default_outside_grid(self):
        self.assertEqual(sample_height(self.grid, 90, 195, default=-1), -1)

    def test_handles_missing_grid(self):
        self.assertEqual(sample_height(None, 0, 0, default=7), 7)

    def test_handles_nodata_cell(self):
        grid = dict(self.grid)
        grid["values_m"] = [[10, None], [30, 40]]
        self.assertEqual(sample_height(grid, 100, 200), 10)


if __name__ == "__main__":
    unittest.main()
