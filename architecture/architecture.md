# RouteSense Architecture

This document describes the target architecture for RouteSense: an operational
intelligence platform for a fictional fleet of mobile coffee vehicles.

The foundation in this repository prepares each layer; runtime behavior is
implemented in later phases.

---

## High-level flow

```
┌──────────────────┐
│ Python Generator │  Synthetic ops events (vehicles, sales, weather, …)
└────────┬─────────┘
         │ batch / (future) stream
         ▼
┌──────────────────┐
│     BigQuery     │  Raw → trusted → analytics
└────────┬─────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐  ┌─────────┐
│ Looker │  │ FastAPI │  Semantic BI + application API
└────────┘  └────┬────┘
                 │
                 ▼
           ┌──────────┐
           │  Next.js │  Operator UI
           └──────────┘

                 … later …
                 ▼
           ┌───────────┐
           │ Vertex AI │  Forecasts + Gemini insights
           └───────────┘
```

ASCII pipeline (as requested):

```
Python Generator
       ↓
   BigQuery
       ↓
    Looker
       ↓
    FastAPI
       ↓
    Next.js
       ↓
 Vertex AI (future)
```

---

## Layers

### 1. Data generation (`data-generator/`)

Python producers create realistic synthetic datasets:

| Domain | Examples |
|--------|----------|
| Vehicles | GPS points, status, route segments |
| Sales | Orders, line items, payment method |
| Customers | Loyalty profiles, visit frequency |
| Products | SKUs, categories, margins |
| Reviews | Ratings, text snippets |
| Weather | Temperature, precipitation by region |

**Current phase:** folder scaffolding only.  
**Next phase:** batch writers to BigQuery (and optionally Cloud Storage).

### 2. Warehouse (`bigquery/`)

Medallion-style datasets:

| Dataset | Purpose |
|---------|---------|
| `routesense_raw` | Append-only landing of generated / streamed events |
| `routesense_trusted` | Cleaned, typed, conformed entities |
| `routesense_analytics` | Business-facing aggregates for BI and APIs |

Naming rationale: [ADR 0001](decisions/0001-medallion-layer-naming.md).

DDL, views, and procedures live under `bigquery/ddl`, `bigquery/views`,
and `bigquery/procedures`. See `bigquery/datasets.md`.

### 3. Semantic / BI (`lookml/`)

Looker consumes analytics tables via LookML:

- **Models** — explores and join graphs
- **Views** — dimensions & measures
- **Dashboards** — fleet, sales, region, product

Looker is the analytics surface for stakeholders; FastAPI is the product API.

### 4. Application API (`backend/`)

FastAPI exposes read-oriented endpoints over BigQuery (and later Vertex AI):

- Fleet / vehicle snapshots
- Sales summaries
- Product & region metrics
- Forecast results (future)

No business rules in this foundation stage — only package layout and config hooks.

### 5. Operator UI (`frontend/`)

Next.js app for:

- Live fleet map (simulated)
- KPI boards
- Drill-downs aligned with Looker metrics
- Future Gemini chat panel

Skeleton only in Phase 0.

### 6. AI layer (`Vertex AI` — future)

- Time-series revenue forecasting
- Gemini for NL analytics and narrative summaries
- Optional embeddings over reviews / incident notes

---

## Future streaming path

Batch generation is enough for demos. Production-like near-real-time telemetry
will follow:

```
Vehicles / POS simulators
         ↓
      Pub/Sub          (topics per domain: gps, sales, …)
         ↓
     Dataflow          (windowing, enrichment, DLQ)
         ↓
     BigQuery          (raw streaming inserts → trusted jobs)
```

| Component | Role |
|-----------|------|
| **Pub/Sub** | Decouple producers; buffer spikes; fan-out to analytics & alerts |
| **Dataflow** | Exactly-once-ish transforms, late data handling, schema enforcement |
| **Cloud Storage** | Landing zone for bulk files and Dataflow staging |
| **Cloud Run** | Host FastAPI (and eventually generator jobs / webhooks) |
| **Artifact Registry** | Container images for Cloud Run & CI |

Terraform modules under `terraform/` provision these building blocks.

---

## Trust boundaries & security (target)

- Least-privilege IAM service accounts per component
- Secrets via Secret Manager (not committed)
- Frontend talks only to FastAPI (not directly to BigQuery in production)
- Looker uses dedicated viewer / explore roles
- CI uses Workload Identity Federation where possible

---

## Environments

| Env | Intent |
|-----|--------|
| `dev` | Personal / PR sandboxes |
| `staging` | Pre-prod datasets & Looker project |
| `prod` | Demo / portfolio “golden” path |

Terraform layouts: `terraform/environments/{dev,staging,prod}`.

---

## Observability (later)

- Structured logs from FastAPI & generator
- Cloud Monitoring dashboards for API latency & pipeline freshness
- Data quality checks (row counts, null rates) before analytics refresh

---

## Related docs

- [Vision](../docs/vision.md)
- [Roadmap](../docs/roadmap.md)
- [Tech stack](../docs/tech-stack.md)
- [BigQuery datasets](../bigquery/datasets.md)
- [ADR index](decisions/README.md)
