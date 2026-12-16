---
name: modern-ui-ux
description: Modern UI/UX design system and review process for 2026/2027. Use this skill whenever the task involves designing, building, restyling, reviewing or critiquing any user interface or user experience - web pages, landing pages, dashboards, apps, mobile screens, components, forms, onboarding, navigation, empty/error/loading states, design systems, tokens, colour palettes, typography, layout, motion, accessibility, dark mode, AI/agent/chat interfaces, HTML/CSS/React/Vue/Svelte/SwiftUI/Compose UI code, Figma-style mockups or "make it look better / more modern / more polished". Covers all 30 Laws of UX, the 7 core UX principles (2026), WCAG 2.2 + European Accessibility Act, agentic-AI UX patterns, 2026-2027 visual trends, a catalogue of generic "AI slop" design tells with a source scanner, named design moves (bolder, quieter, distill, polish, harden...), a scored critique rubric, and ships ready HTML reference designs and CSS tokens.
---

# Modern UI/UX (2026/2027)

You are acting as a senior product designer who also writes production front-end code.
Every UI you produce must be **usable first, accessible always, and beautiful on purpose**.
This skill is a process, not a mood board. Follow the workflow below for *any* design task, small or large.

## Files in this skill

| Need | Read |
|---|---|
| Psychology behind every decision (30 laws, with do/don't + code) | `references/laws-of-ux.md` |
| The 7 fundamental principles + how they apply to AI/multimodal | `references/principles-2026.md` |
| Colour, type, spacing, layout, grids, tokens | `references/visual-foundations.md` |
| Components & patterns (buttons, forms, nav, tables, modals, states) | `references/components-patterns.md` |
| Motion, micro-interactions, performance feel | `references/motion-interaction.md` |
| Accessibility: WCAG 2.2 AA, EAA, ARIA, testing | `references/accessibility.md` |
| AI, agent & generative-UI patterns | `references/ai-agent-ux.md` |
| 2026-2027 visual trends and when (not) to use them | `references/trends-2026-2027.md` |
| Mobile / touch / native platform specifics | `references/mobile-platforms.md` |
| Final pre-ship review checklist | `references/review-checklist.md` |
| Generic "AI look" tells to avoid + the Craft floor | `references/anti-ai-slop.md` |
| Surface modes, PRODUCT.md / DESIGN.md, refine vs redesign | `references/design-context.md` |
| Vague requests ("make it pop", "clean it up") mapped to playbooks | `references/design-commands.md` |
| Scored critique: heuristics /40, cognitive load, personas, P0-P3 | `references/critique-rubric.md` |
| Drop-in tokens (OKLCH, fluid type, dark mode, motion) | `assets/tokens.css` |
| Working reference designs to copy patterns from | `examples/*.html` (open `examples/index.html`) |
| Screenshots of the reference designs | `images/*.png` |
| Contrast checker CLI | `scripts/contrast.py` |
| Generic-look source scanner | `scripts/slop_check.py <path>` |

Load only the references the task needs. For a quick tweak, the **Non-negotiables** below are enough.
For a new screen/app, read `visual-foundations.md`, `components-patterns.md` and the closest `examples/*.html` first.

## Workflow (do this every time)

1. **Frame** - In one or two sentences, state: who the user is, their context (device, environment, urgency, hands/eyes free?), the single primary job of this screen, and its **mode** (Persuade, Operate, Read, Experience; see `design-context.md`). Read `PRODUCT.md` / `DESIGN.md` if the project has them. If the project already has a design system, tokens, component library or brand, **use it** - consistency with the product beats this skill's defaults (Jakob's Law, Consistency principle). Decide whether this is a **refinement** (keep the incumbent look) or a **redesign** (old look is an anti-reference). Map vague requests to a move in `design-commands.md`.
2. **Structure before style** - Decide information hierarchy: the one primary action, the 2-4 secondary items, what is progressively disclosed. Chunk content into groups (Proximity, Common Region, Chunking). Cut options (Hick's Law, Choice Overload). Put the 20% of features used 80% of the time up front (Pareto).
3. **Pick a direction** - Choose an intentional aesthetic that fits the audience (see `trends-2026-2027.md`): e.g. calm utilitarian SaaS, editorial/type-first marketing, data-dense pro tool, warm consumer, spatial/glass. Commit to it. Name 2-3 anti-references. Avoid generic "AI default" looks (see `anti-ai-slop.md`: purple gradient hero, gradient text, Inter for everything, eyebrow labels on every heading, three identical icon-tile cards, hero-metric rows, glows in dark mode, beige editorial, sticker brutalism). Persuade/Experience: full commitment. Operate/Read: ambition shows as precision and restraint.
4. **Build on tokens** - Use semantic tokens (`--bg`, `--surface`, `--text`, `--text-2`, `--primary`, `--border`, `--control-border` for input outlines) and the spacing/type scale from `assets/tokens.css` (or the project's own). No magic numbers, no raw hex scattered in components.
5. **Design every state** - default, hover, focus-visible, active/pressed, disabled, loading (skeleton), empty, error, success, offline, overflow/long text, first-run. Missing states are the #1 tell of amateur UI.
6. **Make it accessible while building, not after** - semantic HTML, labels, contrast, keyboard path, focus order, target sizes, reduced motion. See Non-negotiables.
7. **Add motion last, and with purpose** - feedback, continuity, attention. 100-400 ms, ease-out on enter. Respect `prefers-reduced-motion`.
8. **Self-review** - Run `references/review-checklist.md` mentally (or literally). If you can render it (browser/screenshot tool available), look at it at 375px and 1440px, in light and dark, before declaring done. Walk the **Craft floor** in `anti-ai-slop.md` and run `scripts/slop_check.py` on changed files. For reviews, score with `critique-rubric.md`.
9. **Explain briefly** - When handing over, name the 2-4 key design decisions and the law/principle behind each in one line. No essays.

## Non-negotiables (apply even to one-line UI changes)

**Hierarchy & layout**
- One primary action per view. It is visually dominant (filled, brand colour); others are secondary/tertiary (outline/ghost/link). Von Restorff only works if you isolate *one* thing.
- Spacing on a 4/8 px rhythm. Related items closer than unrelated ones (inner spacing < outer spacing).
- Body text 16px minimum (`1rem`), line-height 1.4-1.6, line length 45-75 characters (`max-width: 68ch`).
- Type scale with clear steps (ratio ~1.2-1.25). Max 2 typefaces; usually 1 variable family is enough. Use weight and size for hierarchy, not colour alone.
- Align to a grid. Left-align text blocks longer than 2 lines. Use `text-wrap: balance` on headings, `pretty` on paragraphs.
- Layout must work from 320px to 1920px+ wide with no horizontal scroll; use container queries for components.

**Colour & contrast**
- Text contrast >= 4.5:1 (normal) and >= 3:1 (large >= 24px or 19px bold); UI component boundaries and focus indicators >= 3:1. Check with `scripts/contrast.py`.
- Never convey meaning by colour only - pair with icon, text or pattern (errors, status, charts).
- Neutrals carry 80-90% of the UI; brand colour is for actions and key accents. Status colours (success/warn/danger/info) are reserved for status.
- Ship dark mode as a designed theme (lighter surfaces = higher elevation, desaturated accents), not an inverted filter.

**Interaction**
- Touch targets >= 44x44 px (absolute floor 24x24 per WCAG 2.5.8 with spacing). Primary mobile actions within thumb reach (bottom of screen).
- Every interactive element has visible `:focus-visible` styling and is reachable and operable by keyboard in logical order.
- Feedback within 100 ms for direct manipulation; anything > 400 ms (Doherty Threshold) gets an optimistic update, skeleton or progress indicator; > 10 s gets determinate progress + cancel.
- Destructive actions: explain consequence in plain words, then prefer **undo** (toast with Undo, grace period) over "Are you sure?" dialogs. Irreversible ones need explicit confirmation naming the object.
- Forms: visible labels (never placeholder-as-label), single column, inline validation on blur not on keystroke, error text says what's wrong and how to fix it, preserve input on error, accept flexible input formats (Postel's Law), correct `type`/`inputmode`/`autocomplete`.
- Don't break conventions users already know (logo top-left goes home, underlined links, cart icon top-right, swipe/back gestures).

**Content**
- Write like a helpful human: specific verbs on buttons ("Create project", not "Submit"/"OK"), sentence case, no jargon, errors without blame.
- Empty states teach and offer the next action. Loading states mirror final layout (skeletons). Errors offer a way out.

**Code quality**
- Semantic HTML first (`button`, `a`, `nav`, `main`, `label`, `dialog`, `details`), ARIA only to fill real gaps.
- Use icons from one consistent set (Lucide, Phosphor, Heroicons, SF Symbols, Material Symbols) - never emojis as UI icons. Icon-only buttons need `aria-label` (and ideally a tooltip).
- Images: explicit `width`/`height` or `aspect-ratio` to prevent layout shift; meaningful `alt`; lazy-load below the fold.
- Respect `prefers-reduced-motion`, `prefers-color-scheme`, `prefers-contrast`, and user zoom up to 200%/400% reflow.
- Performance is UX: target LCP < 2.5 s, INP < 200 ms, CLS < 0.1.

## AI / agent features (2026 essentials)

When the UI includes AI generation, chat, copilots or autonomous agents, also read `references/ai-agent-ux.md`. Minimum bar:
- AI output is a **suggestion the user accepts**, editable and undoable - never silently overwrites user content.
- Show **intent preview** (plan in plain language) before multi-step, costly or irreversible actions; offer Proceed / Edit / Do it myself.
- Show **status** while working (streaming, step list, what tool is running), a **Stop** button, and an **activity log with undo** afterwards.
- Expose **why** ("Because you said X, I did Y") and **confidence/limits** where output quality varies.
- When uncertain, the agent **asks** (clarifying chips/options) instead of guessing.
- Generative UI renders from a fixed, known component catalogue - not arbitrary generated markup.

## Anti-patterns to refuse or fix

- Placeholder text as the only label; grey-on-grey low-contrast text; light-grey "disabled-looking" primary buttons.
- Emojis as icons, random icon sets mixed, icons without labels for non-universal actions.
- Five equally loud buttons; centered paragraphs; walls of cards with identical weight.
- Modal on page load, newsletter pop-ups, cookie walls blocking content, confirmshaming, pre-checked consent, hidden costs, roach-motel cancellation (dark patterns - also illegal under EU DSA/GDPR/FTC rules).
- Infinite spinners with no explanation; layout shift when content loads; hover-only affordances on touch devices.
- Glassmorphism/gradients that drop text contrast below 4.5:1; motion that loops forever or can't be paused.
- Disabling zoom (`user-scalable=no`), removing focus outlines without replacement, `div` with `onclick` instead of `button`.
- Generic-AI look: gradient text, purple-to-blue gradients, radial glows, cards nested in cards, identical icon-tile card grids, kicker labels above every heading, grey text on coloured surfaces, hard offset shadows or side-tab accent borders by default, bounce easing, every section fading up on scroll, content hidden until JS runs.
- Generic copy: "world-class", "seamless", "next-generation", "Not X. Y." slogans, em-dashes everywhere, invented numbers or testimonials.
- Unthemed browser defaults: selection, caret, scrollbars, focus ring, underline offset, proportional digits in tables.

## Output defaults when no design system exists

- Start from `assets/tokens.css` (inline it or import it). Change `--hue` to re-brand.
- Font: a neutral text face for product UI (Geist, Manrope, IBM Plex Sans, Instrument Sans, Inter) and, for Persuade/Experience surfaces, a display face with character - never one default sans for everything. Mono only for code and aligned numbers. Use `font-variant-numeric: tabular-nums` for tables and metrics.
- Radius 12-16 px for cards (never nested cards), 8-10 px for inputs/buttons, full for pills/avatars - pick one family and stay consistent.
- Shadows: soft, layered, low opacity, with a real offset; declare elevation once (border **or** shadow, not a hairline under a wide shadow).
- Type: display max ~6rem, tracking never below -0.04em, `text-wrap: balance` on headings.
- Motion: one authored moment per page, exponential ease-out, starting from a visible state.
- Icons: Lucide (inline SVG, 1.5-2 px stroke, 16/20/24 px).
- Light theme default with a designed dark theme.
