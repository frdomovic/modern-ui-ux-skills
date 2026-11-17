# Visual Foundations

Colour, typography, spacing, layout, shape, elevation, iconography, imagery and token architecture.
Everything here maps onto `assets/tokens.css`. Use semantic tokens in components (`--bg`, `--surface`, `--surface-2`, `--text`, `--text-2`, `--text-3`, `--primary`, `--border`), the spacing scale (`--s-1` ... `--s-24`), the type scale (`--step--1` ... `--step-5`), radii (`--r-*`), shadows (`--shadow-1..4`) and motion (`--dur-*`, `--ease-*`). Never paste raw hex into components.

---

## 1. Colour

### 1.1 Why OKLCH

| Property | HSL / hex | OKLCH |
|---|---|---|
| Perceptual lightness | No (HSL 50% yellow is far brighter than 50% blue) | Yes: same L = same perceived lightness across hues |
| Predictable ramps | Hand-tuned per hue | Step L linearly, keep C/H, ramps line up across hues |
| Wide gamut (P3) | No | Yes, chroma above sRGB is clipped gracefully |
| Theming by one number | Awkward | Change `--hue`, everything follows |
| Support | Universal | All evergreen browsers since 2023 (Safari 15.4, Chrome 111, Firefox 113) |

`oklch(L C H / alpha)`: L 0-100%, C 0-~0.37 (practical UI 0-0.22), H 0-360.

### 1.2 Building a ramp

Rule: fix hue, step lightness, and arc chroma (low at both ends, peak around L 55-65%).

| Step | L | C (brand) | C (neutral) | Typical use |
|---|---|---|---|---|
| 50 | 97% | 0.02 | 0.005 | Soft backgrounds, selected rows |
| 100 | 93% | 0.05 | 0.007 | Hover fill, badges |
| 200 | 88% | 0.08 | 0.010 | Borders on tinted surfaces |
| 300 | 78% | 0.12 | 0.012 | Dark-mode primary |
| 400 | 68% | 0.17 | 0.014 | Illustrations, charts |
| 500 | 58% | 0.20 | 0.016 | Brand mark, large accents |
| 600 | 51% | 0.21 | 0.016 | Light-mode primary (white text passes 4.5:1) |
| 700 | 44% | 0.19 | 0.016 | Hover/pressed, links on white |
| 800 | 36% | 0.15 | 0.014 | Text on soft brand bg |
| 900 | 28% | 0.11 | 0.012 | Headings on brand-50 |

Hue shifting: for warm hues (yellow/orange) rotate hue 5-15 degrees toward red at the dark end, otherwise dark yellows go olive/muddy. Yellow primary is hard: keep it as accent, use dark text on it.

```css
:root {
  --hue: 262;
  --b-500: oklch(58% 0.20 var(--hue));
  /* derive states without new tokens */
  --primary-hover: oklch(from var(--primary) calc(l - 0.07) c h);   /* relative colour syntax: Chrome 119, Safari 18, FF 128 */
  --primary-tint:  color-mix(in oklch, var(--primary) 12%, var(--surface));
}
```

`color-mix()` is safe everywhere evergreen. Relative colour syntax `oklch(from ...)` is Baseline 2024; provide a static fallback first if older Safari matters.

### 1.3 Proportion: 60-30-10

| Share | Role | Tokens |
|---|---|---|
| ~60% | Dominant neutral background | `--bg`, `--surface` |
| ~30% | Secondary neutral structure: cards, sidebars, borders, secondary text | `--surface-2`, `--border`, `--text-2` |
| ~10% | Accent: primary actions, active states, focus, key data | `--primary`, `--primary-soft`, `--focus-ring` |

In product UI the accent is often closer to 5%. If more than ~15% of the screen is brand colour, nothing stands out (Von Restorff collapses).

### 1.4 Neutrals tinted to brand

Pure grey (`C = 0`) looks dead next to a saturated brand. Tint neutrals with chroma 0.003-0.016 at the brand hue (tokens.css does this). For a warm brand use warm neutrals (H 60-90), for cool brands cool neutrals (H 220-270).

Do: `oklch(56% 0.016 var(--hue))`. Don't: `#888`, `gray`, Tailwind `gray-500` next to a violet primary.

### 1.5 Semantic roles

