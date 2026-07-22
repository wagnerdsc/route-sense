"""Generation pipeline — dimensions, facts, and events."""

from __future__ import annotations

from routesense_generator.config import GenerateConfig
from routesense_generator.generators.dimensions import (
    CUSTOMER_FIELDS,
    LOCATION_FIELDS,
    PRODUCT_FIELDS,
    REGION_FIELDS,
    VEHICLE_FIELDS,
    generate_customers,
    generate_locations,
    generate_products,
    generate_regions,
    generate_vehicles,
)
from routesense_generator.generators.events import (
    SALE_FIELDS,
    SALE_ITEM_FIELDS,
    generate_reviews,
    generate_sales_and_items,
    generate_vehicle_events,
    generate_weather,
)
from routesense_generator.seed import make_rng
from routesense_generator.writers import write_csv, write_json, write_jsonl


def run_generate(config: GenerateConfig) -> dict[str, int]:
    config.validate()
    rng = make_rng(config.seed)
    out = config.output_dir

    regions = generate_regions(rng, config.regions)
    locations = generate_locations(rng, regions, config.locations)
    vehicles = generate_vehicles(rng, regions, config.vehicles, config)
    products = generate_products(rng, config.products)
    customers = generate_customers(rng, regions, config.customers, config)
    weather = generate_weather(rng, regions, config)
    vehicle_events = generate_vehicle_events(rng, vehicles, locations, config)
    sales, sale_items = generate_sales_and_items(
        rng, vehicles, customers, locations, products, config
    )
    reviews = generate_reviews(rng, sales, sale_items, config)

    write_csv(out / "dimensions" / "regions.csv", regions, REGION_FIELDS)
    write_csv(out / "dimensions" / "locations.csv", locations, LOCATION_FIELDS)
    write_csv(out / "dimensions" / "vehicles.csv", vehicles, VEHICLE_FIELDS)
    write_csv(out / "dimensions" / "products.csv", products, PRODUCT_FIELDS)
    write_csv(out / "dimensions" / "customers.csv", customers, CUSTOMER_FIELDS)
    write_csv(out / "facts" / "sales.csv", sales, SALE_FIELDS)
    write_csv(out / "facts" / "sale_items.csv", sale_items, SALE_ITEM_FIELDS)
    write_jsonl(out / "events" / "vehicle_events.jsonl", vehicle_events)
    write_jsonl(out / "events" / "weather.jsonl", weather)
    write_jsonl(out / "events" / "reviews.jsonl", reviews)

    counts = {
        "regions": len(regions),
        "locations": len(locations),
        "vehicles": len(vehicles),
        "products": len(products),
        "customers": len(customers),
        "sales": len(sales),
        "sale_items": len(sale_items),
        "vehicle_events": len(vehicle_events),
        "weather": len(weather),
        "reviews": len(reviews),
    }
    write_json(
        out / "manifest.json",
        {
            "seed": config.seed,
            "start_date": config.start_date.isoformat(),
            "end_date": config.end_date.isoformat(),
            "timezone": config.timezone,
            "counts": counts,
            "status": "complete",
        },
    )
    return counts
