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
    if not values or rows < 2 or cols < 2 or resolution <= 0:
        return float(default)
    if len(values) < rows:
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
    samples = (
        values[r0][c0], values[r0][c1],
        values[r1][c0], values[r1][c1],
    )
    if any(value is None for value in samples):
        valid = [float(value) for value in samples if value is not None]
        return sum(valid) / len(valid) if valid else float(default)

    top = float(samples[0]) * (1.0 - dc) + float(samples[1]) * dc
    bottom = float(samples[2]) * (1.0 - dc) + float(samples[3]) * dc
    return top * (1.0 - dr) + bottom * dr
