#!/usr/bin/env python3
"""S19a — README screenshots, the only honest way to take them.

A dashboard screenshot is a picture of a service inventory. If the pixels
come from the live instance, the repo gains host facts in a format the
hygiene scanner cannot read (grep sees no text inside a PNG). So this
script never points its browser at the serving app. It builds an isolated
demo machine instead:

  1. a scratch directory holding its own SQLite file — the app's database
     path is CWD-relative, so nothing here can touch the real history;
  2. the frontend build mounted by symlink, so the pixels are real
     renders of the real bundle, not mock-ups;
  3. the host scanner patched to an idle coroutine BEFORE the app's
     lifespan starts — the demo instance is structurally incapable of
     scanning the machine it runs on;
  4. a synthetic world seeded into that DB: a textbook four-core Ubuntu
     box named 'anatomy-demo', generic listeners (SSH, nginx, Postgres,
     Redis, an HTTP app, a model server) on standard ports, a handful of
     generic residents, eight days of hourly raw scans plus thirty-five
     days of archived hours so every period toggle draws a real chart.

Then Playwright's headless Chromium visits 127.0.0.1:<ephemeral> three
times — ?theme=vps, ?theme=light, ?theme=academic — and writes
docs/screenshots/home-<theme>.png. The server thread is joined and the
scratch directory removed before this process exits.

Zero host facts, zero network exposure, zero tracked database. Re-run
anytime the UI changes:

    python3 scripts/capture-demo-screenshots.py
"""
import os
import shutil
import socket
import sys
import tempfile
import threading
import time
from datetime import datetime, timedelta

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND = os.path.join(REPO, "backend")
OUTDIR = os.path.join(REPO, "docs", "screenshots")

# --------------------------------------------------------------------------
# The synthetic world. Every constant below is invented on purpose: the
# demo machine is nobody's server. Standard ports and stock distro paths
# only — the same textbook facts the API examples (S26) already publish.
MACHINE = dict(
    hostname="anatomy-demo",
    os="Ubuntu 24.04 LTS",
    arch="x86_64",
    cpus=4,
    ram_gb=7.7,
    disk_total_gb=40.0,
    disk_used_gb=21.3,
    uptime_days=57,
    ip_public="unknown",
)

# port -> (name, owner, bind, public, sometimes_gone)
SERVICES = [
    (22,    "SSH",           "sshd",     "0.0.0.0",   True,  False),
    (80,    "HTTP",          "nginx",    "0.0.0.0",   True,  False),
    (443,   "HTTPS",         "nginx",    "0.0.0.0",   True,  False),
    (3000,  "Preview app",   "node",     "127.0.0.1", False, True),
    (5432,  "PostgreSQL",    "postgres", "127.0.0.1", False, False),
    (6379,  "Redis",         "redis-server", "127.0.0.1", False, True),
    (8080,  "HTTP app",      "uvicorn",  "127.0.0.1", False, False),
    (11434, "Model server",  "ollama",   "127.0.0.1", False, False),
]

# module_id -> (name, always_live)
MODULES = [
    ("model-server",    "Model server",    False),
    ("container-engine", "Container engine", False),
    ("build-agent",     "Build agent",     True),
    ("task-runner",     "Task runner",     True),
    ("web-frontend",    "Web frontend",    False),
]


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def deterministic_variant(i, salt):
    """Cheap reproducible pseudo-randomness — the demo look is stable
    across runs, so a re-capture never churns the README's pixels."""
    return (i * 7 + salt * 13) % 10


def seed():
    """Create the scratch DB and fill it with the synthetic world."""
    from database import engine
    from models import Base, MachineState, ServiceState, ModuleState, Change, LatencySample, TrendHour
    from sqlalchemy.orm import sessionmaker

    Base.metadata.create_all(bind=engine)
    db = sessionmaker(bind=engine)()
    now = datetime.utcnow().replace(second=0, microsecond=0)

    # Eight days of hourly raw scans: the day/week charts draw from these.
    for i in range(8 * 24 + 1):
        ts = now - timedelta(hours=8 * 24 - i)
        up = deterministic_variant(i, 1)
        db.add(MachineState(
            timestamp=ts,
            **{**MACHINE,
               "ram_gb": round(7.4 + up / 20.0, 2),
               "disk_used_gb": round(20.9 + i * 0.006, 2)})
        )
        for p, name, owner, bind, public, flaps in SERVICES:
            if flaps and deterministic_variant(i, p) > 6:
                continue  # this hour, the port was down — a bar lower than its neighbours
            db.add(ServiceState(timestamp=ts, port=p, name=name, owner=owner,
                                bind=bind, public=public, protocol="tcp",
                                status="running"))
        for mid, mname, always in MODULES:
            live = always or deterministic_variant(i, len(mid)) < 8
            db.add(ModuleState(timestamp=ts, module_id=mid, name=mname,
                               status="live" if live else "stopped",
                               data={"port": 11434} if mid == "model-server" else {}))

    # Thirty-five days of archived hours for the month chart — the shape
    # retention's own rollup would have left behind.
    for i in range(35 * 24):
        hour_ts = now - timedelta(hours=35 * 24 - i)
        key = hour_ts.strftime("%Y-%m-%dT%H:00:00Z")
        up = deterministic_variant(i, 2)
        db.add(TrendHour(
            hour=key, scans=118 + (up % 5),
            services_listening=6 + (up % 3),
            modules_live=3 + (up % 3),
            ram_gb_avg=round(7.4 + up / 25.0, 2),
            disk_used_gb_avg=round(20.6 + i * 0.002, 2),
        ))

    # A short, generic change log: the same event wording the live
    # diffing code produces, about ports that only exist in this file.
    events = [
        (5,  "service_started", "service", "port_6379", "Redis started on port 6379"),
        (26, "service_stopped", "service", "port_3000", "Preview app stopped (port 3000 no longer listening)"),
        (31, "service_started", "service", "port_3000", "Preview app started on port 3000"),
        (49, "module_stopped",  "module",  "container-engine", "Container engine is now stopped"),
        (55, "module_started",  "module",  "container-engine", "Container engine is now live"),
        (73, "service_stopped", "service", "port_6379", "Redis stopped (port 6379 no longer listening)"),
    ]
    for hours_ago, ctype, etype, eid, desc in events:
        db.add(Change(timestamp=now - timedelta(hours=hours_ago),
                      change_type=ctype, entity_type=etype, entity_id=eid,
                      description=desc))

    # Fresh loopback timings for the newest scan, so Signal Flow and
    # Lesson 5 have numbers that are demo numbers.
    for p, *_rest in SERVICES:
        db.add(LatencySample(timestamp=now, port=p,
                             connect_ms=round(0.04 + deterministic_variant(p, 3) / 50.0, 3),
                             ok=True, probes=3, hits=3))
    db.commit()
    db.close()