| Role | Token | Rule |
|---|---|---|
| Page background | `--bg` | Slightly off-white (L 97-98.5%) in light, near-black not black in dark |
| Raised surface | `--surface`, `--surface-2` | Cards, panels, menus |
| Sunken | `--surface-sunk` | Inputs on tinted backgrounds, code wells, table zebra |
| Border | `--border`, `--border-strong` | Decorative 1px dividers; input borders need >= 3:1 against bg (use `--border-strong` or darker) |
| Text | `--text`, `--text-2`, `--text-3` | Primary ~15:1, secondary >= 4.5:1, tertiary only for large or non-essential |
| Action | `--primary`, `--primary-hover`, `--on-primary` | Only for interactive/selected things |
| Status | `--ok`, `--warn`, `--danger`, `--info` | Reserved for status; always paired with icon + text |
| Focus | `--focus-ring` | >= 3:1 against adjacent colours (WCAG 2.4.13 aims for 2px solid) |
| Overlay | `--scrim` | Modal backdrops, 40-65% opacity |

Status needs three flavours each: solid (`--danger`), soft background (`color-mix(in oklch, var(--danger) 12%, var(--surface))`) and on-soft text (darker step, L ~40%).

Do not use red for "brand" if red also means error. Do not use green primary buttons if green also means success (ambiguity on "Delete" vs "Save").

### 1.6 Contrast numbers (WCAG 2.2 AA)

| Element | Minimum | Aim |
|---|---|---|
| Body text (< 24px, < 18.66px bold) | 4.5:1 | 7:1 for long reading |
| Large text (>= 24px, or >= 18.66px bold) | 3:1 | 4.5:1 |
| UI component boundaries (input borders, toggles, icons that convey meaning) | 3:1 | 3:1+ |
| Focus indicator vs adjacent | 3:1 | 2px+ solid ring with offset |
| Placeholder text | 4.5:1 if it carries info | Prefer not to rely on it |
| Disabled controls | Exempt | Still keep ~2.5:1 so they are legible |
| Logos / pure decoration | Exempt | - |

APCA (WCAG 3 draft) is useful as a second opinion for dark mode and thin fonts: body text Lc 75+, large headings Lc 60+, non-text Lc 45+. Ship against WCAG 2.2 numbers (legal baseline, EAA), use APCA to catch dark-mode cases WCAG 2 over-rates.

Check with `scripts/contrast.py`.

### 1.7 Dark mode, properly

Dark mode is a separate designed theme, not `filter: invert()`.

