# Roadmap

RouteSense is delivered in six implementation phases after the foundation.
**Foundation / Phase 0 is complete** on `main`. Functional delivery starts at Phase 1.

Branch convention: `phase/<nn>-<slug>` (see [GitHub Flow](github-flow.md)).

---

## Current status

| Stage | Status |
|-------|--------|
| Foundation (Phase 0) | **Completed** — layout, docs, scaffolds, CI, governance |
| Phase 1 — Data Platform | Not started |
| Phase 2 — Looker Analytics | Not started |
| Phase 3 — Backend API | Not started |
| Phase 4 — Frontend Operational Portal | Not started |
| Phase 5 — AI and Forecasting | Not started |
| Phase 6 — Cloud Deployment | Not started |

---

## Phase 1 — Data Platform

Branch: `phase/01-data-platform`

- [ ] Domain specification and data dictionary
- [ ] Synthetic data generator (vehicles, sales, customers, products, reviews, weather)
- [ ] BigQuery DDL for `routesense_raw`, `routesense_trusted`, `routesense_analytics`
- [ ] Transformations raw → trusted → analytics
- [ ] Data quality tests
- [ ] Table documentation

---

## Phase 2 — Looker Analytics

Branch: `phase/02-looker-analytics`

- [ ] LookML views
- [ ] Models and explores
- [ ] Governed metrics
- [ ] Core dashboards (fleet, sales, products, regions)
- [ ] Analytical documentation

---

## Phase 3 — Backend API

Branch: `phase/03-backend-api`

- [ ] FastAPI operational endpoints
- [ ] Request/response contracts
- [ ] BigQuery access layer
- [ ] Error handling and observability
- [ ] API tests

---

## Phase 4 — Frontend Operational Portal

Branch: `phase/04-frontend-operations`

- [ ] Next.js operational dashboard
- [ ] Fleet map and vehicle views
- [ ] Products and sales visualizations
- [ ] Integration with the Backend API

---

## Phase 5 — AI and Forecasting

Branch: `phase/05-ai-intelligence`

- [ ] BigQuery ML demand forecasting
- [ ] Review sentiment analysis
- [ ] Vertex AI / Gemini insights
- [ ] Operational recommendations

---

## Phase 6 — Cloud Deployment

Branch: `phase/06-cloud-deployment`

- [ ] Terraform for BigQuery, Cloud Run, Artifact Registry, IAM, Secret Manager
- [ ] CI/CD deployment pipelines
- [ ] Monitoring and runbooks
- [ ] Deployment documentation

---

## Out of scope for the MVP

These items may appear later as stretch goals; they are **not** required to complete Phases 1–6:

- Multi-tenant SaaS / production billing
- Real customer PII or payment processing
- Full streaming path (Pub/Sub + Dataflow) as a hard MVP gate
- Embedded Looker in the Next.js UI
- Multi-region active-active deployment
- Cloning any specific commercial analytics product

Streaming (Pub/Sub / Dataflow) remains a documented **future architecture** option after the batch MVP path is solid.
