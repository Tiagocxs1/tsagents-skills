"""Small, dependency-light helpers for the local projected terrain grid."""
from __future__ import annotations


def sample_height(terrain, x_local, y_local, default=0.0):
    """Bilinearly sample a terrain JSON grid; return default outside its bounds."""
    if not terrain:
        return float(default)
    values = terrain.get("values_m")
    rows = int(terrain.get("rows", 0))
    cols = int(terrain.get("cols", 0))
    resolution = float(terrain.get("resolution_m", 0.0))
    if not values or rows < 2 or cols < 2 or resolution <= 0 or len(values) < rows:
        return float(default)

    col = (float(x_local) - float(terrain["origin_x_local_m"])) / resolution
    row = (float(terrain["origin_y_local_m"]) - float(y_local)) / resolution
    if col < 0 or row < 0 or col > cols - 1 or row > rows - 1:
        return float(default)

    c0 = min(int(col), cols - 1)
    r0 = min(int(row), rows - 1)
    c1 = min(c0 + 1, cols - 1)
    r1 = min(r0 + 1, rows - 1)
    dc = col - c0
    dr = row - r0
    weighted_samples = (
        (values[r0][c0], (1.0 - dr) * (1.0 - dc)),
        (values[r0][c1], (1.0 - dr) * dc),
        (values[r1][c0], dr * (1.0 - dc)),
        (values[r1][c1], dr * dc),
    )
    valid = [(float(value), weight) for value, weight in weighted_samples
             if value is not None and weight > 0]
    weight_sum = sum(weight for _, weight in valid)
    if weight_sum <= 0:
        return float(default)
    return sum(value * weight for value, weight in valid) / weight_sum
