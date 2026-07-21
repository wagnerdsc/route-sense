# RouteSense

**Operational intelligence for a fictional mobile coffee network.**

RouteSense is an open-source analytics platform that demonstrates a modern Google Cloud data architecture: synthetic event generation, BigQuery warehousing, Looker dashboards, a FastAPI service layer, and a Next.js control plane — with a clear path to Vertex AI (Gemini) for forecasting and conversational analytics.

> **Portfolio project.** Inspired by the idea of operational analytics platforms (not a clone of any specific product). Built to showcase Data Engineering, Analytics Engineering, and cloud-native application design.

---

## Description

RouteSense simulates a fleet of mobile coffee vehicles and turns their operational data into actionable insights:

| Capability | Status |
|------------|--------|
| Real-time vehicle tracking (simulated) | Planned |
| Sales & product analytics | Planned |
| Regional performance | Planned |
| Revenue forecasting | Planned |
| Looker dashboards | Planned |
| Gemini / Vertex AI assistants | Future |

This repository currently ships the **foundation only**: folder layout, architecture docs, data model stubs, empty FastAPI/Next.js skeletons, Terraform modules, and CI — no business logic yet.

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
| **BigQuery** | Raw → curated → mart datasets and analytical views |
| **Looker** | Semantic model (LookML) and executive dashboards |
| **FastAPI** | API gateway over BigQuery (and later Vertex AI) |
| **Next.js** | Operator-facing web experience |
| **Vertex AI** | Forecasting and Gemini-powered insights (roadmap) |

Future streaming path: **Pub/Sub → Dataflow → BigQuery**.

See [architecture/architecture.md](architecture/architecture.md) for the full design.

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
routesense/
├── architecture/      # System design & diagrams
├── docs/              # Vision, roadmap, standards
├── frontend/          # Next.js application (skeleton)
├── backend/           # FastAPI service (skeleton)
├── data-generator/    # Synthetic data producers (scaffold)
├── bigquery/          # DDL, views, procedures, dataset docs
├── lookml/            # Looker models, views, dashboards
├── terraform/         # GCP infrastructure modules
├── .github/           # CI workflows
├── tests/             # Cross-cutting test layout
└── scripts/           # Dev & ops helper scripts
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
git clone https://github.com/<your-org>/routesense.git
cd routesense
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

| Phase | Focus |
|-------|--------|
| **0 — Foundation** | Repo layout, docs, empty services, IaC stubs, CI *(current)* |
| **1 — Data** | Generator + BigQuery DDL/views + seed loads |
| **2 — BI** | LookML semantic layer + first Looker dashboards |
| **3 — API & UI** | FastAPI read APIs + Next.js operator console |
| **4 — Streaming** | Pub/Sub + Dataflow near-real-time pipeline |
| **5 — AI** | Vertex AI forecasting + Gemini insights |

Details: [docs/roadmap.md](docs/roadmap.md).

---

## Future features

- Live vehicle map and route heatmaps
- Product mix and inventory signals
- Region / territory scorecards
- Revenue forecast endpoints and charts
- Embedded Looker experiences
- Natural-language Q&A over ops data (Gemini)
- Alerting on anomalies (sales drop, idle vehicles)

---

## Contributing

This is an early-stage portfolio / learning project. Issues and PRs that improve clarity, structure, or documentation are welcome once contribution guidelines are published.

---

## License

Released under the [MIT License](LICENSE).
