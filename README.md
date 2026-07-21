# RouteSense

**Operational intelligence for a fictional mobile coffee network.**

RouteSense is an open-source analytics platform that demonstrates a modern Google Cloud data architecture: synthetic event generation, BigQuery warehousing, Looker dashboards, a FastAPI service layer, and a Next.js control plane — with a clear path to Vertex AI (Gemini) for forecasting and conversational analytics.

> **Portfolio project.** Inspired by the idea of operational analytics platforms (not a clone of any specific product). Built to showcase Data Engineering, Analytics Engineering, and cloud-native application design.
>
> **Repository:** [`wagnerdsc/route-sense`](https://github.com/wagnerdsc/route-sense) — product name is **RouteSense**; GitHub repository slug is **route-sense**.

---

## Current status

**Foundation / Phase 0 — completed.**

This repository ships project layout, architecture docs, governance conventions, empty FastAPI/Next.js skeletons, BigQuery/LookML/Terraform stubs, and basic CI. **No business features are implemented yet.** Planned capabilities below remain *planned* until their phase lands.

| Capability | Status |
|------------|--------|
| Real-time vehicle tracking (simulated) | Planned (Phase 1+) |
| Sales & product analytics | Planned (Phase 1–2) |
| Regional performance | Planned (Phase 1–2) |
| Revenue forecasting | Planned (Phase 5) |
| Looker dashboards | Planned (Phase 2) |
| Gemini / Vertex AI assistants | Planned (Phase 5) |

---

## Architecture

```
Python Generator  →  BigQuery  →  Looker
                         ↓
                      FastAPI  →  Next.js
                         ↓
                   Vertex AI (future)
```

| Layer | Role |
|-------|------|
| **Data Generator** | Synthetic vehicles, sales, customers, products, reviews, weather |
| **BigQuery** | `routesense_raw` → `routesense_trusted` → `routesense_analytics` |
| **Looker** | Semantic model (LookML) and executive dashboards |
| **FastAPI** | API gateway over BigQuery (and later Vertex AI) |
| **Next.js** | Operator-facing web experience |
| **Vertex AI** | Forecasting and Gemini-powered insights (roadmap) |

Future streaming path (post-MVP): **Pub/Sub → Dataflow → BigQuery**.

See [architecture/architecture.md](architecture/architecture.md) and [ADR 0001](architecture/decisions/0001-medallion-layer-naming.md).

---

## Technologies

- **Languages:** Python, TypeScript, LookML, HCL (Terraform)
- **Data:** BigQuery, (future) Pub/Sub, Dataflow
- **BI:** Looker
- **ML / AI:** Vertex AI / Gemini (future)
- **Backend:** FastAPI
- **Frontend:** Next.js
- **IaC:** Terraform
- **Runtime:** Docker, Cloud Run, Artifact Registry
- **CI/CD:** GitHub Actions

---

## Project structure

```
route-sense/                 # GitHub repository root
├── architecture/            # System design, ADRs
├── docs/                    # Vision, roadmap, standards, GitHub Flow
├── frontend/                # Next.js application (skeleton)
├── backend/                 # FastAPI service (skeleton)
├── data-generator/          # Synthetic data producers (scaffold)
├── bigquery/                # DDL, views, procedures, dataset docs
├── lookml/                  # Looker models, views, dashboards
├── terraform/               # GCP infrastructure modules
├── .github/                 # CI workflows and templates
├── tests/                   # Cross-cutting test layout
└── scripts/                 # Dev & ops helper scripts
```

Each directory includes a short README describing its purpose.

---

## How to run

> Foundation stage: services are scaffolds. Commands below prepare the local workspace.

### Prerequisites

- Docker & Docker Compose
- Node.js 20+
- Python 3.12+
- (Optional) `gcloud` CLI and a GCP project

### 1. Clone and configure

```bash
git clone https://github.com/wagnerdsc/route-sense.git
cd route-sense
cp .env.example .env
```

### 2. Start local stack (when services are implemented)

```bash
docker compose up --build
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API docs | http://localhost:8000/docs |

### 3. Backend (local, without Docker)

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 4. Frontend (local, without Docker)

```bash
cd frontend
npm install
npm run dev
```

### 5. Infrastructure (later)

```bash
cd terraform/environments/dev
terraform init
terraform plan
```

---

## Roadmap

| Phase | Focus | Status |
|-------|--------|--------|
| **0 — Foundation** | Layout, docs, scaffolds, IaC stubs, CI, governance | **Completed** |
| **1 — Data Platform** | Generator, BigQuery DDL, raw → trusted → analytics | Not started |
| **2 — Looker Analytics** | LookML, explores, governed metrics, dashboards | Not started |
| **3 — Backend API** | FastAPI contracts, BigQuery access, tests | Not started |
| **4 — Frontend Operational Portal** | Next.js ops UI, map, API integration | Not started |
| **5 — AI and Forecasting** | BQML, Vertex AI, Gemini insights | Not started |
| **6 — Cloud Deployment** | Terraform, Cloud Run, CI/CD, monitoring | Not started |

Details: [docs/roadmap.md](docs/roadmap.md).

---

## Future features

Planned after the foundation (not delivered yet):

- Live vehicle map and route heatmaps
- Product mix and inventory signals
- Region / territory scorecards
- Revenue forecast endpoints and charts
- Embedded Looker experiences
- Natural-language Q&A over ops data (Gemini)
- Alerting on anomalies (sales drop, idle vehicles)

---

## Contributing

This is an early-stage portfolio project. Do not commit directly to `main`. Prefer small pull requests from `phase/*`, `feature/*`, or `chore/*` branches. Detailed GitHub Flow and Conventional Commits guidance will live in `CONTRIBUTING.md` and `docs/github-flow.md` (added on this governance branch).

---

## License

Released under the [MIT License](LICENSE).
