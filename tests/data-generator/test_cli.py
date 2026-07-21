"""CLI smoke tests."""

from __future__ import annotations

from pathlib import Path

from routesense_generator.cli import main


def test_cli_sample_validate_summary(tmp_path: Path) -> None:
    out = tmp_path / "out"
    assert main(["sample", "--output", str(out)]) == 0
    assert main(["validate", "--output", str(out)]) == 0
    assert main(["summary", "--output", str(out)]) == 0
    assert main(["clean", "--output", str(out)]) == 0
