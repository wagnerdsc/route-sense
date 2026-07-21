"""Aggregated API router.

Mount domain routers here as they are introduced. No business endpoints yet.
"""

from fastapi import APIRouter

api_router = APIRouter(prefix="/api/v1")

# Phase 3 examples:
# from app.api import fleet, sales
# api_router.include_router(fleet.router, prefix="/fleet", tags=["fleet"])
# api_router.include_router(sales.router, prefix="/sales", tags=["sales"])
