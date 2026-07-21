# BigQuery table documentation

#
# Purpose: Catalog of Phase 1 tables across raw, trusted, and analytics.
# Field-level detail: [docs/domain/data-dictionary.md](../../docs/domain/data-dictionary.md).
#

## How to apply SQL

```bash
export GCP_PROJECT_ID=your-project
bq query --project_id="$GCP_PROJECT_ID" --use_legacy_sql=false < bigquery/ddl/00_datasets.sql
bq query --project_id="$GCP_PROJECT_ID" --use_legacy_sql=false < bigquery/ddl/raw/01_tables.sql
# load generator CSV/JSONL into raw (manual / script — Phase 6 automates)
bq query --project_id="$GCP_PROJECT_ID" --use_legacy_sql=false < bigquery/ddl/trusted/01_build.sql
bq query --project_id="$GCP_PROJECT_ID" --use_legacy_sql=false < bigquery/ddl/analytics/01_facts.sql
bq query --project_id="$GCP_PROJECT_ID" --use_legacy_sql=false < bigquery/views/01_analytics_views.sql
```

No project IDs are embedded in SQL files.

---

## Raw (`routesense_raw`)

| Table | Source file | Notes |
|-------|-------------|-------|
| regions | `dimensions/regions.csv` | + ingestion metadata |
| locations | `dimensions/locations.csv` | |
| vehicles | `dimensions/vehicles.csv` | |
| products | `dimensions/products.csv` | |
| customers | `dimensions/customers.csv` | |
| sales | `facts/sales.csv` | partitioned by `DATE(sale_ts)` |
| sale_items | `facts/sale_items.csv` | |
| vehicle_events | `events/vehicle_events.jsonl` | partitioned by `DATE(event_ts)` |
| reviews | `events/reviews.jsonl` | partitioned by `DATE(review_ts)` |
| weather | `events/weather.jsonl` | partitioned by `DATE(observed_at)` |

---

## Trusted (`routesense_trusted`)

Latest-wins dedupe by business key (`QUALIFY ROW_NUMBER…`).  
`sale_items` joined to trusted sales; empty string FKs normalized to NULL.

---

## Analytics (`routesense_analytics`)

| Object | Grain | Purpose |
|--------|-------|---------|
| fct_daily_sales_by_vehicle | date × region × vehicle | Fleet revenue |
| fct_daily_sales_by_region | date × region | Regional KPIs |
| fct_product_daily | date × product × region | Product mix |
| fct_daily_weather_by_region | date × region | Weather context |
| fct_daily_reviews | date | Rating quality |
| v_sales_with_region | sale | Enriched sales |
| v_vehicle_latest_event | vehicle | Latest ping |
| v_region_daily_kpis | date × region | Sales + weather |

---

## Generator output

See [data-generator/README.md](../../data-generator/README.md) and `manifest.json` after `python -m routesense_generator sample`.
