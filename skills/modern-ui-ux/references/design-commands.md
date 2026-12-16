# Design commands: a vocabulary for vague requests

Users say "make it pop", "it feels off", "clean this up". Map the request to one of the named moves below and
follow its playbook. Each move has a goal, steps and a done-check. Combine them in the order given at the end.

If the request is ambiguous and nothing is running yet, offer the 2-3 most likely moves in one line instead of
guessing silently.

| User says | Move |
|---|---|
| "make it pop", "too safe", "boring", "generic" | **bolder** |
| "too much", "loud", "busy", "calm it down" | **quieter** |
| "cluttered", "simplify", "too many things" | **distill** |
| "too grey", "flat", "lifeless" | **colorize** |
| "text looks off", "fonts", "hard to read" | **typeset** |
| "cramped", "messy", "don't know where to look" | **layout** |
| "add some animation", "feels static" | **animate** |
| "add personality", "make it fun" | **delight** |
| "wow factor", "push it" | **overdrive** |
| "review this", "what's wrong" | **critique** (UX) / **audit** (technical) |
| "ready to ship?", "final pass" | **polish** |
| "edge cases", "production ready" | **harden** |
| "copy", "labels", "error messages" | **clarify** |
| "mobile", "tablet", "responsive" | **adapt** |
| "slow", "janky" | **optimize** |
| "first run", "empty state", "new users" | **onboard** |
| "plan this screen" | **shape** |
| "make a design system", "tokens" | **document** / **extract** |

---

## Steer

### bolder: amplify a safe design
1. Name the one idea the page is about; make it the biggest thing on the page.
2. Increase scale contrast: display size up, body unchanged (ratio 1.333+ on marketing).
3. Increase weight contrast (400 body vs 700-800 display) and commit to a display face with character.
4. Commit colour: one accent used at full chroma in fewer, larger places, not more places.
5. Break the grid once on purpose (full-bleed image, offset block, oversized number).
6. Add one signature moment (motion, illustration, interaction). Only one.
- Done when: the screenshot is recognisable at thumbnail size; nothing else got louder than the main idea.
- Don't: add gradients, glows, more cards or more badges. Bold is commitment, not decoration.

### quieter: tone down a loud design
1. Count the competing focal points; keep one, demote the rest.
2. Reduce accent usage to actions and the single key highlight.
3. Lower chroma on backgrounds and large surfaces; remove glows, gradients and decorative shadows.
4. Replace borders + shadows with one elevation cue.
5. Unify weights (max 2-3) and sizes (fewer steps).
6. Remove decorative motion; keep feedback motion.
- Done when: a first-time viewer finds the primary action in under 5 seconds.

### distill: strip to essence
1. List every element and ask "what breaks if this is gone?". Remove what survives the question.
2. Merge duplicates (same message stated twice, two buttons doing one thing).
3. Move secondary options behind progressive disclosure.
4. Cut copy by half, keeping the specifics.
- Done when: every element has a job you can name, and no two have the same job.

### colorize: add strategic colour to a grey UI
1. Assign roles: primary action, links, focus, selected state, status (success/warn/danger/info), data series.
2. Tint the neutrals slightly toward the brand hue (OKLCH chroma 0.005-0.02) so grey stops looking dead.
3. Use the accent where it means something (actions, selection, key data), at 5-10% of the surface.
4. Tint secondary text on coloured surfaces instead of using grey.
5. Check every pair: text >= 4.5:1, UI boundaries >= 3:1, meaning never by colour alone.
- Done when: colour tells the user what is actionable and what state things are in.

### typeset: fix fonts, hierarchy, readability
1. Pick roles: display face (character), text face (legibility), mono (code/numbers only). Max 2 families plus mono.
2. Set a scale (1.2 product, 1.25-1.333 marketing) with fluid `clamp()` for display sizes; display <= 6rem.
3. Body >= 16px, leading 1.45-1.6, measure 65-75ch. Headings leading 1.05-1.2.
4. Tracking: display -0.02 to -0.03em (never below -0.04em); small caps labels +0.04 to +0.08em; body 0.
5. `text-wrap: balance` on headings, `pretty` on paragraphs; tabular numerals in tables and metrics.
6. Check real copy at every breakpoint for stragglers, stub lines and overflow.

### layout: spacing, rhythm, where to look
1. Establish the reading path (Z for sparse marketing, F for dense content); put the primary element on it.
2. Spacing scale on 4/8; inner gaps smaller than outer gaps; headings have more space above than below.
3. Replace identical card grids with varied structure (lead item + supporting, list, table, sequence).
4. Flatten nested containers; never cards inside cards.
5. Align everything to one grid; left-align text over 2 lines.
6. Check 320px through 1920px: no horizontal scroll, no clipped popovers, no text against viewport edges.

