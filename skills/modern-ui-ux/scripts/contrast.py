#!/usr/bin/env python3
"""WCAG 2.x contrast checker. Accepts hex, rgb(), or oklch() colours.

Usage:
  python3 contrast.py "#1f2937" "#ffffff"
  python3 contrast.py "oklch(56% 0.016 262)" "oklch(99.5% 0.003 262)"
  python3 contrast.py --pairs fg1,bg1 fg2,bg2 ...

Reports ratio and pass/fail for: normal text AA (4.5), large text AA (3.0),
UI components/focus (3.0), normal text AAA (7.0).
"""
import math
import re
import sys


def _srgb_from_linear(c):
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def parse(color):
    s = color.strip().lower()
    if s.startswith("#"):
        h = s[1:]
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h[:3])
        h = h[:6]
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    m = re.match(r"rgba?\(([^)]+)\)", s)
    if m:
        parts = re.split(r"[ ,/]+", m.group(1).strip())
        return tuple(float(p.rstrip("%")) / (100 if p.endswith("%") else 255) for p in parts[:3])
    m = re.match(r"oklch\(([^)]+)\)", s)
    if m:
        parts = re.split(r"[ ,/]+", m.group(1).strip())
        L = float(parts[0].rstrip("%")) / (100 if parts[0].endswith("%") else 1)
        C = float(parts[1])
        H = math.radians(float(parts[2].replace("deg", "")))
        a, b = C * math.cos(H), C * math.sin(H)
        l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
        m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
        s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
        r = 4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_
        g = -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_
        bl = -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_
        return tuple(_srgb_from_linear(v) for v in (r, g, bl))
    if s in ("white", "#fff"):
        return (1.0, 1.0, 1.0)
    if s == "black":
        return (0.0, 0.0, 0.0)
    raise ValueError(f"Unsupported colour: {color}")


def luminance(rgb):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = sorted((luminance(parse(fg)), luminance(parse(bg))), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def report(fg, bg):
    r = ratio(fg, bg)
    ok = lambda t: "PASS" if r >= t else "FAIL"
    print(f"{fg}  on  {bg}:  {r:.2f}:1")
    print(f"  text AA (4.5)   {ok(4.5)}   large/UI AA (3.0)   {ok(3.0)}   text AAA (7.0)   {ok(7.0)}")
    return r


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--pairs":
        worst = min(report(*p.split(",", 1)) for p in argv[1:])
        return 0 if worst >= 4.5 else 1
    if len(argv) != 2:
        print(__doc__)
        return 2
    return 0 if report(argv[0], argv[1]) >= 4.5 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
