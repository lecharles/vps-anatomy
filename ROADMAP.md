# VPS Anatomy — Roadmap & Ship Plan (Oct 9 – Dec 31, 2026)

Goal: a public engineering artifact that teaches live-server architecture on a
real machine, shipped as **v1.0 on December 18**. Reference bar:
`lecharles/llm-fine-tuner-agent-tester`.

Standing rules:
- Public artifact only: no secrets, env values, handoff files, person names,
  or brand claims in tracked content. `scripts/hygiene.sh` enforces.
- Security first, every commit: no hostname, public IP, port map, service
  inventory or provider identity in git — tree, messages, or history. Only the
  runtime scanner sees host facts; `scripts/hygiene.sh` enforces.
- The repo moves with real slice commits. `scripts/daily-train.sh` (system
  crontab, 05:00 local ≈ 12:00 UTC) runs a LOCAL-ONLY smoke check
  (`scripts/smoke.sh`); it never writes to git. Scanned data stays on the host
  in `data/`, which is gitignored. Zero LLM tokens.
- Pause switch: `PAUSE` file at repo root. Holiday freeze: Dec 19 – Jan 4.

## Big rocks

| Rock | Outcome | Window |
|------|---------|--------|
| R1 · History | scanner DB becomes charts | Oct 10 – Oct 26 |
| R2 · Trust | survives reboots; scanner is tested | Oct 18 – Nov 14 |
| R3 · Depth | lessons cite real code; flows measured live | Oct 28 – Nov 27 |
| R4 · Bar | CI, screenshots, installer, v1.0 release | Dec 1 – Dec 18 |

## Testing

- Smoke: `scripts/smoke.sh` — endpoints + schema + build freshness. Runs on
  every daily-train (05:00) and before any manual deploy. Local output only.
- Unit: pytest fixtures over the scanner — S11a–c (Oct 21–23).
- End-to-end: full user path in a real browser (load page, live data renders,
  theme switch, `/docs`). The owner runs these manually against the staging URL;
  the written E2E checklist landed with S18a → `docs/E2E-CHECKLIST.md`, so
  CI can adopt it later.

## Day-by-day calendar

Every date, October 10 through December 31. Slice letters under R1/R2/R3/R4.
Unassigned days are buffer/soak. Weekends marked (light) are small work.

### October

| Date | Item |
|------|------|
| Fri Oct 9 | train infra: hygiene gate, LICENSE, daily-train script, calendar — done |
| Fri Oct 9 | SD1 · SVG diagram pass (Architecture / Signal Flow / Data Flow) + plain-voice copy pass — done |
| Fri Oct 9 | SD2 · security scrub: host facts → gitignored files, history rewritten, daily-train made local-only — done |
| Sat Oct 10 (light) | S7a · `/api/trends/` — hourly rollup query + schema — done |
| Sun Oct 11 (light) | S7b · trends metric params (services, modules, ram, disk) — done |
| Mon Oct 12 | S7 merge · docs note, ROADMAP tick — done |
| Tue Oct 13 | S8a · trend bars component — SVG, sqrt scale, value labels — done |
| Wed Oct 14 | S8b · Home + Architecture get service/module series — done |
| Thu Oct 15 | S8c · period toggles day/week/month (dashboard language) — done |
| Fri Oct 16 | S9a · retention job: prune raw >60d, keep hourly rollups — done |
| Sat Oct 17 (light) | S9b · trends endpoints documented in Swagger — done |
| Sun Oct 18 (light) | S10a · systemd unit draft `vps-anatomy.service` — done |
| Mon Oct 19 | S10b · `/healthz` endpoint + enable, boot check — code done; enable pending root |
| Tue Oct 20 | S10c · log rotation; retire tmux launcher in docs — rotation done; full launcher drop awaits root enable of S10a unit |
| Wed Oct 21 | S11a · pytest scaffolding; `ss -tlnp` fixtures — done |
| Thu Oct 22 | S11b · catalog mapping + change-diff tests — done |
| Fri Oct 23 | S11c · empty-DB + first-scan baseline regressions (the v0.2 bug class) — done |
| Sat Oct 24 (light) | S12a · trends UI polish, hover detail — done |
| Sun Oct 25 (light) | S12b · bar labels + legend copy — done |
| Mon Oct 26 | **M1 · tag v0.4 (History + Trust complete)** — tagged Nov 12; root-enable of S10a unit still pending one interactive session |
| Tue Oct 27 | soak / buffer |
| Wed Oct 28 | S13a · Lesson 3 rows link to live `/api/services/` data — done |
| Thu Oct 29 | S13b · every port row cites real source or config path on disk — done |
| Fri Oct 30 | S14a · localhost hop-latency probes: design + first numbers — done |
| Sat Oct 31 (light) | S14b · Signal Flow renders measured hop ms — done |

### November

