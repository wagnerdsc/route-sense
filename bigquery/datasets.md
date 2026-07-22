# RouteSense data model (BigQuery)

## Datasets

| Dataset | Layer | Description |
|---------|-------|-------------|
| `routesense_raw` | Raw | Append-only landing for generator / stream events |
| `routesense_trusted` | Trusted | Cleaned entities & conformed dimensions |
| `routesense_analytics` | Analytics | Business aggregates for Looker & FastAPI |

Location default: `US` (override via Terraform / `.env`).

Layer naming is fixed by [ADR 0001](../architecture/decisions/0001-medallion-layer-naming.md).  
Logical domain: [docs/domain/domain-model.md](../docs/domain/domain-model.md).

> SQL objects must not hard-code GCP project IDs. Use dataset-qualified names
> such as `` `routesense_raw.sales` `` and pass `--project_id` at runtime.

---

## Conceptual model

```
regions ──┬── locations ── sales ── sale_items ── products
          │         │
          ├── vehicles ── vehicle_events
          │         │
          │         └── sales ── customers
          │                └── reviews
          └── weather
```

### Core entities (Phase 1)

| Entity | Grain | Key fields |
|--------|-------|------------|
| **regions** | One service area | `region_id`, name, code |
| **locations** | One stop / POI | `location_id`, `region_id`, lat/lon |
| **vehicles** | One van | `vehicle_id`, `region_id`, status |
| **products** | One SKU | `product_id`, category, unit price |
| **customers** | One customer | `customer_id`, loyalty tier |
| **sales** | One ticket | `sale_id`, vehicle/customer/location, `sale_ts` |
| **sale_items** | One line | `sale_item_id`, `sale_id`, `product_id`, qty |
| **vehicle_events** | One telemetry ping | `event_id`, `vehicle_id`, `event_ts`, lat/lon |
| **reviews** | One review | `review_id`, rating 1–5, refs |
| **weather** | Region × hour | `weather_id`, `region_id`, `observed_at` |

Field details: [data dictionary](../docs/domain/data-dictionary.md).

---

## Layering rules

1. **Raw** — Keep payloads close to source; add `ingested_at`, `source_system`.
2. **Trusted** — Enforce types, IDs, referential integrity, deduplication.
3. **Analytics** — Daily rollups and consumption views for BI and APIs.

Looker and FastAPI should prefer **analytics** (and selective trusted dims), not raw.

---

## Partitioning & clustering (target)

| Table | Partition | Cluster |
|-------|-----------|---------|
| `vehicle_events` | `DATE(event_ts)` | `vehicle_id`, `event_type` |
| `sales` | `DATE(sale_ts)` | `region_id`, `vehicle_id` |
| `sale_items` (trusted) | `DATE(sale_ts)` | `sale_id`, `product_id` |
| `weather` | `DATE(observed_at)` | `region_id` |
| `reviews` | `DATE(review_ts)` | `rating` |

---

## DDL / views / procedures

```
bigquery/
  ddl/raw|trusted|analytics/
  views/
  procedures/
  docs/tables/          # per-table docs (Phase 1)
```
