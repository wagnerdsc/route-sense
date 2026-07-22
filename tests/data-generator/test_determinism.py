"""Determinism tests."""

from __future__ import annotations

import hashlib
from pathlib import Path

from routesense_generator.config import sample_config
from routesense_generator.pipeline import run_generate


def _hash_tree(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if path.is_file():
            digest.update(path.relative_to(root).as_posix().encode())
            digest.update(path.read_bytes())
    return digest.hexdigest()


def test_same_seed_produces_identical_output(tmp_path: Path) -> None:
    a = tmp_path / "a"
    b = tmp_path / "b"
    run_generate(sample_config(a))
    run_generate(sample_config(b))
    assert _hash_tree(a) == _hash_tree(b)
