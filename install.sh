#!/usr/bin/env bash
# One-command quickstart: virtualenv, backend deps, frontend build, verify.
# From a fresh clone:
#
#   ./install.sh              install everything, print the start command
#   ./install.sh --run        same, then serve immediately
#
# Overrides: APP_PORT (default 8093), APP_HOST (default 127.0.0.1).
# Set APP_HOST to a non-loopback address only on a machine you mean to
# expose. No sudo, ever: the installer prefers a .venv inside this
# directory; where the venv machinery is missing but the dependencies are
# already provisioned (the production host's own shape), it says so and
# uses that interpreter instead. It writes nothing outside this directory
# except the npm cache. Re-run after a pull — it is idempotent.
#
# The database is created on first start (backend/vps_anatomy.db,
# gitignored). The scanner lives inside the app process, so installing
# the app is installing the scanner — there is no second service to set up.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
PY=""

step() { printf '\n==> %s\n' "$1"; }
die()  { printf 'install: %s\n' "$1" >&2; exit 1; }

[ -f backend/requirements.txt ] || die "not at the repo root — clone first, then run ./install.sh"

# 1. Python: the app targets 3.10+ (CI runs 3.12).
command -v python3 >/dev/null || die "python3 not found"
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' \
  || die "python3 >= 3.10 required (found $(python3 -c 'import platform; print(platform.python_version())'))"

step "backend: interpreter + dependencies"
if [ -d .venv ] && ! .venv/bin/python -m pip --version >/dev/null 2>&1; then
  echo "removing a broken .venv (created by a failed run)"
  rm -rf .venv
fi
if [ ! -d .venv ]; then
  # A half-written .venv is worse than none: on a box without ensurepip,
  # python3 -m venv exits non-zero but leaves the skeleton behind.
  if ! python3 -m venv .venv 2>/dev/null || ! [ -x .venv/bin/python ] || ! .venv/bin/python -m pip --version >/dev/null 2>&1; then
    rm -rf .venv
    if python3 -c "import fastapi, uvicorn, sqlalchemy, pydantic" 2>/dev/null; then
      echo "venv machinery unavailable (python3-venv not installed) — falling back to"
      echo "the system python3, which already carries this app's dependencies."
      PY="$(command -v python3)"
    else
      die "cannot create a virtualenv (python3-venv is likely missing: apt install python3-venv) and the system python lacks the app's dependencies"
    fi
  fi
fi
if [ -z "$PY" ]; then
  PY="$ROOT/.venv/bin/python"
  "$PY" -m pip install --quiet --upgrade pip
  "$PY" -m pip install --quiet -r backend/requirements.txt
fi
"$PY" -c "import fastapi, uvicorn, sqlalchemy, pydantic" \
  && echo "imports clean: fastapi, uvicorn, sqlalchemy, pydantic"

# 2. Frontend: with npm present, build from source and sync into
#    backend/static/ (one origin, no CORS). Without npm, fall back to the
#    prebuilt bundle that ships in the repo — the app still serves fully.
if command -v npm >/dev/null 2>&1; then
  step "frontend: build from source"
  ( cd frontend && npm ci --no-audit --no-fund && npm run build )
  bash scripts/deploy-static.sh
else
  step "frontend: npm not found — using the committed prebuilt bundle"
fi
[ -f backend/static/index.html ] || die "no frontend bundle to serve: install Node 20+ and re-run"

# 3. Verify: an import, not a boot. Importing the app loads every router
#    and the SPA mount without starting the lifespan (that is where the
#    scanner begins), so nothing is written and no port is touched.
step "verify"
( cd backend && "$PY" -c "import main" ) \
  && echo "app imports: routers + static mount load clean"

port="${APP_PORT:-8093}"
host="${APP_HOST:-127.0.0.1}"

if [ "${1:-}" = "--run" ]; then
  step "starting on http://${host}:${port} — first launch creates the database; Ctrl-C stops"
  cd backend
  exec "$PY" -m uvicorn main:app --host "$host" --port "$port"
fi

step "done"
cat <<EOF
Start it:

    cd backend && $PY -m uvicorn main:app --host ${host} --port ${port}

Then prove it answers like itself from another terminal:

    bash scripts/smoke.sh http://${host}:${port}

EOF
