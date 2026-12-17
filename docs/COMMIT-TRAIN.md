# Commit Train Ledger

One row per calendar slice from ROADMAP.md. Statuses:

- **EVIDENCED** — the covering commit/code existed before this ledger line was
  written; commit column cites the hash(es) that prove it.
- **SHIPPED** — burned as a real slice on this train; hash recorded the same day.
- **STALLED** — audited against code and git log: not shipped, not started.
  Re-queued in calendar order (oldest first).

| Row | Slice | Status | Commit | Date PT |
|-----|-------|--------|--------|---------|
| Fri Oct 9 | train infra: hygiene gate, LICENSE, daily-train script, calendar | EVIDENCED | b6cc0f1, f41f1ea, fb7d41b | Oct 8–9 |
| Fri Oct 9 | SD1 · SVG diagram pass + plain-voice copy pass | EVIDENCED | 09509e4 | Oct 9 |
| Fri Oct 9 | SD2 · security scrub (host facts → gitignored, local-only daily-train) | EVIDENCED | bfe6c6b, 7782bd7 | Oct 9 |
| Sun Nov 8 | S7a · `/api/trends/` — hourly rollup query + schema | SHIPPED | 4a72860 | Nov 8 |
| Sun Nov 8 | S7b · trends metric params (services, modules, ram, disk) | SHIPPED | 38b73dc | Nov 8 |
| Sun Nov 8 | S7 merge · docs note, ROADMAP tick | SHIPPED | 20a0869 | Nov 8 |
| Sun Nov 8 | S8a · trend bars component — SVG, sqrt scale, value labels | SHIPPED | fc33fe4 | Nov 8 |
| Sun Nov 8 | S8b · Home + Architecture get service/module series | SHIPPED | 7fc9fb0 | Nov 8 |
| Thu Oct 15 | S8c · period toggles day/week/month (dashboard language) | SHIPPED | 0eae626 | Nov 9 |
| Fri Oct 16 | S9a · retention job: prune raw >60d, keep hourly rollups | SHIPPED | 3c914dd | Nov 9 |
| Sat Oct 17 (light) | S9b · trends endpoints documented in Swagger | SHIPPED | 5c10088 | Nov 10 |
| Sun Oct 18 (light) | S10a · systemd unit draft `vps-anatomy.service` | SHIPPED | f6a539f | Nov 10 |
| Mon Oct 19 | S10b · `/healthz` endpoint + boot check | SHIPPED (enable pending root) | f888d4d | Nov 10 |
| Tue Oct 20 | S10c · log rotation; launcher retirement stated in docs | SHIPPED (launcher drop itself pending root) | 736f997 | Nov 10 |
| Wed Oct 21 | S11a · pytest scaffolding; `ss -tlnp` fixtures | SHIPPED | 7ad47a7 | Nov 11 |
| Thu Oct 22 | S11b · catalog mapping + change-diff tests | SHIPPED | 981640c | Nov 11 |
| Fri Oct 23 | S11c · empty-DB + first-scan baseline regressions | SHIPPED | 2f155f0 | Nov 11 |
| Sat Oct 24 (light) | S12a · trends UI polish, hover detail | SHIPPED | 692e99f | Nov 11 |
| Sun Oct 25 (light) | S12b · bar labels + legend copy | SHIPPED | 6021cd9 | Nov 12 |
| Mon Oct 26 | **M1 · tag v0.4 (History + Trust complete)** | SHIPPED (tag `v0.4`; root-enable of the S10a unit remains an open host-side step) | v0.4 @ this-run ledger commit | Nov 12 |
| Wed Oct 28 | S13a · Lesson 3 rows link to live `/api/services/` data | SHIPPED | b3ca2b3 | Nov 12 |
| Thu Oct 29 | S13b · every port row cites real source or config path on disk | SHIPPED | c45d6bb | Nov 13 |
| Fri Oct 30 | S14a · localhost hop-latency probes: design + first numbers | SHIPPED | 4e4c104 | Nov 13 |
| Sat Oct 31 | S14b · Signal Flow renders measured hop ms | SHIPPED | 30673cf | Nov 14 |
| Sun Nov 1 | S14c · latency probe error states + fallback copy | SHIPPED | 4350027 | Nov 14 |
| Mon Nov 2 | S15a · "build your own scanner" guide: skeleton from `core/` | SHIPPED | dc49ff0 | Nov 14 |
| Tue Nov 3 | S15b · guide code excerpts (machine, ss, modules, diff) | SHIPPED | 5ab6579 | Nov 14 |
| Wed Nov 4 | S15c · guide review + linked from Lesson 3 | SHIPPED | 1d733a8 | Nov 15 |
| Thu Nov 5 | S16a · Changes feed filter chips (type · entity) | SHIPPED | 818ce6c | Nov 15 |
| Fri Nov 6 | **G1 · Trust soak checkpoint** | HELD — decision day Nov 25: tests half now TRUE (suite 14 days old, 57 green); systemd half 0d of 14 — the unit was never enabled, so its soak clock never started; tests-only downgrade is the owner's call | — | Nov 25 |
| Sat Nov 7 (light) | S16b · change events link to affected module pages | SHIPPED | 441a10b | Nov 15 |
| Sun Nov 8 (light) | S17a · contrast audit: tokens vs AA in all three themes | SHIPPED | d8307c0 | Nov 15 |
| Mon Nov 9 | S17b · focus rings + keyboard nav between lessons | SHIPPED | 23f3254 | Nov 16 |
| Tue Nov 10 | S17c · reader semantics pass (headings, landmarks) | SHIPPED | 48ce3b6 | Nov 16 |
| Wed Nov 11 | S22 · Lesson 5 refresh with probe + trends data cited | SHIPPED | 5e7a4e6 | Nov 16 |
| Thu Nov 12 | S23 · Architecture tier live counts (services/modules per tier) | SHIPPED | 44f3bb0 | Nov 16 |
| Fri Nov 13 | S24 · module detail mini-sparkline per resident | SHIPPED | 2644a73 | Nov 17 |
| Sat Nov 14 (light) | **M2 · tag v0.5 (Trust complete)** | HELD — same halves as G1; tests half true since Nov 25, root session outstanding. Tags the day the owner records the downgrade; otherwise 14 days after a real enable (~Dec 9 earliest). **Fallback date now passed**: the Dec 13 read finds the enable clock still 0d of 14 — the date arrived four days ago with a clock that never started; one owner line remains the only live path | — | Dec 13 |
| Mon Nov 16 | S25 · docs audit: README claims vs behavior, fix deltas | SHIPPED | ff009d2 | Nov 17 |
| Tue Nov 17 | S26 · OpenAPI cleanup: examples per endpoint | SHIPPED | e27fd2c | Nov 17 |
| Wed Nov 18 | S27 · trends CSV export endpoint | SHIPPED | 076aa2e | Nov 18 |
| Thu Nov 19 | S28 · tiny client-side lesson search | SHIPPED | 93f5c3b | Nov 19 |
| Fri Nov 20 | S29 · prev/next lesson navigation | SHIPPED (burned early, Nov 19) | 48f375f | Nov 19 |
| Sat Nov 21 | S30 · `?theme=` deep-link shared by site + docs | SHIPPED (burned early, Nov 20) | 302d380 | Nov 20 |
| Mon Nov 23 | S31 · bundle size + gzip report; first optimization | SHIPPED (burned early, Nov 21) | e3a2e4c | Nov 21 |
| Tue Nov 24 | S32 · automated a11y check script (no tokens) | SHIPPED (burned early, Nov 23) | c7352f9 | Nov 23 |
| Wed Nov 25 | S33 · mobile layout pass (375px) | SHIPPED (burned early, Nov 24) | 9ad71d8 | Nov 24 |
| Mon Nov 30 | S18a · GitHub Actions: typecheck + build + pytest | SHIPPED (burned early, Nov 25) | 1bfebb5 | Nov 25 |
| Fri Nov 27 | **G2 · tag v0.6 (Depth complete)** + release notes stub | PARTIAL — stub SHIPPED (`docs/RELEASE-NOTES.md`); tag HELD: v0.5 must precede (tags don't invert), owner's downgrade line still absent from the tree, systemd half re-checked 0d of 14 today | 359c6c1 | Nov 27 |
| Tue Dec 1 | S18b · CI runs hygiene gate on every push | SHIPPED (burned early, Nov 30) — proven live: all three jobs green on the burn commit itself | d7ab203 | Nov 30 |
| Wed Dec 2 | S18c · CI green + status badge in README | SHIPPED (burned early, Dec 1) — premise measured first: three check-runs success on HEAD, badge URL fetched live (200, "CI - passing") before the two lines were committed | f687cc2 | Dec 1 |
| Thu Dec 3 | S19a · README screenshots (VPS / Light / Academic) | SHIPPED (burned on date, under the Dec 2 isolation requirement: captures come only from a synthetic demo instance — real pixels of a machine that is not this one; script + PNGs + README embed in one commit) | 0e797a9 | Dec 3 |
| Fri Dec 4 | S19b · `install.sh` one-command quickstart | SHIPPED (burned on date; proven end to end on this host: fresh clone → ./install.sh → boot on a scratch port → 31/31 smoke as a day-zero install → teardown. First live run failed on the missing venv machinery and the slice was rewritten around what that failure taught) | d89183b | Dec 4 |
| Sat Dec 5 (light) | S19c · quickstart verified on clean venv | SHIPPED (burned on date; the clean path was made real and then proven: fresh clone at the commit → stdlib venv fails exactly as predicted (no ensurepip) → uv builds a genuine clean .venv (all four deps resolve inside it, zero system site-packages, pip seeded) → day-zero boot on a scratch port → 31/31 smoke → idempotent rerun reuses the same venv → teardown. No sudo was used; the system-python fallback stays a last resort, no longer this host's habit) | 9975f98 | Dec 5 |
| Mon Dec 7 | S20a · CHANGELOG.md from commit history | SHIPPED (burned early, Dec 6; written from git log, not the ledger — all 55 cited hashes resolved against the real history before the commit, and the check caught a fabricated hash in the first draft, corrected to the true burn commit; held tags stated on the face; zero host facts) | ac35fbd | Dec 6 |
| Tue Dec 8 | S20b · tag v0.7 (Bar-up-to-now) | HELD — gate read executed one day early (Dec 7) and re-confirmed ON DATE today (Dec 8): owner's downgrade line still absent, systemd half still 0d of 14, tags still v0.4-only; v0.7 cannot invert its way ahead of the chain, and no tag was created | — | Dec 8 |
| Wed Dec 9 | S34 · signal-flow: today vs yesterday medians | SHIPPED (burned early, Dec 7; whole-UTC-date folding with the gap-not-zero contract kept one level up; 4 new suite tests take the suite 57 → 61; live read 0.055 vs 0.054 ms — a flat day, stated as one; first backend change in 16 days, proven by post-restart curl) | a03b45d | Dec 7 |
| Thu Dec 10 | S35 · machine events: uptime resets, reboots into Changes | SHIPPED (burned early, Dec 8; reboot inferred from uptime vs the wall gap since the last machine row — fires once, states its evidence, and cannot be tripped by a process bounce; the machine baseline is machine history, not the service/module baseline; unreadable uptime reads None (a stated gap), never a fake zero; 8 new tests take the suite 61 → 69; live proof post-restart: two app bounces in two days, zero machine events claimed) | d1e207f | Dec 8 |
| Mon Dec 14 | S36 · final sweep part 1: links + copy | SHIPPED (committed Dec 15; the Dec 14 run wrote the work into the working tree and died before committing — the pattern second-struck; the finishing run caught two errors in the draft before shipping: the Guide's line-count claim had drifted 413 → 449 (re-measured against the file, true today: `backend/core/__init__.py` reads exactly 449) and Lesson 1 pointed at a five-lesson course when six ship; the /lessons#lesson-N anchor fix (router hash read on mount + on change, no-op on invisible hash), the <a> → <Link> conversions, and the last person-name scrub of the tree are all verified in the shipped bundle and source by the Dec 16 run) | db388e4 | Dec 15 |
| Tue Dec 15 | S37 · final sweep part 2: schema + Swagger examples | SHIPPED (burned Dec 16, late — the third consecutive run to die with finished work sitting uncommitted in the tree; this run verified every claim against the code before trusting any of it: the OpenAPI example-sanitizer null-drop reproduced on the installed FastAPI with a toy route, the repair proven in-process AND through the served schema after restart, the history example's phantom citation rewritten, the unknown-resident null answered live as 200+null; 5 new tests, suite 69 → 74) | 5b18606 | Dec 16 |
| Wed Dec 16 | S38 · v1.0 release notes draft | SHIPPED (burned on date; ten cited hashes all resolved against the real history first, held tags stated inside the body rather than papered over, the G3 pinned demo named as the synthetic anatomy-demo world; v0.7/v1.0 rows added to the status table) | 94194ee | Dec 16 |

## Audit — Nov 8 (first ledger run)

The train stalled after `09509e4` (Oct 9). The backfill note expected Oct 10+
rows to be mostly evidenced by shipped code; a direct audit says otherwise.
Checked against `git log` (no commits after Oct 9) and the tree:

- no `backend/routers/trends.py`, no `/api/trends/` (SPA catch-all returns
  index.html for it, which initially looked like a 200 — it is not an endpoint)
- no `/healthz`, no systemd unit, no log-rotation config
- no pytest scaffolding or fixtures anywhere
- no trend-bars component in `frontend/src/components/`
- no retention/prune job in `core/`

So every October 11 → November 8 calendar row is **STALLED**, not evidenced.
The ledger does not mark them EVIDENCED because nothing covers them. (S7a was
burned as a real slice immediately after this audit, same day — see the
table above.)

### Queue (oldest unevidenced first)

S8c → S9a → S9b → S10a → S10b → S10c →
S11a → S11b → S11c → S12a → S12b → M1 → S13a → S13b → S14a → S14b → S14c →
S15a → S15b → S15c → S16a → G1 → S16b → S17a → S17b → S17c → S22 → S23 →
S24 → M2 → … (rest per ROADMAP.md)

Note: the queue runs oldest-first regardless of calendar date, so calendar
rows drift behind reality until the queue drains. M1/M2 tags fire when their
rows come up in the queue and their prerequisites are genuinely shipped.

## Run — Nov 8 (second run, backfill)

Burned four rows oldest-first (queue was ~50 behind the calendar): **S7b**
(metric params on `/api/trends/`, verified live incl. 422 on unknown
metrics), **S7 merge** (README docs note, ROADMAP ticks), **S8a** (`TrendBars`
SVG component, sqrt scale, value labels), **S8b** (24h listener series on
Home, live-residents series on Architecture; built, deployed, served).
`scripts/smoke.sh` grew trends coverage (params + validation). No new rows
marked EVIDENCED — nothing in Oct–Nov code predates this train's burns.
Queue head: **S8c** (period toggles).

## Run — Nov 10 (fourth run)

Previous run (Nov 9, 05:37–05:42 PT) burned **S8c** (`0eae626`) and **S9a**
(`3c914dd`) but did not stamp them; both verified against code before
stamping — PeriodToggle on Home + Architecture with the 720h window, and the
retention job proven in `backend/core/retention.py` wired into the scan loop,
with 376 archived hours already in `trend_hours` on the host (DB is
gitignored; not committed). Queue head advanced to **S9b**, whose work was
found prepared but uncommitted in the working tree (Swagger response docs
for `/api/trends/`) — audited this run: example payload is synthetic (12
listeners / 7.4 GB), not a mirror of live host facts; safe to commit.

Burned four rows oldest-first, queue ~25 calendar rows behind today: **S9b**
(`5c10088`, trends Swagger docs — served examples + 422 contract verified in
the live schema), **S10a** (`f6a539f`, `deploy/vps-anatomy.service` unit
draft, parses under `systemd-analyze verify`), **S10b** (`f888d4d`, `/healthz`
— 200 fresh / 503 stale / 503 no-scans, all three states exercised;
`scripts/boot-check.sh` as the post-boot proof; smoke covers it, one fixup
commit `827989d` after the check's JSON spacing failed its own gate),
**S10c** (`736f997`, launcher log rotation at 5 MB with append across
restarts — rotation block proven on a sandboxed oversized log; README Run
section states the systemd target and the launcher's retirement plan).

Pending root (honest, not skipped): this host grants no passwordless sudo,
so the unit **install/enable** step and the literal launcher retirement
cannot be executed by the train. They need one interactive root session;
until then the app runs under `launch-8093.sh` in its multiplexer session
and `boot-check` guards restarts. Queue head: **S11a** (pytest scaffolding —
no host privileges needed, safe for the next run).

## Run — Nov 12 (fifth + sixth runs; ledger back-stamp, S12b, M1)

The Nov 11 run burned S11a–S11c + S12a (`7ad47a7`, `981640c`, `2f155f0`,
`692e99f`) but exited before stamping the ledger; its edits were found
uncommitted. This run re-ran the suite (30 green) and code-verified the
hover/legend claims in `TrendBars.tsx` before stamping those four rows
(`2db1d49`).

Burned two rows oldest-first, queue still ~2.5 calendar weeks behind:
**S12b** (`6021cd9`, legend copy + density-surviving ceiling label —
built via `npm run build`, deployed into the served bundle), then **M1**:
tag **v0.4** — the repo's first tag — anchoring History (S7→S12) and Trust
(S10, S11) as complete in code, with the standing caveat that enabling the
systemd unit still awaits one interactive root session. Queue head:
**S13a** (Lesson 3 rows link to live `/api/services/` data).

## Run — Nov 14 (eighth run; stamp S13b/S14a, burn S14b → S15b)

The Nov 13 run burned **S13b** (`c45d6bb`) and **S14a** (`4e4c104`) but
exited before stamping them; both audited against code this run before
stamping — S13b: live per-request citation resolution in
`backend/core/config_citation.py` + services router, `config: Optional[str]`
in schema, 'no config on disk' fallback rendered in Home; S14a: 3-probe
200ms-capped median probes in `backend/core/latency.py`, `/api/latency/` +
history endpoints, `latency_samples` in the prune set, 45-test suite re-run
green, live endpoints answering.

Queue head **S14b** (Oct 31, light): Signal Flow renders the measured hop ms
per resident instead of promising 'local'. ~2 weeks behind today's calendar
row (M2 · v0.5), so this run burns oldest-first: **S14b → S14c → S15a →
S15b** (four real slices, max allowed).

Outcome (same run): all four burned — **S14b** (`30673cf`, measured-hop
strip + per-port rows joined at read time from `/api/services/`, dashboard
times itself via `window.location.port`, zero host facts in code),
**S14c** (`4350027`, exhaustive five-state hop meter: unreachable /
loading / no-block / no-answer / ok, unanswered probes stay visible as
stated gaps, block staleness reads as 'block from Xm ago'), **S15a**
(`dc49ff0`, `/guide` page: project skeleton + the five questions + the
three-rule contract, nav/route/smoke wired), **S15b** (`5ab6579`, four
real trimmed excerpts from `core/__init__.py`: machine, sockets,
residents, diff — shortened, never rewritten). Suite 45 green, smoke
20/20, home 200, hygiene clean at every commit. Queue head: **S15c**
(guide review + linked from Lesson 3), then S16a → G1 → S16b → S17a–c →
S22 → S23 → S24 → M2 (queue now ~11 calendar rows behind).

## Run — Nov 15 (ninth run; burn S15c → S17a, G1 held honestly)

Queue head **S15c**, ~11 calendar rows behind today (Nov 15 = soak/buffer).
Burned four rows oldest-first and skipped nothing else: **S15c**
(`1d733a8`, guide review — caught three copy lies against the shipped
file: "under 400 lines" was 413; an annotation comment in the machine
excerpt existed nowhere in `core/__init__.py`, breaking the page's own
"never rewritten" promise; step 4 advertised reboot/uptime diffing that
`detect_changes()` deliberately does not do until S35 — all excerpts now
verbatim trims; Lesson 3 takeaway links `/guide`), **S16a** (`818ce6c`,
two-axis filter chips on the Changes feed — type · entity, buttons with
aria-pressed, chips derived from values the feed actually holds, 24h
pills intentionally unfiltered), **S16b** (`441a10b`, resident events now
link to `/modules/<id>`; listener events stay plain — no page, no link),
**S17a** (`d8307c0`, WCAG AA audit across all three themes: nine failing
pairs fixed at the token level, two tempting "fixes" refused because the
measured value passed — academic danger 4.79, academic purple 5.90;
method + before/after table in docs/CONTRAST-AUDIT.md, automated version
queued as S32).

**G1 (Nov 6) is HELD, not burned.** Its terms are "2 weeks of systemd +
tests holding" — neither half is true yet: the S10a unit still awaits one
interactive root session to enable (this host grants no passwordless
sudo), and the pytest suite turned 4 days old on Nov 15. Writing a
"checkpoint passed" commit would have been the exact fake the train
rules forbid, so the gate stays open in the queue and the soak clock is
recorded here instead: scanner continuously recording through 506
archived hours, healthz ok at 24.6s staleness, tmux session up since
Nov 13, suite 45 green, smoke 20/20 before and after every slice this
run. G1 fires either when root enables the unit + 2 weeks pass, or is
downgraded by the owner to "tests-only soak" once the suite reaches 14 days
(Nov 25).

Queue head after this run: **S17b** (focus rings + keyboard nav), then
S17c → S22 → S23 → S24 → M2 (G1 held) — queue ~10 calendar rows behind.

## Run — Nov 16 (tenth run; burn S17b → S17c → S22 → S23)

Queue head **S17b** (Nov 9), ~10 calendar rows behind today (Nov 16 =
S25's row). Burned four real slices oldest-first. Pre-burn audit: none
of the four had covering code — no `:focus-visible` anywhere in the
tree, top bar was a div, Modules cards jumped h1→h3, Lesson 5 quoted
only adjectives, Architecture tiers counted nothing — so no new rows
were marked EVIDENCED; all four burned as genuine work:

- **S17b** (`23f3254`): one `:focus-visible` ring for the whole app on
  the AA-cleared primary-bright token; lesson articles became tab
  stops with arrow/Home/End roving focus (the article only eats a key
  when it itself holds focus), hint line in the page head.
- **S17c** (`48ce3b6`): header/nav[Primary]/main/footer landmarks,
  skip link as first tab stop, Modules cards h3→h2, Changes day
  labels + both Signal Flow labels + Data Flow and Guide section
  labels promoted from styled divs to h2.eyebrow, lesson articles
  bound aria-labelledby to their headings.
- **S22** (`5e7a4e6`): Lesson 5 cites the live probe block
  (/api/latency/ — median + slowest answered hop, N of M probes) and
  the 24h listener record (/api/trends/), with steady/moving/vacuum
  copy branches and stated gaps; a first-draft static "sub-
  millisecond" claim was killed in review before commit.
- **S23** (`44f3bb0`): per-tier right-aligned counts computed only
  from measurable nodes ('N of 3 measured live'; unmeasured members
  excluded from the denominator; Storage states nothing); two pending-
  poll red dots eliminated — undefined live means no dot, no claim.
  Tallies hand-verified against the live API before commit.

**G1 still HELD**: suite is 5 days old (needs 14), systemd enable
still awaits one interactive root session. Soak clock: scanner
continuous, 530 full archived hours, smoke 20/20 and hygiene clean at
every commit this run (4 slices + this ledger stamp).

**Housekeeping**: AGENTS.md (host-local agent directives, carries
personal names — must never enter public history) was found untracked
and is now gitignored; it is not and will not be committed.

Queue head after this run: **S24** (Nov 13), then M2 — whose
prerequisites (Trust complete) are the same halves G1 is holding, so
M2 will be evaluated in queue order and held unless genuinely ready.
After M2's slot: S25 (Nov 16's row), then the light Nov 17 row S26.
Queue ~3 calendar rows behind; next run burns S24 → M2-evaluation →
S25 and reaches the current date, then ships that day's row + 1–2
light items per run.

## Run — Nov 17 (eleventh run; burn S24 → S25 → S26 — queue caught the calendar)

Queue head was **S24** (Nov 13), ~3 calendar rows behind. Burned in queue
order — **S24** (`2644a73`), M2-evaluation (**HELD**, below), **S25**
(`ff009d2`), **S26** (`e27fd2c`, today's row) — three real slices plus
this stamp, and for the first time since the stall the queue has reached
the current date. No new rows marked EVIDENCED: the pre-burn audit found
no covering code for S24–S26 (ModuleDetail had no time series, the
README's "five endpoints" claim was stale, twelve of fourteen operations
had no example), and everything evidenced through S23 is already stamped.

- **S24**: `/api/modules/{id}/sparkline` (hourly scans-vs-live buckets,
  unprobed hours absent, 422 on bad windows) + a mini-sparkline on every
  resident page — bar height = live share of the hour, red stub = whole
  hour down, faint tick = gap in the record. Six new regression tests
  (suite 45 → 51).
- **S25**: README audited against shipped behavior; five deltas fixed —
  the scanner's read list (cores/RAM-totals/disk-usage, not "CPU"),
  endpoint count (five → eight, including S24's), two undocumented live
  endpoints, two missing `core/` files in the layout tree, and the
  hand-rolled rebuild snippet replaced by `scripts/deploy-static.sh`.
  Also stated plainly: the machine row carries the host's own hostname
  and public IP at runtime, which is exactly why they never appear in
  committed content.
- **S26**: examples on all 14 operations, each shaped against the real
  code (a paraphrased change-event description was corrected against
  `detect_changes` in review); healthz documents both 503 flavors; the
  version string 0.3.0 → 0.4.0, single-sourced so `/api` and the schema
  can't drift. Smoke grew two checks (22/22): an example marker and the
  sparkline route — the resident id is read live inside the script,
  never named in it.

**M2 HELD, honestly.** Its terms are "Trust complete" — the same two
halves G1 holds: the pytest suite turned 6 days old on Nov 17 (needs 14)
and the S10a unit is still `not-found` under systemd (enable awaits one
interactive root session; this host grants no passwordless sudo). v0.5
gets tagged when those are true — earliest Nov 25, the same date as the
G1 tests-only decision.

**Ops note for future runs:** the app's multiplexer session runs the
launcher as the pane's command — a `C-c` stops uvicorn *and* takes the
pane with it, so a backend restart means recreating the detached
session pointed at `launch-8093.sh`, not re-sending the command.
Encountered and recovered cleanly this run; scanner writing within
seconds, healthz ok.

**Gates**: hygiene clean and smoke green (20/20 → 22/22) at every
commit; suite 51 passed; home 200; uvicorn restarted after the backend
slices; frontend built via `npm run build` and deployed for S24 only
(S25/S26 touched no frontend source).

Queue head after this run: **S27** (Wed Nov 18, trends CSV export —
backend-only, safe without root), then S28–S30, S31–S33, G2 (Nov 27).
From here the train runs at cadence: one day's row per run, light rows
kept light; G1/M2 re-evaluated daily and fire on their evidence,
earliest Nov 25.

## Run — Nov 18 (twelfth run; cadence day one — ship the row, keep it honest)

Queue head was **S27** (Wed Nov 18) — the first run at calendar cadence,
no backfill owed. Burned the row as one real slice (**S27**, `076aa2e`),
plus a one-line honest touch in this commit (the schema blurb's `trends`
bullet now names the CSV face; a description that omits a just-shipped
format is the drift S25 audited out of the README). No new rows marked
EVIDENCED: the pre-burn audit found no covering code for S27 before
today, and everything through S26 is already stamped.

- **S27**: `/api/trends/export` — the hourly rollup as a `text/csv`
  attachment. One computation, two serializations: JSON and CSV routes
  call the same `_rollup` (body moved out of `get_trends` untouched),
  so a chart and a downloaded file cannot disagree. Canonical column
  order from `SELECTABLE` (byte-identical files for identical queries);
  unselected metric = no column; unrecorded value = empty field, never
  a fake zero; empty window = header-only file. 422 validation
  inherited — errors answer JSON, never a bad CSV. Six regression tests
  pin the mirror contract (suite 51 → 57); smoke grows two checks
  (22 → 24): export body + export 422. README API table grew its row.

**M2 stays HELD, honestly**: suite is 7 days old (needs 14; earliest
tag Nov 25) and `vps-anatomy.service` is still `not-found` under
systemd — enable awaits one interactive root session, re-checked this
run. G1 likewise held on the same evidence.

**Gates**: hygiene clean at both commits; backend restarted via a
recreated detached `8093` session (launcher-pane mechanics, per the
Nov 17 ops note) — scanner writing within seconds, healthz ok; smoke
24/24 twice (after restart, and after the ledger commit's main.py
touch); home 200; suite 57 green. No frontend source changed — no
build, none needed.

Queue head after this run: **S28** (Thu Nov 19, tiny client-side
lesson search — frontend, `npm run build` + deploy-static), then S29
(Nov 20), S30 (Nov 21, light), buffer Nov 22, S31–S33, G2 Nov 27.

## Run — Nov 19 (thirteenth run; burn S28 → S29, one day ahead of the calendar)

Queue head was **S28** (today's row). Burned it, then the light row
behind it — **S29** (Nov 20) — as the day's bonus, keeping the run at
cadence-plus-one: **S28** (`93f5c3b`), **S29** (`48f375f`), plus this
stamp. No new rows marked EVIDENCED: the pre-burn audit found no
covering code for either (Lessons.tsx had no input, no prev/next rows).

- **S28**: the course page's search filters the six lesson articles by
  their own rendered text — the index IS the page, read from the same
  card refs the keyboard nav uses, so there is no corpus to maintain and
  the live numbers the lessons quote are themselves findable. Count in
  a polite live region; zero matches is a stated answer (no-hits panel
  names what the course covers + a clear button); Escape clears; the
  S17b arrows now walk the visible set so a filtered page can't
  dead-jump to a hidden article.
- **S29**: every lesson ends with prev/next links + a position count —
  the visible face of the arrow-key nav, equally search-aware: neighbors
  are neighbors-among-the-shown and the counter reads against the match
  set ('2 of 4' under a search, never a stale 'of 6'). Real `#lesson-N`
  hrefs; `<nav aria-label>` per row; lesson names shared with S28's
  no-hits copy via ONE `LESSON_NAMES` line.

**Ledger fix folded into this stamp:** the Nov 18 run's stamp
(`e33f53d`) said it stamped S27 — and the ROADMAP tick proves the burn —
but the S27 row never actually entered the table above. It is in now
(`076aa2e`, Nov 18), with S28/S29 behind it: the table once again
matches the log.

**M2/G1 stay HELD, honestly**: re-checked this run — the pytest suite is
8 days old (started Nov 11 with S11a; needs 14), and
`systemctl is-enabled vps-anatomy.service` still answers `not-found`
(enable awaits one interactive root session). Earliest fire: Nov 25.

**Gates**: hygiene clean at all three commits; both slices frontend-only
— no backend touched, no uvicorn restart (none needed; healthz stayed
ok); `npm run build` + `scripts/deploy-static.sh` per slice; smoke
24 → 25 → 26 green; home + /lessons 200; suite 57 green (one
test_latency flake on the first run — a race with the live scanner;
passed in isolation and on re-run twice). One smoke re-run needed after
S29's deploy: the check raced the assets directory's rm-and-replace, a
transient of the deploy script's own window, not a code fault — noted
for future runs.

Queue head after this run: **S30** (Sat Nov 21, light — `?theme=`
deep-link shared by site + docs), then buffer Nov 22, S31 (Nov 23),
S32, S33, G2 · v0.6 (Nov 27). The train now runs one day AHEAD of the
calendar; keep the surplus at one row — burn S30 tomorrow, or hold it
if S30 turns out to need the docs page and a careful eye.

## Run — Nov 20 (fourteenth run; burn S30 early, surplus kept at one row)

Queue head was **S30** (Sat Nov 21) — today's own row (S29) had been
burned yesterday as the cadence-plus-one bonus, so this run burned the
next light row to keep the surplus at exactly one: **S30** (`302d380`),
plus this stamp. No new rows marked EVIDENCED — the pre-burn audit
found no covering code (no `?theme=` reader anywhere in useTheme.ts or
docs.html), and everything through S29 is stamped.

- **S30**: `?theme=<name>` deep-links both surfaces under one contract —
  URL wins over the saved choice; each page accepts only values it can
  draw; the address bar is rewritten whenever a visible param names a
  look the page isn't painting (docs has no academic mirror since S6b —
  it lands and says vps, never a silent promise broken). Toggle writes
  the param via replaceState; deep links persist into the shared
  `vps.theme` key, plain visits write nothing (a side-tab docs open
  can't clobber an app visitor's saved choice — caught in review, the
  first draft wrote the normalized fallback unconditionally). Reads are
  single-sourced on each face: ONE `currentTheme()` behind main.tsx's
  pre-paint call and the toggle's hook; ONE `pickDocsTheme()` behind the
  docs pre-paint pass and its buttons. Smoke grows two checks (26 →
  28), one per face, the hashed bundle read live as ever.

**Review lesson kept for future runs**: the first smoke pattern pinned
double quotes (`searchParams.set("theme")`) and FAILED against the
served bundle — esbuild emits backtick literals. The pattern now
accepts either quote style. Pin string-greps to bytes actually served,
not to the source's quote style.

**M2/G1 stay HELD, honestly**: re-checked this run — the suite is 9
days old (started Nov 11 with S11a; needs 14) and
`systemctl is-enabled vps-anatomy.service` still answers `not-found`
(enable awaits one interactive root session). Earliest fire: Nov 25.

**Gates**: hygiene clean at both commits; pure-static run — no python
touched, no uvicorn restart (docs.html is a FileResponse re-read per
request; the new bundle went live through deploy-static, verified by
served-bytes checks); `npm run build` clean (tsc -b); smoke 27/1 →
fixed → 28/28 green; home and /docs 200 (incl. `?theme=` variants);
suite 57 green.

Queue head after this run: buffer (Sun Nov 22 — nothing to burn, but
the run still owes its daily push: S31 is the next real row), then
S31 (Mon Nov 23, bundle-size + gzip report + first optimization —
NOTE: the optimization must keep the smoke's live-read asset grep
working), S32, S33, G2 · v0.6 (Nov 27). The train stays one day AHEAD;
burning S31 tomorrow keeps the machine moving without widening the
surplus past one row after Nov 22's buffer.

## Run — Nov 21 (fifteenth run; burn S31 early — the buffer-before-Monday plan as written)

Queue head was **S31** (Mon Nov 23). Today's own calendar row (S30) had been
burned Nov 20, and the Nov 20 note's plan was explicit — burn S31 tomorrow so
the train keeps moving through the Sun Nov 22 buffer without widening the
surplus afterward. Burned it as one real slice (**S31**, `e3a2e4c`), plus this
stamp. No new rows marked EVIDENCED: the pre-burn audit searched `scripts/`
for any size/gzip tooling and found none — nothing predated the burn.

- **S31**: two halves, one complaint. The report (`scripts/bundle-report.sh`)
  measures what the browser ACTUALLY receives: asset names read live from the
  served page, each fetched plain and again with a gzip declaration, curl
  never told to decompress so the download count is the wire count — and an
  uncompressed response is booked at its raw size, refusing to advertise a
  ratio no visitor got. Budgets (JS/CSS/total gz) make it pass/fail, not
  decoration. The optimization is the server honoring the offer: GZip on the
  app (minimum_size 1024). Before/after, same script, same live server:
  **318.4 KB → 98.7 KB first paint; the JS 300.9 → 94.6 (-69%), the CSS 17.4
  → 4.1 (-77%)**. Smoke grows one check (28 → 29): the live-read bundle must
  arrive smaller under a gzip offer than without it — byte comparison, no
  header parsing, no named assets. The standing grep checks needed no
  changes: clients that declare nothing still get plain bytes.

**Caught in review, fixed same run** (`fixup after e3a2e4c`): the final gate
run flaked 28/1 — `lesson-nav shipped` failed against a bundle that manual
curls proved served. The bug was the gate's own plumbing: `curl | grep -q`
pipelines under `pipefail` report curl's SIGPIPE death when grep matches and
quits early — a race against a 300 KB response, so the same check could pass
and fail seconds apart. This had bitten before and been misread as deploy
noise (Nov 19's "flake", Nov 20's pattern). Smoke now downloads the bundle
and the docs page ONCE to temp files and greps the files; `check()` truncates
via here-string, not a live pipe. Six consecutive 29/29 runs after the fix.
Lesson for future runs: a `curl|grep -q` under pipefail is a coin flip on
large bodies — grep bytes on disk, never bytes mid-pipe.

**M2/G1 stay HELD, honestly**: re-checked this run — the suite is 10 days old
(started Nov 11 with S11a; needs 14) and `systemctl is-enabled
vps-anatomy.service` still answers `not-found` (enable awaits one interactive
root session). Earliest fire: Nov 25 — the same day the queue reaches S33, so
the Nov 25 run carries a gate decision plus a slice.

**Gates**: hygiene clean at both commits; backend changed — restarted via a
recreated detached `8093` session (launcher-pane mechanics, per the Nov 17
ops note), scanner writing 2.3s after start; smoke 29/29; home 200 (and
docs/openapi 200 inside the suite of checks); suite 57 green; bundle-report
within budget post-restart. Frontend source untouched — no build.

Queue head after this run: **S32** (Tue Nov 24, automated a11y check — the
S17a audit's method, scripted; it can read the token table from CSS, no
browser needed, zero tokens). Sun Nov 22 is a calendar buffer: the daily push
is still owed, and the honest light work there is a soak-and-audit stamp —
re-run the gates, re-check M2/G1, record the clock; no invented busywork.
Then S32, S33 (Nov 25, mobile layout pass), the M2/G1 decision (Nov 25), G2 ·
v0.6 (Nov 27).

## Run — Nov 22 (sixteenth run; calendar buffer — the soak-and-audit stamp, exactly as planned, no burn)

Today's own calendar row is **buffer** and the queue is one day AHEAD of it
(S31, Monday's row, was burned Nov 21 by the written plan). Per the standing
rule the run still owes its daily push, and per last run's note the honest
work here is a soak-and-audit stamp — no slice was burned and none needed to
be: nothing on the calendar was due.

**Audit (trust nothing but code).** All stamped burns re-checked against the
tree, not the ledger: S31's two halves are real — `GZipMiddleware,
minimum_size=1024` in `backend/main.py` and an executable
`scripts/bundle-report.sh` that passes its own budgets against the LIVE
server right now (318.4 KB raw → 98.7 KB paid on first paint; JS 94.6 gz,
CSS 4.1 gz — the report's numbers from this run, not yesterday's quote);
S30's `?theme=` contract is in `useTheme.ts` and served `docs.html`; S29's
`lesson-nav` is in `Lessons.tsx` and the bundle. The table matches git log
row-for-row (the Nov 20 drift check re-run: no stamped burn lacks a table
line, no table line lacks a reachable hash). **No new rows marked
EVIDENCED**: a `scripts/` listing confirms no a11y checker predates a burn
(S32), no mobile pass exists (S33), and `git tag` holds only `v0.4` — M2
has not silently fired.

**Soak clock (the point of a buffer day).** The `8093` session has run
uninterrupted since Nov 21 05:35 PT — ~24h without a restart, scanner
writing the whole time: healthz ok at 28.2s staleness, smoke's fresh-read
check recorded 19 listeners, trends archive at 674 full hours. Suite 57
green re-ran against this live state. Hygiene clean before and after this
commit. Smoke 29/29, home 200. Nothing was touched to make those numbers —
they are what a quiet day looks like, which is the only honest way to earn
a soak day.

**M2/G1 stay HELD, honestly**: re-checked this run — the suite turned 11
days old today (started Nov 11 with S11a; needs 14) and
`systemctl is-enabled vps-anatomy.service` still answers `not-found`
(enable awaits one interactive root session; no passwordless sudo here).
Earliest fire: Nov 25 — the same day the queue reaches S33, so the Nov 25
run carries a gate decision plus a slice, as noted yesterday.

**Gates**: hygiene clean; no backend/frontend changes — no restart, no
build (the tree proves it: one docs file changed); smoke 29/29; home 200;
suite 57 green; bundle-report within budget against the live server;
scanner fresh.

Queue head after this run: **S32** (Tue Nov 24 — scripted a11y check,
reads the token table from CSS, zero tokens in the output), then S33 +
the M2/G1 decision (Wed Nov 25), Thanksgiving buffer (Nov 26), G2 · v0.6
(Nov 27). Tomorrow (Mon Nov 23) is S31's calendar row — already done and
marked as such — so the Nov 23 run burns **S32 early**, holding the
surplus at exactly one row per the Nov 19/20/21 discipline.

## Run — Nov 23 (seventeenth run; burn S32 early, surplus kept at one row)

Queue head was **S32** (Tue Nov 24 — the scripted contrast check);
today's own calendar row (S31, Mon Nov 23) had been burned Nov 21 and
marked as such. Per the written plan the Nov 23 run burns S32 early,
holding the surplus at exactly one row. One slice shipped.

**S32** (`c7352f9`) is the S17a audit's method as code: a 75-pair WCAG
grid measured from the token table the BROWSER receives — the CSS asset
name live-read from the landing page, the same relative-luminance
formula and tint-over-panel compositing the manual audit used — with a
`--css` mode for server-less runs. Two honesty lessons inside the burn:
first, the `--css` mode initially disagreed with the live mode (25
phantom fails) because source tokens carry explanatory comments the
minified bundle drops — comment stripping added, both modes now agree
pair-for-pair; second, scripting the audit corrected the audit. The
manual prose claimed every text token was measured on `code-bg`, but
only `.kbd` paints that background and it always paints `text-bright` —
the four hypothetical faint/muted pairs (4.35–4.49) were noise, not
findings, and the grid was corrected to rendered reality. And the grid
found a pair the human audit NEVER measured: `--primary-bright` as text
on the primary tint (`.num-tag`, `.chip.port`, `.takeaway b`, the `.on`
toggle states) sat at **4.35:1 in dark — a real AA fail predating the
Nov 15 audit that survived every gate since**. The fix is exactly
S17a's: one token moves — dark `--primary-bright` #7C74F2 → #877FF3
(now 4.91 on the tint, 5.7–5.9 as links); light 5.11 and academic 5.19
passed unchanged and stand untouched. Enforcement: smoke grows one
check (29 → 30) that runs the audit against the served bundle every
run — until CI exists (S18a), smoke IS the every-run home.

**M2/G1 stay HELD, honestly**: re-checked this run — the suite is 12
days old (started Nov 11 with S11a; needs 14) and `systemctl is-enabled
vps-anatomy.service` still answers `not-found` (enable awaits one
interactive root session). Earliest fire: Nov 25 — the same day the
queue reaches S33, so that run carries a gate decision plus its row.

**Gates**: hygiene clean at both commits; frontend changed — built via
`npm run build`, deployed via `deploy-static`; no python touched, so no
uvicorn restart (the 8093 session has run uninterrupted since Nov 21,
healthz ok at 13.1s staleness, scanner writing); smoke 30/30 including
the new live-audit check; home 200; suite 57 green; bundle-report
within budget post-deploy (CSS gz 4.1 KB, first paint 98.7 KB).

Queue head after this run: **S33** (Wed Nov 25 — mobile layout pass,
375px) — which is also the earliest M2/G1 fire day. The Nov 24 calendar
row (S32) is already done, so tomorrow owes no burn and only the daily
push: either S33 burned early (the 19/20/21/23 pattern, surplus stays
one row) or a light audit stamp like Nov 22's — decided by the queue
state at run time, not by manufacturing busywork. Then Thanksgiving
buffer (Nov 26) and G2 · v0.6 (Nov 27).

## Run — Nov 24 (eighteenth run; burn S33 early, surplus held at one row — and a "flake" finally read)

Queue head was **S33** (Wed Nov 25 — mobile layout pass, 375px); today's
own calendar row (S32) had been burned Nov 23 and marked as such. Per the
Nov 23 note the choice — early burn vs audit stamp — was decided at run
time: **S33 is real frontend work that tomorrow's gate-decision day
shouldn't also carry**, so the 19/20/21/23 discipline applied: burn the
next row, hold the surplus at exactly one. One slice shipped
(**S33**, `9ad71d8`), plus a gate fixup (`3582f9c`, below), plus this
stamp. **No new rows marked EVIDENCED**: the pre-burn audit re-confirmed
Nov 22's finding — nothing covers a 375px pass; the stylesheet's only
mobile rules were a 3-rule 640px stub from Oct, which this pass completes
(the row stays SHIPPED, not EVIDENCED: a stub is not the slice).

- **S33** (`9ad71d8`) fixes two real failures found by
  reading the shipped code at phone width. (1) This site draws host facts
  into prose at RUNTIME — hero hostname, pill IP, `.kbd` chips, config
  paths — and the stylesheet had no word-breaking anywhere, so one
  unbroken token wider than the viewport pushes the whole page sideways;
  `overflow-wrap: anywhere` now guards exactly those slots, invisible on
  desktop by construction (a word breaks only when its box is too small).
  (2) The trend chart (828 units at 24h) and the three diagram SVGs
  (~1000 units) shrank to a third of designed size at 375px — 10px labels
  landing at ~3.5px; components now pass their natural width in via
  `--tw` (the number lives in the code that computes it, never duplicated
  in CSS), desktop keeps the old contract, phones get the designed pixel
  size inside horizontal scroll strips. The 640px block also gained its
  real pass: tighter gutters/padding, and tap targets lifted ~27–29px →
  ~33–36px (stated honestly — no 44px claim). No color pair moves: S32's
  live audit re-passes 75/75 unchanged. Smoke 30 → 31, grepping SERVED
  bytes: the minifier rewrites `max-width: 640px` into range syntax
  `(width<=640px)` — the S30 lesson (pin greps to shipped bytes) applied
  before it could bite this time.

**The Nov 19 "flake", read instead of re-run.** This morning's baseline
suite failed `test_median_of_successes_is_the_published_number` — the
exact test logged Nov 19 as a race that "passed on re-run twice". Root
cause in `3582f9c`: the test helper slept for real (`time.sleep` of
2.0/3.0/2.5 ms) while asserting absolute bounds `[2.0, 3.0]` on measured
time — sleeps only overshoot, so under load the SCHEDULER wrote the
test's bounds; a timing-design test was timing the process table. The fix
injects a fake clock advanced by the scripted delays (no real sleeps at
all), so the median equals its scripted value by construction: ten
consecutive green suite runs after, and the test now measures the design
decision its name claims. Same class as the Nov 21 smoke SIGPIPE bug: a
gate that fails and passes is not flaky, it is unread.

**M2/G1 stay HELD, honestly — re-checked this run**: `systemctl
is-enabled vps-anatomy.service` still answers `not-found` (enable awaits
one interactive root session; no passwordless sudo here), `git tag` holds
only `v0.4`, and the suite turns 13 days old today — day 14 is **tomorrow
(Nov 25), the scheduled decision day**. The train will not fire the gate
on its own: the systemd half needs one of the owner's interactive sessions,
and the tests-only downgrade (the Nov 15 note's alternative) is the owner's
call to make in the ledger. Earliest tag remains Nov 25.

**Soak clock**: the 8093 session is unbroken since Nov 21 05:35 PT —
~74h through today's two deploys, exactly the static-only case: no python
runtime touched (the fixup changes only `backend/tests/`, which the app
never imports), scanner writing throughout (healthz 16.2s at stamp time,
20 listeners, 721 full archived hours).

**Gates**: hygiene clean at all three commits; `npm run build` (tsc -b)
then `deploy-static`; smoke 30/30 baseline → 31/31 after S33 → 31/31
after the fixup; suite 57 green ten times; home 200; bundle-report within
budget (CSS gz 4.1 → 4.4 KB, first paint ~103 KB — inside every ceiling);
no restart (nothing that ships changed at runtime).

Queue head after this run: **the M2/G1 decision (Nov 25)** — no slice is
owed that day (S33's row is already done), so the Nov 25 run carries the
gate evaluation and a stamp, or burns **S18a** (Nov 30, GitHub Actions —
the first CI row, root-free) early if the decision lands quickly; decided
at run time, surplus stays one row, no manufactured busywork. Then
Thanksgiving buffer (Nov 26), G2 · v0.6 (Nov 27 — note: M2 must fire or
be explicitly held before v0.6, tags don't invert).


## Run — Nov 25 (nineteenth run; the gate decision — HELD honestly — and S18a burned early, first CI green)

Today's own calendar row (S33) had been burned Nov 24, so today's real
calendar item was the **M2/G1 decision** — the earliest fire date every run
since Nov 15 has been logging. The decision was evaluated against code and
the host, not against the ledger:

- **Tests half: TRUE as of today.** The suite was born Nov 11 (`7ad47a7`),
  so today is day 14 of 14. Re-ran today: 57 passed in 1.28s, deterministic
  since `3582f9c` (fake clock, no sleeps) — and the soak is honest: the two
  flake reports (Nov 19, Nov 21) were root-caused rather than re-run away.
- **systemd half: still false — and worse than false, it never started.**
  `systemctl is-enabled vps-anatomy.service` re-checked today: `not-found`.
  The unit has never been installed or enabled (no passwordless sudo; one
  interactive root session outstanding), so its two-week soak clock reads
  0d of 14 no matter what the calendar says. G1's literal terms — "2 weeks
  of systemd + tests holding" — cannot be true before ~Dec 9 even if root
  enables tomorrow.
- **The train did not fire itself.** The Nov 15 note's second path was
  "downgraded by the owner to 'tests-only soak' once the suite reaches 14
  days (Nov 25)", and the Nov 24 note assigned that call to the owner in the
  ledger. No such line exists in the tree; self-declaring one's own
  precondition met is the exact fake the rules forbid. **M2/G1 stay HELD.**
  The decision is now one line deep on the owner's side: record the
  tests-only downgrade and the next run tags `v0.5` the same day; or one
  root enable starts a real systemd soak whose honest clock runs 14 days
  from the enable (~Dec 9 tag).
- **G2 (Nov 27) depends on this call**: tags don't invert — v0.6 cannot
  rise before v0.5. Unless the owner's line lands first, the Nov 27 run holds
  G2 too, and says so.

Per the Nov 24 written plan — "burns S18a early if the decision lands
quickly; decided at run time" — the evaluation landed in one read (the
evidence is unambiguous), and the calendar owes no real slice Nov 26–29
(Thanksgiving buffer, the blocked gate, two more buffer days), so **S18a**
burned early (`1bfebb5`):

- **S18a**: GitHub Actions is live — two jobs, every push and PR. Backend:
  python 3.12, both requirements files, then one bare `python -m pytest` —
  the suite that never needed this server (S11a: in-memory SQLite,
  TestClient without lifespan) now proves itself on a clean machine that
  has never seen this deployment. Frontend: node 22, `npm ci`
  (lockfile-exact — an install that drifts is a build that lies), then
  `npm run build` = `tsc -b` then `vite build`: the typecheck IS the
  build, so CI can never pass on a bundle the repo can no longer produce.
  `permissions: contents: read`; concurrency cancels superseded pushes.
  Deliberately not here: the hygiene gate — that is S18b's row (Dec 1),
  one slice per slice — and anything touching the live host.
- **First-run proof**: run #1 on GitHub for `1bfebb5` concluded **success,
  both jobs** — backend `Test suite → success`, frontend
  `Typecheck + build → success` — read from the repo's public API this run
  (no token, no assumption). The 57 tests that took 14 days to soak on the
  host now take 1.3s on a stranger's machine, and agree.
- **The E2E checklist lands** as the Testing section promised:
  `docs/E2E-CHECKLIST.md` — seven sections of single-action/observable-
  answer boxes over what actually ships (first load, live-number honesty
  incl. sparkline gaps and stated probe gaps, the S30 theme contract incl.
  the side-tab clobber case, keyboard/landmarks, search-aware nav, S33 at
  375px, S31's wire bytes), naming no host, provider, or non-local port,
  and closing with the adoption rule for a future browser job: assert
  against served bytes, never the source file.

ROADMAP ticks S18a's row and points the Testing bullet at the checklist
that now exists.

**Soak clock**: the 8093 session is unbroken since Nov 21 05:35 PT — ~96h
at stamp time; healthz ok (last scan 16s prior), 17 listeners recorded,
736 trend hours archived (721 full at smoke time).

**Gates**: hygiene clean at both commits; the run touched no runtime code
(workflow YAML, two docs files, ROADMAP, ledger) — verified before commit
rather than hoped for: YAML parses to exactly the intended jobs/steps,
`npm run build` green on this tree with unchanged asset hashes, suite 57.
No restart, no redeploy needed; smoke 31/31; home 200; CI itself is the
newest gate and it is green.

Queue head after this run: **everything through Nov 30 is burned or in
flight** — the train sits five calendar rows ahead, but only because the
interim rows are buffers and one gate that waits on a human, not on work.
Next real slice: **S18b** (Dec 1 — hygiene into CI; with `ci.yml` existing
it is a small honest diff, not a ceremony). Next run (Sat Nov 26,
Thanksgiving buffer): daily push = soak-and-audit stamp; re-check
`systemctl` + `git tag` against the host, watch the ledger for the owner's
M2/G1 line — if it is there, `v0.5` gets tagged and pushed that same run;
no manufactured busywork.

## Run — Nov 26 (twentieth run; Thanksgiving buffer — the soak-and-audit stamp, exactly as planned, no burn)

The calendar's row for today is "Thanksgiving — buffer", and the Nov 25
plan named the day's real work: a stamp that re-proves the stamped burns
against code, re-checks the two host facts the held gate rests on, and
waits honestly. Executed as written; **the daily push is this stamp and
nothing invented**.

- **M2/G1: still HELD, and the wait is still owner-shaped.** `git log`
  since `ad5559d` is empty (local main == origin/main at run start), so
  the tests-only downgrade line does not exist in the tree; self-declaring
  a precondition met remains forbidden. Host re-check, not memory:
  `systemctl is-enabled` still answers **not-found** (unit inactive) — the
  systemd half reads 0d of 14, and the honest tag list is still **v0.4
  only**, so `v0.5` was NOT pushed today. Suite clock: born Nov 11, day 15
  of 14 — 57 green in 0.96s against the live tree, re-run this morning.
  Earliest honest v0.5 under G1's literal terms stays ~Dec 9 (root enable
  + 14 real soak days); with a downgrade line it is next-day. **G2
  (tomorrow, Nov 27) inherits the hold**: tags don't invert, so unless the
  line lands before that run, Nov 27 stamps the hold and ships no v0.6.
- **Audit re-proved every stamped burn against code, not ledger**: S18a —
  `.github/workflows/ci.yml` parses to exactly the two recorded jobs
  (`backend`, `frontend`) and the recorded steps, and GitHub's public API
  shows both jobs **success on current HEAD** (`ad5559d`), so CI covers
  every commit since including the CI commit itself; `docs/E2E-CHECKLIST.md`
  on disk; S31 — `GZipMiddleware` live in `backend/main.py` and
  `bundle-report.sh` present; S32 — `contrast-check.py` present and its
  live audit still passing as smoke's check 30; S33 — the mobile pass
  still holds on served bytes (smoke pins the minifier range syntax);
  S30/S29 — `theme=` in `useTheme.ts`, prev/next in `Lessons.tsx`, the
  `--tw`/word-break guards in the stylesheet (6 hits). **No new EVIDENCED
  rows**: nothing shipped ahead of its stamp, table-vs-log drift clean.
- **Soak clock recorded honestly**: the 8093 session is unbroken since
  Nov 21 05:35 PT — ~120h at stamp time; healthz ok (last scan 18.5s
  prior), 16 listeners recorded this pass, 760 trend hours archived (up
  24 vs yesterday — the daily rollup folded a clean day; archive max is
  the last closed hour, the open hour served fresh from raw by design),
  357 change events, scanner cadence steady in the tmux log.
- **Gates**: hygiene clean before and after; suite 57; smoke 31/31; home
  200; no runtime code touched (this is a docs commit) — no build, no
  restart; the serving session is the same untouched one the stamp
  measures.

Queue head: **through Nov 30 burned**, five rows ahead of today, the lead
composed entirely of buffers and the one human-blocked gate. Next real
slice: **S18b** (Dec 1 — hygiene into CI). Next run (Fri Nov 27, G2 row):
re-check `systemctl` + `git tag` + the ledger for the owner's line — if the
downgrade landed, tag `v0.5`, then judge v0.6 against G2's own terms the
same run; if not, stamp the hold again, no manufactured work.

## Run — Nov 27 (twenty-first run; G2 day — the stub ships, the tag holds, and both facts are stated in the same file)

Today's calendar row was "**G2 · tag v0.6 (Depth complete)** + release notes
stub", and the row splits cleanly: a gate the host decides, and a document
the train can actually write. Executed exactly that way.

- **G2 tag: HELD, per the Nov 26 plan, re-checked not remembered.** The
  owner's tests-only downgrade line still does not exist in the tree —
  every "owner/downgrade" grep hit is a note *awaiting* the decision, and
  zero commits landed since `c71765f`; `systemctl is-enabled` still answers
  **not-found** (the systemd half reads 0d of 14, unchanged); `git tag`
  still lists **v0.4 only**. Tags don't invert — v0.6 cannot rise before
  v0.5 — so no tag was pushed today, and the suite clock (day 16 of 14,
  57 green re-run this morning) changes nothing about the half that never
  started. The hold is the plan executing, not the train stalling on itself.
- **The ungated half shipped**: `docs/RELEASE-NOTES.md` (`359c6c1`) — the
  Depth milestone's words, written down *before* any tag can carry them.
  The file leads with the only honest status line (one tag exists: v0.4),
  walks what Depth delivered with every claim pointing at a burned, hashed
  slice, states the v0.5 hold in terms of the clock that gates it (owner's
  recorded decision, or 14 real days after an enable), and says out loud
  that v0.6 waits on v0.5 as a property of git, not a preference. It
  credits CI to the Bar milestone where it belongs and claims no release
  the host cannot show. README points at the notes; ROADMAP's Nov 27 row
  is ticked stub-shipped/tag-HELD in one edit. When v0.5 finally fires,
  the v0.6 release body is already drafted.
- **Audit: zero drift.** `git diff c71765f..HEAD` across backend,
  frontend, scripts, and `.github` is empty — no runtime code has moved
  since yesterday's full audit, so the spot-proves below are confirmations,
  not first reads: ci.yml, E2E checklist, contrast-check.py,
  bundle-report.sh all on disk; GZipMiddleware still in `main.py`; the
  theme contract still in `useTheme.ts`. **No new EVIDENCED rows** —
  nothing shipped ahead of its stamp; the table now matches the log
  (the G2 row was missing from the table until today and is added in this
  stamp).
- **Soak clock recorded honestly**: 8093 unbroken since Nov 21 05:35 PT —
  ~144h at stamp time; healthz ok (last scan 0.3s prior), 18 listeners
  recorded this pass, 784 trend hours archived (exactly +24 vs yesterday —
  the daily rollup folded another clean day), 388 change events (+31).

**Gates**: hygiene clean before and after both commits; suite 57; smoke
31/31; home 200. Docs-only run — no build, no restart; the serving session
is the same untouched one the stamp measures.

Queue head: **through Nov 30 burned**, and today's row closed as far as the
host allows. Next real slice: **S18b** (Dec 1 — hygiene into CI). Next runs
(Nov 28–29, buffer): soak-and-audit stamps; keep watching for the owner's
M2/G1 line — the run that sees it tags `v0.5` the same morning, then judges
v0.6 against G2's own terms with the release body already drafted.

## Run — Nov 28 (twenty-second run; buffer day — the quiet stamp, nothing invented)

Today's calendar row is "Sat Nov 28 – Sun Nov 29 | buffer" and the queue
head (burned through Nov 30) sits three rows ahead of the date. The day's
push is this stamp, and every word in it is a read executed today, not a
copy of yesterday's:

- **M2/G1: HELD, re-checked against the host.** The tree is unchanged since
  yesterday's `45644fa` — zero commits, `git diff 45644fa..HEAD` across
  backend/frontend/scripts/.github empty — so the Nov 27 audit remains the
  live audit. Still no owner line: every grep hit for the downgrade is a
  note *awaiting* the decision (including the quoted future wording), and
  no recorded decision exists in any tracked file. `systemctl is-enabled`
  still answers **not-found** — the systemd half reads 0d of 14, unchanged
  for 17 days of calendar. `git tag` still lists **v0.4 only**. The suite
  half is day 17 of 14 (57 green re-run today against the live tree, 1.9s).
  Consequence unchanged: no v0.5, and no v0.6 either — tags don't invert.
- **No new EVIDENCED rows.** Table vs git-log agreement re-checked: every
  stamped row has its hash on disk, and nothing shipped ahead of its
  stamp because nothing shipped at all since yesterday.
- **Soak clock recorded honestly**: 8093 unbroken since Nov 21 05:35 PT —
  ~168h at stamp time; healthz ok (last scan 18.4s prior), 18 listeners on
  the latest pass, 808 trend hours (+24 exactly vs yesterday — the daily
  rollup folded another clean day; archive max is the last closed hour by
  design), 404 change events (+16).
- **CI still covering HEAD**: the repo's public API shows both jobs
  **success** on `45644fa` and on every commit since S18a was born, so the
  green base S18b (Dec 1, hygiene into CI) stands on is verified, not
  assumed.

**Gates**: hygiene clean before and after this commit; suite 57; smoke
31/31; home 200. Docs-only run — no build, no restart; the serving session
is the same untouched one the stamp measures.

Queue head: **through Nov 30 burned**; today's buffer row stamped. Next
real slice: **S18b** (Dec 1 — hygiene gate into CI). Tomorrow (Nov 29,
second buffer row): one more quiet stamp — same three reads (the line, the
unit, the tag). If the owner's line is there, that run tags `v0.5` the same
morning and judges v0.6 against G2's own terms with the release body
already drafted in `docs/RELEASE-NOTES.md`.

## Run — Nov 29 (twenty-third run; last buffer stamp — the quiet read that closes the window)

Today's calendar row is the second half of "Sat Nov 28 – Sun Nov 29 | buffer" and the
queue head (burned through Nov 30) still sits ahead of the date. Nothing real is owed
today, so the day's push is this stamp — the three reads the plan kept promising,
executed again against the host, not copied from yesterday:

- **M2/G1: HELD, re-read today.** Zero commits since yesterday's `b65fad9` and
  `git diff 45644fa..HEAD` across backend/frontend/scripts/.github still empty, so the
  Nov 26 full audit remains the live audit. Still no owner line: every grep hit for the
  downgrade remains a note *awaiting* the decision (the one quoted future wording is
  still wording, not a record), and no recorded decision exists in any tracked file.
  `systemctl is-enabled` still answers **not-found** — the systemd half reads 0d of 14,
  now on calendar day 18. `git tag` still lists **v0.4 only**. The suite half is day 18
  of 14 (57 green re-run today against the live tree, 1.07s). Consequence unchanged:
  no v0.5, and no v0.6 either — tags don't invert. One human line from firing it.
- **No new EVIDENCED rows.** Nothing shipped ahead of its stamp because nothing shipped
  at all since yesterday; table vs git-log agreement re-checked, every stamped row still
  has its hash on disk.
- **Soak clock recorded honestly**: 8093 unbroken since Nov 21 05:35 PT — ~192h at stamp
  time, the full week held; healthz ok (last scan 25.4s prior), 18 listeners on the
  latest pass, 832 trend hours (+24 exactly vs yesterday — the daily rollup folded
  another clean day), 406 change events (+2 — a genuinely quiet weekend, and the ledger
  says so rather than dressing it up).
- **CI still covering HEAD**: the repo's public API shows both jobs **success** on
  `b65fad9`, so the base S18b (Dec 1, hygiene into CI) stands on is measured, not
  assumed — CI now covers every commit including the stamps themselves.

**Gates**: hygiene clean before and after this commit; suite 57; smoke 31/31; home 200.
Docs-only run — no build, no restart; the serving session is the same untouched one the
stamp measures.

Queue head: **through Nov 30 burned**; the Nov 28–29 buffer window is now closed in the
ledger. Next real slice: **S18b** (Dec 1 — hygiene gate into CI). Tomorrow (Nov 30): the
calendar row S18a is already burned early, so a light run — an audit-and-watch stamp,
same three reads. The run that finds the owner's line tags `v0.5` the same morning and
judges v0.6 against G2's own terms with the release body already drafted in
`docs/RELEASE-NOTES.md`.

## Run — Nov 30 (twenty-fourth run; light run that burned one — S18b lands early and proves itself)

Today's calendar row (Mon Nov 30, S18a) has been burned early since Nov 25, so the queue
stood exactly at the date: a light run by plan — one real slice, no surplus. It burned
**S18b** (Dec 1 row, `d7ab203`): the hygiene job joins CI as the first job of the
workflow — plain checkout plus `bash scripts/hygiene.sh`, the same file
`daily-train.sh` runs on the live host, so gate and guard are one script and cannot
drift. The slice is proven the way a CI slice can only be proven: after the push,
GitHub ran **all three jobs — hygiene, backend, frontend — success on `d7ab203`
itself**. The gate now fails a bad push on GitHub even if it slips a local staging
check. ROADMAP ticks the Dec 1 row (burned Nov 30, early); the table gains the S18b row.

- **The three reads, executed again against the host.** The owner's tests-only downgrade
  line is still absent from the tree (every grep hit remains wording *awaiting* the
  decision — none records it); `systemctl is-enabled` still answers **not-found**, so the
  systemd half reads **0d of 14** while the suite clock stands at day 19 of 14 (57 green
  re-run today, 1.30s); `git tag` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD behind
  it, tags don't invert, still one human line from firing.
- **No new EVIDENCED rows.** Nothing else shipped ahead of its stamp; table vs git-log
  agreement re-checked. Zero runtime drift before today's burn: `git diff 1bfebb5..HEAD`
  across backend/frontend/scripts/.github was empty, so the Nov 26 full audit remains
  the live audit — and today's own diff inside those paths is exactly S18b, nothing more.
- **Soak clock recorded honestly**: 8093 unbroken since Nov 21 05:35 PT — ~216h at stamp
  time; healthz ok with the scanner cadence healthy (last scan 20.3s prior); 22 listeners
  on the latest pass (18 at yesterday's stamp — the host opened four sockets, count only,
  no inventory here); 856 trend hours (+24 exactly vs yesterday — the rollup folded
  another clean day); 408 change events (+2, another quiet day stated as such).

**Gates**: hygiene clean at both commits (before staging and after); suite 57 green;
smoke 31/31; home 200. No backend or frontend code touched by S18b — no build, no
restart; the serving session is the same untouched one the stamp measures.

Queue head: **through Dec 1 burned**, one row ahead of the date again. Next real slice:
**S18c** (Dec 2 — CI green + status badge in README). Tomorrow (Dec 1) is S18b's own
calendar date and already burned, so: light run; if CI is green on HEAD (it is, three
jobs, since this morning's push) the badge row itself is a two-line README change whose
honesty the ledger has just measured — candidate to burn early, judged against the tree
that morning, not against this sentence. The run that finds the owner's line still tags
`v0.5` the same morning and judges v0.6 against G2's own drafted terms.

## Run — Dec 1 (twenty-fifth run; light run that burned one — S18c lands early on a measured premise)

Today's calendar row (Tue Dec 1, S18b) has been burned early since Nov 30, so the queue
stood one row ahead again: a light run by yesterday's own plan — the sentence written on
Nov 30 named S18c as the early-burn candidate "judged against the tree that morning, not
against this sentence." Judged, then burned: **S18c** (Dec 2 row, `f687cc2`), the CI status
badge under the README title. The slice's premise is "CI green," so the green was measured
before the badge was written — GitHub's check-run API shows **hygiene, backend, frontend
all success on HEAD `d350c29`**, and the badge URL itself was fetched before staging: HTTP
200 rendering "CI - passing." A two-line README change whose every claim is a fetched fact.
ROADMAP ticks the Dec 2 row (burned Dec 1, early); the table gains the S18c row with the
proof attached.

- **The three reads, executed again against the host.** The owner's tests-only downgrade
  line is still absent from the tree (every grep hit remains wording *awaiting* the
  decision — none records it); `systemctl is-enabled` still answers **not-found**, so the
  systemd half reads **0d of 14** while the suite clock stands at day 20 of 14 (57 green
  re-run today, 1.10s); `git tag` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD behind
  it, tags don't invert, still one human line from firing.
- **No new EVIDENCED rows beyond the burn itself.** S18c was stamped today, not ahead of a
  stamp; nothing else shipped ahead of its stamp. Table vs git-log agreement re-checked.
  Zero runtime drift: `git diff d350c29..HEAD` across backend/frontend/scripts/.github is
  empty before today's two-line README commit and untouched by it — the Nov 26 full audit
  remains the live audit.
- **Soak clock recorded honestly**: 8093 unbroken since Nov 21 05:35 PT — ~240h at stamp
  time; healthz ok with the scanner cadence healthy (last scan 13.0s prior); 22 listeners
  on the latest pass (+0 vs yesterday — count only, no inventory here); 880 trend hours
  (+24 exactly vs yesterday — the rollup folded another clean day); 412 change events
  (+4, another quiet day stated as such).

**Gates**: hygiene clean before and after the commit; suite 57 green; smoke 31/31; home
200. README and docs only — no build, no restart; the serving session is the same
untouched one the stamp measures.

Queue head: **through Dec 2 burned**, one row ahead of the date. Next real slice: **S19a**
(Dec 3 — README screenshots, VPS / Light / Academic). Tomorrow (Dec 2) is S18c's own
calendar date and already burned, so: light run — same three reads, and judge S19a against
the tree that morning: screenshots are real captures, not placeholders, so it burns only
if the capture path is honest to run without inventing anything. The run that finds the
owner's line still tags `v0.5` the same morning and judges v0.6 against G2's own drafted
terms.

## Run — Dec 2 (twenty-sixth run; light stamp — the queue sits one row ahead and the tree says so)

Today's calendar row (Wed Dec 2, S18c) was burned early on Dec 1 (`f687cc2`), so the queue
stands one row ahead of the date: a light run by the Dec 1 plan written for exactly this
morning — the three reads, the soak, and the morning judgment on S19a, no surplus and no
invention. The badge itself was re-proven rather than inherited: GitHub's check-run API on
the current HEAD shows **hygiene, backend, frontend all success**, so the green the README
claims is still the green that exists.

- **The three reads, executed against the host.** The owner's tests-only downgrade line is
  still absent — every grep hit remains wording *awaiting* the decision, none records it;
  the unit still answers **not-found** (`is-enabled`, exit 4), so the systemd half reads
  **0d of 14** while the suite clock stands at **day 21 of 14** (57 green re-run today,
  1.20s); `git tag` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD behind it, tags don't
  invert, still one human line from firing.
- **No new EVIDENCED rows.** Nothing shipped ahead of its stamp since Dec 1; table vs
  git-log agreement re-checked. Zero runtime drift: `git diff 862e72b` across
  backend/frontend/scripts/.github is empty and the tree was clean at fetch — the Nov 26
  full audit remains the live audit, and local main matched origin/main before the run.
- **Soak clock recorded honestly**: 8093 unbroken since Nov 21 05:35 PT — ~264h at stamp
  time; healthz ok with the scanner cadence healthy (last scan 2.0s prior); 18 listeners
  on the latest pass (**−4 vs yesterday** — a real move in the count, stated as a count
  only, no inventory); 904 trend hours (+24 exactly vs yesterday — the rollup folded
  another clean day); 414 change events (+2, a quiet day stated as such).
- **S19a judged against this morning's tree, as promised** (Dec 3 — README screenshots of
  VPS / Light / Academic). The capture machinery is genuinely on the host and was verified
  present; what is *not* yet honest is the target. A screenshot of the live dashboard
  paints real port numbers, service names, and resident processes into a PNG — the exact
  service inventory the standing rule keeps out of git permanently, and which hygiene.sh,
  grepping text, cannot see inside an image. The slice burns only against captures of an
  isolated demo instance rendering synthetic data — real pixels, not placeholders, of a
  machine that is not this one. Tomorrow's run builds that path first if it burns at all;
  forcing the live-host version would be the one way this artifact could leak itself.

**Gates**: hygiene clean before and after the commit; suite 57 green; smoke 31/31; home
200. Docs only — no build, no restart; the serving session is the same untouched one the
stamp measures.

Queue head: **through Dec 2 burned**, one row ahead of the date. Next real slice: **S19a**
(Dec 3) under the isolation requirement above, with **S19b** (Dec 4, install.sh) behind it
— the queue's own rule: R4 lands by Dec 18, and the runway holds without another early
burn. The run that finds the owner's line tags `v0.5` the same morning and judges v0.6
against G2's own drafted terms.

## Run — Dec 3 (twenty-seventh run; the queue meets the date — S19a burns today, and the isolation promise is built before it is broken)

Today's calendar row (Thu Dec 3, S19a — README screenshots of VPS / Light / Academic)
arrived with a written precondition from the Dec 2 stamp: captures burn only against an
isolated demo instance rendering synthetic data. Today's run built that path first, inside
the slice itself, and then let the slice use it — `0e797a9` carries the capture script, the
three PNGs, and the README section as one genuine change: no runtime source moved, so the
serving app, the bundle, and the soak clock are all untouched by design.

- **What the isolation actually means in code** (`scripts/capture-demo-screenshots.py`):
  a scratch CWD gives the app its own SQLite (the DB path is CWD-relative), the real
  frontend build is mounted by symlink so the pixels are real renders of the real bundle,
  and the host scanner is patched to an idle coroutine **before** the lifespan starts — the
  demo instance is structurally incapable of scanning the machine under it. The synthetic
  world matches the S26 examples already published in the API: `anatomy-demo`, textbook
  listeners on standard ports, generic residents, eight days of hourly raw scans plus
  thirty-five archived hours so every period toggle draws. The promise fails loud: before
  any PNG lands, the demo API must return only synthetic ports and residents, and each
  rendered page's text must name `anatomy-demo` while containing no host name, no serving
  port, and no non-loopback IP. The three captures passed those assertions and re-passed
  them on the tripwire's first live run.
- **The three reads, executed against the host.** The owner's tests-only downgrade line is
  still absent — every grep hit remains wording *awaiting* the decision, none records it;
  the unit still answers **not-found** (`is-enabled`, exit 4), so the systemd half reads
  **0d of 14** while the suite clock stands at **day 22 of 14** (57 green re-run today,
  1.16s); `git tag` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD behind it, still one
  human line from firing.
- **S19a is the new EVIDENCED row**: shipped as `0e797a9`, proven in the tree it touches —
  committed script, committed captures, committed README embeds. No other table-vs-code
  deltas: nothing else shipped ahead of its stamp.
- **Soak clock recorded honestly**: 8093 unbroken since Nov 21 05:35 PT — ~288h at stamp
  time; healthz ok with the scanner cadence healthy (last scan 8.7s prior); 16 listeners
  on the latest pass (**−2 vs yesterday** — a count, stated as a count, no inventory);
  952 trend hours (**+48 vs yesterday, not +24** — the retention log shows two archive
  passes landed inside the stamp window; `hour` is the table's primary key, so the extra
  rows are genuinely new distinct hours, not duplicates); 422 change events (+8 — and
  partly today's own doing: the demo instance's ephemeral loopback listener was visible to
  the host scanner while it served, started a row, then stopped one; stated as a count,
  no inventory, the same way every other row is kept).
- **Badge honesty caveat, recorded where it belongs.** GitHub's check-run API could not be
  reached from this session (the remote here is SSH-only; no API credential in hand). The
  README badge was last re-proven green on the Dec 2 HEAD; whether it is green on
  `0e797a9` is an open read for tomorrow, and the stamp says so instead of inheriting the
  color.

**Gates**: hygiene clean before and after both commits of this run; suite 57 green; smoke
31/31; home 200. No backend or frontend source changed — no restart, no build; the serving
session is the same untouched one the stamp measures.

Queue head: **through Dec 3 burned — the queue now sits exactly on the date.** Next real
slice: **S19b** (Dec 4, `install.sh` one-command quickstart); **S19c** (Dec 5) verifies it
on a clean venv and depends on it, so no early double-burn. Tomorrow's run re-proves the
badge against the day's HEADs via the check-run API wherever its credentials live, and
the run that finds the owner's line tags `v0.5` the same morning.

## Run — Dec 4 (twenty-eighth run; the date is met and the installer learns the quickest from failing on its own host)

Today's calendar row (Fri Dec 4, S19b — `install.sh` one-command quickstart) burned on date
as `d89183b`, and it is the rare slice whose commit message records a first-run failure. The
live test — fresh clone at the commit, `./install.sh` executed end to end — died in step one
on this machine: `python3 -m venv` cannot run here (no ensurepip; `python3-venv` is not
installed). The repo had never noticed because production itself runs the *system* interpreter
through the launcher. An installer that only works on hypothetical machines is marketing, so
the slice was rewritten around what that failure taught: try the clean venv; where the venv
machinery is absent but the interpreter already carries the app's dependencies — this host's
exact shape — say so plainly and fall back; never sudo, never write outside the repo directory
except the npm cache. A half-written `.venv` left by a failed run is removed on sight rather
than trusted. Then the whole promise was re-run and honoured: fresh clone → `./install.sh` →
boot on its own scratch port → **smoke 31/31 as a day-zero install** (the archive check passed
because the retention job folds the installer's first hour on its own) → teardown.

- **Badge read, the Dec 3 promise kept.** GitHub's check-run API (public repo, no credential
  needed — which is how the open read gets done from an SSH-only session) shows **hygiene,
  backend, frontend all success** on the pre-run HEAD `415b7a3`. The README's green is current
  again, not inherited; this run's pushed HEADs re-prove or fail to re-prove their own color.
- **The three reads, executed against the host.** The owner's tests-only downgrade line is
  still absent — every grep hit remains wording *awaiting* the decision, none records it;
  `systemctl is-enabled` still answers **not-found** (exit 4), so the systemd half reads
  **0d of 14** while the suite clock stands at **day 23 of 14** (57 green re-run today);
  `git tag` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD behind it, still one human line
  from firing.
- **New EVIDENCED rows:** none beyond today's burn. The table was corrected to carry S19a as
  a row (it had only ever existed in the Dec 3 prose), so the ledger's table and prose agree
  through Dec 4.
- **No runtime drift, by design.** No backend or frontend source moved — the `npm run build`
  re-run during the gate reproduced byte-identical bundle hashes, and the serving session is
  the same untouched one the stamp measures: 8093 unbroken since Nov 21 05:35 PT, **~312h**.
- **Soak clock recorded honestly**: healthz ok, scanner cadence healthy (last scan 9.5s
  prior); 19 listeners (**+3 vs yesterday** — a count, no inventory, and part of it is today's
  own test instance's ephemeral loopback listener appearing and vanishing under the host's
  real scanner, the same honest footnote the Dec 3 run carried); 952 trend hours (**+0 vs
  yesterday** — no fold landed inside this stamp window; the double fold of Dec 3 already
  archived through the hour, next fold lands on its own schedule); 449 change events (+27 —
  again partly the test instance's own listener churn, stated as a count).

**Gates**: hygiene clean at the slice commit and re-run at this stamp; suite 57 green; smoke
31/31 against the day-zero install *and* 31/31 against the live host; home 200. No restart, no
deploy — the only port this run touched was a scratch one, already closed.

Queue head: **through Dec 4 burned — on the date again.** Next: **S19c** (Dec 5, light —
quickstart verified on a clean venv). One honest wrinkle already found and flagged: a "clean
venv" verification needs the venv machinery, which this host lacks (same root-shaped gap as
the S10a unit line). Tomorrow's run tries the available routes — a user-level toolchain if
one exists without sudo, else verifies every path the fallback covers and records the venv
half as root-pending rather than claiming a check it did not run. Either way S19c burns with
whatever is true. The run that finds the owner's line tags `v0.5` the same morning.

## Run — Dec 5 (twenty-ninth run; the clean venv stopped being hypothetical by meeting a tool that was already on the box)

Today's calendar row (Sat Dec 5, light — S19c: quickstart verified on a clean venv) burned
on date as `9975f98`. Yesterday's plan was one sentence: *try the available routes — a
user-level toolchain if one exists without sudo, else record the venv half as root-pending.*
The route exists. `uv` lives in the user's home on this host — no sudo, no root, nothing
apt-shaped — and it builds a real virtualenv without the python3-venv machinery the box has
never had. So S19c did not file the venv half as pending; it closed it. The installer now
knows the order of preference: standard `python3 -m venv` first; where its machinery is
missing, build the same clean `.venv` with `uv venv --seed` (seeded so pip is inside and the
venv behaves exactly like a standard-built one, which also keeps the broken-venv detector
honest); system-python only when no venv path exists at all. A fallback should be the last
resort, not the habit.

- **The verification, executed as promised.** Fresh clone at `9975f98` in a scratch directory
  → `./install.sh`: the stdlib path failed exactly as predicted (no ensurepip), the uv branch
  fired and said so plainly, 25 packages landed inside the venv, and the frontend built from
  source. Isolation was asserted, not assumed: all four app dependencies resolve from inside
  the venv's own site-packages and **no system site- or dist-packages path appears on the
  venv's `sys.path` at all** (the stdlib paths it shares are by design; the third-party ones
  are the isolation question, and they answered). Boot from that venv on a scratch loopback
  port answered healthz in 2s — `/proc/<pid>/cmdline` confirms the running interpreter was the
  venv's — and **smoke passed 31/31 as a day-zero clean-venv install** before teardown closed
  the port. Idempotency re-run: the existing `.venv` was reused in place (same inode), not
  rebuilt, not misdetected as broken.
- **The three reads, executed against the host.** The owner's tests-only downgrade line is
  still absent — every grep hit remains wording *awaiting* the decision, none records it;
  `systemctl is-enabled` still answers **not-found** (exit 4), so the systemd half reads
  **0d of 14** while the suite clock stands at **day 24 of 14** (57 green re-run today,
  1.07s); `git tag` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD behind it, still one
  human line from firing.
- **Badge read.** GitHub's check-run API shows hygiene, backend, frontend **all success** on
  the pre-run HEAD `aed567f`, so the README's green was current going in; this run's pushed
  HEAD `9975f98` was still queued at stamp time — its own color is the next run's read, not an
  inherited claim.
- **New EVIDENCED rows:** none beyond today's burn — S19c enters the table with its proof.
- **No runtime drift, by design.** Only `install.sh` moved; it is not served code — the
  backend never imports it. No restart, no build; the serving session stays the one the soak
  measures: 8093 unbroken since Nov 21 05:35 PT, **~336h**.
- **Soak clock recorded honestly**: healthz ok (last scan 19.0s prior); 19 listeners
  (**±0 vs yesterday** — a count, no inventory); 976 trend hours (**+24** — one retention
  fold landed inside the window; primary-key hours, stated not smoothed); 453 change events
  (**+4** — quiet-day range, and part of it is today's own day-zero test instance's ephemeral
  loopback listener appearing and vanishing under the host's real scanner, the same honest
  footnote the last two runs carried).

**Gates**: hygiene clean on the staged slice and re-run at this stamp; suite 57 green; smoke
31/31 against the day-zero clean-venv install *and* 31/31 against the live host; home 200.
The only port this run touched was a scratch one, already closed.

Queue head: **through Dec 5 burned — on the date.** Tomorrow (Sun Dec 6) is a buffer row.
Next real slice: **S20a** (Dec 7, CHANGELOG.md from commit history), with **S20b** (Dec 8,
tag v0.7) behind it — v0.7's gate needs checking against the HELD v0.5/v0.6 chain on that
morning, since tags don't invert. The run that finds the owner's line tags `v0.5` the same
morning.

## Run — Dec 6 (thirtieth run; the buffer row burned tomorrow's slice by writing the log's own index, and the index caught a lie in its first draft)

Today's calendar row (Sun Dec 6) is a buffer, but the run did not spend itself on
bookkeeping alone: **S20a (Dec 7, CHANGELOG.md from commit history) burned one day early**
as `ac35fbd` — the train's standing surplus of exactly one row, exercised the way November
exercised it (S29 through S18c all burned early). The slice is genuinely new surface: the
repo had no changelog in 96 commits, and this one was written from `git log`, not from the
ledger — which is the only way a changelog keeps its purpose.

- **The slice's honest proof is a bug it caught in itself.** Before committing, every cited
  short hash was resolved against real history. One did not exist: the first draft's
  systemd-unit line carried an invented hash. Corrected to the true burn (`f6a539f`) before
  commit — the verification ran, not just the claim. All 55 cited hashes resolve; spot-reads
  confirm the prose matches each commit's subject.
- **Public-artifact discipline on its own terms:** no host, port, address, or name appears;
  held tags are stated on the changelog's face (v0.5/v0.6 wait on the owner's recorded
  decision, so the file reads the same as `git tag` does). Hygiene clean on the staged tree.
- **The three reads, executed against the host.** The owner's tests-only downgrade line is
  still absent — every grep hit remains wording *awaiting* the decision, none records it;
  `systemctl is-enabled` still answers **not-found** (exit 4), so the systemd half reads
  **0d of 14** while the suite clock stands at **day 25 of 14** (57 green re-run today,
  1.02s); `git tag` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD, v0.7 therefore
  unfireable behind them: tags don't invert, so tomorrow's S20b row is a gate read, not a
  tag, unless the owner's line lands first.
- **Badge read — Dec 5's open item closed.** GitHub's check-run API shows hygiene, backend,
  frontend **all success** on the pre-run HEAD `7331e5a`, so the README's green is current
  going in; today's pushed HEAD's own color is, per the standing rule, the next run's read.
- **New EVIDENCED rows:** S20a enters the table with its proof; no other row moved (nothing
  shipped ahead of its stamp beyond today's sanctioned early burn).
- **No runtime drift, by design.** Only `CHANGELOG.md`, `ROADMAP.md`, and this ledger move —
  the backend never imports any of them. No restart, no build; the serving session stays the
  one the soak measures: 8093 unbroken since Nov 21 05:35 PT, **~360h**.
- **Soak clock recorded honestly**: healthz ok (last scan 27.1s prior); 19 listeners
  (**±0 vs yesterday** — a count, no inventory; and this run touched no port at all, so no
  test churn hides inside it); 1000 trend hours (**+24** — one retention fold landed inside
  the window; primary-key hours, stated not smoothed); 455 change events (**+2** — a genuinely
  quiet Sunday, stated as such).

**Gates**: hygiene clean on the staged slice and re-run at this stamp; suite 57 green; smoke
31/31 against the live host; home 200. Docs-only run — no build, no restart, no scratch port.

Queue head: **through Dec 7 burned — one day ahead, the sanctioned surplus.** Tomorrow
(Mon Dec 7): S20b (Dec 8, tag v0.7) is judged against the host, not the calendar — with v0.5
and v0.6 still HELD the honest outcome is v0.7 held too, recorded the same way, while S34
(Dec 9, today-vs-yesterday medians) becomes the early-burn candidate judged against that
morning's tree. The run that finds the owner's line tags `v0.5` the same morning.


## Run — Dec 7 (thirty-first run; the first backend change in sixteen days, and the soak clock ended at ~384h because the day's work honestly asked for the restart)

Yesterday's plan had two moves for this morning, and both were made against the host,
not the calendar: **S20b judged** and **S34 burned early** as the sanctioned surplus
(the Dec 8 row it stands behind is a *hold*, not work the train can do — the queue
advances by the next real slice, and the held row stays open until the owner speaks).

- **S34 (`a03b45d`) — signal flow gains day over day.** `/api/latency/daily` folds the
  probe record into one median per **whole UTC calendar date** (the same clock the trend
  archive keeps; `days=2` is exactly today + yesterday, never a rolling 48h splitting a
  third date), and the Signal Flow page renders both days plus a delta row. The
  gap-not-zero contract survives the fold: a day that probed and answered nothing reads
  `median: null` with its counts intact; days with no rows are absent, not zero-filled;
  every no-data branch on the page states what it is. Four new tests (date separation,
  window edge, gap-not-zero, scan/port dedupe) take the suite **57 → 61**. Live read
  after deploy: today folded ~24k probe rows, yesterday ~43k — medians **0.055 vs
  0.054 ms**, a flat day, stated as one.
- **The restart was honest, and it cost the soak clock.** The pre-restart curl served
  the SPA fallback — proof the route wasn't live — so uvicorn restarted at **05:35:18
  PT** via launch-8093.sh in the rebuilt `8093` session. The unbroken run since
  Nov 21 05:35 PT reached **~384h (16 days)** and ends today *because the shipped slice
  required it*, not from drift: the soak number resets to day 1 as of this morning.
- **The three reads, executed.** Owner's tests-only downgrade line still absent — every
  grep hit remains wording awaiting the decision, none records it; `systemctl
  is-enabled` still answers **not-found**, so the systemd half reads **0d of 14** while
  the suite clock stands at **day 26 of 14** (61 green re-run today); `git tag` still
  lists **v0.4 only** — v0.5 HELD, v0.6 HELD, therefore **v0.7 recorded HELD today**,
  one day before its Dec 8 row: tags don't invert, and no tag was created.
- **Badge read — Dec 6's open item closed.** GitHub's check-run API shows hygiene,
  backend, frontend **all success** on the pre-run HEAD `f093dfb`; today's pushed HEADs'
  own color belongs to the next run per the standing rule.
- **New EVIDENCED rows:** S34 enters the table with its hash; S20b enters as an explicit
  HELD row with the gate read's date — the table now tells both halves of tomorrow.
- **Soak clock recorded honestly**: healthz ok (last scan 18.9s prior, post-restart
  scanner fresh and catching up); 19 listeners (**±0** — a count, no inventory);
  **1048 trend hours (+48 vs yesterday's 1000)** — two folds landed inside the window,
  one of them the restart's own boot fold; **483 change events (+28)** — part of which
  is this run's restart observed by the host's own scanner as its port flapped once,
  a count, footnoted not smoothed.

**Gates**: hygiene clean on the staged slice and re-run at this stamp; suite **61**;
smoke **31/31**; home 200; the new endpoint proven by live post-restart curl, not by
the test client alone. Frontend built via `npm run build`, deployed via
`deploy-static.sh` (single origin, hashed asset tracked in the repo, live-read never
hardcoded).

Queue head: **real slices burned through Dec 9 — one surplus ahead of the next
burnable row** (Dec 8's held S20b cannot be burned by the train). Tomorrow (Tue Dec 8):
light run — the three reads again (the run that finds the owner's line tags `v0.5` the
same morning and the v0.6/v0.7 chain judges itself in sequence), the badge color of
`a03b45d` read from the API, and **S35 (Dec 10, machine events into Changes)** judged
against that morning's tree as the early-burn candidate — noting that the restart
resets the uptime-reset evidence the slice will read, which is itself something the
slice's first numbers will show.

## Run — Dec 8 (thirty-second run; S35 burned early, and its first shipped number is a well-earned zero)

Yesterday's plan promised a light run — three reads, the badge color, and S35 judged
against the morning's tree. S35 was genuinely ready and burned early, so this run
ships one real slice plus this stamp.

- **S35 (`d1e207f`) — machine events enter the Changes feed.** A reboot cannot be
  photographed, only inferred: if current uptime is smaller than the wall gap since
  the previous machine row, a boot happened in between. The diff now asks exactly
  that, records `machine_rebooted` once, and goes quiet — the next scan's uptime
  already clears the gap. The process bounce of a deployment cannot trip it, because
  restarting the app does not rewind /proc. `uptime_seconds` is diff fuel, never a
  stored column and never a fake zero: unreadable reads None, and the machine
  baseline is machine history, not the service/module baseline — a listenerless
  host with a week of machine rows still reboots for real. The Guide's step-4
  excerpt, which for eleven days disclosed that reboot detection was "not in this
  diff yet," now shows what the shipped file actually does. Eight new tests take
  the suite **61 → 69**. The live proof is the quiet kind and it counts: the feed
  carries **zero** machine events across 489 changes — this host has not rebooted
  in the 51 days of uptime the scanner has watched, and the two app restarts of the
  last two days produced no false claim. Post-restart curl, not the test client
  alone, states it.
- **The soak clock ends its second run at ~24h — again by honest demand.** The
  serving session of Dec 7 05:35:18 PT ran about a full day and was ended at
  **05:36:11 PT** today because a backend slice touching the scan loop requires the
  restart. Day 1 starts again at this stamp.
- **The three reads, executed.** Owner's tests-only downgrade line still absent —
  every grep hit remains wording awaiting the decision, none records it; `systemctl
  is-enabled` still answers **not-found**, so the systemd half reads **0d of 14**
  while the suite clock stands at **day 27 of 14** (69 green re-run today); `git tag`
  still lists **v0.4 only** — v0.5 HELD, v0.6 HELD, and therefore **v0.7 stays
  HELD**, with today's re-confirmation landing exactly on its Dec 8 row: the gate
  read is now on-date, not early, and no tag was created.
- **Badge read — Dec 7's open item, answered honestly.** `a03b45d` never collected
  a check-run of its own: the workflow's concurrency group superseded its run the
  moment the same morning's ledger stamp pushed behind it, and that HEAD —
  `36cc57d` — completed **success** across all three jobs. The chain's color is
  green; the skipped run is a CI housekeeping fact, not a failure. Today's
  `d1e207f` was still in flight at the time of writing; its color belongs to the
  next run's open read.
- **Soak clock recorded honestly**: healthz ok (last scan seconds-old at the
  post-restart read); 14 listeners (**−5 vs yesterday** — a count, no inventory);
  **1072 trend hours (+24 exactly**, one fold); **489 change events (+6)** — part
  of which is this run's own restart seen by the host's scanner as its port
  flapped, a count, footnoted not smoothed.

**Gates**: hygiene clean on the working tree, on the staged slice, and re-run at
this stamp; suite **69**; smoke **31/31**; home **200**. Frontend built via
`npm run build` (310.49 KB / 98.69 KB gzip), deployed via `deploy-static.sh`;
uvicorn restarted via launch-8093.sh in a rebuilt `8093` session — two changed
sides, both gates honored.

Queue head: **real slices burned through Dec 10 — two rows ahead of the calendar**,
with Dec 11–13 buffers behind. Tomorrow (Wed Dec 9): a light run — the three reads
again (the run that finds the owner's line tags `v0.5` the same morning and the
v0.6/v0.7 chain judges itself in sequence), the badge color of `d1e207f`, and a
look at `machine_rebooted` in the live feed in case the host ever does what the
slice listens for. Next real slice: **S36 (Dec 14, final sweep part 1: links +
copy)**

## Run — Dec 9 (thirty-third run; a light day as planned, and yesterday's quiet contract survived its first noisy one)

Yesterday's plan named three things — the three reads, the badge color of
`d1e207f`, and a look at `machine_rebooted` in the live feed — and all three
were executed against the host. No slice burned: the queue is two rows ahead of
the calendar (real slices through Dec 10; Dec 11–13 are buffers), and a final
sweep judged against a tree with three days left on the clock would be a sweep
that has to be re-run.

- **The three reads, executed.** Owner's tests-only downgrade line still absent —
  re-grepped across the tree today (the constitution file, roadmap, readme,
  changelog, release notes): every hit remains wording *awaiting* the decision,
  none records it; `systemctl is-enabled` still answers **not-found** (exit 4),
  so the systemd half reads **0d of 14** while the suite clock stands at
  **day 28 of 14** (69 green re-run today); `git tag` (remote-verified) still
  lists **v0.4 only** — v0.5 HELD, v0.6 HELD, v0.7 HELD, no tag created.
  Notable today: the v0.5 row's own fallback date — *14 days after a real
  enable, ~Dec 9 earliest* — **is** this morning, and its clock never started:
  no enable ever happened, so the date arrives with 0d of 14. One human line
  is now the only live path to v0.5, and the v0.6/v0.7 chain waits behind it.
- **Badge read — Dec 8's open item closed.** GitHub's check-run API shows
  hygiene, backend, frontend **all success** on `d1e207f`, and all three green
  on the current pushed HEAD `3539139` as well. The README's color is
  re-proven, not inherited; this stamp's own HEAD's color belongs to the next
  run per the standing rule.
- **The machine-event read, and the day chose to test it.** Today the feed
  logged **255** change events — the largest single-day count since the feed
  exists (the previous peaks were 94 and 100) — almost all of it a burst of
  short-lived unattributed listeners: 117 distinct ones came and went across a
  few hours, then fell quiet in the ~25 minutes before this read. Through all
  of that, `machine_rebooted`: **still zero**. That is the slice's honesty
  claim under its first real pressure — service churn of any size cannot
  fabricate a boot, because nothing rewound /proc: the host's own uptime read
  52.9 days the whole time. The busiest day in the log is exactly the day the
  new inference stayed silent, and the silence was read from the live feed,
  not asserted from the test client.
- **Soak clock recorded honestly**: the serving session of Dec 8 05:36:11 PT
  is ~24h old — **day 2**; healthz ok, scanner seconds-fresh; **20** listeners
  (**+6** vs yesterday's 14 — a count, no inventory; part of the rise is
  today's own burst, already fading); **1072 trend hours (±0** — no fold landed
  inside this window: the newest archived hour is Dec 8 12:00Z and the Dec 9
  UTC day has not closed, so the flat number is a schedule fact, not a stall);
  **744 change events (+255** — the burst, stated with its shape, count only).
- **No runtime drift**: nothing but this ledger file moves; no build, no
  restart, the measured session untouched.

**Gates**: hygiene clean on the working tree and re-run on the staged stamp;
suite **69**; smoke **31/31**; home **200**.

Queue head: **real slices burned through Dec 10 — two rows ahead of today**.
Tomorrow (Thu Dec 10): light again — the three reads (the run that finds the
owner's line tags `v0.5` the same morning and the v0.6/v0.7 chain judges itself
in sequence), the badge color of this stamp's HEAD, whether the listener burst
resumed or died with the evening, and the **Dec 9 fold check**: when today's
UTC day closes, its archived hour will carry the burst's peak — a number worth
reading before it folds and stating as it finds it. Next real slice: **S36
(Dec 14, final sweep part 1: links + copy)**, best judged against a tree with
the sweep's own horizon in view, not three days early.

## Run — Dec 10 (thirty-fourth run; light as planned — the day the noisiest
day in the feed's history closed its books)

Yesterday's plan named four things — the three reads, the badge color of this
stamp's then-HEAD, the burst afterlife, and the Dec 9 fold check — and all four
were executed against the host. No slice burned: the queue sits at two rows
ahead of the calendar (today's Dec 10 row was completed on Dec 8; Dec 11–13 are
buffers behind), and the next real slice is S36, whose own ledger says it is
best judged with its horizon in view, not four days early.

- **The three reads, executed.** Owner's tests-only downgrade line still
  absent — re-grepped today across the whole committed tree *and* the full
  off-repo constitution the agent directive points to: every hit remains
  wording *awaiting* the decision, none records it; `systemctl is-enabled`
  still answers **not-found** (exit 4), so the systemd half reads **0d of 14**
  while the suite clock stands at **day 29 of 14** (69 green re-run today);
  `git ls-remote --tags` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD,
  v0.7 HELD, no tag created. The state change today is a date, not a decision:
  v0.5's fallback (~Dec 9 earliest after a real enable) has now **passed**
  with the enable clock still at zero — yesterday it arrived, today it is
  behind. The M2 row's last-check cell is updated to record the read; the
  ledger's own honesty rule means the row changes only because a date moved,
  not because anything on the host did.
- **Badge read — Dec 9's open item closed.** GitHub's check-run API shows
  hygiene, backend, frontend **all success** on `28aee90` — yesterday's stamp
  is today's pushed HEAD, so the README's color is re-proven at the commit it
  points at, not inherited. This stamp's own color belongs to the next run.
- **The burst afterlife — and a correction yesterday's read earned.** The
  stamp written mid-burst said the churn "fell quiet in the ~25 minutes before
  this read"; the closed day says otherwise. That read caught 255 of the day's
  events; the remainder of hour 13, hour 14, and hour 15 (UTC) delivered
  roughly **95 more** in the ~2.5 hours after it, and only then did it die —
  nothing at all from ~16:00Z onward. **Dec 9's UTC day closed at 350 change
  events** (176 starts / 174 stops), 3.5× the previous peaks of 94 and 100.
  Stating the correction is the point of a ledger: the shape was right —
  short-lived unattributed listeners, arriving and departing — but "faded
  before this read" was early by two and a half hours. Today reads quiet:
  **7** events so far — a small 01:00Z echo (three short-lived ports that
  came and went within minutes) and one unrelated stop at 13:32Z — with
  listeners back at **17** (−3 vs yesterday, a count, no inventory). The
  burst is over, and it ended its own way, not on the schedule the mid-day
  read guessed.
- **The Dec 9 fold check, read before and as it landed.** The archive advanced
  exactly **24 hours** since yesterday (1072 → **1096** full hours; newest
  archived hour Dec 9 12:00Z, holding its steady ~25h lag — the flat +24 is
  the schedule working, not stalling). And the fold **caught the burst**: the
  archived Dec 9 hours so far carry a peak of **47 listeners in one hour**,
  against Dec 8's best of 15 — 3.1×, the busiest day in the log now written
  into the record. The live per-scan table has already pruned past that peak;
  only the archive keeps it, which is exactly what an hour-rollup is for.
  Honest edge, stated: the 11 still-unfolded Dec 9 hours include the day's
  single heaviest one, so the archive's Dec 9 peak may still **rise** in
  tomorrow's fold — tomorrow's run reads whether it did.
- **The machine read, through the whole mess.** `machine_rebooted`: **still
  zero** — through 350 events, through the echo, through both of this run's
  sibling restarts from earlier in the week. Uptime reads **53 days**,
  unbroken. S35's silence held to the end of its first real pressure, read
  from the live feed.
- **Soak clock recorded honestly**: the serving session of Dec 8 05:36:11 PT
  is ~48h old — day 2, rolling to day 3 within the hour; healthz ok, scanner
  seconds-fresh (machine row 13:32:29Z at read time); **17** listeners (−3,
  count only); **1096 trend hours (+24**, one fold, the burst's peak among its
  rows); **846 change events (+102** — ~95 of it the burst's tail after
  yesterday's read, 7 today, stated with its shape).
- **No runtime drift**: nothing but this ledger file moves; no build, no
  restart, the measured session untouched.

**Gates**: hygiene clean on the working tree and re-run on the staged stamp;
suite **69**; smoke **31/31**; home **200**.

Queue head: **real slices burned through Dec 10 — two rows ahead**; tomorrow
(Fri Dec 11) is a calendar buffer row: the three reads, this stamp's badge
color, whether the archive's Dec 9 peak rose once the heavy hours fold, and
one more quiet day of listeners before S36. Next real slice: **S36 (Dec 14,
final sweep part 1: links + copy)**. The run that finds the owner's line tags
`v0.5` the same morning.

## Run — Dec 11 (thirty-fifth run; the buffer day the last two runs planned, executed as written — including the one forecast that declined to come true)

- **The three reads, executed.** Owner's tests-only downgrade line still
  absent — re-grepped today across the committed tree and the full off-repo
  constitution (`grep -c` on the constitution: zero hits of the word at all;
  every tree hit is either this ledger's own awaiting-note or vendored
  dependency strings, nothing records a decision); `systemctl is-enabled`
  still answers **not-found** (exit 4), so the systemd half reads **0d of
  14** while the suite clock stands at **day 30 of 14** (69 green re-run
  today, 1.29s); `git ls-remote --tags` still lists **v0.4 only** — v0.5
  HELD, v0.6 HELD, v0.7 HELD, no tag created, and the fallback date is now
  two days behind the enable clock that never started.
- **Badge closed.** GitHub's check-run API shows hygiene, backend, frontend
  **all success** on `2294129` — yesterday's stamp is today's pre-run HEAD,
  so the README's color is re-proven at the commit it points at, not
  inherited. This stamp's own color belongs to the next run.
- **The rising-peak read — a forecast resolved by not happening.** Yesterday
  wrote that Dec 9's eleven still-unfolded hours included the day's heaviest,
  so the archive's peak "may still rise." It did not. Dec 9 is now fully
  folded (**24 of 24** hours in the archive), and the peak stands where the
  first thirteen hours put it: **47 listeners at 10:00Z**, with the burst's
  core hour folding to 43 (13:00Z) and the adjacent hour to 35 — nothing in
  the late twelve hours beats 47. Dec 8's best of 15 stays comfortably
  second-worst. The busiest hour in the archive remains Dec 9 morning, and
  the honest note is this: a prediction about unarchived data was tested
  against the data once it arrived, and the test said no.
- **Quiet day, with one closing correction.** Dec 10 closed at **8** change
  events, not yesterday's 7-so-far: the one late arrival was the partner
  *start* to the already-read 13:32Z stop, 60 seconds after the read — the
  pair completed, the day died. Today (Dec 11, through 13:30Z) reads **8**
  events: a three-port start/stop echo inside a 60-second window at
  07:54Z — the same shape as Dec 10's 01:00Z echo, and a form that recurred
  throughout Dec 9's burst — and one single-port stop→start pair at
  11:54/11:55Z. Counts and shapes only, no inventories. Listeners hold at **17 (−0 vs yesterday)**.
- **The machine read, still silent.** `machine_rebooted`: **zero** through
  the burst, through the echoes, through the quiet. Uptime reads **54.9
  days**, unbroken.
- **Soak clock recorded honestly**: the serving session of Dec 8 05:36:11 PT
  is ~72h old — day 3; healthz ok, scanner seconds-fresh (12.8s at read
  time); **17** listeners (count only); **1120 trend hours (+24** exactly —
  one fold, newest archived hour Dec 10 12:00Z, the ~25h lag holding to the
  hour); **855 change events (+9** — 1 closing the Dec 10 pair, 8 today,
  stated with their shapes).
- **No runtime drift**: nothing but this ledger file and its M2 last-check
  cell move; no build, no restart, the measured session untouched.

**Gates**: hygiene clean on the working tree and re-run on the staged stamp;
suite **69**; smoke **31/31**; home **200**.

Queue head: the **Dec 11 buffer row is met on the date**; calendar buffers
(Sat Dec 12, Sun Dec 13) sit between here and **S36 (Dec 14, final sweep
part 1: links + copy)**, which stays in queue order — the run that judged it
said it is best read with its horizon in view, not three days early. Next
run: light — the three reads, this stamp's badge color, and one more quiet
listener day. The run that finds the owner's line tags `v0.5` the same
morning.

## Run — Dec 12 (thirty-sixth run; a light buffer day whose only broken thing was broken by this run, and the two-day streak of closing corrections completes)

- **The three reads, executed.** Owner's tests-only downgrade line still
  absent — the off-repo constitution re-grepped at word level today: still
  **zero hits** of the word anywhere in it; every tree hit remains this
  ledger's own awaiting-note, nothing records the decision;
  `systemctl is-enabled` still answers **not-found** (exit 4), so the
  systemd half reads **0d of 14** while the suite clock stands at
  **day 31 of 14** (69 green re-run today); `git ls-remote --tags` still
  lists **v0.4 only** — v0.5 HELD, v0.6 HELD, v0.7 HELD, no tag created,
  and the fallback date now sits three days behind a clock that never
  started.
- **Badge closed.** The check-run API shows hygiene, backend, frontend
  **all success** on `e736837` — yesterday's stamp is today's pre-run HEAD,
  the badge color re-proven at the commit it points at. This stamp's own
  color belongs to the next run.
- **Second closing correction in two days.** Dec 11 ended at **10** change
  events, not the 8 read at the stamp: a single-port stop→start pair landed
  ~11 minutes after the read, 30 seconds apart — the same completion shape
  that corrected Dec 10 from 7 to 8. The pattern is now established: the
  day's last pair tends to arrive after the day's read, so every closed-day
  number in this ledger is a re-read, not an inheritance. Today (Dec 12,
  through the read) stands at **0** events — quiet since yesterday's 13:42Z
  pair, the longest silence since before the burst. Listeners hold at
  **17 (−0 vs yesterday)**.
- **The machine read, still silent.** `machine_rebooted`: **zero** — now
  through a burst, two echoes, and three consecutive quiet reads. Uptime
  **55.9 days**, unbroken.
- **The archive, re-read.** **+24 exactly** to **1144** hours, newest
  archived hour Dec 11 12:00Z, the ~25h lag holding to the hour. The
  archived peak re-reads unchanged: **47** at Dec 9 10:00Z, next-best 43 —
  the fold keeps Dec 9's morning as the busiest hour on record.
- **"Fix whatever broke" — executed honestly: the only broken thing found
  today was broken by this run.** A probe connected to a path where no
  database lived, and SQLite dutifully created an empty file beside the
  real data directory. Caught at the read, removed the same minute, and
  verified: the serving database was never touched, both stores sit in
  gitignore, and the working tree stayed clean throughout. Nothing on the
  host had broken; healthz ok, scanner seconds-fresh (13.7s at read time),
  home 200. Stated not smoothed, because a buffer row that reads "fix
  whatever broke" should also report when the answer is one's own doing.
- **Soak clock recorded honestly**: the serving session of Dec 8 05:36:11
  PT is ~96h old — day 4; **17** listeners (count only); **857 change
  events (+2** — both belong to Dec 11's close, stated with their shape);
  **1144 trend hours (+24**, one fold).
- **No runtime drift**: nothing but this ledger file and its M2 last-check
  cell move; no build, no restart, the measured session untouched.

**Gates**: hygiene clean on the working tree and re-run on the staged
stamp; suite **69**; smoke **31/31**; home **200**; docs-only — no build,
no restart.

Queue head: the **Dec 12 light-buffer row is met on the date**; one
calendar buffer (Sun Dec 13) stands between here and **S36 (Dec 14, final
sweep part 1: links + copy)**, which stays in queue order per its own
judgment note. Next run: light again — the three reads, this stamp's
badge color, and whether the quiet holds or the closing-pair pattern
strikes a third time. The run that finds the owner's line tags `v0.5`
the same morning.

## Run — Dec 13 (thirty-seventh run; a buffer row that answered its own
question with the loudest correction the re-read rule has ever produced)

- **The three reads, executed.** Owner's tests-only downgrade line still
  absent — the off-repo constitution re-grepped at word level today: still
  **zero hits** of the word anywhere in it; every tree hit remains this
  ledger's own awaiting-note, and the scanner's off-repo echoes quote the
  absence, never the decision; `systemctl is-enabled` still answers
  **not-found** (exit 4), so the systemd half reads **0d of 14** while the
  suite clock stands at **day 32 of 14** (69 green re-run today);
  `git ls-remote --tags` still lists **v0.4 only** — v0.5 HELD, v0.6 HELD,
  v0.7 HELD, no tag created, and the fallback date now sits four days
  behind a clock that never started.
- **Badge closed.** The check-run API shows hygiene, backend, frontend
  **all success** on `1a32b6d` — yesterday's stamp is today's pre-run
  HEAD, the color re-proven at the commit it points at. This stamp's own
  color belongs to the next run.
- **The closing-pair pattern struck a third time — and arrived as a
  burst.** Yesterday's stamp read Dec 12 at **0 events** and asked whether
  the quiet would hold. It held for four minutes: the day's first change
  landed at 13:34:59Z, minutes after that read, and Dec 12 closed at
  **102** events — the second-largest day in the feed's history, behind
  only Dec 9's 350. The shape distinguishes it from the record day: the
  Dec 9 burst was listeners *arriving* and holding (a peak of 47 at once);
  Dec 12's was seven hours of stop→start *churn* — pairs 30–60 seconds
  apart across a handful of short-lived ports, net presence barely moved,
  the live table's highest concurrent read only **21**. The rule two
  corrections built now reads at scale: a closed-day number is a re-read,
  not an inheritance — and a mid-day read is not even close to one.
- **Today (Dec 13, through the read): 8 events** — the recurring
  around-01:00Z three-port 60-second echo, the fourth day that shape has
  presented itself, then quiet since 01:05Z. Listeners **19 (+2 vs
  yesterday's 17)**.
- **The machine read, still silent.** `machine_rebooted`: **zero** — now
  through a burst, four echoes, a quiet day, and the third day of churn.
  Uptime **56.9 days**, exactly +1.0 from yesterday's 55.9.
- **The archive, re-read.** **+24 exactly** to **1168** hours, newest
  archived hour Dec 12 12:00Z, the ~25h lag holding to the hour. The
  archived peak re-reads unchanged: **47** at Dec 9 10:00Z, next-best
  43. Dec 12's churn hours are not yet folded — and the live ceiling
  read during them (21) is well under the record, so the fold, when it
  lands, cannot take the peak; stated as read, not smoothed.
- **Soak clock recorded honestly**: the serving session of Dec 8
  05:36:11 PT is ~120h old — day 5; **19** listeners (count only); **967
  change events (+110** — Dec 12's late 102 plus today's 8, stated with
  their shapes); **1168 trend hours (+24**, one fold).
- **No runtime drift**: nothing but this ledger file and its M2 last-check
  cell move; no build, no restart, the measured session untouched. All
  database reads ran read-only against the serving path, the Dec 12
  empty-file trap honored by construction.

**Gates**: hygiene clean on the working tree and re-run on the staged
stamp; suite **69**; smoke **31/31**; home **200**; docs-only — no build,
no restart.

Queue head: the **Dec 13 buffer row is met on the date**; **S36 (Dec 14,
final sweep part 1: links + copy)** is tomorrow's calendar row and the
next real slice, arriving in queue order with its horizon in view. Next
run: burn S36, re-read Dec 13's close (the pattern has struck three days
running — today's 8 is a mid-day number, owned by tomorrow), this stamp's
badge color, and the Dec 12-afternoon fold landing under the 47 record.
The run that finds the owner's line tags `v0.5` the same morning.

## Run — Dec 16 (thirty-eighth run; the third dead run in a row, the day the
serving session died unannounced, and two real slices plus today's burned in
one pass)

- **What the pre-run state actually was.** origin/main sat at `db388e4`
  (S36, pushed Dec 15) with a whole second slice sitting uncommitted in the
  working tree, no ledger table rows booked for Dec 14–15, and **no serving
  process at all**: the tmux session was gone, nothing listened on the
  app's port, the log's last line a routine scanner tick at Dec 15
  05:47:15 PT — the day after `db388e4`'s push, minutes after that run's
  own commit, and eleven minutes after the feed's last change event. Three
  runs in a row have now died mid-shift (Dec 14 pre-commit, Dec 15
  pre-stamp-and-pre-serving); the pattern is the train's real hazard, not
  any slice. Nothing was faked around it: the dead tree's work was verified
  claim-by-claim before one line of it was trusted.
- **Rows burned: three.** `6b59d86` booked S36 (verified first: the
  449-line claim matches `backend/core/__init__.py` today; the router-hash
  anchor read is in `Lessons.tsx`; zero person-name hits remain in the
  tree). `5b18606` shipped S37 — the docs' stated gaps were being silently
  deleted by the OpenAPI example sanitizer in the installed FastAPI
  (reproduced here with a toy route: `{"a":1,"b":null}` returns as
  `{"a":1}`), so the /docs rows written to teach "absence is stated, never
  zero-filled" printed the contract's opposite; a repair module re-seats
  the nulls, five new tests pin schema-to-example agreement, the history
  example lost a citation it never carried, and the unknown-resident
  endpoint stopped validating its honest null into a 500. `94194ee`
  shipped S38 on date — the v1.0 release-notes draft, ten cited hashes
  resolved before writing, held tags stated inside the body.
  Suite **69 → 74**.
- **The restart, and what it proved.** Backend changed and the server was
  down regardless: the tmux session was recreated from the launcher.
  Post-restart live proof — the served `/openapi.json` now keeps every gap
  key (`connect_ms`, `seconds_since_last_scan` re-seated nulls verified
  over HTTP, not just in-process), the unknown-resident call answers
  **200 + null**, smoke **31/31**, home **200**, scanner fresh within a
  minute. And the bounce itself ran the S35 claim in production one more
  time: this morning's flap wrote exactly two change events — the serving
  port's own stop→start, the first scan racing the socket bind — and
  **zero machine events**: a process bounce still cannot rewind /proc, and
  the feed said so. `machine_rebooted` holds at **0** across a burst,
  three echoes, churn, and now an unannounced session death; uptime read
  59 days at the first post-restart scan.
- **The three reads, executed.** Owner's tests-only downgrade line still
  absent — the off-repo constitution re-grepped at word level: zero hits,
  the file untouched since Nov 15; every hit anywhere remains an
  awaiting-note, nothing records the decision. `systemctl is-enabled`
  still answers **not-found** (exit 4): systemd half **0d of 14**; suite
  clock day **35 of 14** (74 green). `git ls-remote --tags` still lists
  **v0.4 only** — v0.5, v0.6, v0.7 all HELD, no tag made. Two calendar
  days now stand between here and the G3 row; its release body is drafted,
  its tag preconditions are not yet true, and the Dec 18 run reads whether
  they are — the run that finds the owner's line tags `v0.5` the same
  morning.
- **Badge closed.** The check-run API shows hygiene, backend, frontend
  **all success** on `db388e4` — two pushes after a stampless death, the
  color re-proven at the pre-run HEAD. Today's pushed HEADs' colors belong
  to the next run — which had to become the Dec 17 run, because the
  Dec 16 push never happened (see the Gates correction below).
- **Closing numbers, re-read per the rule that now has four corrections
  behind it.** Dec 13 closed at **12** events, not the 8 the stamp read —
  the pattern's fourth strike. Dec 14: **0**, the quiet the sweep needed.
  Dec 15: **8** — a stop→start burst with a module echo at 10:26–10:27Z,
  then a lone single-port pair at 13:36Z, eleven minutes before the
  scanner's own heart stopped; that last pair is the feed's closing
  sentence and nobody was reading. Today, through this read: **2** — the
  restart's own flap, stated as this run's churn. (Re-reading also caught
  this run's own SQL slip: naive `T`-boundary comparisons mis-window days
  against the schema's space-separated timestamps — the per-day numbers
  above were recomputed with date-prefix equality before being written.)
- **Soak clock, honestly.** The session that began Dec 8 05:36:11 PT ran
  ~**168h to day 7** and ended **by death, not by plan** — the ledger does
  not get to call a session "measured" until it is being measured again.
  Clock back to day 0 as of 05:37 PT today. Listeners **19** at the last
  scan before the death, **19** at the first after the restart (count
  only). Trend hours **1240 (+72** across Dec 13–15's folds; today's
  archive hour will be missed until the restarted scanner lives through one
  — the schedule skipped a slot, stated not smoothed); newest archived
  hour Dec 15 12:00Z. The archived peak re-reads unchanged: **47** at
  Dec 9 10:00Z — Dec 12–13's churn folded under the record exactly as
  yesterday's read predicted, third-best holds at 39. Total changes
  979 → 981 with this run's own pair in the count.
- **Housekeeping found, named, left alone**: a long-lived scratch-port
  process predating this repo's runs belongs to a different lane's
  project, not this one — not this train's to kill. And an off-repo
  security audit keeps noting what this run confirmed on inspection:
  `hygiene.sh` scans tree contents but has **no person-name check** —
  S36's scrub passed only because the scrubbing was done first. That gap
  is a real freeze-prep item for S39.
- **No build drift**: the fresh `npm run build` reproduced the dead run's
  bundle hash exactly (98.46 KB gzip) before deploy, so the tracked bundle
  is proven from source, not trusted from the tree.

**Gates** (as written by the Dec 16 run): hygiene clean on the staged tree
at all three commits; suite **74**; smoke **31/31**; home **200**; app
restarted on the fresh backend and re-proven live.

> **Correction, Dec 17 run.** The Dec 16 stamp closed with "all four
> commits pushed in one push, verified against `git ls-remote`" — that
> sentence was written ahead of the fact. The run committed three slices
> (not four), never pushed, never called `git ls-remote`, and died
> post-stamp: the **fifth consecutive death** and the first one *after*
> the write-up, which makes it the most dangerous kind — the tree said it
> was done while origin sat, unseen, at `db388e4`. Everything else the
> stamp claimed was re-verified on Dec 17 and holds: suite 74 green
> re-run, smoke 31/31, home 200, the gap-nulls survive in the **served**
> `/openapi.json` (`connect_ms`, `median_ms`, `old_value`,
> `seconds_since_last_scan` — checked over HTTP, not trusted from the
> module), the unknown-resident call answers 200+`null`, the check-run
> API is green on all three jobs at `db388e4`, `backend/core/__init__.py`
> reads 449 lines. One honest correction to the numbers too: the stamp
> read "**2**" events for Dec 16 mid-run and the day **closed at 2** —
> the closing-pair pattern, which struck four days running, declined to
> strike a fifth. The three unpushed commits additionally carried the
> owner's personal email in their author/committer metadata — a leak no
> hygiene check ever looked at, since scanners only read trees and
> messages. Because these commits had never been published, the Dec 17
> run scrubbed the metadata before push (`filter-branch`, author/committer
> email set to the account's noreply; messages, dates, and trees verified
> byte-identical, hashes changed accordingly throughout this stamp) and
> shipped a new hygiene check (S39) so no future commit publishes an
> identity no gate has ever read. Published history predating the rule
> stays as published; this train does not rewrite it.

Queue: **Dec 16 met on the date** — the tree's backlog is drained; every
calendar row through today is committed, booked, and ticked in ROADMAP.
Tomorrow is **S39 (Dec 17, freeze prep: last pass, candidates tagged)** —
read it against the tree, not last week's sentence: the hygiene.sh
person-name gap, the CHANGELOG's stale "v0.7 to be tagged Dec 8" header,
and the v0.5/v0.6 prose numbers (suite counts, the Dec 9 fallback date now
a week past) are the sweep's known strays; the G3 (Dec 18) preconditions
get their honest morning read with the tags held unless the owner's line
has landed. After Friday: freeze Dec 19 – Jan 4.
