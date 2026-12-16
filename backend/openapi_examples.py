"""S37 — the documented examples, and the repair that keeps their gaps.

Every payload in this file is synthetic (the S26 rule): shape only, no
fact read from the serving host. What lives here now is the set of
examples whose documented shape CONTAINS a stated gap — a key whose
value is null. Those rows exist to teach the site's core contract,
"absence is stated, never zero-filled" (S14c).

The bug this module exists for: FastAPI 0.143 serializes the inline
`example` payloads of the generated OpenAPI schema through an encoder
that silently DROPS keys whose value is None. The endpoints themselves
never drop them — live JSON answers "connect_ms": null, "config": null,
"old_value": null — but the docs examples lost the key entirely. So the
very rows written to demonstrate the gap-not-zero contract were served,
at /docs, as rows where the field seemed absent by design:

  /api/services/              row 2 lost  "config": null   (unattributed)
  /api/latency/               row 3 lost  "connect_ms": null (port silent)
  /api/latency/daily          row 2 lost  "median_ms": null  (day gap)
  /api/changes/               row 1 lost  "old_value": null  (fresh start)
  /api/changes/by-type/...    same row, same loss
  /healthz (503 no-scans)     lost  "seconds_since_last_scan": null

repair_openapi() re-seats the original payloads after FastAPI builds
the schema. It is idempotent and conservative: it only touches nodes
where the sanitizer already placed an example — a route whose docs
declares no example stays example-free.

One more honesty fix belongs to this sweep: the services HISTORY example
used to reuse the current-state row, config citation and all, while the
route's own description states history rows carry no citation (they are
resolved live, current-state endpoint only). The example now matches
the description: "config": null, a stated gap on a stated-gaps route.
"""
from copy import deepcopy

# ---------------------------------------------------------------- machine
# (no nulls in this example — it stays defined in routers/machine.py;
# this registry owns only the gap-carrying payloads plus what healthz
# needs inline.)

# --------------------------------------------------------------- services
SERVICES_EXAMPLE_ROWS = [
    {
        "id": 40271,
        "timestamp": "2026-01-15T09:30:00.123456",
        "port": 22,
        "bind": "0.0.0.0",
        "name": "SSH",
        "owner": "sshd",
        "protocol": "tcp",
        "public": True,
        "status": "running",
        "config": "/etc/ssh/sshd_config",
    },
    {
        "id": 40272,
        "timestamp": "2026-01-15T09:30:00.123456",
        "port": 8080,
        "bind": "127.0.0.1",
        "name": "HTTP app",
        "owner": "uvicorn",
        "protocol": "tcp",
        "public": False,
        "status": "running",
        "config": None,
    },
]

# History rows are stored without a citation and served without one —
# the example says so with an explicit null, not with a deleted key.
SERVICES_HISTORY_EXAMPLE_ROWS = [
    {**SERVICES_EXAMPLE_ROWS[0], "config": None},
]

# ---------------------------------------------------------------- changes
CHANGES_EXAMPLE_ROWS = [
    {
        "id": 8891,
        "timestamp": "2026-01-15T09:29:30.123456",
        "change_type": "service_started",
        "entity_type": "service",
        "entity_id": "port_22",
        "description": "SSH started on port 22",
        "old_value": None,
        "new_value": {
            "port": 22,
            "bind": "0.0.0.0",
            "name": "SSH",
            "owner": "sshd",
            "protocol": "tcp",
            "public": True,
        },
    },
    {
        "id": 8890,
        "timestamp": "2026-01-14T22:03:00.123456",
        "change_type": "module_stopped",
        "entity_type": "module",
        "entity_id": "model-server",
        "description": "Model server is now stopped",
        "old_value": {"status": "live"},
        "new_value": {"status": "stopped"},
    },
    {
        "id": 8889,
        "timestamp": "2026-01-13T04:11:07.123456",
        "change_type": "machine_rebooted",
        "entity_type": "machine",
        "entity_id": "machine",
        "description": "machine rebooted — uptime reset to 41s",
        "old_value": {"uptime_days": 26, "scan_age_seconds": 30},
        "new_value": {"uptime_seconds": 41.3},
    },
]

# ---------------------------------------------------------------- latency
LATENCY_EXAMPLE_ROWS = [
    {"timestamp": "2026-01-15T09:30:00.123456", "port": 22,
     "connect_ms": 0.18, "ok": True, "probes": 3, "hits": 3},
    {"timestamp": "2026-01-15T09:30:00.123456", "port": 8080,
     "connect_ms": 0.24, "ok": True, "probes": 3, "hits": 3},
    {"timestamp": "2026-01-15T09:30:00.123456", "port": 11434,
     "connect_ms": None, "ok": False, "probes": 3, "hits": 0},
]

LATENCY_DAILY_EXAMPLES = [
    {"day": "2026-01-15", "median_ms": 0.21,
     "scans": 690, "ports": 3, "samples": 2070, "answered": 1380},
    {"day": "2026-01-14", "median_ms": None,
     "scans": 700, "ports": 3, "samples": 2100, "answered": 0},
]

# ----------------------------------------------------------------- health
HEALTHZ_200_EXAMPLE = {
    "status": "ok",
    "version": "0.4.0",
    "seconds_since_last_scan": 12.3,
}

HEALTHZ_503_EXAMPLES = {
    "stale": {"value": {
        "status": "stale", "seconds_since_last_scan": 412.7,
    }},
    "no-scans": {"value": {
        "status": "no-scans", "seconds_since_last_scan": None,
    }},
}

# -------------------------------------------------------------- the repair
# (path, status, example-key, payload). Only routes that already declare
# an example are re-seated; the payload is deep-copied so the served
# schema can never be mutated through the shared module constant.
GAP_EXAMPLES = [
    ("/api/services/", 200, "example", SERVICES_EXAMPLE_ROWS),
    ("/api/services/history", 200, "example", SERVICES_HISTORY_EXAMPLE_ROWS),
    ("/api/changes/", 200, "example", CHANGES_EXAMPLE_ROWS),
    ("/api/changes/by-type/{change_type}", 200, "example",
     CHANGES_EXAMPLE_ROWS[:1]),
    ("/api/latency/", 200, "example", LATENCY_EXAMPLE_ROWS),
    ("/api/latency/history", 200, "example", LATENCY_EXAMPLE_ROWS[:2]),
    ("/api/latency/daily", 200, "example", LATENCY_DAILY_EXAMPLES),
    ("/healthz", 503, "examples", HEALTHZ_503_EXAMPLES),
]


def repair_openapi(schema: dict) -> dict:
    """Re-seat gap-carrying examples after FastAPI's None-dropping pass.

    Idempotent: re-running sets the same values. Defensive: a route that
    disappeared or lost its content node is skipped, never invented.
    """
    for path, status, key, payload in GAP_EXAMPLES:
        route = schema.get("paths", {}).get(path, {}).get("get")
        if route is None:
            continue
        content = (route.get("responses", {}).get(str(status), {})
                   .get("content", {}).get("application/json"))
        if content is None or key not in content:
            continue
        content[key] = deepcopy(payload)
    return schema
