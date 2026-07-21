# RouteSense data model (BigQuery)

## Datasets

| Dataset | Layer | Description |
|---------|-------|-------------|
| `routesense_raw` | Raw | Append-only landing for generator / stream events |
| `routesense_trusted` | Trusted | Cleaned entities & conformed dimensions |
| `routesense_analytics` | Analytics | Business aggregates for Looker & FastAPI |

Location default: `US` (override via Terraform / `.env`).

Layer naming is fixed by [ADR 0001](../architecture/decisions/0001-medallion-layer-naming.md).

---

## Conceptual model

```
regions ──┬── vehicles ──── vehicle_positions (events)
          │
          ├── sales_orders ── sales_items ── products
          │        │
          │        └── customers
          │
          ├── reviews ── customers / products / vehicles
          └── weather_observations
```

### Core entities (planned)

| Entity | Grain | Key fields (illustrative) |
|--------|-------|---------------------------|
| **regions** | One row per service area | `region_id`, name, geo bounds |
| **vehicles** | One row per van | `vehicle_id`, `region_id`, status |
| **vehicle_positions** | GPS ping | `vehicle_id`, `ts`, lat/lon, speed |
| **customers** | One customer | `customer_id`, loyalty tier |
| **products** | One SKU | `product_id`, category, unit price |
| **sales_orders** | One ticket | `order_id`, `vehicle_id`, `customer_id`, `ts`, total |
| **sales_items** | Line on a ticket | `order_id`, `product_id`, qty, amount |
| **reviews** | One review | `review_id`, rating, text, refs |
| **weather_observations** | Region × time | `region_id`, `ts`, temp_c, precip_mm |

---

## Layering rules

1. **Raw** — Keep payloads close to source; add `ingested_at`, `source_system`.
2. **Trusted** — Enforce types, IDs, slowly changing dims where needed.
3. **Analytics** — Degenerate facts / rollups: daily sales by vehicle, region KPIs, product mix.

Looker and FastAPI should prefer **analytics** (and selective trusted dims), not raw.

---

## Partitioning & clustering (target)

| Table | Partition | Cluster |
|-------|-----------|---------|
| `vehicle_positions` | `DATE(ts)` | `vehicle_id` |
| `sales_orders` | `DATE(order_ts)` | `region_id`, `vehicle_id` |
| `weather_observations` | `DATE(ts)` | `region_id` |

---

## DDL / views / procedures

Placeholders live beside this file. Phase 1 fills them with executable SQL.

```
bigquery/
  ddl/           # CREATE TABLE statements
  views/         # CREATE VIEW statements
  procedures/    # CALL-able refresh / QC routines
```
