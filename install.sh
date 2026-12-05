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
# directory built the standard way; where the standard venv machinery is
# missing it builds the same clean .venv with uv (a user-level tool, no
# root) before it will consider anything else; only where no venv path
# exists at all but the dependencies are already provisioned (the
# production host's own shape) does it say so and use that interpreter.
# It writes nothing outside this directory except tool caches (npm, uv).
# Re-run after a pull — it is idempotent.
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
    # Second choice: uv. It builds a real clean venv without the
    # python3-venv machinery, lives in the user's home, and needs no
    # sudo — so a machine that cannot do the standard thing can still do
    # the clean thing. --seed puts pip inside, keeping a uv-built venv
    # indistinguishable (to this script and to the user) from a
    # standard-built one.
    UV=""
    if command -v uv >/dev/null 2>&1; then UV="$(command -v uv)"
    elif [ -x "$HOME/.local/bin/uv" ]; then UV="$HOME/.local/bin/uv"
    fi
    if [ -n "$UV" ] && "$UV" venv --seed .venv >/dev/null 2>&1 \
       && [ -x .venv/bin/python ] && .venv/bin/python -m pip --version >/dev/null 2>&1; then
      echo "python3 -m venv machinery unavailable (no ensurepip) — building the"
      echo "clean venv with uv instead (user-level, no sudo)."
      USING_UV=1
    elif python3 -c "import fastapi, uvicorn, sqlalchemy, pydantic" 2>/dev/null; then
      echo "no venv path on this machine (python3-venv and uv both absent) — falling"
      echo "back to the system python3, which already carries this app's dependencies."
      PY="$(command -v python3)"
    else
      die "cannot create a virtualenv (install python3-venv or uv) and the system python lacks the app's dependencies"
    fi
  fi
fi
if [ -z "$PY" ]; then
  PY="$ROOT/.venv/bin/python"
  if [ "${USING_UV:-0}" = 1 ]; then
    "$UV" pip install --python "$PY" -r backend/requirements.txt
  else
    "$PY" -m pip install --quiet --upgrade pip
    "$PY" -m pip install --quiet -r backend/requirements.txt
  fi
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
