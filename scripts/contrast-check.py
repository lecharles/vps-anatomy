#!/usr/bin/env python3
"""S32 — the S17a contrast audit, scripted.

Re-measures every text pair the app renders, with the exact method the
manual audit used (docs/CONTRAST-AUDIT.md): WCAG 2.1 relative luminance,
rgba/hex-alpha tint backgrounds composited over the panel before
measuring, bar 4.5:1 for text and 3:1 for non-text UI.

The token table is READ, never copied: by default the script fetches the
CSS the browser actually receives (asset name live-read from the landing
page, never hardcoded), so the measurement applies to what ships — and a
token that exists in source but not in the served bundle fails the gate.
`--css FILE` measures a local file instead (the frontend source, or a
saved bundle), for runs with no server.

Output is design-token names and ratios only — no host facts, ever.
Exit 0 when every pair passes, 1 when any pair fails.

Usage:
  python3 scripts/contrast-check.py [BASE_URL]        # served bundle
  python3 scripts/contrast-check.py --css FILE        # local CSS
"""
import re
import sys
import urllib.request

BASE_DEFAULT = "http://127.0.0.1:8093"

# ---------------------------------------------------------------- color math
def parse_color(v):
    """Return (r, g, b, a) 0..1 floats, or None if v is not a plain color."""
    v = v.strip().lower()
    m = re.fullmatch(r"#([0-9a-f])([0-9a-f])([0-9a-f])", v)
    if m:
        return tuple(int(c * 2, 16) / 255 for c in m.groups()) + (1.0,)
    m = re.fullmatch(r"#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})?", v)
    if m:
        r, g, b = (int(x, 16) / 255 for x in m.groups()[:3])
        a = int(m.group(4), 16) / 255 if m.group(4) else 1.0
        return (r, g, b, a)
    m = re.fullmatch(r"rgba?\(([^()]+)\)", v)
    if m:
        parts = [p.strip() for p in re.split(r"[,\s/]+", m.group(1)) if p.strip()]
        if len(parts) >= 3:
            def chan(p):
                return float(p[:-1]) / 100 if p.endswith("%") else float(p) / 255
            rgb = [chan(p) for p in parts[:3]]
            a = float(parts[3]) if len(parts) > 3 else 1.0
            return tuple(rgb) + (a,)
    return None

def composite(fg, bg):
    """Premultiply fg (with its alpha) over an opaque bg; returns opaque rgb."""
    r = fg[3] * fg[0] + (1 - fg[3]) * bg[0]
    g = fg[3] * fg[1] + (1 - fg[3]) * bg[1]
    b = fg[3] * fg[2] + (1 - fg[3]) * bg[2]
    return (r, g, b)

def lum(rgb):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(fg_rgb, bg_rgb):
    a, b = lum(fg_rgb), lum(bg_rgb)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)

# ---------------------------------------------------------------- token read
SELECTORS = {
    "dark":     lambda s: s.strip().startswith(":root"),
    "light":    lambda s: re.search(r'\[data-theme=["\']?light["\']?\]', s),
    "academic": lambda s: re.search(r'\[data-theme=["\']?academic["\']?\]', s),
}
DECL = re.compile(r"--([a-z][a-z0-9-]*)\s*:\s*([^;{}]+)")

def read_themes(css):
    """{theme: {token: color-tuple}} — token blocks merged in document order."""
    # strip block comments first: the SOURCE css annotates every token
    # (e.g. "/* S17a: was #62666D */") and the served bundle does not —
    # both inputs must measure identically, or the local mode lies
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    themes = {name: {} for name in SELECTORS}
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        sel = sel.strip()
        for name, match in SELECTORS.items():
            if match(sel):
                for tok, val in DECL.findall(body):
                    c = parse_color(val)
                    if c:  # fonts, radii etc. parse as None and are skipped
                        themes[name][tok] = c
    return themes

