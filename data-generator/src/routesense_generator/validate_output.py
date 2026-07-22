"""Output validation and summaries (scaffold hooks)."""

from __future__ import annotations

import json
from pathlib import Path


EXPECTED_FILES = (
    "dimensions/regions.csv",
    "dimensions/locations.csv",
    "dimensions/vehicles.csv",
    "dimensions/products.csv",
    "dimensions/customers.csv",
    "facts/sales.csv",
    "facts/sale_items.csv",
    "events/vehicle_events.jsonl",
    "events/weather.jsonl",
    "events/reviews.jsonl",
    "manifest.json",
)


def clean_output(output_dir: Path) -> int:
    """Remove generated artifacts; keep README/.gitkeep."""
    removed = 0
    if not output_dir.exists():
        return removed
    keep = {".gitkeep", "README.md"}
    for path in output_dir.rglob("*"):
        if path.is_file() and path.name not in keep:
            path.unlink()
            removed += 1
    # remove empty dirs except output root
    for path in sorted(output_dir.rglob("*"), reverse=True):
        if path.is_dir() and path != output_dir and not any(path.iterdir()):
            path.rmdir()
    return removed


def validate_output(output_dir: Path) -> list[str]:
    """Return list of validation errors (empty if OK)."""
    errors: list[str] = []
    if not output_dir.exists():
        return [f"output directory missing: {output_dir}"]
    for rel in EXPECTED_FILES:
        if not (output_dir / rel).exists():
            errors.append(f"missing file: {rel}")
    manifest_path = output_dir / "manifest.json"
    if manifest_path.exists():
        try:
            json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"invalid manifest.json: {exc}")
    return errors


def summarize_output(output_dir: Path) -> dict[str, object]:
    summary: dict[str, object] = {"output_dir": str(output_dir), "files": {}}
    if not output_dir.exists():
        return summary
    files: dict[str, int] = {}
    for path in sorted(output_dir.rglob("*")):
        if path.is_file() and path.name not in {".gitkeep", "README.md"}:
            if path.suffix == ".csv":
                lines = path.read_text(encoding="utf-8").splitlines()
                files[str(path.relative_to(output_dir))] = max(0, len(lines) - 1)
            elif path.suffix == ".jsonl":
                lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
                files[str(path.relative_to(output_dir))] = len(lines)
            elif path.name == "manifest.json":
                files[str(path.relative_to(output_dir))] = 1
    summary["files"] = files
    return summary
