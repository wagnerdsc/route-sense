# Tech stack

## Overview

| Area | Choice | Why |
|------|--------|-----|
| Generator | Python 3.12+ | Ecosystem for data, GCP clients, notebooks |
| Warehouse | BigQuery | Serverless analytics, SQL-first, GCP-native |
| BI | Looker + LookML | Governed semantic layer for portfolio-grade BI |
| API | FastAPI | Typed, async-ready, OpenAPI by default |
| UI | Next.js (App Router) | Modern React DX for operator consoles |
| IaC | Terraform | Repeatable GCP environments |
| Containers | Docker / Compose | Local parity with Cloud Run images |
| Registry | Artifact Registry | Official GCP image/store for deployables |
| Compute (API) | Cloud Run | Scale-to-zero HTTP services |
| CI | GitHub Actions | Standard OSS automation |
| AI (future) | Vertex AI / Gemini | Forecasting + generative insights |
| Stream (future) | Pub/Sub + Dataflow | Near-real-time ops telemetry |

## Language & tooling defaults

### Python (backend, generator, tests)

- Package layout with clear `app/` or `src/` boundaries
- `ruff` for lint/format (to be added in Phase 1)
- `pytest` under `tests/`
- Type hints on public functions

### TypeScript (frontend)

- Next.js App Router
- Strict TypeScript
- ESLint + Prettier (Phase 1+)

### SQL / LookML

- Explicit dataset prefixes (`raw_`, `trusted_`, `analytics_` or dataset names)
- Views documented in `bigquery/datasets.md`
- LookML views mirror analytics entities, not raw dumps

### Terraform

- Modules under `terraform/modules/*`
- Env roots under `terraform/environments/*`
- No secrets in `.tf` files; use variables + Secret Manager later

## Local vs cloud

| Concern | Local | Cloud |
|---------|-------|-------|
| API | uvicorn / Compose | Cloud Run |
| UI | `next dev` | Cloud Run or static hosting (later) |
| Data | Optional files / BQ sandbox | BigQuery datasets |
| BI | Looker (hosted) | Same |
| Images | Docker Desktop | Artifact Registry |

## Deliberate non-choices (for now)

- No Kafka (Pub/Sub is enough for the demo narrative)
- No Kubernetes (Cloud Run keeps ops light)
- No custom auth server in Phase 0–2 (demo mode first)