| Date | Item |
|------|------|
| Sun Nov 1 (light) | S14c · latency probe error states + fallback copy — done |
| Mon Nov 2 | S15a · "build your own scanner" guide: skeleton from `core/` — done |
| Tue Nov 3 | S15b · guide code excerpts (machine, ss, modules, diff) — done |
| Wed Nov 4 | S15c · guide review + linked from Lesson 3 — done |
| Thu Nov 5 | S16a · Changes feed filter chips (type · entity) — done |
| Fri Nov 6 | **G1 · Trust soak checkpoint** — 2 weeks of systemd + tests holding |
| Sat Nov 7 (light) | S16b · change events link to affected module pages — done |
| Sun Nov 8 (light) | S17a · contrast audit: tokens vs AA in all three themes — done |
| Mon Nov 9 | S17b · focus rings + keyboard nav between lessons — done |
| Tue Nov 10 | S17c · reader semantics pass (headings, landmarks) — done |
| Wed Nov 11 | S22 · Lesson 5 refresh with probe + trends data cited — done |
| Thu Nov 12 | S23 · Architecture tier live counts (services/modules per tier) — done |
| Fri Nov 13 | S24 · module detail mini-sparkline per resident — done |
| Sat Nov 14 (light) | **M2 · tag v0.5 (Trust complete)** |
| Sun Nov 15 | soak / buffer |
| Mon Nov 16 | S25 · docs audit: README claims vs behavior, fix deltas — done |
| Tue Nov 17 | S26 · OpenAPI cleanup: examples per endpoint — done |
| Wed Nov 18 | S27 · trends CSV export endpoint — done |
| Thu Nov 19 | S28 · tiny client-side lesson search — done |
| Fri Nov 20 | S29 · prev/next lesson navigation — done (burned Nov 19, early) |
| Sat Nov 21 (light) | S30 · `?theme=` deep-link shared by site + docs — done (burned Nov 20, early) |
| Sun Nov 22 | buffer |
| Mon Nov 23 | S31 · bundle size + gzip report; first optimization — done (burned Nov 21, early) |
| Tue Nov 24 | S32 · automated a11y check script (no tokens) — done (burned Nov 23, early) |
| Wed Nov 25 | S33 · mobile layout pass (375px) — done (burned Nov 24, early) |
| Thu Nov 26 | Thanksgiving — buffer |
| Fri Nov 27 | **G2 · tag v0.6 (Depth complete)** + release notes stub — stub shipped (`docs/RELEASE-NOTES.md`); tag HELD behind v0.5 (stamped Nov 27) |
| Sat Nov 28 – Sun Nov 29 | buffer |
| Mon Nov 30 | S18a · GitHub Actions: typecheck + build + pytest — done (burned Nov 25, early) |

### December

| Date | Item |
|------|------|
| Tue Dec 1 | S18b · CI runs hygiene gate on every push — done (burned Nov 30, early) |
| Wed Dec 2 | S18c · CI green + status badge in README — done (burned Dec 1, early) |
| Thu Dec 3 | S19a · README screenshots (VPS / Light / Academic) — done (isolated synthetic demo instance; capture path committed with the pixels) |
| Fri Dec 4 | S19b · `install.sh` one-command quickstart — done (burned on date; fresh clone proven end to end) |
| Sat Dec 5 (light) | S19c · quickstart verified on clean venv — done (clean path made real via user-level uv; proven on this host end to end: fresh clone → real .venv → day-zero boot → 31/31 → teardown) |
| Sun Dec 6 | buffer |
| Mon Dec 7 | S20a · CHANGELOG.md from commit history — done (burned Dec 6, early; every cited hash verified against the log) |
| Tue Dec 8 | S20b · tag v0.7 (Bar-up-to-now) — gate read Dec 7 (early), re-confirmed on date Dec 8: HELD (v0.5/v0.6 still ahead unfireable; tags don't invert) |
| Wed Dec 9 | S34 · signal-flow: today vs yesterday medians — done (burned Dec 7, early; day-folded `/api/latency/daily` + Day over day panel, suite 57→61) |
| Thu Dec 10 | S35 · machine events: uptime resets, reboots into Changes — done (burned Dec 8, early; `machine_rebooted` inferred from uptime vs scan gap, suite 61→69) |
| Fri Dec 11 | buffer |
| Sat Dec 12 (light) | buffer: fix whatever broke |
| Sun Dec 13 | buffer |
| Mon Dec 14 | S36 · final sweep part 1: links + copy — done (committed Dec 15 by the run that finished the dead run's tree; booked Dec 16) |
| Tue Dec 15 | S37 · final sweep part 2: schema + Swagger examples — done (burned Dec 16, late: the writing run died before committing; null-gap examples re-seated after the OpenAPI sanitizer, five new tests, suite 69→74, post-restart live proof) |
| Wed Dec 16 | S38 · v1.0 release notes draft — done (burned on date; v1.0.0 body drafted with every cited hash resolved against the log, held tags stated not skipped) |
| Thu Dec 17 | S39 · freeze prep: last pass, candidates tagged — done (burned on date: the hygiene gate now reads commit metadata and scans names from an out-of-repo denylist; stale CHANGELOG/notes numbers re-measured; held-tag candidates pinned, not fired) |
| **Fri Dec 18** | **G3 · v1.0.0 tag + release + pinned demo** |
| Dec 19 – Jan 4 | holiday freeze (cron skips; backlog note below) |

## Done

- [x] S1 v0.2 baseline · S2 design system (3 themes) · S3 scanner reliability
- [x] S4 content pass · S5 public-info hygiene · S6 themed Swagger at `/docs`
- [x] S6b docs third theme = stock Swagger Default · MIT LICENSE
- [x] T0 train infra: hygiene gate + daily-train (zero-LLM, local-only) + deploy-static
- [x] SD1 SVG diagrams: Architecture tiers, Signal Flow pipeline, Data Flow sequence
- [x] SD2 security scrub: host data out of tree and history; smoke-based cadence

## Backlog (2027)

Auth for any non-public endpoints · multi-host compare · report.md export ·
og:image dark screenshots · lessons per-module quizzes · scanner plugin API.
