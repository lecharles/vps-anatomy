"""S14a — the measured localhost hops, served raw.

No smoothing, no rollups, no cached promises: /api/latency/ answers
with the probe block written by the newest scan that produced one.
`connect_ms` is the median loopback TCP handshake in milliseconds —
connect-only, as the module docstring in core/latency.py explains.
A null is a port that answered nothing across all probes, stated as
such by `ok: false`; it is never a silent zero.
"""
from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from database import get_db
from models import LatencySample
from schemas import LatencyReading as LatencyReadingSchema
from schemas import LatencyDaily
from typing import List
from datetime import datetime, timedelta
import statistics

router = APIRouter(prefix="/api/latency", tags=["latency"])

# S26 — synthetic block: three answered hops and one stated gap. The
# null `connect_ms` with ok=false is the contract in row form — a port
# that answered nothing reads as absent timing, never a fake zero.
EXAMPLE_ROWS = [
    {"timestamp": "2026-01-15T09:30:00.123456", "port": 22,
     "connect_ms": 0.18, "ok": True, "probes": 3, "hits": 3},
    {"timestamp": "2026-01-15T09:30:00.123456", "port": 8080,
     "connect_ms": 0.24, "ok": True, "probes": 3, "hits": 3},
    {"timestamp": "2026-01-15T09:30:00.123456", "port": 11434,
     "connect_ms": None, "ok": False, "probes": 3, "hits": 0},
]


@router.get("/", response_model=List[LatencyReadingSchema],
            summary="Loopback hop latency, newest scan",
            responses={200: {
                "description": (
                    "One row per listening port probed in the newest "
                    "scan that produced a block, ordered by port. "
                    "`connect_ms` is the median of `probes` loopback "
                    "handshakes; `ok: false` names a stated gap "
                    "(`hits` of `probes` answered), never a zero."
                ),
                "content": {"application/json": {"example": EXAMPLE_ROWS}},
            }},
)
def get_latest_latency(db: Session = Depends(get_db)):
    """Median TCP-handshake ms per port from the newest probe block."""
    latest = db.query(LatencySample.timestamp) \
               .order_by(LatencySample.timestamp.desc()).first()
    if not latest:
        return []
    return db.query(LatencySample).filter(
        LatencySample.timestamp == latest[0]).order_by(LatencySample.port).all()


@router.get("/history", response_model=List[LatencyReadingSchema],
            summary="Hop latency history, optionally one port",
            responses={200: {
                "description": (
                    "Recent probe blocks, newest first; pass `port` "
                    "for one hop's record. Rows are pruned past the "
                    "retention window like the other raw tables."
                ),
                "content": {"application/json": {"example": EXAMPLE_ROWS[:2]}},
            }},
)
def get_latency_history(port: int = None, limit: int = 200,
                        db: Session = Depends(get_db)):
    """Recent probe blocks, newest first; narrow to one port with `port`."""
    query = db.query(LatencySample)
    if port is not None:
        query = query.filter(LatencySample.port == port)
    return query.order_by(LatencySample.timestamp.desc()) \
                .limit(min(max(limit, 1), 5000)).all()


@router.get("/daily", response_model=List[LatencyDaily],
            summary="Hop latency medians folded by UTC day",
            responses={200: {
                "description": (
                    "One row per UTC day (newest first) over the last "
                    "`days` calendar days. `median_ms` is the median of "
                    "that day's per-scan probe medians — a day-over-day "
                    "signal, not a smoothing of the raw record. A day "
                    "whose ports never answered reads `median_ms: null` "
                    "with its counts intact: the stated gap, one level "
                    "up. Days with no rows at all are absent, not "
                    "zero-filled."
                ),
                "content": {"application/json": {"example": [
                    {"day": "2026-01-15", "median_ms": 0.21,
                     "scans": 690, "ports": 3, "samples": 2070,
                     "answered": 1380},
                    {"day": "2026-01-14", "median_ms": None,
                     "scans": 700, "ports": 3, "samples": 2100,
                     "answered": 0},
                ]}},
            }},
)
def get_latency_daily(days: int = 2, db: Session = Depends(get_db)):
    """S34 — today vs yesterday (and back): the day-folded hop median.

    Buckets on the UTC calendar date, the same clock the trend archive
    keeps, so 'today' means the same day everywhere on this site. The
    figure is a median of medians — each scan already published the
    median of its probes; the day takes the median of those. The raw
    rows stay at /api/latency/history; this folds them for the signal,
    it does not replace the record.
    """
    days = min(max(days, 1), 30)
    # Whole UTC calendar dates only: start at 00:00 of the oldest day
    # in range, so `days=2` means exactly today + yesterday, never a
    # rolling 48h that splits a third date in half.
    since = (datetime.utcnow() - timedelta(days=days - 1)).replace(
        hour=0, minute=0, second=0, microsecond=0)
    rows = db.query(LatencySample).filter(
        LatencySample.timestamp >= since).all()
    if not rows:
        return []
    by_day: dict[str, dict] = {}
    for r in rows:
        day = r.timestamp.strftime("%Y-%m-%d")
        b = by_day.setdefault(
            day, {"meds": [], "scans": set(), "ports": set(),
                  "samples": 0, "answered": 0})
        b["scans"].add(r.timestamp)
        b["ports"].add(r.port)
        b["samples"] += 1
        if r.ok and r.connect_ms is not None:
            b["answered"] += 1
            b["meds"].append(r.connect_ms)
    out = []
    for day in sorted(by_day, reverse=True):
        b = by_day[day]
        out.append(LatencyDaily(
            day=day,
            median_ms=(round(statistics.median(b["meds"]), 3)
                       if b["meds"] else None),
            scans=len(b["scans"]), ports=len(b["ports"]),
            samples=b["samples"], answered=b["answered"],
        ))
    return out
