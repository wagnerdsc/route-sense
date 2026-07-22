# RouteSense operational domain model

**Phase:** 1 — Data Platform  
**Geography:** Goiânia, Goiás, Brazil (fictional mobile coffee fleet)  
**Timezone:** `America/Sao_Paulo`  
**Warehouse layers:** `routesense_raw` → `routesense_trusted` → `routesense_analytics`  
([ADR 0001](../../architecture/decisions/0001-medallion-layer-naming.md))

---

## Narrative

RouteSense simulates a fleet of coffee vans that operate across city regions,
stop at curated locations (parks, business districts, campuses), sell products
to synthetic customers, emit vehicle telemetry, collect reviews, and experience
regional weather. All identifiers, names, and emails are fictional.

---

## Entity relationship (logical)

```
regions 1──* locations
regions 1──* vehicles
regions 1──* weather

vehicles 1──* vehicle_events
vehicles 1──* sales
locations 1──* sales
customers 1──* sales
sales 1──* sale_items *──1 products

customers 1──* reviews
sales 0..1──* reviews
vehicles 0..1──* reviews
products 0..1──* reviews
```

---

## Entities in scope (MVP)

| Entity | Kind | Grain |
|--------|------|-------|
| `regions` | Dimension | One service region / sector in Goiânia |
| `locations` | Dimension | One operational stop / point of interest |
| `vehicles` | Dimension | One mobile coffee vehicle |
| `products` | Dimension | One sellable SKU |
| `customers` | Dimension | One synthetic customer |
| `sales` | Fact | One sales ticket (order header) |
| `sale_items` | Fact | One line item on a sale |
| `vehicle_events` | Event | One GPS / status telemetry ping |
| `reviews` | Fact | One customer review |
| `weather` | Snapshot | One hourly observation per region |

### Explicitly out of scope (Phase 1)

| Candidate | Reason |
|-----------|--------|
| `inventory_snapshots` | Not required for sales / fleet / weather KPIs |
| `route_recommendations` | Belongs to AI / optimization (Phase 5) |

---

## Keys and cardinality

| Entity | PK | Foreign keys | Cardinality notes |
|--------|----|--------------|-------------------|
| regions | `region_id` | — | Parent for locations, vehicles, weather |
| locations | `location_id` | `region_id` | N locations → 1 region |
| vehicles | `vehicle_id` | `region_id` (home base) | N vehicles → 1 region |
| products | `product_id` | — | Referenced by sale_items / reviews |
| customers | `customer_id` | `preferred_region_id?` | Optional preferred region |
| sales | `sale_id` | `vehicle_id`, `customer_id`, `location_id`, `region_id` | Ticket at a location by a vehicle |
| sale_items | `sale_item_id` | `sale_id`, `product_id` | N items → 1 sale |
| vehicle_events | `event_id` | `vehicle_id`, `region_id`, `location_id?` | Telemetry stream |
| reviews | `review_id` | `customer_id`, `sale_id?`, `vehicle_id?`, `product_id?` | At least customer required |
| weather | `weather_id` | `region_id` | Hourly per region |

---

## Temporal strategy

- Business timestamps are timezone-aware in `America/Sao_Paulo`.
- Generator CLI defines an inclusive civil date window (`start_date` … `end_date`).
- Sales occur during commercial hours (approximately 07:00–21:00).
- Vehicle events occur throughout active service windows.
- Weather is one observation per region per hour in the window.
- Reviews occur at or shortly after a related sale when linked.
- Raw landing adds `ingested_at` and `source_system` (`routesense_generator`).
- Dimensions are Type-1 (current snapshot); no SCD2 in Phase 1.

---

## Geography

- City: Goiânia metro area (synthetic points only).
- Bounding box (approx.): latitude `-16.85` … `-16.55`, longitude `-49.45` … `-49.10`.
- Regions map to fictionalized sectors (e.g. Centro, Bueno, Marista, Campinas).

---

## Identifier convention

Synthetic string IDs with stable prefixes:

`reg_` · `loc_` · `veh_` · `prd_` · `cus_` · `sal_` · `sli_` · `evt_` · `rev_` · `wth_`

---

## Layer mapping

| Layer | Contents |
|-------|----------|
| **raw** | Generator files landed as-is (+ ingestion metadata) |
| **trusted** | Typed, deduplicated, referentially consistent tables |
| **analytics** | Daily aggregates and consumption-ready views for Looker / API |

---

## Related docs

- [Data dictionary](data-dictionary.md)
- [BigQuery datasets](../../bigquery/datasets.md)
- [ADR 0001 — medallion naming](../../architecture/decisions/0001-medallion-layer-naming.md)
