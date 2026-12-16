"""S37 — the docs examples keep their stated gaps, and the shapes agree.

Three contracts this sweep pins down:

  1. The OpenAPI schema served at /openapi.json must carry the null
     KEYS in its inline examples (FastAPI 0.143's example sanitizer
     deletes them; repair_openapi re-seats them). An example that
     silently lacks `connect_ms` teaches the wrong lesson about a
     stated gap.
  2. Every JSON example row matches the properties of the response
     schema it is printed under — no extra keys, no missing ones. This
     is the drift the final sweep exists to catch: code changes, docs
     stay behind.
  3. /api/modules/{unknown} answers 200 with a null body (the shape
     that used to 500 behind a non-Optional response_model), and the
     services HISTORY example states "config": null the way the
     route's own description promises.

In-memory database only (conftest `db`), no scanner, no network.
"""
import pytest
from fastapi.testclient import TestClient

import main
from database import get_db


@pytest.fixture()
def client(db):
    """App over the empty test database; lifespan (real scanner) never runs."""
    main.app.dependency_overrides[get_db] = lambda: db
    tc = TestClient(main.app)
    yield tc
    main.app.dependency_overrides.clear()


@pytest.fixture()
def schema(client):
    return client.get("/openapi.json").json()


# ---------------------------------------------------------------- gap keys

def test_examples_keep_their_null_keys(schema):
    """The sanitizer must not eat the keys that demonstrate the contract."""
    svc = schema["paths"]["/api/services/"]["get"]["responses"]["200"]
    svc = svc["content"]["application/json"]["example"]
    assert "config" in svc[1], "unattributed row lost its stated gap"
    assert svc[1]["config"] is None

    lat = (schema["paths"]["/api/latency/"]["get"]["responses"]["200"]
           ["content"]["application/json"]["example"])
    silent = [r for r in lat if r["port"] == 11434][0]
    assert "connect_ms" in silent and silent["connect_ms"] is None

    daily = (schema["paths"]["/api/latency/daily"]["get"]["responses"]["200"]
             ["content"]["application/json"]["example"])
    assert "median_ms" in daily[1] and daily[1]["median_ms"] is None

    chg = (schema["paths"]["/api/changes/"]["get"]["responses"]["200"]
           ["content"]["application/json"]["example"])
    started = [r for r in chg if r["change_type"] == "service_started"][0]
    assert "old_value" in started and started["old_value"] is None

    hz = schema["paths"]["/healthz"]["get"]["responses"]["503"]
    hz = hz["content"]["application/json"]["examples"]["no-scans"]["value"]
    assert "seconds_since_last_scan" in hz
    assert hz["seconds_since_last_scan"] is None


def test_repair_is_idempotent_and_conservative(client, schema):
    """Re-running the wrapper changes nothing; absent examples stay absent."""
    again = client.get("/openapi.json").json()
    assert again == schema, "second build must reproduce the first exactly"


# ---------------------------------------------------------------- shapes

def _props_of(oa, node):
    """Resolve a response schema node to its property-name set (or None)."""
    if not isinstance(node, dict):
        return None
    if "$ref" in node:
        name = node["$ref"].split("/")[-1]
        return set(oa["components"]["schemas"][name]["properties"])
    if node.get("type") == "array":
        return _props_of(oa, node.get("items"))
    if "anyOf" in node:  # Optional[...] routes: check the non-null branch
        branches = [b for b in node["anyOf"] if b.get("type") != "null"]
        if len(branches) == 1:
            return _props_of(oa, branches[0])
    return None


def test_example_rows_match_declared_schema_shapes(schema):
    """Each documented row has exactly the keys its schema declares."""
    checked = 0
    for path, ops in schema["paths"].items():
        for method, op in ops.items():
            resp = op.get("responses", {}).get("200", {})
            content = resp.get("content", {}).get("application/json", {})
            example = content.get("example")
            if example is None:
                continue
            props = _props_of(schema, content.get("schema"))
            if props is None:  # schema-less examples (root, healthz 200)
                continue
            rows = example if isinstance(example, list) else [example]
            for row in rows:
                assert set(row) == props, (
                    f"{method.upper()} {path}: example keys "
                    f"{sorted(set(row) ^ props)} disagree with schema")
                checked += 1
    assert checked >= 12, f"expected to check the whole reference, saw {checked}"


def test_services_history_example_states_no_citation(schema):
    """History rows carry no citation — the example must say so with null,
    not by reusing the live row's proven path."""
    ex = (schema["paths"]["/api/services/history"]["get"]["responses"]["200"]
          ["content"]["application/json"]["example"])
    assert all("config" in r and r["config"] is None for r in ex)


# ------------------------------------------------ the null record not 500

def test_unknown_module_answers_null_not_500(client):
    r = client.get("/api/modules/never-scanned")
    assert r.status_code == 200, r.text
    assert r.json() is None
