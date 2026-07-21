# LookML (Looker)

#
# Purpose: Semantic layer and dashboard definitions for RouteSense analytics.
# Connects to BigQuery analytics datasets. No live Looker project wiring in Phase 0.
#

## Layout

| Path | Purpose |
|------|---------|
| [models/](models/) | Model files & explores |
| [views/](views/) | LookML views (dimensions / measures) |
| [dashboards/](dashboards/) | Dashboard definitions (LookML or LKML) |

## Planned explores

- Fleet / vehicles
- Sales orders & items
- Products
- Regions
- Reviews (later)
- Weather impact (later)

## Planned dashboards

- Executive overview
- Fleet operations
- Sales performance
- Product mix
- Regional scorecard

## Convention

Prefer **analytics** tables as the source for views. Keep measure names aligned with
FastAPI metric names once APIs exist.
