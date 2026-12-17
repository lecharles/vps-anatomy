# Release Notes

Stub landed with the G2 calendar row (Nov 27); the v1.0 body was drafted
with S38 (Dec 16), two days before its gate. Read the status line
first — **the only tag that exists today is `v0.4`**. Nothing in this file
claims a release that `git tag` does not show.

| Version | Status |
|---------|--------|
| v0.4 | **TAGGED** — History + Trust, Nov 12 |
| v0.5 | DRAFT — waits on the Trust soak decision (see below) |
| v0.6 | DRAFT — Depth is complete in code; the tag waits on v0.5, because tags don't invert |
| v0.7 | DRAFT — Bar-up-to-now; gate read Dec 8 found it held behind the same two decisions |
| v1.0 | **DRAFTED Dec 16** — the body below is written; the tag, the release, and the pinned demo fire with G3 on Dec 18 if their preconditions read true that morning |

### Candidates pinned Dec 17 (S39 — freeze prep; pinned is not tagged)

If a held gate ever turns true, these are the commits each tag would
point at, resolved against the real history (the S20a rule):

| Tag | Candidate | What fixes it there |
|-----|-----------|-------------------|
| v0.5 | `ee05b1b` | The commit `v0.4` already peels to — Trust's code scope finished inside v0.4, so this tag would add elapsed time, not new commits; that is stated rather than dressed up |
| v0.6 | `b2558e4` | The last commit of the Depth era (Nov 29), one before the first Bar burn |
| v0.7 | the commit this file is read in | The last Bar-era burn, freeze prep included |
| v1.0.0 | G3's morning HEAD | Recorded in the ledger's Dec 17 stamp; re-resolved if anything lands before the gate |

Pinning a candidate is bookkeeping, not a release: `git tag` still shows
exactly one tag, `v0.4`, and nothing here fires a tag that the
preconditions have not earned.

## v0.4 — History + Trust (tagged Nov 12)

The scanner's SQLite history became charts: hourly rollups behind
`/api/trends/` with metric params and day/week/month toggles, SVG trend
bars with value labels on Home and Architecture, a retention job that
prunes raw rows past 60 days while keeping the hourly archive, and a
pytest scaffolding over the scanner's fixtures. The dashboard stopped
describing a remembered server and started describing the live one.

## v0.5 — Trust (DRAFT, held)

Everything the code owes for this tag already exists: the regression suite
(74 tests today, deterministic, born Nov 11 — it has only grown since the
era this tag covers), `/healthz`, log rotation, and a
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

## v1.0.0 — the whole artifact (DRAFTED Dec 16, tag gate G3 Dec 18)

What this is, in one paragraph: a public, self-teaching dashboard of a
real live server — the scanner, the history, the charts, the course —
where the machine it runs on stays private by construction. Host facts
exist only in a gitignored runtime database; every tracked file passes a
hygiene gate that runs on every push; the screenshots are real pixels of
a synthetic demo machine, never of the serving one; and the teaching
copy is re-measured against the tree it describes, because a docs site
that outlives its claims teaches the wrong lesson.

**What v1.0 adds on top of the Depth milestone** (all hashes live in the
changelog and the ledger; each was burned as a real commit):

- **A bar a stranger can lean on.** CI runs typecheck, build, the test
  suite, and the hygiene gate on every push (`1bfebb5`, `d7ab203`), with
  a README badge whose color was fetched from GitHub's own API before it
  was claimed (`f687cc2`). `./install.sh` takes a fresh clone to a
  running app with no sudo (`d89183b`), and the clean-venv path was made
  real and proven end to end, including the failure mode it routes
  around (`9975f98`). A CHANGELOG where every cited hash was resolved
  against the actual history before the file was committed (`ac35fbd`).
- **The feed learns time and boots.** Signal flow folds into whole-UTC-day
  medians with the gap-not-zero contract kept a level up (`a03b45d`), and
  the Changes feed infers reboots from uptime versus the scan gap — an
  event that an app bounce can never fake, proven by two bounces that
  correctly claimed nothing (`d1e207f`).
- **The final sweep.** Deep links into the lessons actually land on the
  lessons (`db388e4`); the API docs no longer print the opposite of the
  site's core contract — an OpenAPI quirk that silently deleted null
  keys from the very examples documenting stated gaps was found by
  reading the site against its own promise, reproduced against the
  installed library, fixed with a re-seating pass, and pinned by five new
  tests that hold every example to its declared schema (`5b18606`).

**The contracts v1.0 ships with**: absence is stated, never zero-filled
(every null in this API is a sentence, not a bug); measured, not promised
(every millisecond on the diagrams is a probe that ran); the public tree
carries no host facts, no secrets, no person names — enforced by a gate,
not by hope; the test suite is deterministic and runs on every push
(74 tests); the daily smoke checks (31) run before any deploy.

**What v1.0 deliberately does not claim**: that `v0.5`–`v0.7` fired —
they remain held behind one recorded owner decision (or a real systemd
enablement), and the tag chain will not invert to make the table look
tidy. If G3 reads those holds still true on Dec 18, the release ships
with this honesty inside it, not stapled on after. The pinned demo the G3
row promises is the synthetic `anatomy-demo` world the screenshot
pipeline already builds — pixels of a machine that is not this one.