# ---------------------------------------------------------------- the pairs
# The grid docs/CONTRAST-AUDIT.md measured, corrected to pairs that ACTUALLY
# RENDER (measuring a hypothetical pair is noise; the audit's prose claimed
# every text token on code-bg, but only .kbd paints code-bg and it always
# paints text-bright):
#   - the four text tokens on bg and panel; text-bright alone on code-bg
#   - each semantic color used as small-caps chip/badge text, on panel and
#     on its own tint (rgba tints composited over the panel first)
#   - primary-bright: as chip/pill text on panel and on primary-tint
#     (.num-tag, .chip.port, .takeaway b, toggle .on — a rendered pair the
#     manual audit never measured; S32's first catch)
#   - primary-bright as link text on bg/panel (the audit's link measure)
#   - the S16a active chip: text-bright on primary tint
#   - teal/coral/info at the 3:1 non-text bar: they only ever render as
#     SVG accents and dots (grep-verified, not tradition)
TEXT_TOKENS = ["text", "text-bright", "text-muted", "text-faint"]
SEMANTIC_ON_PANEL = ["success", "danger", "warning", "purple", "primary-bright"]
NONTEXT_UI = ["teal", "coral", "info"]
BAR_TEXT, BAR_UI = 4.5, 3.0

def measure(themes):
    """[(theme, description, bar, ratio-or-None)] — None means a token is
    missing from the table and the pair cannot be measured (that is a
    FAIL: the gate refuses to grade what it cannot see)."""
    results = []
    def add(theme, desc, fg_tok, bg_tok, bar, over=None):
        t = themes[theme]
        fg, bg = t.get(fg_tok), t.get(bg_tok)
        if fg is None or bg is None:
            results.append((theme, desc, bar, None))
            return
        if over is not None:
            # the token is a tint that renders over the panel — composite
            # first, measure after, exactly the audit's method
            base = t.get(over)
            if base is None:
                results.append((theme, desc, bar, None))
                return
            bg = composite(bg, base)
            desc += f" [{bg_tok} over {over}]"
        else:
            bg = composite(bg, (0.0, 0.0, 0.0)) if bg[3] < 1 else bg[:3]
        results.append((theme, desc, bar, ratio(composite(fg, bg), bg)))

    for theme in ("dark", "light", "academic"):
        for fg in TEXT_TOKENS:
            for bg in ("bg", "panel"):
                add(theme, f"{fg} on {bg}", fg, bg, BAR_TEXT)
        add(theme, "text-bright on code-bg (.kbd)", "text-bright", "code-bg", BAR_TEXT)
        for tok in SEMANTIC_ON_PANEL:
            add(theme, f"{tok} on panel (chip/badge text)", tok, "panel", BAR_TEXT)
            tint = "primary-tint" if tok == "primary-bright" else f"{tok}-tint"
            add(theme, f"{tok} on its tint", tok, tint, BAR_TEXT, over="panel")
        for bg in ("bg", "panel"):
            add(theme, f"primary-bright link on {bg}", "primary-bright", bg, BAR_TEXT)
        add(theme, "active chip: text-bright on primary tint",
            "text-bright", "primary-tint", BAR_TEXT, over="panel")
        for tok in NONTEXT_UI:
            add(theme, f"{tok} on panel (non-text UI)", tok, "panel", BAR_UI)
    return results

# ---------------------------------------------------------------- main
def main():
    args = sys.argv[1:]
    if args and args[0] == "--css":
        if len(args) != 2:
            sys.exit("usage: contrast-check.py [BASE_URL] | --css FILE")
        css = open(args[1]).read()
        source = f"file {args[1]}"
    else:
        base = args[0] if args else BASE_DEFAULT
        page = urllib.request.urlopen(base.rstrip("/") + "/", timeout=8).read().decode()
        href = re.search(r'/assets/[A-Za-z0-9._-]+\.css', page)
        if not href:
            sys.exit(f"contrast-check: landing page at {base} references no /assets CSS — is a build deployed?")
        url = base.rstrip("/") + href.group(0)
        css = urllib.request.urlopen(url, timeout=8).read().decode()
        source = f"served bundle {href.group(0)}"

    themes = read_themes(css)
    results = measure(themes)
    print(f"contrast-check — {len(results)} pairs from the {source} token table (WCAG 2.1)")
    fails = 0
    for theme, desc, bar, r in results:
        if r is None:
            print(f"  FAIL {theme:<9} {desc:<52} token missing from the table")
            fails += 1
        elif r >= bar:
            print(f"  ok   {theme:<9} {desc:<52} {r:5.2f}:1  (bar {bar})")
        else:
            print(f"  FAIL {theme:<9} {desc:<52} {r:5.2f}:1  need ≥{bar}")
            fails += 1
    total = len(results)
    if fails:
        print(f"contrast-check: {total - fails}/{total} pass — {fails} pair(s) FAIL")
        sys.exit(1)
    print(f"contrast-check: {total}/{total} pass — every rendered pair meets its bar")

if __name__ == "__main__":
    main()
