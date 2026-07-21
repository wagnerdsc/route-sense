# Data generator

#
# Purpose: Deterministic synthetic datasets for the RouteSense mobile coffee
# fleet in Goiânia. Runs fully offline (no GCP credentials required).
#

## Package

Install editable from this directory:

```bash
cd data-generator
python -m pip install -e ".[dev]"
```

Or set `PYTHONPATH=src` when invoking the module.

## CLI

```bash
python -m routesense_generator generate \
  --seed 42 \
  --start-date 2026-01-01 \
  --end-date 2026-01-31 \
  --vehicles 20 \
  --customers 5000 \
  --output data-generator/output

python -m routesense_generator sample --output data-generator/output/sample
python -m routesense_generator validate --output data-generator/output
python -m routesense_generator summary --output data-generator/output
python -m routesense_generator clean --output data-generator/output
```

## Output layout

```
output/
  dimensions/*.csv
  facts/*.csv
  events/*.jsonl
  manifest.json
```

Generated files are gitignored. Only `output/.gitkeep` and `output/README.md` are tracked.

## Domains

regions · locations · vehicles · products · customers · sales · sale_items ·
vehicle_events · reviews · weather

See [docs/domain/domain-model.md](../docs/domain/domain-model.md).
