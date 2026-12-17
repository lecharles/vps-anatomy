# Changelog

What shipped, in the order it shipped, with the commit that proves it.
Plain voice; short hashes are `git show`-able. Dates are when the change
landed on `main`, not when the calendar asked for it.

This file is generated from the commit history at each milestone; if a row
here and the log disagree, the log wins and this file has a bug.

## Unreleased — work since `v0.4` (v0.5–v0.7 held: no recorded owner
decision and no systemd enablement yet; candidate commits are pinned in
the release notes, pinned is not tagged)

Three tags are held (`v0.5`, `v0.6`, `v0.7`): their gates wait on a soak
decision the owner records, not on code. That hold is stated here rather
than skipped —
the changelog should read the same as the tags do.

### Bar: proof the artifact can be judged by strangers — Dec 1–17

- CI hygiene gate on every push/PR — `d7ab203`
- CI status badge in the README, backed by live check-runs — `f687cc2`
- README screenshots from an isolated synthetic demo instance (three themes,
  real pixels, zero live host facts) — `0e797a9`
- `./install.sh` one-command quickstart, proven end to end on a fresh clone — `d89183b`
- Clean-venv install path made real (stdlib venv → user-level uv fallback),
  day-zero boot and 31/31 smoke verified from a fresh clone — `9975f98`
- This changelog — the commit you are reading it in
- Day-folded latency medians: `/api/latency/daily` gives Signal Flow a
  today-vs-yesterday number, gaps stated not zero-filled — `a03b45d`
- Reboot events inferred from uptime versus the scan gap — a bounce can't
  fake one, and the live feed has never claimed one falsely — `d1e207f`
- Lesson deep links land (router-hash scroll), copy re-measured against
  the tree, the last personal names leave it — `db388e4`
- The Swagger gap-rows fixed: an OpenAPI sanitizer was deleting the null
  keys that documented stated absence, so the docs printed the opposite
  of the contract; re-seated, pinned by schema-agreement tests — `5b18606`
- v1.0 release notes drafted two days before their gate, every cited hash
  resolved against the log first — `94194ee`
- Freeze prep: the hygiene gate starts reading commit metadata (the leak
  it closes was in every new commit), names scan from an out-of-repo
  denylist, and the held tags get pinned candidate commits — the commit
  you are reading it in

### Depth: the course cites live data — Nov 12–25

- Lesson 3 port rows carry live counts from the services API — `b3ca2b3`
- Every port row cites a config path that exists on disk right now, or
  says "no config on disk" — `c45d6bb`
- Loopback hop-latency probes: median of three timed handshakes per port — `4e4c104`
- Signal Flow renders the measured hop ms, "measured, not promised" — `30673cf`
- Latency error states: every failure mode gets an honest sentence — `4350027`
- "Build your own scanner" guide at `/guide`, skeleton of the real core — `dc49ff0`
- Guide quotes verbatim excerpts of the shipped scanner functions — `5ab6579`
- Guide review pass: three copy lies found and fixed against the source — `1d733a8`
- Changes feed filter chips (type · entity), keyboard-reachable — `818ce6c`
- Change events link to the resident they describe — `441a10b`
- Contrast audit vs WCAG AA across all three themes — `d8307c0`
- Focus rings + keyboard navigation between lessons — `23f3254`
- Reader semantics pass: landmarks and heading order — `48ce3b6`
- Lesson 5 refresh cites probe + trends data live — `5e7a4e6`
- Architecture tiers count what they can prove, live — `44f3bb0`
- Per-resident liveness sparkline on module pages — `2644a73`
- README claims re-checked against shipped behavior; five deltas fixed — `ff009d2`
- Swagger reference at `/docs` shows per-endpoint response examples — `e27fd2c`
- Trends CSV export endpoint — `076aa2e`
- Client-side lesson search — `93f5c3b`
- Prev/next navigation at the end of every lesson — `48f375f`
- `?theme=` deep link, one shared contract between site and docs — `302d380`
- Bundle size + gzip report as a budget gate; GZipMiddleware cut first
  paint 318 KB → 99 KB on the wire — `e3a2e4c`
- Contrast audit becomes an automated gate (and immediately caught a real
  AA fail the human audit missed) — `c7352f9`
- Mobile layout pass at 375px: no sideways page, charts scroll at
  designed size — `9ad71d8`
- Gate fixups along the way: SIGPIPE race killed in smoke plumbing — `3419857`;
  latency test flake root-caused and made deterministic — `3582f9c`

## v0.4 — History + Trust — tagged Nov 12 (work landed Oct 8–Nov 12)

The first honest tag: the scanner records history, history survives
restarts, and a test suite proves the scanner's promises.

### Trust: survives reboots and strangers' machines

- Pytest scaffolding with ugly-real `ss` fixtures (IPv6 rows, malformed
  lines); the first run caught a bracketed-address bug — `7ad47a7`
- Catalog mapping + change-diff tests; caught a real mute-everything
  baseline bug — `981640c`
- Empty-DB / first-scan regressions pinning the v0.2 bug class — `2f155f0`
- systemd unit draft (enable awaits a root session — stated, not hidden) — `f6a539f`
- `/healthz` that only answers 200 while the scan loop is alive, plus a
  boot check — `f888d4d`
- Launcher log rotation with a bounded disk footprint — `736f997`

### History: the scanner DB became charts

- `/api/trends/`: hourly rollups of listeners, residents, RAM, disk — `4a72860`
- Metric params per chart; unknown names 422 — `38b73dc`
- TrendBars: SVG bars, sqrt scale, value labels — `fc33fe4`
- Home + Architecture charts wired to the rollups — `7fc9fb0`
- Day/week/month period toggles with daily roll-up — `0eae626`
- Retention job: archive hourly, prune raw past 60 days, charts fill
  from the archive — `3c914dd`
- Trends endpoints documented in Swagger — `5c10088`
- Chart hover detail — `692e99f`
- Bar labels + legend copy — `6021cd9`

## Before v0.4 — Oct 8–9 (untagged foundations)

- React + TypeScript + FastAPI app with live VPS monitoring — `e4587b1`
- VPS design system adopted as the default theme — `eba71a2`
- University branding and personal narration removed — the public-artifact
  rule begins — `ec9453d`
- Themed Swagger reference at `/docs` — `a4b8659`
- Ship plan to year end, MIT license, hygiene gate script — `b6cc0f1`
- Day-by-day calendar roadmap through v1.0 (Dec 18) — `fb7d41b`
- Host facts moved to gitignored files; history scrubbed — `bfe6c6b`
- SVG diagrams + plain-voice copy pass — `09509e4`
