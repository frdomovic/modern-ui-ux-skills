# Anti-"AI slop": the tells of generated UI and how to fix them

Generated interfaces converge on the same handful of defaults. Any one of them is harmless; three together and
the page reads as "an AI made this" before anyone reads a word. This file is the catalogue: what each tell is,
why it happens, and what to do instead.

**How to use it**
- A tell is a reason to look closer, not an automatic defect. If the brief, the brand or the project's
  `DESIGN.md` explicitly asks for it (a neobrutalist brand *wants* hard offset shadows), the brief wins.
- Run `scripts/slop_check.py <path>` for the source-detectable ones. The rest need a rendered page or judgement.
- After every batch of UI edits, walk the **Craft floor** at the bottom before calling the work done.

---

## 1. The generic-AI look in one paragraph

Inter for everything. A purple-to-blue gradient hero with gradient text. A small uppercase label above every
heading. Three identical cards, each with a rounded-square icon tile above its title. A big-number "hero metric"
row. Soft radial glows behind content in dark mode. Grey secondary text sitting on a coloured surface. Generic
claims ("world-class", "next-generation"), em-dashes everywhere, and slogans built as "Not X. Y." If your output
has more than two of these, change direction, not just values.

Two newer house styles to avoid as defaults too:
- **The beige editorial look**: cream/beige background, italic serif display headline, tiny numbered section labels,
  kicker labels everywhere.
- **The sticker look**: thick black borders, hard offset shadows, rotated sticker badges, on a product that is not
  actually playful.
- And the dated 2022 look: purple gradients, glass cards, neon glows.

---

## 2. Typography tells

| Tell | Why it reads as generated | Do instead |
|---|---|---|
| One overused sans for everything (Inter, Roboto, Arial, system-ui as the *display* voice) | It's the model default; zero brand signal | Pick a face with character for display (see `visual-foundations.md` 2.3) and keep a neutral text face only if the body needs it. Two roles, two decisions |
| Single font, single weight family, flat hierarchy | Headings differ from body only by size | Build a scale with real steps (ratio >= 1.25 for marketing, 1.2 for product) and use weight contrast (400 vs 600-700) |
| Eyebrow / kicker label above every heading | Template habit, adds a line of noise per section | Use it at most once (hero) or not at all. The heading should carry itself |
| Pill badge above the hero headline ("New - v2 is live") | Every generated landing page has one | Only when there is real news, and link it |
| Icon tile stacked above every card heading | Rounded square + icon + title + 2 lines = the default card | Put the icon inline with the title, use a real image, or drop the icon |
| Italic serif display headline | The current "tasteful AI" default | Fine when the brand is editorial; otherwise choose upright |
| Oversized hero (> 6rem) that wraps into 4 lines | Size used as a substitute for an idea | Cap display at ~6rem; shorten the headline |
| Crushed tracking (< -0.04em) | Tight tracking copied from big type onto small type | Large display: -0.02 to -0.03em. Body: 0. Never below -0.04em |
| Wide tracking on body text, all-caps paragraphs | Looks "designed", reads badly | Tracking and caps only on short labels (<= 3 words) |
| Stragglers and stub lines (one word alone on the last line) | Nobody checked the wrap | `text-wrap: balance` on headings, `pretty` on paragraphs; check at every breakpoint with real copy |
| Tiny UI text (< 12px) and body < 16px | Density faked by shrinking | 12px floor for meta, 14px for dense UI, 16px for body |
| Monospace as a "technical" costume | Signals "dev tool" without being one | Mono only for code, IDs, numbers that align |
| Justified text, line-height < 1.3 on body, lines > 75 characters | Defaults never checked | Left-aligned, 1.45-1.6 leading, 65-75ch measure |

## 3. Colour and contrast tells

| Tell | Do instead |
|---|---|
| Purple/violet-to-blue gradients, the "AI palette" | Derive the palette from the product's world; one accent hue used with intent |
| Gradient text on headings | Emphasise with weight, size or a single solid accent colour |
| Radial halos / soft spotlight glows behind content | A real image, a real surface change, or nothing |
| Dark mode with glowing neon accents | Desaturate accents in dark mode; elevation through lighter surfaces, not glow |
| Grey text on a coloured background | Tint secondary text from the background hue (same hue, lower chroma/contrast), still >= 4.5:1 |
| Cream/beige everything | Only if it comes from the brand; otherwise choose warmth through accent, not background |
| Light or dark mode picked by category ("dev tool = dark") | Pick from the use scene: where, when, under what light is this used? |
| Everything grey, colour only in the logo | The opposite failure; colour should mark actions, states and character (see "colorize" in `design-commands.md`) |

## 4. Layout and space tells

| Tell | Do instead |
|---|---|
| Identical card grids as the page structure (icon + heading + text, x3 or x6) | Vary the rhythm: one lead item and supporting items, a list, a table, a diagram, a sequence |
| Cards nested inside cards | Always wrong. Flatten: use spacing, a divider or a subtle background step inside one container |
| "Hero metric" layout (big number, small label, 3 supporting stats, accent colour) | Only when the number is the story and it's real; otherwise lead with the outcome in words |
| Section numbers 01 / 02 / 03 | Only when the sequence carries meaning (a real step-by-step) |
| Monotonous spacing (every gap the same) | Tight inside groups, generous between groups, more space *above* a heading than below it |
| Heading sitting closer to the previous section than to its own content | Fix the rhythm: margin-top > margin-bottom on headings |
| Cards flush against a horizontal scroller's edge | Scroll padding / inline padding so the first and last card breathe |
| Unbalanced opening columns, text occluded by images, clipped menus/popovers, content overflowing | Render it and look. These are only visible in a browser |
| Modals for tasks that need neither interruption nor focus protection | Inline expansion, a drawer, or a separate page |

