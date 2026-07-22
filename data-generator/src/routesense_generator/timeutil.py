"""Timezone-aware time helpers (America/Sao_Paulo)."""

from __future__ import annotations

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

TZ_SAO_PAULO = ZoneInfo("America/Sao_Paulo")


def zone(name: str = "America/Sao_Paulo") -> ZoneInfo:
    return ZoneInfo(name)


def at_sao_paulo(d: date, t: time) -> datetime:
    return datetime(
        d.year, d.month, d.day, t.hour, t.minute, t.second, tzinfo=TZ_SAO_PAULO
    )


def date_range(start: date, end: date) -> list[date]:
    days: list[date] = []
    cur = start
    while cur <= end:
        days.append(cur)
        cur += timedelta(days=1)
    return days


def format_ts(dt: datetime) -> str:
    """ISO-8601 with offset."""
    return dt.isoformat(timespec="seconds")
