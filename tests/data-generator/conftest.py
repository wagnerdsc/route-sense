"""Shared fixtures for data-generator tests."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import pytest

from routesense_generator.config import sample_config
from routesense_generator.pipeline import run_generate


@pytest.fixture(scope="session")
def sample_output(tmp_path_factory: pytest.TempPathFactory) -> Path:
    out = tmp_path_factory.mktemp("routesense_sample")
    run_generate(sample_config(out))
    return out


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def read_jsonl(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows
