# Data generator

#
# Purpose: Produce synthetic operational datasets for the fictional mobile
# coffee fleet — vehicles, sales, customers, products, reviews, and weather.
# Phase 0 prepares domain folders only; generators are implemented in Phase 1.
#

## Domains

| Folder | Output (planned) |
|--------|------------------|
| `generators/vehicles/` | Fleet registry + GPS / status events |
| `generators/sales/` | Orders and line items |
| `generators/customers/` | Customer / loyalty profiles |
| `generators/products/` | Product catalog |
| `generators/reviews/` | Ratings and short text |
| `generators/weather/` | Regional weather observations |

## Layout

```
data-generator/
├── generators/     # Domain packages (stubs)
├── schemas/        # JSON / Avro / dataclass contracts (later)
├── output/         # Local artifacts (gitignored)
├── main.py         # CLI entry (stub)
├── requirements.txt
├── Dockerfile
└── README.md
```

## Run (later)

```bash
pip install -r requirements.txt
python main.py --help
```
