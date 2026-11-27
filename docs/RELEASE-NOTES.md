# Release Notes

Stub landed with the G2 calendar row (Nov 27): the words the Depth milestone
shipped, written down before any tag can carry them. Read the status line
first — **the only tag that exists today is `v0.4`**. Nothing in this file
claims a release that `git tag` does not show.

| Version | Status |
|---------|--------|
| v0.4 | **TAGGED** — History + Trust, Nov 12 |
| v0.5 | DRAFT — waits on the Trust soak decision (see below) |
| v0.6 | DRAFT — Depth is complete in code; the tag waits on v0.5, because tags don't invert |

## v0.4 — History + Trust (tagged Nov 12)

The scanner's SQLite history became charts: hourly rollups behind
`/api/trends/` with metric params and day/week/month toggles, SVG trend
bars with value labels on Home and Architecture, a retention job that
prunes raw rows past 60 days while keeping the hourly archive, and a
pytest scaffolding over the scanner's fixtures. The dashboard stopped
describing a remembered server and started describing the live one.

## v0.5 — Trust (DRAFT, held)

Everything the code owes for this tag already exists: the regression suite
(57 tests, deterministic, born Nov 11), `/healthz`, log rotation, and a
systemd unit file on disk. The held part is not code — it is time. The
checkpoint asks for two weeks of *systemd + tests* holding; the test half
turned true on Nov 25 (day 14 of 14), the systemd half never started
because installing the unit needs one interactive root session the project
owner has not run. The tag fires on whichever honest clock completes: a
recorded decision in the commit ledger to count the tests-only soak, or
fourteen real days after the unit is actually enabled. Until one of those
exists on disk, this section stays a draft and `v0.5` stays untagged.

## v0.6 — Depth (DRAFT, held behind v0.5)

Depth's promise was that every diagram, lesson, and number points at
reality, and a stranger can reproduce the machinery. What actually shipped,
in plain voice:

- **Lessons cite the live machine.** Lesson 3 rows link to the services
  endpoint they describe; every port row names a real source or config
  path on disk; Lesson 5 reads like it was written with the probe numbers
  and trend archive open (because it was). (S13a–b, S22)
- **Hops are measured, not asserted.** Localhost latency probes run on the
  scan cadence, publish median milliseconds into the Signal Flow diagram,
  and say so honestly when a measurement is missing. (S14a–c)
- **The scanner teaches itself.** A build-your-own-scanner guide excerpts
  the real `core/` code — machine facts, socket tables, kernel modules,
  successive-scan diffs — and Lesson 3 links into it. (S15a–c)
- **The change feed became navigable.** Filter chips by type and entity,
  each event linking to the module page it affected. (S16a–b)
- **Accessibility moved from claim to gate.** A contrast audit across all
  three themes, focus rings and keyboard travel between lessons, a reader
  semantics pass for headings and landmarks — and the audit itself is now
  a script that runs inside the daily smoke check, so a regressed token
  fails the day's gates instead of waiting for a human eye. (S17a–c, S32)
- **Live counts everywhere.** Architecture tiers carry real service and
  module counts; module pages draw a mini-sparkline per resident from the
  hourly archive. (S23–S24)
- **The docs keep up with the code.** A README-claims-vs-behavior audit,
  an example on every OpenAPI endpoint, a CSV export of the trend archive,
  client-side lesson search, prev/next navigation. (S25–S29)
- **Shareable, cheap, and phone-shaped.** A `?theme=` deep link with one
  shared theme contract across site and docs; a bundle report that books
  the bytes a browser actually pays — and the first optimization that
  moved them, 318 KB to 99 KB on the wire; a mobile pass at 375px where
  wide charts scroll at their designed size instead of shrinking to mush.
  (S30–S33)

One slice of the *next* milestone is already live: every push now gets
typecheck, build, and the suite on a clean machine via CI. That belongs to
the Bar release, not this one, and is noted here only so nobody reads v0.6
notes as pre-CI. (S18a)

When this tag fires, the release body is this section — plus whatever the
Bar milestone has stacked up by then. It cannot fire before `v0.5` does;
that is a property of git tags, not a preference.
