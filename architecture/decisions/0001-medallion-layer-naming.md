# ADR 0001 — Medallion layer naming

- **Status:** Accepted
- **Date:** 2026-07-21
- **Deciders:** RouteSense maintainers

## Context

RouteSense stores operational data for a fictional mobile coffee fleet in
BigQuery using a medallion-style progression (landing → cleaned →
consumption). The foundation initially documented layers as
`raw` → `curated` → `mart`.

The delivery plan for Phase 1 and later phases standardizes on
`raw` → `trusted` → `analytics`. Keeping two vocabularies would confuse
contributors, Terraform module stubs, Looker sources, and API configuration.

We need a single, documented naming convention before any DDL or generators
are implemented.

## Decision

Adopt the following BigQuery dataset names and conceptual layers:

| Layer | Dataset ID | Role |
|-------|------------|------|
| **raw** | `routesense_raw` | Append-only landing of generator (and later stream) payloads |
| **trusted** | `routesense_trusted` | Cleaned, typed, conformed entities and dimensions |
| **analytics** | `routesense_analytics` | Business aggregates and consumption models for Looker and FastAPI |

Conceptual references to **curated** map to **trusted**.  
Conceptual references to **mart** map to **analytics**.

Looker and the FastAPI read path should prefer **analytics** (and selective
**trusted** dimensions), never **raw**, for product and BI consumption.

## Alternatives considered

1. **Keep `curated` / `mart`**  
   Familiar medallion / Kimball wording, but conflicts with the Phase 1 plan
   and portfolio narrative already framed as trusted / analytics.

2. **Use generic `bronze` / `silver` / `gold`**  
   Widely recognized, but less descriptive for a domain-specific demo and
   weaker signal in a portfolio README.

3. **Single dataset with table prefixes**  
   Simpler provisioning, weaker IAM boundaries and unclear ownership between
   landing and consumption.

## Consequences

- Documentation, `.env.example`, backend settings, and Terraform stubs must
  use `trusted` / `analytics` consistently.
- Phase 1 DDL and SQL transformations will create objects under
  `routesense_raw`, `routesense_trusted`, and `routesense_analytics`.
- Existing prose that said curated/mart is updated as part of foundation
  governance; no physical BigQuery resources exist yet to migrate.
- Future ADRs may refine partitioning, clustering, or promotion jobs without
  renaming these layers unless explicitly superseded.