### animate: purposeful motion
1. Pick the one moment that deserves authored motion (hero reveal, key transition, success).
2. Feedback motion for interactions: 100-200ms; entrances 200-400ms; exponential ease-out; exits faster than entrances.
3. Animate from a visible state; never hide content until JS runs.
4. Prefer transform/opacity; use blur, clip-path, mask or shadow when smooth on target devices.
5. No bounce/elastic on UI, no scroll-fade on every section, no infinite loops without a pause control.
6. Honour `prefers-reduced-motion` (swap to opacity or instant).

### delight: personality and memorable moments
1. Find the emotional peaks: first success, completion, empty states, errors, waiting.
2. Add one touch per peak: a warm line of copy, a small illustration, a tactile micro-interaction.
3. Keep it in the brand voice from PRODUCT.md; never at the cost of speed or clarity.
4. Make it skippable and quiet on repeat (don't celebrate the 100th save like the first).

### overdrive: push past the usual limits
Shaders, WebGL/WebGPU, spring physics, scroll-driven animation (`animation-timeline: scroll()`), view
transitions, variable-font animation. Rules: progressive enhancement (the page works without it), 60fps on a
mid-range phone, reduced-motion fallback, lazy-load heavy assets, and only in Persuade/Experience mode.

---

## Review

### critique: scored UX review
Follow `critique-rubric.md`: heuristics score /40, cognitive-load check, persona walkthroughs, ranked P0-P3
problems with fixes, plus a pass over `anti-ai-slop.md`.

### audit: technical quality
Check and report P0-P3 across: accessibility (WCAG 2.2 AA, keyboard, screen reader, contrast via
`scripts/contrast.py`), performance (LCP/INP/CLS, image weight, fonts), theming (tokens used, dark mode,
DESIGN.md drift), responsive (320-1920px, zoom 200%), and generic-look tells (`scripts/slop_check.py`).

---

## Finish

### polish: final pre-ship pass
1. Run the Craft floor in `anti-ai-slop.md`.
2. Pixel pass: alignment, optical spacing, icon sizes, radius consistency, nested radius rule.
3. States pass: hover, focus-visible, active, disabled, loading, empty, error, success.
4. Browser surfaces: `::selection`, `caret-color`, `scrollbar-color`, `accent-color`, focus rings, underline offset.
5. Copy pass: typos, sentence case, consistent terms, button verbs.
6. Screenshots at 375 / 1440, light and dark.

### harden: production-ready edge cases
- Long and short content (40-char names, 1-char names, 10k items, zero items).
- Errors: network failure, timeout, server error, permission denied, offline; each with a recovery.
- i18n: text expansion (+30-40% for German), RTL via logical properties, locale formats for date/number/currency.
- Input: paste, autofill, double submit, back button, refresh mid-flow (state persisted).
- Overflow: truncation with full text available (title/tooltip), wrapping rules, min-width: 0 on flex children.

### clarify: UX copy
- Buttons are verbs naming the outcome ("Create project", "Send invite"); never "Submit", "OK".
- Errors: what happened, why (if useful), how to fix; no blame, no codes alone.
- Labels in the user's words (PRODUCT.md voice); one term per concept everywhere.
- Empty states: what this is, why it's empty, the next action.
- Cut filler and generic claims; specific beats impressive.

### adapt: other screens and devices
Mobile-first; content priority per breakpoint; touch targets 44px; primary actions in thumb reach; no
hover-only affordances; container queries for components; `dvh`/safe-area insets; test landscape and 200% zoom.
For native targets see `mobile-platforms.md`.

### optimize: loading and rendering
Diagnose first (Lighthouse/Web Vitals), then fix the biggest: image sizes and formats (AVIF/WebP, `srcset`),
font subsetting and `font-display: swap`, critical CSS, code splitting, virtualised long lists, no layout shift
(reserve space), avoid animating layout properties. Measure again; report before/after.

### onboard: first-run and empty states
- Get users to the first real success fast; ask only what's needed now.
- Empty states as onboarding: explain, show an example, one primary action; offer sample data.
- Progressive tips at the moment of need, dismissible, never a 7-step tour on load.

---

## Plan and system

### shape: plan before code
Write (and show) a short brief before building a new surface:
mode, user and context, primary job, content hierarchy (1 primary / 2-4 secondary / disclosed), direction
in 3 adjectives, 2-3 anti-references, the one signature moment, states to design, success check. Then build.

### document: write DESIGN.md from the code
Inventory tokens, fonts, sizes, radii, shadows, colours and components actually used; collapse near-duplicates;
write DESIGN.md (format in `design-context.md`); flag inconsistencies as follow-ups.

### extract: pull repetition into the system
Find repeated values and markup; promote them to tokens and components; replace usages; keep behaviour identical.

---

## Combining moves

Typical order for a weak screen: **shape → layout → typeset → colorize → clarify → harden → animate → polish**.
Review moves (critique/audit) can run any time; rescore after fixes.
