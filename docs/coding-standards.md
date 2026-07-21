# Coding standards

These conventions keep RouteSense readable as a portfolio codebase.
They apply as soon as implementation begins (Phase 1+).

---

## General

- Prefer clarity over cleverness.
- Do not implement unused abstractions “for later.”
- Every new directory should have a one-paragraph README stating purpose.
- Never commit secrets; use `.env.example` as the contract.
- Keep PRs focused: data, API, UI, or infra — avoid mega-diffs.

---

## Python

- Target Python **3.12+**.
- Use type hints on public APIs.
- Modules: `snake_case.py`; packages: short nouns (`api`, `services`, `repositories`).
- FastAPI routers stay thin; business logic (when added) lives in services.
- BigQuery access behind a repository / client wrapper — no SQL strings in routers.
- Docstrings for non-obvious modules; skip noise on trivial getters.

```text
backend/app/
  api/           # route handlers
  core/          # settings, logging
  models/        # pydantic schemas
  services/      # orchestration
  repositories/  # BigQuery / external I/O
```

---

## TypeScript / Next.js

- Strict mode on.
- App Router under `src/app`.
- Shared UI in `src/components`; API clients in `src/lib`.
- Prefer server components by default; client components only when needed.
- Environment vars: only `NEXT_PUBLIC_*` for browser-visible config.

---

## SQL / BigQuery

- One concern per object; name tables `entity` or `entity_events`.
- Partition large fact tables by date; cluster by common filters (e.g. `vehicle_id`, `region_id`).
- Views in `bigquery/views`; keep DDL idempotent where practical.
- Comment non-obvious grain (what one row means).

---

## LookML

- Views map to **analytics** entities, not raw landing tables.
- Centralize measure definitions; avoid duplicate “revenue” calcs.
- Dashboard titles and tiles use business language, not table names.

---

## Terraform

- Modules expose minimal variables; document outputs.
- Use `snake_case` for resource names and locals.
- Tag resources with `project = routesense` and `environment`.
- `terraform fmt` / `validate` in CI when modules are active.

---

## Git & CI

- Conventional, imperative commit subjects: `Add BigQuery raw sales DDL`.
- CI must stay green: lint placeholders → real tests as code lands.
- Do not bypass hooks unless explicitly required.

---

## Documentation

- Update `architecture/architecture.md` when a new integration lands.
- Roadmap checkboxes move only when the phase criterion is met.
- Prefer short docs linked from the root README over large duplicated text.
