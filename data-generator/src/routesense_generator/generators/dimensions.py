"""Dimension generators."""

from __future__ import annotations

import random
from datetime import time, timedelta

from routesense_generator import catalog
from routesense_generator.config import GenerateConfig
from routesense_generator.geo import random_point
from routesense_generator.seed import choose
from routesense_generator.timeutil import at_sao_paulo, format_ts


def generate_regions(rng: random.Random, count: int) -> list[dict[str, object]]:
    seeds = catalog.REGION_SEED[:count]
    if len(seeds) < count:
        raise ValueError(f"requested {count} regions but only {len(catalog.REGION_SEED)} defined")
    rows: list[dict[str, object]] = []
    for idx, (name, code) in enumerate(seeds, start=1):
        lat, lon = random_point(rng)
        rows.append(
            {
                "region_id": f"reg_{idx:03d}",
                "name": name,
                "code": code,
                "centroid_lat": lat,
                "centroid_lon": lon,
                "is_active": True,
                "notes": f"Synthetic Goiânia sector {code}",
            }
        )
    return rows


def generate_locations(
    rng: random.Random, regions: list[dict[str, object]], count: int
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for idx in range(1, count + 1):
        region = choose(rng, regions)
        lat, lon = random_point(rng)
        prefix = choose(rng, catalog.LOCATION_NAME_PREFIXES)
        loc_type = choose(rng, catalog.LOCATION_TYPES)
        rows.append(
            {
                "location_id": f"loc_{idx:04d}",
                "region_id": region["region_id"],
                "name": f"{prefix} {region['code']} {idx}",
                "location_type": loc_type,
                "lat": lat,
                "lon": lon,
                "address_synthetic": f"Rua Sintética {idx}, Goiânia - GO",
                "is_active": True,
            }
        )
    return rows


def generate_vehicles(
    rng: random.Random,
    regions: list[dict[str, object]],
    count: int,
    config: GenerateConfig,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for idx in range(1, count + 1):
        region = choose(rng, regions)
        name = catalog.VEHICLE_NAMES[(idx - 1) % len(catalog.VEHICLE_NAMES)]
        if idx > len(catalog.VEHICLE_NAMES):
            name = f"{name} {idx}"
        commissioned = at_sao_paulo(
            config.start_date - timedelta(days=rng.randint(30, 400)),
            time(9, 0),
        )
        rows.append(
            {
                "vehicle_id": f"veh_{idx:03d}",
                "region_id": region["region_id"],
                "plate_synthetic": f"RSN{idx:02d}A{rng.randint(10, 99)}",
                "display_name": name,
                "status": choose(rng, catalog.VEHICLE_STATUSES),
                "capacity_cups": rng.choice([80, 100, 120, 150]),
                "commissioned_at": format_ts(commissioned),
            }
        )
    return rows


def generate_products(rng: random.Random, count: int) -> list[dict[str, object]]:
    defs = catalog.PRODUCT_DEFS[:count]
    if len(defs) < count:
        # extend synthetically from base defs
        extra = []
        base_i = 0
        while len(defs) + len(extra) < count:
            sku, name, category, price, cost = catalog.PRODUCT_DEFS[base_i % len(catalog.PRODUCT_DEFS)]
            n = len(defs) + len(extra) + 1
            extra.append((f"{sku}-{n}", f"{name} #{n}", category, price, cost))
            base_i += 1
        defs = list(defs) + extra
    rows: list[dict[str, object]] = []
    for idx, (sku, name, category, price, cost) in enumerate(defs, start=1):
        rows.append(
            {
                "product_id": f"prd_{idx:03d}",
                "sku": sku,
                "name": name,
                "category": category,
                "unit_price_brl": f"{price:.2f}",
                "cost_brl": f"{cost:.2f}",
                "is_active": True,
                "tags": category,
            }
        )
    return rows


def generate_customers(
    rng: random.Random,
    regions: list[dict[str, object]],
    count: int,
    config: GenerateConfig,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for idx in range(1, count + 1):
        first = choose(rng, catalog.FIRST_NAMES)
        last = choose(rng, catalog.LAST_NAMES)
        email = f"{first.lower()}.{last.lower()}.{idx}@example.com"
        created = at_sao_paulo(
            config.start_date - timedelta(days=rng.randint(0, 365)),
            time(rng.randint(8, 20), rng.randint(0, 59)),
        )
        preferred = choose(rng, regions)["region_id"] if rng.random() < 0.7 else ""
        rows.append(
            {
                "customer_id": f"cus_{idx:05d}",
                "synthetic_name": f"{first} {last}",
                "synthetic_email": email,
                "loyalty_tier": choose(rng, catalog.LOYALTY_TIERS),
                "preferred_region_id": preferred,
                "created_at": format_ts(created),
            }
        )
    return rows


REGION_FIELDS = (
    "region_id", "name", "code", "centroid_lat", "centroid_lon", "is_active", "notes",
)
LOCATION_FIELDS = (
    "location_id", "region_id", "name", "location_type", "lat", "lon",
    "address_synthetic", "is_active",
)
VEHICLE_FIELDS = (
    "vehicle_id", "region_id", "plate_synthetic", "display_name", "status",
    "capacity_cups", "commissioned_at",
)
PRODUCT_FIELDS = (
    "product_id", "sku", "name", "category", "unit_price_brl", "cost_brl",
    "is_active", "tags",
)
CUSTOMER_FIELDS = (
    "customer_id", "synthetic_name", "synthetic_email", "loyalty_tier",
    "preferred_region_id", "created_at",
)
