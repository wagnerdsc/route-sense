"""Referential integrity and uniqueness."""

from __future__ import annotations

from pathlib import Path

from conftest import read_csv, read_jsonl


def test_primary_keys_unique(sample_output: Path) -> None:
    checks = {
        "dimensions/regions.csv": "region_id",
        "dimensions/locations.csv": "location_id",
        "dimensions/vehicles.csv": "vehicle_id",
        "dimensions/products.csv": "product_id",
        "dimensions/customers.csv": "customer_id",
        "facts/sales.csv": "sale_id",
        "facts/sale_items.csv": "sale_item_id",
    }
    for rel, pk in checks.items():
        rows = read_csv(sample_output / rel)
        values = [r[pk] for r in rows]
        assert len(values) == len(set(values)), f"duplicate PK in {rel}"


def test_sales_foreign_keys(sample_output: Path) -> None:
    vehicles = {r["vehicle_id"] for r in read_csv(sample_output / "dimensions/vehicles.csv")}
    customers = {r["customer_id"] for r in read_csv(sample_output / "dimensions/customers.csv")}
    locations = {r["location_id"] for r in read_csv(sample_output / "dimensions/locations.csv")}
    regions = {r["region_id"] for r in read_csv(sample_output / "dimensions/regions.csv")}
    products = {r["product_id"] for r in read_csv(sample_output / "dimensions/products.csv")}
    sales = read_csv(sample_output / "facts/sales.csv")
    items = read_csv(sample_output / "facts/sale_items.csv")
    sale_ids = {s["sale_id"] for s in sales}

    for sale in sales:
        assert sale["vehicle_id"] in vehicles
        assert sale["customer_id"] in customers
        assert sale["location_id"] in locations
        assert sale["region_id"] in regions

    for item in items:
        assert item["sale_id"] in sale_ids
        assert item["product_id"] in products


def test_events_reference_vehicles_and_regions(sample_output: Path) -> None:
    vehicles = {r["vehicle_id"] for r in read_csv(sample_output / "dimensions/vehicles.csv")}
    regions = {r["region_id"] for r in read_csv(sample_output / "dimensions/regions.csv")}
    for event in read_jsonl(sample_output / "events/vehicle_events.jsonl"):
        assert event["vehicle_id"] in vehicles
        assert event["region_id"] in regions
    for row in read_jsonl(sample_output / "events/weather.jsonl"):
        assert row["region_id"] in regions
