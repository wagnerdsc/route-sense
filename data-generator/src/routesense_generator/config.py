"""Generation configuration."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class GenerateConfig:
    """Parameters controlling a deterministic generation run."""

    seed: int = 42
    start_date: date = date(2026, 1, 1)
    end_date: date = date(2026, 1, 31)
    vehicles: int = 20
    customers: int = 5000
    locations: int = 40
    products: int = 25
    regions: int = 10
    output_dir: Path = Path("data-generator/output")
    timezone: str = "America/Sao_Paulo"

    def validate(self) -> None:
        if self.end_date < self.start_date:
            raise ValueError("end_date must be >= start_date")
        if self.vehicles < 1:
            raise ValueError("vehicles must be >= 1")
        if self.customers < 1:
            raise ValueError("customers must be >= 1")
        if self.locations < 1:
            raise ValueError("locations must be >= 1")
        if self.products < 1:
            raise ValueError("products must be >= 1")
        if self.regions < 1:
            raise ValueError("regions must be >= 1")


def sample_config(output_dir: Path) -> GenerateConfig:
    """Small deterministic profile for local smoke / CI."""
    return GenerateConfig(
        seed=42,
        start_date=date(2026, 1, 1),
        end_date=date(2026, 1, 3),
        vehicles=5,
        customers=50,
        locations=8,
        products=10,
        regions=4,
        output_dir=output_dir,
    )
