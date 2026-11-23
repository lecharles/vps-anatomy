# Contrast Audit — S17a (Nov 8)

WCAG 2.1 relative-luminance ratios measured from the token values in
`frontend/src/index.css`, for every text pair the app actually renders:
body, bright, muted and faint text on `--bg`, `--panel` and `--code-bg`,
and every semantic color used as text on its own tint (chips, feed type
badges, live counts). Rule: ≥ 4.5:1 for normal text (AA), ≥ 3:1 for
large text and non-text UI (dots, strokes).

Method: standard formula — linearize sRGB channels
(`c/12.92` below 0.04045, `((c+0.055)/1.055)^2.4` above),
`L = 0.2126R + 0.7152G + 0.0722B`, ratio `(Lhi+0.05)/(Llo+0.05)`.
Tint backgrounds were measured as their token colors; rgba tints over
panels were composited before measuring.

## What failed before the fix

| Token | Theme | Measured pair | Before | After |
|-------|-------|---------------|--------|-------|
| `--text-faint` | dark | faint on panel / bg | **3.28 / 3.39** | 4.77 / 4.94 |
| `--text-faint` | light | faint on panel / bg | **2.79 / 2.58** | 4.97 / 4.59 |
| `--text-faint` | academic | faint on panel / bg | **2.86 / 2.98** | 4.72 / 4.93 |
| `--success` | light | green on panel / tint | **3.57 / 3.15** | 6.33 / 5.58 |
| `--success` | academic | green on panel / tint | **3.42 / 3.15** | 6.33 / 5.58 |
| `--warning` | light | amber on panel / tint | **3.86 / 3.41** | 5.36 / 4.74 |
| `--warning` | academic | amber on panel / tint | **3.70 / 3.41** | 5.20 / 4.74 |
| `--danger` | light | red on panel / tint | **4.65 / 3.92** | 5.98 / 5.04 |
| `--purple` | light | purple on panel / tint | **4.95 / 4.28** | 6.46 / 5.60 |

`faint` mattered most because it is not decoration: feed timestamps,
`seealso` lines, empty-state copy and footer text are all `faint` —
i.e. content, in 10.5–12.5px type. The semantic colors all appear as
small uppercase chips, so 3:1 "large text" was never an exemption.

## What passed unchanged

Every `--text` / `--text-bright` pair (12.9:1 to 17.2:1), `--muted`
everywhere (4.7–6.0), dark-theme `success`/`danger`/`warning`/`purple`
(5.4–11.9), academic-theme `danger` and `purple` (4.79 and 5.90 on their
tints — left untouched, a token that passes does not move),
`--primary-bright` as link color in all three themes
(5.1–5.9), and the S16a filter chips (new — measured at authoring
time; active chip is bright-on-primary-tint ≥ 5:1 in each theme).

`--teal`, `--coral` and `--info` were left alone: they only ever render
as SVG accents or dots — non-text UI, where the 3:1 bar is met with
headroom in all themes.

## Standing rule

New text colors enter through the token block, not through one-off
hex values.

## S32: the audit, scripted

`scripts/contrast-check.py` is this method as a gate: it reads the token
table from the CSS the browser actually receives (asset name live-read
from the landing page), computes the same relative-luminance ratios with
the same tint compositing, and fails on any rendered pair below its bar.
`--css FILE` measures a local stylesheet instead, for runs with no
server. The check runs inside `scripts/smoke.sh` on every run, so a
token that regresses fails the day's gates rather than waiting for a
human to notice.

Scripting the audit also corrected two things about the audit itself:

1. **Scope, honestly.** The prose above claims every text token was
   measured on `--code-bg`; only `.kbd` ever paints that background, and
   it always paints `--text-bright` (15:1 in every theme). The grid is
   now measured against rendered reality — the hypothetical
   faint/muted-on-code-bg pairs sat at 4.35–4.49 and measure as noise.
2. **One pair the manual audit never measured.** `--primary-bright` is
   used as text on the primary tint all over the app (`.num-tag`,
   `.chip.port`, `.takeaway b`, the `.on` toggle states). Measured:
   4.35:1 in the dark theme — a fail hiding in plain sight for three
   weeks. The token moved, exactly as in the table above: dark
   `--primary-bright` #7C74F2 → #877FF3, now 4.91 on the tint and 5.7–5.9
   as link text; light (5.11) and academic (5.19) passed unchanged and
   stand untouched — a token that passes does not move.
