"""Operational fact and event generators."""

from __future__ import annotations

import random
from datetime import datetime, time, timedelta
from decimal import Decimal, ROUND_HALF_UP

from routesense_generator import catalog
from routesense_generator.config import GenerateConfig
from routesense_generator.geo import random_point
from routesense_generator.seed import choose
from routesense_generator.timeutil import at_sao_paulo, date_range, format_ts


def _money(value: float | Decimal) -> str:
    return str(Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def generate_weather(
    rng: random.Random,
    regions: list[dict[str, object]],
    config: GenerateConfig,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    wid = 0
    for day in date_range(config.start_date, config.end_date):
        for hour in range(24):
            for region in regions:
                wid += 1
                cond = choose(rng, catalog.WEATHER_CONDITIONS)
                precip = 0.0 if cond != "rain" else round(rng.uniform(0.2, 12.0), 2)
                temp = round(rng.uniform(18.0, 34.0), 1)
                observed = at_sao_paulo(day, time(hour, 0))
                rows.append(
                    {
                        "weather_id": f"wth_{wid:06d}",
                        "region_id": region["region_id"],
                        "observed_at": format_ts(observed),
                        "temp_c": temp,
                        "precip_mm": precip,
                        "condition_code": cond,
                        "humidity_pct": round(rng.uniform(35.0, 95.0), 1),
                        "wind_kmh": round(rng.uniform(2.0, 28.0), 1),
                    }
                )
    return rows


def generate_vehicle_events(
    rng: random.Random,
    vehicles: list[dict[str, object]],
    locations: list[dict[str, object]],
    config: GenerateConfig,
) -> list[dict[str, object]]:
    locs_by_region: dict[str, list[dict[str, object]]] = {}
    for loc in locations:
        locs_by_region.setdefault(str(loc["region_id"]), []).append(loc)

    rows: list[dict[str, object]] = []
    eid = 0
    active = [v for v in vehicles if v["status"] == "active"] or vehicles
    for day in date_range(config.start_date, config.end_date):
        for vehicle in active:
            # ~ every 30 minutes during 07-21
            minute = 0
            hour = 7
            while hour < 21 or (hour == 21 and minute == 0):
                eid += 1
                region_id = str(vehicle["region_id"])
                nearby = locs_by_region.get(region_id, locations)
                loc = choose(rng, nearby) if nearby and rng.random() < 0.6 else None
                if loc:
                    lat, lon = float(loc["lat"]), float(loc["lon"])
                    # small jitter
                    lat = round(lat + rng.uniform(-0.002, 0.002), 6)
                    lon = round(lon + rng.uniform(-0.002, 0.002), 6)
                    location_id = loc["location_id"]
                else:
                    lat, lon = random_point(rng)
                    location_id = ""
                event_ts = at_sao_paulo(day, time(hour, minute))
                event_type = "gps_ping"
                if minute == 0 and hour in (7, 12, 18) and rng.random() < 0.3:
                    event_type = "status_change"
                rows.append(
                    {
                        "event_id": f"evt_{eid:07d}",
                        "vehicle_id": vehicle["vehicle_id"],
                        "region_id": region_id,
                        "location_id": location_id,
                        "event_ts": format_ts(event_ts),
                        "event_type": event_type,
                        "lat": lat,
                        "lon": lon,
                        "speed_kmh": round(rng.uniform(0.0, 45.0), 1),
                        "heading_deg": round(rng.uniform(0.0, 359.9), 1),
                        "status": vehicle["status"],
                    }
                )
                minute += 30
                if minute >= 60:
                    minute = 0
                    hour += 1
    return rows


def generate_sales_and_items(
    rng: random.Random,
    vehicles: list[dict[str, object]],
    customers: list[dict[str, object]],
    locations: list[dict[str, object]],
    products: list[dict[str, object]],
    config: GenerateConfig,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    locs_by_region: dict[str, list[dict[str, object]]] = {}
    for loc in locations:
        locs_by_region.setdefault(str(loc["region_id"]), []).append(loc)

    active_vehicles = [v for v in vehicles if v["status"] == "active"] or vehicles
    sales: list[dict[str, object]] = []
    items: list[dict[str, object]] = []
    sale_idx = 0
    item_idx = 0

    for day in date_range(config.start_date, config.end_date):
        daily_sales = max(5, config.vehicles * 3)
        for _ in range(daily_sales):
            sale_idx += 1
            vehicle = choose(rng, active_vehicles)
            customer = choose(rng, customers)
            region_id = str(vehicle["region_id"])
            region_locs = locs_by_region.get(region_id, locations)
            location = choose(rng, region_locs)
            hour = rng.randint(7, 20)
            minute = rng.randint(0, 59)
            sale_ts = at_sao_paulo(day, time(hour, minute))
            n_lines = rng.randint(1, 4)
            line_total = Decimal("0.00")
            sale_id = f"sal_{sale_idx:07d}"
            for _line in range(n_lines):
                item_idx += 1
                product = choose(rng, products)
                qty = rng.randint(1, 3)
                unit = Decimal(str(product["unit_price_brl"]))
                line_amount = (unit * qty).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                line_total += line_amount
                items.append(
                    {
                        "sale_item_id": f"sli_{item_idx:08d}",
                        "sale_id": sale_id,
                        "product_id": product["product_id"],
                        "quantity": qty,
                        "unit_price_brl": _money(unit),
                        "line_amount_brl": _money(line_amount),
                        "promo_code": "WELCOME10" if rng.random() < 0.08 else "",
                    }
                )
            discount = (
                (line_total * Decimal("0.10")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                if rng.random() < 0.1
                else Decimal("0.00")
            )
            net = line_total - discount
            sales.append(
                {
                    "sale_id": sale_id,
                    "vehicle_id": vehicle["vehicle_id"],
                    "customer_id": customer["customer_id"],
                    "location_id": location["location_id"],
                    "region_id": region_id,
                    "sale_ts": format_ts(sale_ts),
                    "payment_method": choose(rng, catalog.PAYMENT_METHODS),
                    "status": "completed",
                    "gross_amount_brl": _money(line_total),
                    "discount_brl": _money(discount),
                    "net_amount_brl": _money(net),
                    "channel": "counter" if rng.random() < 0.85 else "app",
                }
            )
    return sales, items


def generate_reviews(
    rng: random.Random,
    sales: list[dict[str, object]],
    sale_items: list[dict[str, object]],
    config: GenerateConfig,
) -> list[dict[str, object]]:
    items_by_sale: dict[str, list[dict[str, object]]] = {}
    for item in sale_items:
        items_by_sale.setdefault(str(item["sale_id"]), []).append(item)

    rows: list[dict[str, object]] = []
    rid = 0
    # ~15% of completed sales get a review
    for sale in sales:
        if sale["status"] != "completed" or rng.random() > 0.15:
            continue
        rid += 1
        sale_ts = datetime.fromisoformat(str(sale["sale_ts"]))
        review_ts = sale_ts + timedelta(minutes=rng.randint(5, 180))
        # clamp to window end + 1 day soft limit still ok for tests — keep within end_date+1
        end_limit = at_sao_paulo(config.end_date, time(23, 59, 59))
        if review_ts > end_limit:
            review_ts = end_limit
        lines = items_by_sale.get(str(sale["sale_id"]), [])
        product_id = choose(rng, lines)["product_id"] if lines else ""
        rows.append(
            {
                "review_id": f"rev_{rid:06d}",
                "customer_id": sale["customer_id"],
                "sale_id": sale["sale_id"],
                "vehicle_id": sale["vehicle_id"],
                "product_id": product_id,
                "rating": rng.randint(1, 5),
                "review_ts": format_ts(review_ts),
                "comment_synthetic": choose(rng, catalog.REVIEW_COMMENTS),
            }
        )
    return rows


SALE_FIELDS = (
    "sale_id", "vehicle_id", "customer_id", "location_id", "region_id",
    "sale_ts", "payment_method", "status", "gross_amount_brl", "discount_brl",
    "net_amount_brl", "channel",
)
SALE_ITEM_FIELDS = (
    "sale_item_id", "sale_id", "product_id", "quantity", "unit_price_brl",
    "line_amount_brl", "promo_code",
)