| Rule | Why | How |
|---|---|---|
| Background near-black, not `#000` | Pure black + white text causes halation/smearing on OLED and for astigmatic users | `--bg: oklch(14.5% 0.01 H)` (~#0f0f14) |
| Text off-white, not `#fff` | Reduces glare | `--text: oklch(96-98% ...)`; secondary L ~70% |
| Elevation = lighter surface | Shadows are invisible on dark | bg 14.5% -> surface 20% -> surface-2 27% -> menus 30% |
| Desaturate and lighten accents | Saturated mid-tones vibrate on dark | Primary goes from 600 (L 51, C .21) to 300 (L 78, C .12) |
| Flip `--on-primary` | Light primary needs dark text | `--on-primary: var(--n-950)` |
| Borders lighter, subtler | Separation without glare | L 28-38%, or `oklch(100% 0 0 / 0.08)` |
| Re-check every status colour | Red at L 55 is too dark on near-black | Lift to L 65-72 |
| Images and illustrations | Bright images glare | Optional `filter: brightness(.9)` on decorative images; provide dark variants of illustrations and logos |
| Shadows | Use darker, larger, higher opacity, or drop them for borders | tokens.css dark shadows |

```css
:root { color-scheme: light dark; }
.card {
  /* light-dark() : Baseline 2024 (Chrome 123, Safari 17.5, FF 120). Requires color-scheme. */
  background: light-dark(var(--n-0), var(--n-900));
  border: 1px solid light-dark(var(--n-200), oklch(100% 0 0 / 0.08));
}
```

Prefer swapping the semantic tokens in a dark block (tokens.css pattern) for the whole system; use `light-dark()` for one-offs. Always support three states: system, light, dark (store the user choice, set `data-theme` on `<html>` before first paint to avoid a flash).

```html
<script>
  try { const t = localStorage.getItem('theme'); if (t) document.documentElement.dataset.theme = t; } catch {}
</script>
```

### 1.8 Data visualisation palettes (colour-blind safe)

About 8% of men and 0.5% of women have colour vision deficiency (mostly red-green).

| Palette type | Use | Rule |
|---|---|---|
| Categorical | Unordered series | Max 6-8 hues; vary lightness too, not only hue; fixed order across the product |
| Sequential | Magnitude (heatmaps) | Single hue, L from 95% to 30% |
| Diverging | Above/below a midpoint | Two hues (blue/orange, not red/green), neutral centre |
| Highlight | One series vs the rest | Accent + neutrals |

Okabe-Ito categorical (CVD-safe):

```css
--viz-1: #0072B2; /* blue */      --viz-2: #E69F00; /* orange */
--viz-3: #009E73; /* green */     --viz-4: #CC79A7; /* pink */
--viz-5: #56B4E9; /* sky */       --viz-6: #D55E00; /* vermillion */
--viz-7: #F0E442; /* yellow, avoid for thin lines on white */
```

OKLCH alternative: same L (~65%) and C (~0.15), hues spaced >= 45 degrees (e.g. 250, 30, 160, 330, 200, 80), then add L variation (55/70/60/75...) so greyscale still separates them.

Do: direct-label lines instead of legends, add shapes/dashes/patterns, test with a CVD simulator (Chrome DevTools > Rendering > Emulate vision deficiencies). Don't: red vs green for good/bad, rainbow/jet for sequential data, more than 8 colours in one chart.

---

## 2. Typography

### 2.1 Type scales

| Ratio | Name | Feel | Use |
|---|---|---|---|
| 1.125 | Major second | Tight, calm | Dense apps, dashboards, mobile |
| 1.2 | Minor third | Balanced | Default product UI |
| 1.25 | Major third | Clear hierarchy | Product + marketing (tokens.css desktop) |
| 1.333 | Perfect fourth | Editorial | Content sites, blogs |
| 1.5-1.618 | Perfect fifth / golden | Dramatic | Landing heroes only |

tokens.css ships a fluid ~1.2 -> 1.25 scale: `--step--1` (13-14px) to `--step-5` (40-68px).

Typical mapping:

| Role | Token | Weight | Line-height | Tracking |
|---|---|---|---|---|
| Hero / display | `--step-5` | 600-700 (or serif 400) | 1.0-1.1 | -0.03 to -0.04em |
| H1 | `--step-4` | 600-700 | 1.1 | -0.025em |
| H2 | `--step-3` | 600 | 1.15 | -0.02em |
| H3 | `--step-2` | 600 | 1.25 | -0.015em |
| H4 / card title | `--step-1` | 600 | 1.3 | -0.01em |
| Body | `--step-0` | 400 | 1.5-1.6 | 0 |
| UI label / button | `--step-0` or 14-15px | 500-600 | 1.2-1.4 | 0 |
| Caption / meta | `--step--1` | 400-500 | 1.4 | 0 to +0.01em |
| Overline / eyebrow | 11-12px | 600 | 1.3 | +0.06 to +0.1em, uppercase |

### 2.2 Fluid type with clamp()

`font-size: clamp(min, preferred, max)` with `preferred = rem + vw`. Always include a `rem` component so user zoom still scales the text (WCAG 1.4.4). Never use pure `vw`.

```css
/* 16px at 360px viewport -> 18px at 1280px */
--step-0: clamp(1rem, 0.951rem + 0.217vw, 1.125rem);
/* Formula: slope = (max - min) / (maxVW - minVW); intercept = min - slope * minVW */
```

Generators: utopia.fyi (type + space), fluid-type-scale.com. Keep max/min ratio <= 2.5 so zoom to 200% still works.

### 2.3 Recommended fonts (2026)

All below are free/open or widely licensed and have variable versions unless noted.

| Use | Font | Character | Notes |
|---|---|---|---|
| Product UI default | Inter / Inter Variable (v4) | Neutral, very legible | Enable `cv11` (single-storey a), `ss01`, `tnum` for numbers; Inter Display optical size for headings |
| Product UI, technical | Geist / Geist Mono | Clean, Swiss, dev-tool feel | Vercel; pairs perfectly with its mono |
| Friendly SaaS | Manrope | Geometric-humanist, rounded | Great at 600-800 for headings |
| Modern grotesk | Instrument Sans | Slightly condensed, crisp | Width axis; good for marketing + UI |
| Enterprise / data | IBM Plex Sans | Engineered, neutral | Big family (Sans, Serif, Mono, Condensed, many scripts) |
| Brandy geometric | Satoshi (Fontshare) | Modern geometric | Free for commercial use via Fontshare |
| Brandy grotesk | General Sans (Fontshare) | Warm grotesk | Pairs with a serif display |
| System stack | `system-ui, -apple-system, "Segoe UI", Roboto` | Native, zero bytes | Fine for tools, admin, apps |
| Serif display | Instrument Serif | Condensed, elegant, editorial | Display only (single weight + italic) |
| Serif display/text | Fraunces | "Wonky" soft serif, opsz/SOFT/WONK axes | Warm consumer, editorial |
| Serif text | Newsreader | Optical sizes, made for reading | Long-form, news, docs |
| Serif text | Source Serif 4 | Robust, opsz | Docs, reports |
| Mono | JetBrains Mono, Geist Mono, IBM Plex Mono, Berkeley Mono (paid) | Code, IDs, numbers | Use for code, hashes, keys, tabular IDs |

### 2.4 Pairing rules

- Max 2 families (plus mono). One variable family with weight + optical size often suffices.
- Contrast in structure, harmony in proportion: serif display + sans body works; two similar sans fonts look like a mistake.
- Match x-height: if mixing, adjust with `font-size-adjust: ex-height 0.53` (Baseline 2024) or `size-adjust` in `@font-face`.
- Proven pairs: Instrument Serif + Inter; Fraunces + Manrope; Newsreader + Inter; Geist + Geist Mono; IBM Plex Sans + Plex Mono; General Sans + Instrument Serif.
- Serif display only at >= 32px; body stays sans in product UI.

### 2.5 Variable fonts and loading

```css
@font-face {
  font-family: "InterVariable";
  src: url("/fonts/InterVariable.woff2") format("woff2");
  font-weight: 100 900;
  font-display: swap;            /* or optional for non-critical */
  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+2000-206F, U+20AC, U+2122;
}
/* metric-matched fallback to kill layout shift */
@font-face {
  font-family: "Inter Fallback";
  src: local("Arial");
  size-adjust: 107%; ascent-override: 90%; descent-override: 22%; line-gap-override: 0%;
}
body { font-family: "InterVariable", "Inter Fallback", system-ui, sans-serif; }
h1 { font-variation-settings: "opsz" 32; font-weight: 650; } /* any weight, not just 600/700 */
```

- Preload only the one or two critical WOFF2 files: `<link rel="preload" as="font" type="font/woff2" href="..." crossorigin>`.
- Self-host (privacy, GDPR rulings on Google Fonts CDN in the EU) and subset.
- Use `font-optical-sizing: auto` (default) so opsz fonts adapt.

### 2.6 Numerals and features

```css
.metric, td.num, .price { font-variant-numeric: tabular-nums; }        /* columns align */
.prose { font-variant-numeric: oldstyle-nums proportional-nums; }       /* serif body text */
.fraction { font-variant-numeric: diagonal-fractions; }
.id { font-variant-numeric: slashed-zero; }                              /* 0 vs O */
abbr, .caps { font-variant-caps: all-small-caps; letter-spacing: 0.04em; }
```

Use tabular numerals in tables, KPIs, timers, prices that update, and anything that animates (otherwise digits jitter).

### 2.7 Letter-spacing

| Size | Tracking |
|---|---|
| >= 48px display | -0.03 to -0.04em |
| 24-48px headings | -0.015 to -0.025em |
| 14-20px body | 0 (font default) |
| 11-13px small text | +0.005 to +0.01em |
| Uppercase labels / overlines | +0.06 to +0.12em |
| All-caps buttons (avoid in general) | +0.04em |

Never letter-space lowercase body text. Never set negative tracking on small text.

### 2.8 Line length and line height

| Context | Line length | Line height |
|---|---|---|
| Long-form reading | 60-72ch (max 75) | 1.55-1.7 |
| Product UI paragraphs | 45-75ch, `max-width: var(--measure)` (68ch) | 1.45-1.55 |
| Narrow columns / mobile | 35-50ch | 1.4-1.5 |
| Headings | 20-35ch (balance) | 1.05-1.25 |
| Display / hero | <= 15 words | 0.95-1.1 |
| Dense tables / UI labels | n/a | 1.2-1.35 |
| CJK text | 30-40 characters | 1.7-1.8 |

Larger text needs tighter leading; long lines need looser leading. Use unitless line-heights. Use `text-wrap: balance` for headings (<= 6 lines, Baseline 2024) and `text-wrap: pretty` for paragraphs (avoids orphans; Chrome 117, Safari 26, Firefox not yet - harmless fallback).

Paragraph spacing: `p + p { margin-top: 0.75em-1em }`. Headings: more space above than below (proximity binds heading to its content): e.g. `margin-block: 2em 0.5em`.

---

## 3. Spacing

### 3.1 The 4/8 system

All spacing and sizing are multiples of 4px; layout-level spacing is multiples of 8.

| Token | px | Typical use |
|---|---|---|
| `--s-1` | 4 | Icon-to-text gap in tight chips, label-to-help-text |
| `--s-2` | 8 | Icon-to-label in buttons, between inline items |
| `--s-3` | 12 | Input padding-x, list item gap, tight card padding |
| `--s-4` | 16 | Default card padding (mobile), form field gap |
| `--s-5` | 20 | - |
| `--s-6` | 24 | Card padding (desktop), group gap |
| `--s-8` | 32 | Between sections in a panel |
| `--s-10/12` | 40/48 | Between page blocks |
| `--s-16..24` | 64-96 | Marketing section spacing (`--section` is fluid) |
| `--gutter` | 16-32 fluid | Page side padding |

Component heights also follow the grid: 24 / 32 / 40 / 48 / 56.

### 3.2 Inner < outer (proximity)

Space inside a group must be smaller than space between groups, ideally by a factor of 1.5-2.

```
label -> input        4-8px
field -> field        16-24px
group -> group        32-48px
section -> section    64-96px
```

If every gap is 16px, nothing is grouped. Build hierarchy with space before you reach for borders or boxes.

### 3.3 Density modes

| Mode | Row height | Control height | Body size | Use |
|---|---|---|---|---|
| Compact | 32-36px | 28-32px | 13-14px | Pro tools, tables, trading, IDEs |
| Comfortable (default) | 44-48px | 36-40px | 14-16px | Most SaaS |
| Spacious | 56-64px | 44-48px | 16-18px | Consumer, touch, onboarding, marketing |

```css
:root { --density: 1; }
[data-density="compact"]  { --density: 0.75; }
[data-density="spacious"] { --density: 1.25; }
.row { padding-block: calc(var(--s-3) * var(--density)); }
```

Let users choose density in data-heavy products. Even compact must keep hit targets >= 24px (WCAG 2.5.8) and on touch >= 44px.

---

## 4. Layout

### 4.1 Grid

| Viewport | Columns | Gutter | Margin |
|---|---|---|---|
| < 600px | 4 | 16px | 16px |
| 600-1023px | 8 | 16-24px | 24-32px |
| >= 1024px | 12 | 24-32px | 32px+ or centred container |

12 divides into halves, thirds, quarters and sixths. Use it for page structure; let components lay themselves out with flex/grid and container queries.

### 4.2 Content widths

| Container | Max width |
|---|---|
| Prose / article | 68ch (~640-720px) |
| Forms | 480-640px single column |
| Settings / narrow app pages | 720-880px |
| Standard marketing container | 1120-1280px |
| Wide app / dashboards | 1440-1600px, or fluid with max for text blocks |
| Modals | 400 (confirm) / 560 (form) / 800 (complex) px |

### 4.3 CSS grid recipes

**App shell (holy grail)**

```css
.app {
  display: grid;
  grid-template:
    "header header" auto
    "nav    main"   1fr
    / minmax(220px, 260px) 1fr;
  min-height: 100dvh;
}
.app > header { grid-area: header; position: sticky; top: 0; z-index: var(--z-sticky); }
.app > nav    { grid-area: nav; overflow-y: auto; border-inline-end: 1px solid var(--border); }
.app > main   { grid-area: main; min-width: 0; }          /* min-width:0 stops overflow blowouts */
@media (width < 768px) {
  .app { grid-template: "header" auto "main" 1fr / 1fr; }
  .app > nav { display: none; }                          /* move to drawer or bottom tab bar */
}
```

**Sidebar layout without media queries (content-driven)**

```css
.with-sidebar { display: flex; flex-wrap: wrap; gap: var(--s-6); }
.with-sidebar > aside { flex-basis: 280px; flex-grow: 1; }
.with-sidebar > main  { flex-basis: 0; flex-grow: 999; min-inline-size: 60%; }
```

**Auto-fit cards**

```css
.cards {
  display: grid;
  gap: var(--s-6);
  grid-template-columns: repeat(auto-fill, minmax(min(100%, 18rem), 1fr));
}
```

`min(100%, 18rem)` prevents overflow on screens narrower than 18rem. Use `auto-fill` to keep column width consistent with few items, `auto-fit` to stretch them.

**Bento grid**

```css
.bento {
  display: grid;
  gap: var(--s-4);
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: minmax(180px, auto);
  grid-auto-flow: dense;
}
.bento .wide { grid-column: span 2; }
.bento .tall { grid-row: span 2; }
.bento .hero { grid-column: span 2; grid-row: span 2; }
@media (width < 900px) { .bento { grid-template-columns: repeat(2, 1fr); } }
@media (width < 560px) { .bento { grid-template-columns: 1fr; } .bento > * { grid-column: auto; grid-row: auto; } }
```

Bento rules: one hero tile, consistent radius and gap, each tile one idea, keep DOM order = reading order (`dense` can reorder visually; check keyboard focus order).

**Subgrid for aligned card internals** (Baseline 2023)

```css
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(16rem, 1fr)); gap: var(--s-6); }
.card  { display: grid; grid-row: span 3; grid-template-rows: subgrid; gap: var(--s-3); }
/* title, body, footer now align across all cards in a row */
```

**Full-bleed inside a centred column**

```css
.page {
  display: grid;
  grid-template-columns: [full-start] minmax(var(--gutter), 1fr) [content-start] min(68ch, 100% - 2 * var(--gutter)) [content-end] minmax(var(--gutter), 1fr) [full-end];
}
.page > * { grid-column: content; }
.page > .bleed { grid-column: full; }
```

### 4.4 Container queries

Components respond to their container, not the viewport. Baseline 2023.

```css
.card-wrap { container: card / inline-size; }
.card { display: grid; gap: var(--s-3); }
@container card (inline-size > 420px) {
  .card { grid-template-columns: 160px 1fr; }
}
.card h3 { font-size: clamp(1rem, 4cqi, 1.375rem); }   /* container query units */
```

Rule: viewport media queries for page layout (shell, nav pattern); container queries for everything reusable.

`:has()` (Baseline 2023) for parent-aware styling:

```css
.field:has(input:user-invalid) label { color: var(--danger); }
.card:has(img) { padding-top: 0; }
body:has(dialog[open]) { overflow: hidden; }
```

### 4.5 Breakpoints

Content-first: add a breakpoint where the layout breaks, not per device. Useful defaults:

| Name | Min width | Typical change |
|---|---|---|
| sm | 480px | 2-col cards |
| md | 768px | Sidebar appears, tab bar -> sidebar/rail |
| lg | 1024px | 3-col, persistent side panels |
| xl | 1280px | Max container, extra detail pane |
| 2xl | 1536px | Three-pane layouts |

Use range syntax `@media (width >= 768px)` (Baseline 2023). Test at 320, 375, 768, 1024, 1440, 1920 and at 200% zoom (reflow at 320 CSS px, WCAG 1.4.10).

---

## 5. Shape and elevation

### 5.1 Radius families

Pick one family and apply it consistently.

| Family | Small (chips, inputs) | Medium (buttons, cards) | Large (modals, sheets) | Feel |
|---|---|---|---|---|
| Sharp | 0-2px | 2-4px | 4-6px | Editorial, brutalist, finance |
| Subtle | 4px | 6-8px | 10-12px | Enterprise, dev tools |
| Soft (default) | 6-8px | 10-14px | 16-20px | Modern SaaS |
| Round | 10-12px | 16-20px | 24-32px | Consumer, iOS-like, Material Expressive |
| Pill | full | full buttons, 20px cards | 28px+ | Playful |

Tokens: `--r-xs 4`, `--r-sm 6`, `--r-md 10`, `--r-lg 14`, `--r-xl 20`, `--r-2xl 28`, `--r-full`.

### 5.2 Nested radius rule

Outer radius = inner radius + padding. Otherwise corners look uneven.

```css
.card  { --pad: var(--s-2); --r-inner: var(--r-md); padding: var(--pad); border-radius: calc(var(--r-inner) + var(--pad)); }
.card img { border-radius: var(--r-inner); }
```

If padding >= outer radius, inner radius may be 0-small. iOS-style continuous corners ("squircle"): `corner-shape: squircle` is coming (Chrome 139+ experimental); fallback is regular radius.

### 5.3 Shadows

- Layer two shadows: a tight one for contact, a large soft one for ambient (tokens `--shadow-1..4`).
- Tint shadows with the hue, low opacity (4-16%). Never `rgba(0,0,0,.5)` drop shadows.
- Light from above: positive y offset only.
- Elevation scale: 0 flat (in-page), 1 cards/hover, 2 dropdowns/popovers, 3 sticky/floating panels, 4 modals.
- Prefer border + surface step for in-page cards; shadows for things that float (menus, dialogs, toasts).
- Dark mode: shadows darker and bigger, plus lighter surface for elevation; optional 1px top highlight `inset 0 1px 0 oklch(100% 0 0 / 0.06)`.

---

## 6. Iconography

| Rule | Detail |
|---|---|
| One set | Lucide (default), Phosphor, Heroicons, Tabler, Material Symbols, SF Symbols (Apple only). Never mix sets. Never emoji as UI icons |
| Sizes | 16px (inline, dense), 20px (default UI), 24px (nav, touch), 32-48px (empty states, features) |
| Stroke | 1.5px at 20-24px, 1.75-2px at 16px; keep stroke consistent with type weight (heavier type -> 2px) |
| Grid | Icon box aligned to 4px grid; icon + label gap 6-8px |
| Colour | `currentColor`; meaningful icons need 3:1 contrast |
| Optical alignment | Centre visually, not mathematically: play triangles shift 1-2px right; icons next to text align to cap-height/x-height, not the line box |
| Filled vs outline | Outline default, filled for selected/active state (tab bar) |
| Labels | Icon-only only for universal actions (close, search, menu, more, play). Otherwise icon + text. Icon-only needs `aria-label` + tooltip |

```html
<button class="btn" type="button">
  <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M5 12h14"/></svg>
  New project
</button>
```

```css
.btn svg { flex: none; margin-block: -2px; }        /* keep row height = text height */
.icon-btn { inline-size: var(--tap-min); block-size: var(--tap-min); display: grid; place-items: center; }
```

---

## 7. Imagery

### 7.1 Aspect ratios

| Ratio | Use |
|---|---|
| 1:1 | Avatars, product thumbnails, grid galleries |
| 4:3 / 3:2 | Card media, editorial images |
| 16:9 | Video, hero banners, link previews |
| 1.91:1 | Open Graph images (1200x630) |
| 4:5 / 9:16 | Mobile-first social, stories |
| 21:9 | Cinematic heroes (desktop only) |

```css
.media { aspect-ratio: 16 / 9; object-fit: cover; inline-size: 100%; border-radius: var(--r-md); background: var(--surface-2); }
```

```html
<img src="hero-800.avif" srcset="hero-800.avif 800w, hero-1600.avif 1600w" sizes="(width > 900px) 50vw, 100vw"
     width="1600" height="900" alt="Team reviewing a dashboard on a laptop" loading="lazy" decoding="async">
```

Hero/LCP image: no `loading="lazy"`, add `fetchpriority="high"`. Formats: AVIF > WebP > JPEG.

### 7.2 Rules

- Avoid generic stock (handshakes, people pointing at screens, laughing at salad). Use real product screenshots, real customers, or purposeful illustration.
- AI-generated imagery: avoid the uncanny "AI sheen" look; never use it to depict real people or fake testimonials; label where required.
- Product screenshots beat illustration on marketing pages; crop to the relevant part and annotate.
- Illustration consistency: one style, one stroke weight, one palette (from tokens), consistent perspective and character proportions. Provide dark-mode variants.
- Text on images: overlay gradient scrim (`linear-gradient(to top, oklch(0% 0 0 / .6), transparent 60%)`) and re-check 4.5:1.
- Decorative images: `alt=""`. Informative: describe the purpose, not "image of".

---

## 8. Design token architecture

### 8.1 Three tiers

| Tier | Purpose | Example name | Example value | Who uses it |
|---|---|---|---|---|
| Primitive (core/global) | Raw palette and scales, no meaning | `color.violet.600`, `space.4`, `radius.md` | `oklch(51% 0.21 262)` | Only semantic tokens |
| Semantic (alias/system) | Intent, theme-switchable | `color.bg.surface`, `color.text.secondary`, `color.action.primary` | `{color.violet.600}` | Components, layouts |
| Component | Specific part overrides | `button.primary.bg`, `input.border.focus` | `{color.action.primary}` | That component only |

Components consume semantic or component tokens, never primitives. Themes (dark, high-contrast, brand B) only remap the semantic tier.

### 8.2 Naming

Pattern: `[category].[property/concept].[variant].[state]`, e.g. `color.text.secondary`, `color.action.primary.hover`, `color.border.danger`.

- Name by purpose, not appearance: `text.secondary`, not `grey-text`.
- Consistent order and vocabulary (`bg`, `fg`/`text`, `border`, `icon`; states `hover`, `active`, `disabled`, `focus`).
- CSS custom property output: `--color-text-secondary`. tokens.css uses short aliases (`--text-2`) for authoring speed - fine as long as it is consistent.

### 8.3 W3C Design Tokens (DTCG) format

The Design Tokens Community Group format reached its first stable version (2025.10) in October 2025. Files are JSON (`.tokens` or `.tokens.json`). Key rules:

- Token = object with `$value`; `$type`, `$description`, `$extensions`, `$deprecated` optional. `$type` may be set on a group and inherited.
- Groups are plain nested objects. Names cannot start with `$` or contain `{`, `}`, `.`.
- Aliases use curly braces: `"{color.violet.600}"` (JSON Pointer `$ref` also allowed).
- Types: `color`, `dimension`, `fontFamily`, `fontWeight`, `duration`, `cubicBezier`, `number`, plus composites `strokeStyle`, `border`, `transition`, `shadow`, `gradient`, `typography`.
- Colours are objects with `colorSpace` (incl. `oklch`), `components`, optional `alpha` and `hex` fallback.
- Dimensions are objects `{ "value": 16, "unit": "px" }` (`px` or `rem`); durations `{ "value": 200, "unit": "ms" }`.
- Theming/modes via the Resolver module (sets + modifiers) or separate files per theme.

```json
{
  "color": {
    "$type": "color",
    "violet": {
      "600": { "$value": { "colorSpace": "oklch", "components": [0.51, 0.21, 262], "hex": "#5b3fd9" } },
      "300": { "$value": { "colorSpace": "oklch", "components": [0.78, 0.12, 262], "hex": "#a8a2f0" } }
    },
    "neutral": {
      "50":  { "$value": { "colorSpace": "oklch", "components": [0.98, 0.005, 262], "hex": "#f8f8fb" } },
      "900": { "$value": { "colorSpace": "oklch", "components": [0.20, 0.012, 262], "hex": "#1a1a22" } }
    },
    "action": {
      "primary": {
        "$value": "{color.violet.600}",
        "$description": "Primary buttons, links, selected states"
      }
    },
    "text": {
      "default": { "$value": "{color.neutral.900}" }
    }
  },
  "space": {
    "$type": "dimension",
    "4": { "$value": { "value": 16, "unit": "px" } }
  },
  "motion": {
    "duration": { "fast": { "$type": "duration", "$value": { "value": 180, "unit": "ms" } } },
    "ease": { "out": { "$type": "cubicBezier", "$value": [0.22, 1, 0.36, 1] } }
  },
  "shadow": {
    "raised": {
      "$type": "shadow",
      "$value": [
        { "color": "{color.neutral.900}", "offsetX": { "value": 0, "unit": "px" }, "offsetY": { "value": 2, "unit": "px" },
          "blur": { "value": 4, "unit": "px" }, "spread": { "value": 0, "unit": "px" } }
      ]
    }
  },
  "button": {
    "primary": {
      "bg": { "$type": "color", "$value": "{color.action.primary}" },
      "radius": { "$type": "dimension", "$value": { "value": 10, "unit": "px" } }
    }
  }
}
```

Tooling: Style Dictionary v4+ and Terrazzo read DTCG and emit CSS variables, Swift, Kotlin/Compose, Tailwind theme. Figma Variables export/import DTCG. Keep tokens in the repo as the single source of truth.

### 8.4 Do / Don't

| Do | Don't |
|---|---|
| Change a theme by remapping semantic tokens | Override colours inside components per theme |
| Keep the primitive palette small (one brand ramp, one neutral, 4 status) | 40 one-off hex values |
| Document each semantic token with `$description` | Name tokens after their value (`blue-button`) |
| Version tokens and deprecate with `$deprecated` | Rename silently |
| Generate platform outputs from one JSON | Maintain CSS, iOS, Android tokens by hand |
