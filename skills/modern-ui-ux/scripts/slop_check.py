#!/usr/bin/env python3
"""Scan front-end source for common generic-AI design tells.

Usage:
  python3 scripts/slop_check.py <file-or-dir> [...]   # scan HTML/CSS/JSX/TSX/Vue/Svelte
  python3 scripts/slop_check.py --list                # list rules

Findings are prompts to look closer, not automatic defects (see references/anti-ai-slop.md).
Silence a line with a comment containing:  slop-ok: <rule-id>
Exit code: 0 = clean, 2 = findings.
"""
import os
import re
import sys

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".svelte-kit", "out", "coverage", "vendor"}

RULES = [
    ("gradient-text", r"background-clip\s*:\s*text|bg-clip-text",
     "Gradient text: emphasise with weight, size or one solid accent instead."),
    ("ai-gradient", r"(purple|violet|indigo|fuchsia)-\d{3}.{0,40}(blue|cyan|pink)-\d{3}|#(7c3aed|8b5cf6|a855f7|6366f1).{0,80}#(3b82f6|06b6d4|ec4899)",
     "Purple-to-blue gradient: the default AI palette. Derive colour from the product's world."),
    ("hard-offset-shadow", r"box-shadow\s*:\s*-?\d+px\s+-?\d+px\s+0(px)?\s|shadow-\[\d+px_\d+px_0",
     "Hard offset shadow: only for a deliberately neobrutalist brand."),
    ("side-tab-accent", r"border-left\s*:\s*[3-9]px\s+solid|border-l-[4-8]\b",
     "One-sided accent bar: use a full border, tint or leading icon."),
    ("bounce-easing", r"cubic-bezier\([^)]*-0?\.\d+[^)]*1\.[1-9]|cubic-bezier\([^)]*,\s*1\.[2-9]|ease-bounce|elastic|spring\(.*bounce",
     "Bounce/elastic easing on UI: use exponential ease-out."),
    ("extreme-tracking", r"letter-spacing\s*:\s*-0?\.0[5-9]em|letter-spacing\s*:\s*-0?\.[1-9]em|tracking-\[-0?\.0[5-9]em\]",
     "Tracking tighter than -0.04em: crushed letters."),
    ("overused-font", r"font-family\s*:\s*['\"]?(Inter|Roboto|Arial|Helvetica|system-ui)\b",
     "Overused default font: fine for body if chosen, but give the display voice character."),
    ("radial-glow", r"radial-gradient\([^)]*(transparent|rgba\([^)]*0?\.[0-3]\))",
     "Radial halo/spotlight glow: decoration standing in for content."),
    ("decorative-stripes", r"repeating-linear-gradient",
     "Repeating stripes/grid background: only when the subject has one."),
    ("pulsing-dot", r"animate-pulse|animate-ping|animation\s*:[^;]*pulse",
     "Pulsing indicator: only for genuinely live state."),
    ("marquee", r"<marquee|animate-marquee|@keyframes\s+marquee",
     "Auto-scrolling marquee: use a static row or a user-controlled carousel."),
    ("justified-text", r"text-align\s*:\s*justify|\btext-justify\b",
     "Justified text: uneven word gaps; left-align."),
    ("all-caps-body", r"<p[^>]*class=\"[^\"]*\buppercase\b",
     "All-caps paragraph: caps only on short labels."),
    ("tiny-text", r"font-size\s*:\s*(9|10|11)px|text-\[(9|10|11)px\]",
     "Text under 12px: raise to 12px (meta) / 14px (dense UI) / 16px (body)."),
    ("hidden-at-rest", r"opacity\s*:\s*0\s*;[^}]*(data-aos|reveal|fade)|data-aos=",
     "Content invisible until JS animates it: animate from a visible state."),
    ("emoji-icon", r"<(button|a|span|div|li|h[1-6])[^>]*>\s*[\U0001F300-\U0001FAFF☀-➿]",
     "Emoji used as an icon: use one stroke icon library or authored SVG."),
    ("generic-claim", r"\b(world-class|enterprise-grade|next-generation|next-gen|cutting-edge|best-in-class|revolutionary|seamless(ly)?|supercharge)\b",
     "Generic marketing claim: replace with a specific, checkable one."),
    ("not-x-y-cadence", r"Not (just )?an? [A-Za-z ]{2,30}\.\s+An? [A-Za-z ]{2,30}\.",
     "'Not X. Y.' slogan cadence: say what it does."),
    ("eyebrow-label", r"class=\"[^\"]*\b(eyebrow|kicker|overline)\b",
     "Eyebrow/kicker label: use at most once; let headings carry themselves."),
    ("user-scalable-no", r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b",
     "Zoom disabled: accessibility failure."),
    ("outline-none", r"outline\s*:\s*(none|0)\b",
     "Focus outline removed and no :focus-visible style in this file: add a visible replacement."),
]

COMPILED = [(rid, re.compile(rx, re.IGNORECASE), msg) for rid, rx, msg in RULES]


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in files:
                if os.path.splitext(f)[1].lower() in EXTS and not f.endswith(".min.css") and not f.endswith(".min.js"):
                    yield os.path.join(root, f)


def scan(path):
    out = []
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            lines = fh.readlines()
    except OSError:
        return out
    has_focus_visible = any("focus-visible" in l for l in lines)
    for n, line in enumerate(lines, 1):
        if len(line) > 2000:
            continue
        for rid, rx, msg in COMPILED:
            if rid == "outline-none" and (has_focus_visible or "box-shadow" in line):
                continue
            if rx.search(line) and f"slop-ok: {rid}" not in line:
                out.append((path, n, rid, msg))
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--list":
        for rid, _, msg in RULES:
            print(f"{rid:20} {msg}")
        return 0
    findings = [f for path in iter_files(argv) for f in scan(path)]
    counts = {}
    for path, n, rid, msg in findings:
        print(f"{path}:{n}  [{rid}] {msg}")
        counts[rid] = counts.get(rid, 0) + 1
    if findings:
        print(f"\n{len(findings)} finding(s): " + ", ".join(f"{k} x{v}" for k, v in sorted(counts.items())))
        print("Source scan only. Contrast, overflow, rhythm and stragglers need a rendered page.")
        return 2
    print("No source-level tells found. Still check the rendered page against the Craft floor.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