def main():
    tmp = tempfile.mkdtemp(prefix="vps-demo-capture-")

    # The SPA is served by relative path ("static"); mount the real build
    # into the scratch CWD by symlink — real bundle, real pixels.
    os.symlink(os.path.join(BACKEND, "static"), os.path.join(tmp, "static"))
    os.chdir(tmp)
    sys.path.insert(0, BACKEND)

    import main as app_module

    # THE isolation gate: the lifespan's scan task becomes a coroutine
    # that does nothing. From here on this app cannot see the host.
    async def _idle_scanner():
        return
    app_module.scan_loop = _idle_scanner

    seed()  # scratch DB in the demo CWD, before any request can read it

    import uvicorn
    port = free_port()
    server = uvicorn.Server(uvicorn.Config(
        app_module.app, host="127.0.0.1", port=port, log_level="error",
        lifespan="on",
    ))
    threading.Thread(target=server.run, daemon=True).start()

    import urllib.request, json
    deadline = time.time() + 20
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/machine/", timeout=2) as r:
                if json.load(r).get("hostname") == MACHINE["hostname"]:
                    break
        except Exception:
            time.sleep(0.3)
    else:
        print("demo instance never answered as the demo machine", file=sys.stderr)
        server.should_exit = True
        shutil.rmtree(tmp, ignore_errors=True)
        sys.exit(1)

    from playwright.sync_api import sync_playwright
    os.makedirs(OUTDIR, exist_ok=True)

    # Tripwires: the isolation promise must FAIL LOUD, not sit in a
    # docstring. Every rendered string is checked against the synthetic
    # world before a single pixel is committed.
    synthetic_ports = {p for p, *_ in SERVICES}
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/services/", timeout=5) as r:
        got = json.load(r)
    assert {g["port"] for g in got} <= synthetic_ports, "demo API leaked a foreign port"
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/modules/", timeout=5) as r:
        got = json.load(r)
    assert {g["module_id"] for g in got} <= {m for m, *_ in MODULES}, "demo API leaked a foreign resident"

    forbidden = (socket.gethostname(), "8093")
    ip_like = __import__("re").compile(r"(?<!\d)(?!127\.|0\.0\.0\.0)\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}(?!\d)")
    shots = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 900},
                                device_scale_factor=2)
        for theme in ("vps", "light", "academic"):
            page.goto(f"http://127.0.0.1:{port}/?theme={theme}", wait_until="networkidle")
            page.wait_for_selector(".pill .v", timeout=10000)   # numbers on screen
            page.wait_for_selector(".trend-legend", timeout=10000)  # chart drawn
            page.wait_for_timeout(400)                          # fonts settled
            text = page.inner_text("body")
            assert "anatomy-demo" in text, f"{theme}: demo machine not on screen"
            for bad in forbidden:
                assert bad not in text, f"{theme}: page renders host fact {bad!r}"
            leak = ip_like.search(text)
            assert leak is None, f"{theme}: page renders non-loopback IP {leak.group(0)!r}"
            out = os.path.join(OUTDIR, f"home-{theme}.png")
            page.screenshot(path=out, full_page=True)
            shots.append(out)
        browser.close()

    server.should_exit = True
    time.sleep(1.0)
    shutil.rmtree(tmp, ignore_errors=True)

    for s in shots:
        print(f"wrote {os.path.relpath(s, REPO)} ({os.path.getsize(s) // 1024} KB)")
    print("source: synthetic demo instance (scanner idle; nothing about the "
          "host below it was read, rendered, or written)")


if __name__ == "__main__":
    main()
