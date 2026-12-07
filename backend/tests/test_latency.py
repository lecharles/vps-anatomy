"""S14a — latency probe tests.

Hard rule inherited from conftest: the suite is safe on the live host,
so no test here ever opens a real socket. socket.create_connection is
monkeypatched; the "timing" is an injected fake clock advanced by the
scripted per-attempt delays (no real sleeps — see script_delays). What
is under test is the DESIGN: median beats mean, failure is a stated
None gap, the port set is deduped and sorted, and the endpoint answers
with the newest probe block only.
"""
import pytest

from core import latency
from models import LatencySample

import main
from database import get_db
from fastapi.testclient import TestClient


@pytest.fixture()
def client(db):
    """App over the empty test database; lifespan (real scanner) never runs."""
    main.app.dependency_overrides[get_db] = lambda: db
    tc = TestClient(main.app)
    yield tc
    main.app.dependency_overrides.clear()


class FakeSock:
    def __enter__(self): return self
    def __exit__(self, *a): return False


def script_delays(monkeypatch, delays_ms, fail_times=()):
    """create_connection advances a fake clock by delays_ms[i]; raises on
    listed attempts. probe_port's perf_counter is pinned to the SAME clock,
    so every measured sample equals its scripted delay exactly. The first
    version of this helper slept for real and let the scheduler write the
    assertions' bounds: a 3 ms sleep overshooting to >3.0 under load failed
    test_median_of_successes (the flake logged Nov 19, re-spotted Nov 24).
    Timing design must be tested against a clock, not a coin flip."""
    calls = {"n": 0}
    clock = {"ms": 0.0}

    def fake_connect(addr, timeout=None):
        i = calls["n"]
        calls["n"] += 1
        if i in fail_times:
            raise ConnectionRefusedError("no answer")
        clock["ms"] += delays_ms[i]
        return FakeSock()

    def fake_now():  # seconds, same unit perf_counter returns
        return clock["ms"] / 1000.0

    monkeypatch.setattr(latency.socket, "create_connection", fake_connect)
    monkeypatch.setattr(latency.time, "perf_counter", fake_now)
    return calls


def test_median_of_successes_is_the_published_number(monkeypatch):
    script_delays(monkeypatch, [2.0, 3.0, 2.5])
    out = latency.probe_port(8093)
    assert out["port"] == 8093 and out["ok"] is True and out["hits"] == 3
    assert 2.0 <= out["connect_ms"] <= 3.0


def test_one_slow_outlier_does_not_move_the_median(monkeypatch):
    # fast, wake-up stall, fast — a mean would report ~8 ms, the median ~2.
    script_delays(monkeypatch, [2.0, 20.0, 2.4])
    out = latency.probe_port(8093)
    assert out["connect_ms"] < 5.0


def test_all_probes_dead_is_an_honest_gap(monkeypatch):
    script_delays(monkeypatch, [0, 0, 0], fail_times={0, 1, 2})
    out = latency.probe_port(631)
    assert out["connect_ms"] is None
    assert out["ok"] is False and out["hits"] == 0


def test_partial_failures_stay_partial_not_rounded_up(monkeypatch):
    script_delays(monkeypatch, [0, 3.0], fail_times={0})  # 1st attempt fails
    out = latency.probe_port(8093, probes=2)
    assert out["hits"] == 1 and out["probes"] == 2 and out["ok"] is True


def test_probe_ports_dedupes_and_sorts(monkeypatch):
    script_delays(monkeypatch, [1.0] * 12)
    out = latency.probe_ports([80, 22, 80, 53, 22])
    assert [r["port"] for r in out] == [22, 53, 80]


# ---- HTTP surface ---------------------------------------------------------

def _seed(db, ts, rows):
    for r in rows:
        db.add(LatencySample(timestamp=ts, **r))
    db.commit()


