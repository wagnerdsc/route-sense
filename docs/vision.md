# Vision

## Problem

Mobile food and coffee fleets generate fragmented operational signals:
vehicle location, ticket sales, product mix, weather, and customer feedback.
Without a unified analytics layer, operators react late and underuse their data.

## Solution

**RouteSense** is an open-source operational intelligence platform for a
*fictional* mobile coffee network. It unifies synthetic (and later streaming)
operational data in BigQuery, exposes it through Looker and a FastAPI + Next.js
control plane, and prepares a path to Vertex AI for forecasting and Gemini-assisted insights.

## Principles

1. **Cloud-native & portable** — Prefer managed GCP services with clear IaC.
2. **Medallion data design** — Raw → trusted → analytics; never mix concerns.
3. **Thin product APIs** — The UI and partners consume FastAPI; BI uses Looker.
4. **Demo-first honesty** — Synthetic data is first-class; label it clearly.
5. **Foundation before features** — Structure and contracts before business rules.
6. **Portfolio clarity** — Architecture should be readable in under 15 minutes.

## Personas

| Persona | Needs |
|---------|--------|
| Fleet ops lead | Where are vans? Which are idle or underperforming? |
| Regional manager | Sales by area, weather impact, product gaps |
| Data engineer | Reliable pipelines, schemas, CI, Terraform |
| Analytics engineer | Trusted LookML, documented metrics |
| Hiring reviewer | Clean architecture, modern stack, thoughtful docs |

## Non-goals (Phase 0–1)

- Cloning any specific commercial product
- Production multi-tenant SaaS
- Real payment / PII processing
- Full MLOps platform on day one

## Success (portfolio)

A reviewer can clone the repo, understand the architecture from
`architecture/architecture.md`, see an empty but professional FastAPI/Next.js
layout, and follow a credible roadmap toward BigQuery + Looker + Vertex AI.
