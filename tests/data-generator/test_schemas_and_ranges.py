"""Schema, ranges, and business rules."""

from __future__ import annotations

from datetime import date, datetime
from pathlib import Path

from routesense_generator.geo import in_bbox
from routesense_generator.validate_output import validate_output

from conftest import read_csv, read_jsonl


def test_expected_files_present(sample_output: Path) -> None:
    assert validate_output(sample_output) == []


def test_geo_bbox(sample_output: Path) -> None:
    for loc in read_csv(sample_output / "dimensions/locations.csv"):
        assert in_bbox(float(loc["lat"]), float(loc["lon"]))
    for event in read_jsonl(sample_output / "events/vehicle_events.jsonl"):
        assert in_bbox(float(event["lat"]), float(event["lon"]))


def test_money_and_quantities(sample_output: Path) -> None:
    for sale in read_csv(sample_output / "facts/sales.csv"):
        assert float(sale["gross_amount_brl"]) >= 0
        assert float(sale["discount_brl"] or 0) >= 0
        assert float(sale["net_amount_brl"] or 0) >= 0
    for item in read_csv(sample_output / "facts/sale_items.csv"):
        assert int(item["quantity"]) > 0
        assert float(item["unit_price_brl"]) >= 0
        assert float(item["line_amount_brl"]) >= 0
        expected = round(int(item["quantity"]) * float(item["unit_price_brl"]), 2)
        assert abs(expected - float(item["line_amount_brl"])) < 0.01


def test_timestamps_within_window(sample_output: Path) -> None:
    start = date(2026, 1, 1)
    end = date(2026, 1, 3)
    for sale in read_csv(sample_output / "facts/sales.csv"):
        ts = datetime.fromisoformat(sale["sale_ts"]).date()
        assert start <= ts <= end
    for event in read_jsonl(sample_output / "events/vehicle_events.jsonl"):
        ts = datetime.fromisoformat(event["event_ts"]).date()
        assert start <= ts <= end
    for weather in read_jsonl(sample_output / "events/weather.jsonl"):
        ts = datetime.fromisoformat(weather["observed_at"]).date()
        assert start <= ts <= end


def test_reviews_ratings_and_synthetic_pii(sample_output: Path) -> None:
    for review in read_jsonl(sample_output / "events/reviews.jsonl"):
        assert 1 <= int(review["rating"]) <= 5
        assert review["comment_synthetic"]
    for customer in read_csv(sample_output / "dimensions/customers.csv"):
        assert customer["synthetic_email"].endswith("@example.com")
        assert " " in customer["synthetic_name"]


def test_minimum_record_counts(sample_output: Path) -> None:
    assert len(read_csv(sample_output / "dimensions/regions.csv")) >= 4
    assert len(read_csv(sample_output / "facts/sales.csv")) >= 10
    assert len(read_jsonl(sample_output / "events/weather.jsonl")) >= 24
    assert len(read_jsonl(sample_output / "events/vehicle_events.jsonl")) >= 50