def test_endpoint_serves_only_the_newest_block(client, db):
    from datetime import datetime
    old = datetime(2026, 1, 1, 0, 0, 0)
    new = datetime(2026, 1, 2, 0, 0, 0)
    _seed(db, old, [{"port": 22, "connect_ms": 9.9, "ok": True, "probes": 3, "hits": 3}])
    _seed(db, new, [{"port": 53, "connect_ms": None, "ok": False, "probes": 3, "hits": 0},
                    {"port": 22, "connect_ms": 0.25, "ok": True, "probes": 3, "hits": 3}])

    rows = client.get("/api/latency/").json()
    assert [r["port"] for r in rows] == [22, 53]          # ascending
    assert rows[0]["connect_ms"] == 0.25                  # newest wins
    assert rows[1]["connect_ms"] is None and rows[1]["ok"] is False  # gap stated


def test_endpoint_on_nothing_measured_is_an_empty_list(client):
    assert client.get("/api/latency/").json() == []


def test_history_filters_one_port(client, db):
    from datetime import datetime, timedelta
    base = datetime(2026, 1, 1)
    for i in range(3):
        _seed(db, base + timedelta(minutes=i),
              [{"port": 22, "connect_ms": 0.2 + i, "ok": True, "probes": 3, "hits": 3},
               {"port": 53, "connect_ms": 0.5, "ok": True, "probes": 3, "hits": 3}])

    rows = client.get("/api/latency/history?port=22&limit=10").json()
    assert len(rows) == 3 and all(r["port"] == 22 for r in rows)
    assert rows[0]["timestamp"] > rows[-1]["timestamp"]   # newest first


# ---- S34: day-folded medians ----------------------------------------------

def _day(offset: int, hour: int = 12):
    """A UTC datetime `offset` days back from now, mid-day (so test
    runs near midnight can't straddle a date boundary)."""
    from datetime import datetime, timedelta
    return (datetime.utcnow() - timedelta(days=offset)).replace(
        hour=hour, minute=0, second=0, microsecond=0)


def _ok(ms):
    return {"connect_ms": ms, "ok": True, "probes": 3, "hits": 3}


def test_daily_folds_each_utc_day_separately(client, db):
    # today: three blocks, medians 0.2 / 0.4 / 0.3 -> day median 0.3
    _seed(db, _day(0, 1), [{"port": 22, **_ok(0.2)}])
    _seed(db, _day(0, 2), [{"port": 22, **_ok(0.4)}])
    _seed(db, _day(0, 3), [{"port": 22, **_ok(0.3)}])
    # yesterday: one block 0.9; plus a row two days back (out of window)
    _seed(db, _day(1), [{"port": 22, **_ok(0.9)}])
    _seed(db, _day(2), [{"port": 22, **_ok(9.9)}])

    rows = client.get("/api/latency/daily?days=2").json()
    assert [r["day"] for r in rows] == [_day(0).strftime("%Y-%m-%d"),
                                        _day(1).strftime("%Y-%m-%d")]  # newest first
    assert rows[0]["median_ms"] == pytest.approx(0.3)
    assert rows[0]["scans"] == 3 and rows[0]["answered"] == 3
    assert rows[1]["median_ms"] == pytest.approx(0.9)


def test_daily_day_of_all_gaps_is_stated_none_not_zero(client, db):
    _seed(db, _day(0, 5), [{"port": 631, "connect_ms": None,
                            "ok": False, "probes": 3, "hits": 0}])
    rows = client.get("/api/latency/daily?days=1").json()
    assert len(rows) == 1
    assert rows[0]["median_ms"] is None
    assert rows[0]["samples"] == 1 and rows[0]["answered"] == 0  # gap counted


def test_daily_empty_db_is_empty_list(client):
    assert client.get("/api/latency/daily").json() == []


def test_daily_counts_dedupe_ports_and_scans(client, db):
    # one scan, three ports -> scans=1, ports=3, samples=3
    t = _day(0, 8)
    _seed(db, t, [{"port": 22, **_ok(0.1)},
                  {"port": 53, **_ok(0.2)},
                  {"port": 80, **_ok(0.3)}])
    rows = client.get("/api/latency/daily?days=1").json()
    assert rows[0]["scans"] == 1 and rows[0]["ports"] == 3
    assert rows[0]["samples"] == 3
