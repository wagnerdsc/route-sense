"""Command-line interface for the RouteSense data generator."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from routesense_generator import __version__
from routesense_generator.config import GenerateConfig, sample_config
from routesense_generator.pipeline import run_generate
from routesense_generator.validate_output import (
    clean_output,
    summarize_output,
    validate_output,
)


def _parse_date(value: str) -> date:
    return date.fromisoformat(value)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="routesense-generator",
        description="Deterministic synthetic data generator for RouteSense",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    gen = sub.add_parser("generate", help="Generate synthetic datasets")
    gen.add_argument("--seed", type=int, default=42)
    gen.add_argument("--start-date", type=_parse_date, default=date(2026, 1, 1))
    gen.add_argument("--end-date", type=_parse_date, default=date(2026, 1, 31))
    gen.add_argument("--vehicles", type=int, default=20)
    gen.add_argument("--customers", type=int, default=5000)
    gen.add_argument("--locations", type=int, default=40)
    gen.add_argument("--products", type=int, default=25)
    gen.add_argument("--regions", type=int, default=10)
    gen.add_argument(
        "--output",
        type=Path,
        default=Path("data-generator/output"),
        help="Output directory (contents are gitignored)",
    )

    sample = sub.add_parser("sample", help="Generate a small deterministic sample")
    sample.add_argument(
        "--output",
        type=Path,
        default=Path("data-generator/output/sample"),
    )

    clean = sub.add_parser("clean", help="Remove generated files under output")
    clean.add_argument("--output", type=Path, default=Path("data-generator/output"))

    validate = sub.add_parser("validate", help="Validate generated output layout")
    validate.add_argument("--output", type=Path, default=Path("data-generator/output"))

    summary = sub.add_parser("summary", help="Print record counts for output files")
    summary.add_argument("--output", type=Path, default=Path("data-generator/output"))

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "clean":
        removed = clean_output(args.output)
        print(f"Removed {removed} file(s) under {args.output}")
        return 0

    if args.command == "validate":
        errors = validate_output(args.output)
        if errors:
            print("Validation failed:")
            for err in errors:
                print(f"  - {err}")
            return 1
        print(f"Validation OK: {args.output}")
        return 0

    if args.command == "summary":
        payload = summarize_output(args.output)
        print(json.dumps(payload, indent=2))
        return 0

    if args.command == "sample":
        config = sample_config(args.output)
    elif args.command == "generate":
        config = GenerateConfig(
            seed=args.seed,
            start_date=args.start_date,
            end_date=args.end_date,
            vehicles=args.vehicles,
            customers=args.customers,
            locations=args.locations,
            products=args.products,
            regions=args.regions,
            output_dir=args.output,
        )
    else:
        parser.error(f"unknown command: {args.command}")
        return 2

    try:
        counts = run_generate(config)
    except NotImplementedError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(json.dumps({"status": "ok", "counts": counts}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
