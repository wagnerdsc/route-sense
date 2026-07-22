"""Geographic helpers for Goiânia synthetic coordinates."""

from __future__ import annotations

import random

# Approximate Goiânia metro bounding box
LAT_MIN = -16.85
LAT_MAX = -16.55
LON_MIN = -49.45
LON_MAX = -49.10


def random_point(rng: random.Random) -> tuple[float, float]:
    lat = rng.uniform(LAT_MIN, LAT_MAX)
    lon = rng.uniform(LON_MIN, LON_MAX)
    return round(lat, 6), round(lon, 6)


def in_bbox(lat: float, lon: float) -> bool:
    return LAT_MIN <= lat <= LAT_MAX and LON_MIN <= lon <= LON_MAX
