#!/usr/bin/env bash
# Public-artifact hygiene check. Run after staging, before pushing; CI runs
# it on every push. Exits non-zero on any finding.
set -uo pipefail
cd "$(dirname "$0")/.."

fail=0
report() { echo "HYGIENE FAIL: $1"; fail=1; }

# 1. No secrets-like strings in source (minified bundles excluded).
if git grep --cached -nIE 'sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{20,}|xox[bap]-[A-Za-z0-9-]{10,}|BEGIN [A-Z ]*PRIVATE KEY' -- ':!backend/static' 2>/dev/null | grep -v 'scripts/hygiene'; then
  report "secret-like token found in tracked files"
fi

# 1b. No host identifiers: public-format IPs, provider hostnames, product maps.
if git grep --cached -nE '([0-9]{1,3}\.){3}[0-9]{1,3}' -- '*.md' '*.py' '*.tsx' '*.ts' '*.json' '*.css' '*.html' 2>/dev/null | grep -vE '0\.0\.0\.0|127\.[0-9]+\.[0-9]+\.[0-9]+|scripts/hygiene' ; then
  report "public-format IP literal in tracked source"
fi
if git grep --cached -nIE 'srv[0-9]{5,}|K.i.Mi|M.a.lb.o.ok|E.m.a.il.O.ps|LLM.Tuner|Signal.Ops' -- ':!backend/static' 2>/dev/null | grep -v 'scripts/hygiene'; then
  report "host-specific identifier in tracked files"
fi

# 1c. Host-local configuration must stay untracked.
for f in backend/service_catalog.json backend/host_modules.json; do
  git ls-files --error-unmatch "$f" >/dev/null 2>&1 && report "host-local file tracked: $f"
done

# 2. No private working files tracked.
for pat in '\.env$' '\.db$' 'handoff' '_local'; do
  hits=$(git ls-files | grep -iE "$pat" || true)
  [ -n "$hits" ] && report "private file tracked: $hits"
done

# 3. No brand claims or personal narration in tracked copy.
#    (useTheme.ts keeps 'stanford' only as a localStorage migration — exempt.)
if git grep --cached -niE 'stanford' -- ':!backend/static' ':!frontend/src/hooks/useTheme.ts' ':!frontend/public/docs.html' ':!backend/static_serve*' 2>/dev/null | grep -v 'scripts/hygiene'; then
  report "university brand name in tracked files"
fi
if git grep --cached -nE 'Built by .* for [A-Z]|vision statement' -- '*.md' '*.tsx' '*.py' '*.html' 2>/dev/null | grep -v 'scripts/hygiene'; then
  report "personal narration in tracked files"
fi

# 4. Emails (except example.com) in tracked text.
if git grep --cached -inE '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}' -- '*.md' '*.py' '*.tsx' '*.ts' 2>/dev/null | grep -v 'example\.com' | grep -v 'scripts/hygiene'; then
  report "email address in tracked files"
fi

# 5. Person identity: names (out-of-repo denylist) and commit metadata.
#    The denylist lives OUTSIDE this repo on purpose — a name scanner must
#    not itself commit the names it scans for. CI has no denylist and runs
#    the metadata checks that need no names; local runs gate on names too.
#    (S39: the leak this closes is real — author/committer emails carried
#    a personal address through dozens of commits while every check above
#    only ever read trees and messages. Metadata is published history too.)
NAME_DENYLIST="${HYGIENE_NAME_DENYLIST:-$HOME/.vps-anatomy/name-denylist.txt}"
if [ -f "$NAME_DENYLIST" ]; then
  if git grep --cached -inI -E -f "$NAME_DENYLIST" 2>/dev/null | grep -v 'scripts/hygiene'; then
    report "person name from the denylist in the tracked tree"
  fi
  if git rev-parse --verify -q origin/main >/dev/null; then
    if git log origin/main..HEAD --format='%B%n%an%n%cn' 2>/dev/null | grep -inE -f "$NAME_DENYLIST"; then
      report "person name in unpushed commit messages or identities"
    fi
  fi
else
  echo "hygiene: name-denylist checks skipped (no denylist here)" >&2
fi

# 5b. Commit metadata, name-independent: unpushed commits must not publish
#     a name-shaped address at a free mail provider (first.last@ style).
if git rev-parse --verify -q origin/main >/dev/null; then
  BADMAIL=$(git log origin/main..HEAD --format='%ae%n%ce' \
    | grep -icE '^[A-Za-z]+\.[A-Za-z]+@(gmail|googlemail|yahoo|outlook|live|hotmail|proton(mail)?)\.' || true)
  [ "${BADMAIL:-0}" -gt 0 ] && report "name-shaped free-provider email in commit metadata (${BADMAIL} field(s))"
fi

if [ "$fail" -eq 0 ]; then echo "hygiene: clean"; fi
exit $fail
