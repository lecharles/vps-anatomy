# End-to-End Checklist (the browser pass)

The automated gates prove the parts: 57 pytest tests on synthetic scan
data, 31 smoke checks against the live host, the scripted contrast audit,
the wire-size report, CI typecheck/build/test on every push (`.github/
workflows/ci.yml`). None of them can see the thing a visitor sees: a
pixel on a screen, in order, with a finger on the keyboard. This file is
that pass. It is written for a human first and for a browser-automation
job later — every line is one action with one observable answer, no
judgment calls.

**Setup.** Point `BASE` at any running deployment and open it in a real
browser. This checklist deliberately names no host, no provider, and no
non-local port; the app itself draws the machine's own facts at runtime,
which is exactly why they never appear in committed content.

```sh
export BASE=http://127.0.0.1:8093   # or your deployment's URL
```

A pass is all boxes checked against the same running instance. Anything
that fails is a bug or a lie in this document — fix the smaller one.

## 1. First load (Home)

- [ ] `/` renders without a spinner stuck open; no console errors.
- [ ] The machine row shows real runtime facts (hostname, IP, cores,
      RAM, uptime) — they came from `/api/machine/`, not from a string
      baked into the page.
- [ ] The services list is non-empty, and each port row cites a source:
      a module attribution or a config path, or the stated fallback
      "no config on disk" — never a blank.
- [ ] `/healthz` in a spare tab answers `{"status": "ok", ...}` with a
      small `seconds_since_last_scan`.

## 2. Live data renders (it must be *this machine's* numbers)

- [ ] Trend bars show an hourly series, not flat placeholders; the
      ceiling label survives a resize.
- [ ] Period toggles (24h / 7d / 30d) refetch and relabel; the window
      named in the UI is the window the bars show.
- [ ] A module page (`/modules/<id>`) shows the 24h sparkline; hours
      with no scan read as gaps (faint tick), never as silent zeros.
- [ ] Signal Flow shows measured hop ms per resident; an unanswered
      probe stays visible as a stated gap ("no answer"), and the block
      carries its age ("block from Xm ago").
- [ ] Changes feed lists real events; the type · entity chips filter
      it, `aria-pressed` matches the visible state, and the 24h pills
      stay put (they are intentionally unfiltered).
- [ ] Trends CSV: the export link downloads a file whose columns are
      the metrics you selected, empty cells for unrecorded values —
      open it; no fake zeros.

## 3. Themes (three faces, one contract)

- [ ] The toggle cycles all three looks (vps / light / academic);
      reload keeps the choice (the shared `vps.theme` key).
- [ ] `/lessons?theme=academic` lands academic even when the saved
      choice was different — the URL wins over the key.
- [ ] A param naming a look the page cannot draw is rewritten in the
      address bar to what was actually painted; no visible `?theme=`
      ever lies.
- [ ] Switching themes rewrites the URL in place (replaceState): the
      back button never walks through your theme changes.
- [ ] An app visitor with academic saved opens `/docs?theme=vps` in a
      side tab and comes back — the app tab still shows academic
      after reload (deep links persist; plain visits write nothing).
- [ ] `/docs` offers its own three faces (the stock UI is one of them)
      and honors `?theme=` under the same rule.
- [ ] Text is readable in all three themes — the scripted audit
      (`scripts/contrast-check.py`, 75 rendered pairs, WCAG AA bars)
      runs in smoke daily, but give the lessons page one honest glance
      in academic light anyway; gates catch numbers, eyes catch layout.

## 4. Keyboard and reader semantics

- [ ] The very first Tab lands on the skip link, and activating it
      reaches main content.
- [ ] Focus is always visible with a ring — Tab through the top bar,
      the period toggles, a lesson article.
- [ ] Inside the lessons page: ← / → walk between articles, Home / End
      jump to first / last; the article only takes the key when it
      itself holds focus (arrow keys still scroll normally elsewhere).
- [ ] Every lesson ends with a prev/next row: real links (middle-click
      opens the neighbor), and a position count.
- [ ] Headings nest (page → section → card) and the header/nav/main/
      footer landmarks are real, not styled divs.

## 5. Lesson search

- [ ] Typing in the search input filters the six lessons by their own
      rendered text; the live count says "N of 6".
- [ ] A phrase that appears in no lesson gives the stated answer: the
      no-hits panel names what the course covers and offers clear.
- [ ] Escape clears the search and focus returns sensibly.
- [ ] With a search active, the arrows walk only the visible matches,
      and the prev/next count reads against the match set ("2 of 4",
      never a stale "of 6").

## 6. Phone width (375px)

- [ ] Resize to 375px (or a real phone): the page does not scroll
      sideways — the runtime hostname/IP/config tokens wrap inside
      their slots instead of shoving the layout.
- [ ] Wide charts and diagrams scroll inside their own strips at
      designed size — labels are ~10px, not 3.5px mush.
- [ ] Tap targets on the phone layout are comfortable (~33–36 px);
      gutters and card padding visibly tightened.

## 7. Wire honesty (what the browser pays)

- [ ] DevTools Network, first visit, no cache: HTML + JS + CSS arrive
      gzipped and the paid total is near the bundle-report budget
      (~99 KB compressed on first paint), not the raw ~318 KB.
- [ ] A plain `curl $BASE/` (no gzip offer) still returns readable
      bytes — compression is an offer honored, never a requirement.

## Adopting this into CI later

Lines 1–5 are DOM-assertable and the natural first candidates for a
headless-browser job; 6 and 7 are viewport/network measurements an
automation can approximate (screenshot diff + wire bytes). The rule for
adoption is the same rule this repo already ships by: a client feature
counts as tested only against the bytes the browser actually receives —
test the served bundle, never the source file.
