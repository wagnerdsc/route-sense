# RouteSense data dictionary

Field-level contracts for the Phase 1 operational model.
Types are logical; BigQuery physical types appear in DDL under `bigquery/ddl/`.

Legend: **R** = required, **O** = optional.

---

## regions

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| region_id | STRING | R | PK (`reg_…`) |
| name | STRING | R | Display name (e.g. Setor Bueno) |
| code | STRING | R | Short code (e.g. `BUENO`) |
| centroid_lat | FLOAT64 | O | Region centroid latitude |
| centroid_lon | FLOAT64 | O | Region centroid longitude |
| is_active | BOOL | R | Soft-active flag |
| notes | STRING | O | Free-text synthetic note |

---

## locations

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| location_id | STRING | R | PK (`loc_…`) |
| region_id | STRING | R | FK → regions |
| name | STRING | R | Point of interest name |
| location_type | STRING | R | e.g. `park`, `campus`, `business`, `mall` |
| lat | FLOAT64 | R | Latitude (Goiânia bbox) |
| lon | FLOAT64 | R | Longitude (Goiânia bbox) |
| address_synthetic | STRING | O | Fake street address |
| is_active | BOOL | R | Soft-active flag |

---

## vehicles

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| vehicle_id | STRING | R | PK (`veh_…`) |
| region_id | STRING | R | Home-base region FK |
| plate_synthetic | STRING | R | Fake plate (e.g. `RSN0A12`) |
| display_name | STRING | R | Friendly van name |
| status | STRING | R | `active`, `maintenance`, `retired` |
| capacity_cups | INT64 | R | Nominal cups/hour capacity |
| commissioned_at | TIMESTAMP | O | When the van joined the fleet |

---

## products

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| product_id | STRING | R | PK (`prd_…`) |
| sku | STRING | R | Business SKU code |
| name | STRING | R | Product name |
| category | STRING | R | e.g. `coffee`, `tea`, `food`, `other` |
| unit_price_brl | NUMERIC | R | List unit price (≥ 0) |
| cost_brl | NUMERIC | O | Unit cost (≥ 0) |
| is_active | BOOL | R | Soft-active flag |
| tags | STRING | O | Comma-separated synthetic tags |

---

## customers

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| customer_id | STRING | R | PK (`cus_…`) |
| synthetic_name | STRING | R | Fake full name |
| synthetic_email | STRING | R | Fake email (`*@example.com`) |
| loyalty_tier | STRING | R | `bronze`, `silver`, `gold` |
| preferred_region_id | STRING | O | FK → regions |
| created_at | TIMESTAMP | R | Profile creation time |

---

## sales

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| sale_id | STRING | R | PK (`sal_…`) |
| vehicle_id | STRING | R | FK → vehicles |
| customer_id | STRING | R | FK → customers |
| location_id | STRING | R | FK → locations |
| region_id | STRING | R | FK → regions (denormalized for partition filters) |
| sale_ts | TIMESTAMP | R | Sale timestamp (America/Sao_Paulo) |
| payment_method | STRING | R | `pix`, `card`, `cash` |
| status | STRING | R | `completed`, `refunded`, `cancelled` |
| gross_amount_brl | NUMERIC | R | Sum of line amounts before discount (≥ 0) |
| discount_brl | NUMERIC | O | Discount (≥ 0) |
| net_amount_brl | NUMERIC | O | gross − discount (≥ 0) |
| channel | STRING | O | `counter`, `app` |

---

## sale_items

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| sale_item_id | STRING | R | PK (`sli_…`) |
| sale_id | STRING | R | FK → sales |
| product_id | STRING | R | FK → products |
| quantity | INT64 | R | Units sold (> 0) |
| unit_price_brl | NUMERIC | R | Price at sale time (≥ 0) |
| line_amount_brl | NUMERIC | R | quantity × unit_price (≥ 0) |
| promo_code | STRING | O | Synthetic promo code |

---

## vehicle_events

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| event_id | STRING | R | PK (`evt_…`) |
| vehicle_id | STRING | R | FK → vehicles |
| region_id | STRING | R | FK → regions |
| location_id | STRING | O | FK → locations when near a stop |
| event_ts | TIMESTAMP | R | Event time |
| event_type | STRING | R | `gps_ping`, `status_change`, `break_start`, `break_end` |
| lat | FLOAT64 | R | Latitude |
| lon | FLOAT64 | R | Longitude |
| speed_kmh | FLOAT64 | O | Speed |
| heading_deg | FLOAT64 | O | Heading 0–360 |
| status | STRING | O | Mirror of vehicle status at event time |

---

## reviews

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| review_id | STRING | R | PK (`rev_…`) |
| customer_id | STRING | R | FK → customers |
| sale_id | STRING | O | FK → sales |
| vehicle_id | STRING | O | FK → vehicles |
| product_id | STRING | O | FK → products |
| rating | INT64 | R | Integer 1–5 |
| review_ts | TIMESTAMP | R | Review time |
| comment_synthetic | STRING | R | Short fake comment text |

---

## weather

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| weather_id | STRING | R | PK (`wth_…`) |
| region_id | STRING | R | FK → regions |
| observed_at | TIMESTAMP | R | Observation hour (timezone-aware) |
| temp_c | FLOAT64 | R | Temperature °C |
| precip_mm | FLOAT64 | R | Precipitation mm (≥ 0) |
| condition_code | STRING | R | e.g. `clear`, `clouds`, `rain` |
| humidity_pct | FLOAT64 | O | 0–100 |
| wind_kmh | FLOAT64 | O | Wind speed |

---

## Raw ingestion metadata

Applied on raw landing tables (in addition to domain columns):

| Column | Type | Req | Description |
|--------|------|-----|-------------|
| ingested_at | TIMESTAMP | R | Load / generation timestamp |
| source_system | STRING | R | Constant `routesense_generator` |
| source_file | STRING | O | Relative generator output path |

---

## Related docs

- [Domain model](domain-model.md)
- [BigQuery datasets](../../bigquery/datasets.md)
