# Roadmap

RouteSense is delivered in deliberate phases. **Phase 0 (Foundation)** is the
current scope of this repository.

---

## Phase 0 — Foundation *(current)*

- [x] Repository layout and licensing
- [x] Architecture & product docs
- [x] BigQuery dataset documentation & DDL placeholders
- [x] LookML directory scaffold
- [x] FastAPI skeleton (no business endpoints)
- [x] Next.js skeleton (no screens)
- [x] Data-generator domain folders
- [x] Terraform module stubs (BQ, Cloud Run, AR, GCS, IAM)
- [x] Basic GitHub Actions CI

---

## Phase 1 — Data platform

- [ ] Implement Python generators (vehicles, sales, customers, products, reviews, weather)
- [ ] BigQuery DDL for raw / curated / mart
- [ ] Load scripts (batch) into `routesense_raw`
- [ ] Curated views / scheduled queries
- [ ] Mart tables for sales, fleet, region

---

## Phase 2 — Looker & metrics

- [ ] LookML models and explores
- [ ] Core dashboards: fleet overview, sales, products, regions
- [ ] Documented metric definitions (single source of truth)

---

## Phase 3 — Application layer

- [ ] FastAPI read APIs backed by BigQuery
- [ ] Next.js operator console (map + KPI shells)
- [ ] Auth stub / demo mode
- [ ] Docker Compose full local path

---

## Phase 4 — Streaming

- [ ] Pub/Sub topics per domain
- [ ] Dataflow (or managed alternative) enrichment jobs
- [ ] Near-real-time vehicle positions in BigQuery
- [ ] Freshness SLOs and monitoring

---

## Phase 5 — AI & forecasting

- [ ] Vertex AI forecasting for revenue
- [ ] Gemini insights / NL Q&A over mart metrics
- [ ] Optional review sentiment enrichment
- [ ] UI panel for AI summaries

---

## Stretch

- Embedded Looker in Next.js
- Anomaly alerts (sales drop, prolonged idle)
- Multi-region Terraform examples
- Public demo environment with sample credentials rotation
