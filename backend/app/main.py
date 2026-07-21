"""RouteSense FastAPI application entrypoint.

Foundation only: health check and empty API router mounts.
Business endpoints are intentionally not implemented yet.
"""

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Operational intelligence API for RouteSense (scaffold).",
)

app.include_router(api_router)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    """Liveness probe used by Compose / Cloud Run."""
    return {"status": "ok", "service": settings.app_name}
