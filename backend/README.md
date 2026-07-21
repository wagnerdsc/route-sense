# Backend (FastAPI)

#
# Purpose: Application API for RouteSense — read models over BigQuery and,
# later, Vertex AI. Phase 0 ships structure only; no business endpoints yet.
#

## Layout

```
backend/
├── app/
│   ├── main.py              # FastAPI application entry
│   ├── api/                 # Route modules (empty routers)
│   ├── core/                # Settings, logging
│   ├── models/              # Pydantic schemas (placeholders)
│   ├── services/            # Domain orchestration (empty)
│   └── repositories/        # BigQuery / external I/O (empty)
├── Dockerfile
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Run (when implemented)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

OpenAPI UI: http://localhost:8000/docs
