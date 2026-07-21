# Architecture Decision Records (ADRs)

#
# Purpose: Capture significant architectural decisions for RouteSense so
# reviewers and future contributors understand *why* the system is shaped
# the way it is.
#

## Format

Each ADR lives in this directory as `NNNN-short-title.md` and includes:

- **Status** — proposed | accepted | superseded | deprecated
- **Context** — forces and constraints
- **Decision** — what we chose
- **Alternatives considered** — options we rejected and why
- **Consequences** — trade-offs and follow-ups

## Index

| ADR | Title | Status |
|-----|-------|--------|
| [0001](0001-medallion-layer-naming.md) | Medallion layer naming (`raw` / `trusted` / `analytics`) | Accepted |
