"""Deterministic RNG helpers."""

from __future__ import annotations

import random
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def make_rng(seed: int) -> random.Random:
    return random.Random(seed)


def choose(rng: random.Random, items: Sequence[T]) -> T:
    return items[rng.randrange(len(items))]


def choose_weighted(
    rng: random.Random, items: Sequence[T], weights: Sequence[float]
) -> T:
    return rng.choices(list(items), weights=list(weights), k=1)[0]
