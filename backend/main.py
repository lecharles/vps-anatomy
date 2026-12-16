from contextlib import asynccontextmanager
from datetime import datetime
import os
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse, JSONResponse
from routers import machine, services, modules, changes, trends, latency
from openapi_examples import (
    HEALTHZ_200_EXAMPLE,
    HEALTHZ_503_EXAMPLES,
    repair_openapi,
)
from sqlalchemy import func
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import MachineState
from core import scan_loop
from static_serve import mount_spa
import asyncio

OPENAPI_DESCRIPTION = """
VPS Anatomy exposes the facts a live AI-agent server gathers about itself.
Every endpoint answers one question the scanner can verify in milliseconds:
what is this machine, what is listening, who is alive, what changed.

The same data drives the educational site at `/`. Treat this reference as a
lab notebook: each endpoint is a lens on one layer of the system.

- **machine** — hardware and OS facts (cores, RAM, disk, uptime).
- **services** — TCP listeners, labeled by the port catalog.
- **modules** — the residents: agents, runtimes, containers, scheduler.
- **changes** — the diff between successive scans.
- **trends** — hourly rollups of the recorded history, for charts —
  and as a CSV file at `/api/trends/export`, one computation, two faces.
- **latency** — loopback handshake times for the ports this scan found:
  the machine measuring its own cheapest hops, in milliseconds.
- **health** — liveness of the app and of the scan loop behind it.

Scans run every 30 seconds. Timestamps are UTC, written by the scanner.

Every example payload in this reference is **synthetic** — the shape a
demo machine produces, never a snapshot of the host serving this page.
Live host facts reach a browser only through the endpoints themselves.
"""

@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Create tables
    Base.metadata.create_all(bind=engine)
    # Start background scanner
    task = asyncio.create_task(scan_loop())
    yield
    task.cancel()

app = FastAPI(
    title="VPS Anatomy API",
    # Bumped with the train, not with the tag: the last release is v0.4
    # and this self-claim had been left behind at 0.3.0 — an example
    # reference that lies about itself is worse than no example.
    version="0.4.0",
    description=OPENAPI_DESCRIPTION,
    docs_url=None,   # replaced by the themed page below
    redoc_url=None,
    openapi_tags=[
        {"name": "machine", "description": "Hardware and OS facts of the host."},
        {"name": "services", "description": "TCP listeners currently bound on the host."},
        {"name": "modules", "description": "Software residents (agents, runtimes, containers) and their liveness."},
        {"name": "changes", "description": "Events detected between scans — services and modules that started or stopped."},
        {"name": "trends", "description": "Hourly rollups of the scan history: listeners, live residents, RAM and disk."},
        {"name": "latency", "description": "Measured loopback TCP handshake times — the localhost hops, in ms."},
        {"name": "health", "description": "Liveness of the app and of the scan loop behind it."},
    ],
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Wire compression (S31, the first optimization): the minified JS bundle is
# ~3x smaller gzipped, and until now the server handed every browser the raw
# bytes. Bodies over 1 KB are compressed when the client declares gzip;
# clients that ask for nothing (like the smoke greps) receive the same plain
# bytes as before.
app.add_middleware(GZipMiddleware, minimum_size=1024)

app.include_router(machine.router)
app.include_router(services.router)
app.include_router(modules.router)
app.include_router(changes.router)
app.include_router(trends.router)
app.include_router(latency.router)

# S37 — FastAPI 0.143 serializes inline response examples through an
# encoder that drops keys whose value is None. Every endpoint that
# documents a stated GAP (config, connect_ms, median_ms, old_value,
# seconds_since_last_scan) therefore ships a docs example missing
# exactly the key that proves the contract — while the live JSON
# always includes it. Re-seat the originals after the schema builds;
# details in openapi_examples.py.
_build_openapi = app.openapi


def openapi_with_gaps():
    return repair_openapi(_build_openapi())


app.openapi = openapi_with_gaps

# Themed API reference (Swagger UI + the site's token system).
@app.get("/docs", include_in_schema=False)
async def themed_docs():
    path = os.path.join(os.path.dirname(__file__), "static", "docs.html")
    return FileResponse(path)

# Liveness. Defined before the SPA catch-all so the static mount can never
# swallow it. 200 only while the scan loop is writing — the scanner lands a
# row every 30s, so four missed passes means the loop is not healthy.
HEALTHY_MAX_AGE_S = 120

@app.get(
    "/healthz",
    tags=["health"],
    summary="Liveness + scanner freshness",
    description=(
        "200 when the scan loop wrote within the last "
        f"{HEALTHY_MAX_AGE_S} seconds; 503 when it has not (`stale`) or "
        "the database has no scans yet (`no-scans`). Safe for boot checks, "
        "uptime probes, and CI smoke."
    ),
    responses={
        200: {
            "description": "The scan loop is writing.",
            "content": {"application/json": {
                "example": HEALTHZ_200_EXAMPLE}},
        },
        503: {
            "description": (
                "`stale` carries the age of the newest scan; `no-scans` "
                "answers on a database the scanner has never written — "
                "the age is null there because no scan exists to age."
            ),
            "content": {"application/json": {
                "examples": HEALTHZ_503_EXAMPLES}},
        },
    },
)
def healthz(db: Session = Depends(get_db)):
    latest = db.query(func.max(MachineState.timestamp)).scalar()
    if latest is None:
        return JSONResponse(
            status_code=503,
            content={"status": "no-scans", "seconds_since_last_scan": None},
        )
    age = (datetime.utcnow() - latest).total_seconds()
    if age > HEALTHY_MAX_AGE_S:
        return JSONResponse(
            status_code=503,
            content={"status": "stale", "seconds_since_last_scan": round(age, 1)},
        )
    return {
        "status": "ok",
        "version": app.version,
        "seconds_since_last_scan": round(age, 1),
    }

# Mount SPA last (catches all routes)
mount_spa(app, "static")

@app.get("/api", include_in_schema=False)
async def api_root():
    return {"message": "VPS Anatomy API", "version": app.version, "docs": "/docs", "schema": "/openapi.json"}
