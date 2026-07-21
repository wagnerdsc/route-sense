"""Generation pipeline orchestration (dimensions/events wired in later commits)."""

from __future__ import annotations

from routesense_generator.config import GenerateConfig


def run_generate(config: GenerateConfig) -> dict[str, int]:
    """Execute full generation. Implemented incrementally in Phase 1 commits."""
    config.validate()
    raise NotImplementedError(
        "Generation pipeline not yet implemented — dimension and event "
        "generators land in subsequent commits on this branch."
    )