## 5. Surface and decoration tells

| Tell | Do instead |
|---|---|
| Glassmorphism everywhere | Glass only where something real sits behind it (media, maps), and never under body text that then fails contrast |
| A one-sided coloured bar on a rounded box (left accent border, "side tab") | Full border, a tinted background or a leading icon |
| Hard offset shadow (`box-shadow: 4px 4px 0 #000`) outside a neobrutalist brand | Soft shadow with real offset and blur, or a border |
| 1px hairline border *plus* a wide soft shadow | Declare elevation once: border **or** shadow |
| Zero-offset coloured halos as "shadow" | That's decoration, not depth; shadows need an offset |
| Extreme radius on cards (24px+ on everything) | Cards 12-16px; pills only for small controls (chips, tags, buttons) |
| Decorative grid / dot / stripe backgrounds (`repeating-linear-gradient`) | Only when the subject has one (a map, blueprint, ruler, canvas) |
| Sketchy/doodle SVG illustrations, feTurbulence grain | Real illustration, real photography, crisp geometric diagrams, or none |
| Sparklines, progress rings, rounded rectangles standing in for content | Show the actual content or data |
| Emoji or Unicode glyphs as icons | One stroke icon library (Lucide, Phosphor) or authored SVG |
| Geometric clip-paths faking an organic cut-out of a photo | Use a real alpha mask / cut-out |
| Images buried under heavy overlays | Let the image be seen, or don't use one |
| Placeholder-looking illustrations, broken images | Real assets or none |

## 6. Motion tells

| Tell | Do instead |
|---|---|
| Every section fades up on scroll the same way | One authored motion moment per page; everything else appears instantly |
| Bounce / elastic easing on UI | Exponential ease-out (`cubic-bezier(0.16, 1, 0.3, 1)` or similar) |
| Pulsing status dots, blinking decorative cursors | Static unless the state is genuinely live, and then subtle |
| Auto-scrolling logo marquees | A static, well-spaced row; or a carousel the user controls |
| Content that starts at `opacity: 0` and depends on JS to appear | Visible by default; animate *from* a visible state so nothing is lost if JS fails |

Motion done well: start from a visible default, ease-out exponentially, and reach beyond transform/opacity
(blur, clip-path, mask, shadow) when it stays smooth. Always honour `prefers-reduced-motion`.

## 7. Copy tells

| Tell | Do instead |
|---|---|
| Generic claims: "world-class", "enterprise-grade", "next-generation", "seamless", "powerful" | A specific, checkable claim, or the thing itself |
| Forced contrast / aphorism cadence: "Not a tool. A teammate." | Say what it does, plainly |
| Em-dash in every sentence | Commas, full stops, parentheses |
| Same sentence repeated in the heading, the subheading and the card | Each line adds new information |
| Calling things "theater", "magic", "superpowers" | Name the actual benefit |
| Invented numbers, testimonials, logos | Use supplied truth; label illustrative values as examples |

## 8. General quality tells (usually visible only when rendered)

- JavaScript error on load; content stuck invisible.
- Body text touching the viewport edge on mobile; cramped padding in controls.
- Skipped heading levels; contrast below 4.5:1 (body) / 3:1 (large).
- Browser defaults left in: unstyled text selection, caret, scrollbars, focus ring, link underline offset,
  proportional digits in tables. Theme them from the palette (`::selection`, `caret-color`, `scrollbar-color`,
  `accent-color`, `:focus-visible`, `text-underline-offset`, `font-variant-numeric: tabular-nums`).

---

## Craft floor (check after every batch of UI edits)

Rendered, at the sizes you ship (at least 375px and 1440px). A pinned brief overrides any item here except
accessibility and the no-hate-symbols rule.

1. **Contrast**: body and placeholder text >= 4.5:1, large text >= 3:1. Secondary text on colour is tinted, not grey.
2. **Depth**: shadows have an offset and soft blur; elevation declared once (border or shadow).
3. **Spacing**: tight within groups, generous between, more above headings than below. Check computed values.
4. **Type**: measure 65-75ch, display <= 6rem, tracking >= -0.04em, balanced headings, clear scale and weight steps,
   real copy tested at every breakpoint.
5. **Motion**: one authored moment, exponential ease-out, starting from a visible state, reduced-motion honoured.
6. **States**: hover, focus-visible, active, disabled, loading, empty, error, success, long content, real data.
7. **Browser surfaces**: selection, caret, scrollbars, focus rings, underline offset, tabular numerals themed.
8. **Copy**: the product's own words; buttons name their action; errors name the problem and the fix.
9. **Coverage**: every requirement in the brief exists and can be found in a few seconds.
10. **Tells**: no more than one item from this file, and that one is deliberate.

When every check passes, spend the remaining effort on the committed direction. When torn between "safe and
refined" and "committed", commit.
