# Pre-ship UI/UX review checklist

Run this before declaring any UI done, and use it as the backbone when critiquing a user's UI.
For a small change, run only the sections the change touches plus **Accessibility** and **Components & states**.
Laws: `laws-of-ux.md` - Principles: `principles-2026.md` - WCAG detail: `accessibility.md`.

If you can render the UI (browser/screenshot tool), check it at **375px and 1440px, light and dark** at minimum. If you can't render, say so and review the code against this list.

---

## 1. Purpose & hierarchy
- [ ] The screen's single primary job can be stated in one sentence.
- [ ] Exactly one primary action per view (or per independent region), visually dominant (filled `--primary`).
- [ ] 2-4 secondary actions max at the same level; the rest progressively disclosed (menu, `<details>`, "More").
- [ ] Squint/blur test: the most prominent thing is the most important thing.
- [ ] One `h1`; heading levels don't skip (h2 -> h3, not h2 -> h4).
- [ ] Content ordered by user task frequency (Pareto), not by internal structure.
- [ ] Summary/recommendation before detail (especially dashboards and AI output).
- [ ] Nothing on screen exists only "for completeness" (Occam's Razor).

## 2. Layout & spacing
- [ ] All spacing from the scale (`--s-*`, 4/8px rhythm); no magic numbers.
- [ ] Inner spacing < outer spacing; group gaps >= 2x item gaps (Proximity).
- [ ] Headings closer to the content below than above.
- [ ] Elements align to a grid; few distinct left edges (<= 3-4).
- [ ] Containers used only where proximity isn't enough (Common Region); max one level of card nesting.
- [ ] Content width constrained (`max-width` ~72rem for app content, `68ch` for prose).
- [ ] Consistent radius family and elevation (borders + subtle surface steps over heavy shadows).
- [ ] No horizontal scroll at any width (except intentional 1D scroll regions like data tables, carousels with controls).

## 3. Typography
- [ ] Body >= 16px (`--step-0`), line-height 1.4-1.6, line length 45-75ch.
- [ ] Type scale steps used (`--step-*`); <= 3 sizes and <= 2 weights per component.
- [ ] Max 2 typefaces (usually 1 variable family + mono).
- [ ] Hierarchy by size/weight first, colour second.
- [ ] Headings `text-wrap: balance`; paragraphs `text-wrap: pretty`.
- [ ] Text blocks > 2 lines left-aligned (no centred paragraphs).
- [ ] Numbers in tables/metrics use `tabular-nums`; numbers right-aligned in columns.
- [ ] Long words, URLs, emails wrap (`overflow-wrap: anywhere`); truncation shows full text on hover/focus or detail view.
- [ ] Sentence case for UI labels and buttons; no ALL CAPS paragraphs.
- [ ] Fonts load without layout shift (`font-display: swap` + size-adjusted fallback, or system stack).

## 4. Colour & contrast
- [ ] Only semantic tokens in components (`--bg`, `--surface`, `--text`, `--text-2`, `--primary`, `--border`...); no raw hex scattered.
- [ ] Text >= 4.5:1; large text (>= 24px or >= 18.66px bold) >= 3:1 - checked in both themes.
- [ ] UI boundaries (input borders, toggles, checkboxes), icons that convey meaning, chart marks and focus rings >= 3:1.
- [ ] Text on images/gradients/glass still >= 4.5:1 everywhere it can land (scrim or solid backing).
- [ ] Meaning never by colour alone (status = icon + text; links underlined in prose; charts with labels/patterns).
- [ ] Neutrals carry 80-90% of the UI; brand colour reserved for actions/key accents.
- [ ] Status colours (`--ok`, `--warn`, `--danger`, `--info`) used only for status.
- [ ] Checked with colour-blindness simulation (protan/deutan/tritan) and grayscale.

## 5. Components & states
Every interactive component has **all** applicable states designed and implemented:
- [ ] Default
- [ ] Hover (pointer only; never the sole affordance)
- [ ] Focus-visible (2px outline, offset 2px, >= 3:1)
- [ ] Active / pressed
- [ ] Selected / checked / current (`aria-current`, `aria-selected`, `aria-pressed`)
- [ ] Disabled (prefer not disabling; if disabled, explain why nearby) and read-only
- [ ] Loading (button spinner + label kept, `aria-busy`; skeletons for content)
- [ ] Empty (explains + offers next action; first-run variant vs. "no results" variant vs. "cleared all" variant)
- [ ] Error (inline, specific, recoverable; page-level and field-level)
- [ ] Success / confirmation
- [ ] Partial / degraded (some data failed to load)
- [ ] Offline / reconnecting
- [ ] Permission denied / no access / upgrade required
- [ ] Overflow: long text, many items (1,000+), zero items, one item, huge numbers, missing images/avatars
- [ ] Drag-over / dropping (if applicable), with non-drag alternative
- [ ] Expanded / collapsed
- [ ] Dark-mode variant of each of the above

Component consistency:
- [ ] One component per role (one button system, one input, one modal, one toast); reused, not forked.
- [ ] Icons from one set, one stroke width, sized 16/20/24; no emojis as icons.
- [ ] Destructive actions styled `danger` and separated from frequent actions.

## 6. Forms
- [ ] Visible `<label>` for every field (placeholder is never the label).
- [ ] Single column; related fields grouped in `<fieldset>` with `<legend>`.
- [ ] Correct `type`, `inputmode` and `autocomplete` on every field (`email`, `tel`, `postal-code`, `cc-number`, `one-time-code`, `new-password`...).
- [ ] Only necessary fields; optional ones marked "(optional)" (mark the minority).
- [ ] Flexible input accepted and normalized (spaces in phone/card numbers, case, whitespace) - Postel's Law.
- [ ] Validation on blur or submit, not on every keystroke (except live password-rule checklists / availability checks).
- [ ] Error messages: what's wrong + how to fix, next to the field, icon + text, linked via `aria-describedby`, `aria-invalid="true"`.
- [ ] On submit failure: error summary at top with links to fields, focus moved to it; all input preserved.
- [ ] Paste allowed everywhere, incl. passwords and codes; password managers and passkeys work (WCAG 3.3.8).
- [ ] No redundant entry: data from earlier steps pre-filled or selectable (WCAG 3.3.7).
- [ ] Submit button label is specific ("Create account", "Pay EUR 49.00"), placed directly below the last field.
- [ ] Double-submit prevented (button enters loading state, idempotent request).
- [ ] Multi-step: progress shown ("Step 2 of 4"), back preserves data, drafts autosave.
- [ ] Review step before legal/financial/destructive submissions.

## 7. Navigation & wayfinding
- [ ] Conventions kept: logo top-left links home, account top-right, search where expected (Jakob's Law).
- [ ] Current location indicated (active nav item with `aria-current="page"`, breadcrumbs beyond 2 levels, page title).
- [ ] Top-level items chosen by task importance; most important first and last (Serial Position); no arbitrary 7-item cap.
- [ ] IA depth <= 3 levels; every feature reachable in <= 3 clicks from home for core tasks.
- [ ] Mobile: bottom tab bar for 3-5 top destinations, or a clear menu; primary actions in thumb zone.
- [ ] Back button/gesture works and restores state (scroll position, filters, form input). URLs reflect state (deep-linkable filters, tabs, modals where useful).
- [ ] Search available for large content sets; command palette (Cmd/Ctrl+K) for power users in apps.
- [ ] Help in a consistent location across pages (WCAG 3.2.6).
- [ ] 404 / dead ends offer a way forward (search, home, recent).

## 8. Content & microcopy
- [ ] Buttons use specific verbs + object ("Save changes", "Invite member"); no "Submit", "OK", "Yes/No" in dialogs.
- [ ] Sentence case; consistent terminology (same word for the same thing everywhere).
- [ ] Plain language, no jargon or internal names; abbreviations explained.
- [ ] Errors: no blame, no codes alone, say what happened + what to do ("We couldn't save your changes. Check your connection and try again.").
- [ ] Empty states: what this is, why it's empty, the next action.
- [ ] Confirmation dialogs name the object and the consequence; the confirm button repeats the action ("Delete project").
- [ ] Numbers, dates, currencies localized; relative times ("2 min ago") with absolute on hover.
- [ ] No lorem ipsum; realistic content lengths tested (long names, translations +30-40% length, RTL if supported).
- [ ] Links make sense out of context (no bare "Click here").
- [ ] Tone fits context (calm and direct in error/stress states).

## 9. Accessibility (WCAG 2.2 AA)
- [ ] Semantic HTML: `button` for actions, `a href` for navigation, landmarks (`header`, `nav`, `main`, `footer`), lists, tables with `th`.
- [ ] `<html lang>` set; descriptive unique `<title>` per page/view.
- [ ] Skip link to `main`.
- [ ] Full keyboard operability, logical focus order, no traps; Esc closes overlays; focus returns to trigger.
- [ ] `:focus-visible` on everything interactive; focus never hidden by sticky headers/banners (2.4.11; use `scroll-padding`).
- [ ] Targets >= 24x24px minimum (44px default) with spacing (2.5.8).
- [ ] Drag actions have single-pointer alternatives (2.5.7).
- [ ] Icon-only buttons have `aria-label`; decorative SVGs `aria-hidden="true"`.
- [ ] Images have appropriate `alt` (meaningful or `alt=""`).
- [ ] Custom widgets follow ARIA APG patterns (name, role, state, keyboard).
- [ ] Status messages announced via `role="status"` / `aria-live` (toasts, result counts, saves, AI completion).
- [ ] Reflow at 320px; text resizable to 200%; text spacing override doesn't break layout; zoom not disabled.
- [ ] Media: captions, transcripts, no autoplay with sound; pause for anything moving > 5s.
- [ ] Time limits adjustable/extendable; no auto-advancing carousels.
- [ ] Authentication without cognitive tests (paste, password managers, passkeys, no puzzles).
- [ ] `forced-colors` and `prefers-contrast` checked.
- [ ] axe/Lighthouse: zero violations; keyboard pass done; screen reader spot-check done (VoiceOver or NVDA).

## 10. Motion
- [ ] Every animation has a purpose: feedback, continuity (where did it go), or attention. None purely decorative on loop.
- [ ] Durations: micro 100ms (`--dur-1`), hover/small 180ms (`--dur-2`), panels 260ms (`--dur-3`), large <= 400ms (`--dur-4`).
- [ ] Easing: `--ease-out` on enter, `--ease-in` on exit, `--ease-in-out` on move; exit faster than enter.
- [ ] Animate `transform` and `opacity` only (no layout-thrashing `width/height/top/left` animations).
- [ ] `prefers-reduced-motion` respected (opt-in motion or the global reset); parallax, zoom and large movements removed.
- [ ] Nothing flashes > 3 times per second; no infinite loops in peripheral vision.
- [ ] One animation at a time in the user's focus area.
- [ ] Loading indicators appear only after ~300-400ms to avoid flicker on fast responses; skeletons match final layout.

## 11. Responsive
Check each width; resize continuously between them too.

| Width | Represents | Check |
|---|---|---|
| 320px | Small phones, 400% zoom | Single column, no horizontal scroll, nothing clipped, targets >= 44px |
| 375px | Standard phone (iPhone mini/SE class) | Primary action in thumb zone, nav usable, forms comfortable |
| 768px | Tablet portrait | Layout transitions cleanly (no awkward stretched mobile or squished desktop) |
| 1024px | Tablet landscape / small laptop | Sidebar + content fit; tables readable |
| 1440px | Standard desktop | Line length capped, whitespace balanced, no giant stretched cards |
| 1920px+ | Large desktop | Content max-width respected; layout doesn't float lost in empty space |

- [ ] Components use container queries where their layout depends on available space, not viewport.
- [ ] Touch: no hover-only affordances; gestures have visible button alternatives.
- [ ] Images responsive (`srcset`/`sizes`, `aspect-ratio`), no distortion.
- [ ] Safe areas respected on mobile (`env(safe-area-inset-*)`), virtual keyboard doesn't cover the focused input or submit.
- [ ] Orientation: works in both portrait and landscape (WCAG 1.3.4).
- [ ] Tables: priority columns kept, horizontal scroll container, or stacked card view on small screens.

## 12. Dark mode
- [ ] Designed theme, not inverted: surfaces lighten with elevation (`--bg` < `--surface` < `--surface-2`).
- [ ] No pure `#000` backgrounds with pure `#fff` text for large areas (halation); use tokens.
- [ ] Accents desaturated/lightened (`--primary` maps to `--b-300` in dark); contrast re-checked for every text/accent pair.
- [ ] Shadows replaced/supplemented by borders and surface steps (shadows barely read on dark).
- [ ] Images/illustrations/logos have dark variants or sit on suitable backgrounds; no white-boxed images.
- [ ] Charts, status colours and focus rings re-checked for contrast.
- [ ] Respects `prefers-color-scheme` and offers a manual override (`[data-theme]`) persisted per user; no flash of wrong theme on load.
- [ ] `color-scheme: light dark` set so native controls and scrollbars match.

## 13. Performance (perceived and real)
- [ ] **LCP < 2.5s** (75th percentile, mobile): hero image preloaded/prioritized (`fetchpriority="high"`), no client-side render blocking the main content.
- [ ] **INP < 200ms**: no long tasks (> 50ms) on interaction; heavy work deferred, chunked or moved to workers; immediate visual feedback on input.
- [ ] **CLS < 0.1**: images/video/embeds have `width`/`height` or `aspect-ratio`; skeletons sized like final content; no late-injected banners above content; fonts with matched fallbacks.
- [ ] Feedback < 100ms on every click/tap; > 400ms shows progress (Doherty); > 10s determinate progress + cancel.
- [ ] Optimistic updates for low-risk mutations, with rollback + message on failure.
- [ ] Images in modern formats (AVIF/WebP), responsive sizes, lazy-load below the fold (`loading="lazy"`), never lazy-load the LCP image.
- [ ] JS/CSS budget respected; no unused libraries for trivial effects; icons as inline SVG/sprite, not icon fonts.
- [ ] Works on slow 4G / mid-range Android (test with throttling).

## 14. AI features
- [ ] Clear what the AI can do, what it can't, what it can see, and whether it remembers (Mental Model).
- [ ] AI output that changes user content is a suggestion: Accept / Edit / Discard; never silently overwrites.
- [ ] Streaming output with first feedback < 1s; visible status ("Searching docs...", step list); **Stop** button always available.
- [ ] Intent preview before multi-step, costly or irreversible actions (Proceed / Edit plan / Do it myself).
- [ ] Activity log of agent actions with undo per step.
- [ ] Sources/citations and "why" explanations where output is factual or consequential; confidence/limitations shown where quality varies.
- [ ] Asks clarifying questions (chips/options) when ambiguous instead of guessing.
- [ ] AI-generated content visually marked consistently; disclosed where legally required (EU AI Act transparency for synthetic content/chatbots).
- [ ] Errors and refusals explained with a next step (rephrase, try manual path).
- [ ] Feedback controls (thumbs, report) that are lightweight and optional.
- [ ] Data-use and autonomy controls discoverable, defaults user-protective.
- [ ] Generative UI renders from a known accessible component catalogue; streamed content accessible (announce completion, not tokens).
- [ ] Empty prompt state offers examples/starters.

## 15. Trust & ethics (no dark patterns)
Refuse to build these; flag them in reviews as **blockers** (they are increasingly illegal under EU DSA Art. 25, GDPR consent rules, UCPD, the US FTC Act and state laws such as California's click-to-cancel rules).

- [ ] **No confirmshaming** - declines are neutral ("No thanks"), never "No, I don't like saving money".
- [ ] **No roach motel** - cancelling/deleting an account is as easy as signing up (same channel, similar steps, no forced phone call).
- [ ] **No hidden costs** - total price including fees, taxes and shipping shown before the last step; no surprise charges at checkout.
- [ ] **No forced continuity** - free trials clearly state when billing starts and the price; reminder before charge; easy cancel.
- [ ] **No disguised ads** - ads and sponsored content clearly labelled; no ads styled as content, download buttons or system messages.
- [ ] **No nagging** - a "no" is respected; repeated prompts limited (e.g. at most once per session / with "Don't ask again").
- [ ] **No pre-checked boxes** for consent, marketing, add-ons, insurance or donations.
- [ ] **No fake urgency or scarcity** - countdowns and "only 2 left" / "12 people viewing" only if true and verifiable.
- [ ] No trick questions (double negatives in opt-outs), no visual interference (hiding the reject option in low contrast), no bait-and-switch, no sneaking items into the basket, no privacy zuckering (confusing settings that over-share).
- [ ] Cookie banners: "Reject all" as prominent as "Accept all" on the first layer; no cookie walls blocking content.
- [ ] Social proof, reviews, testimonials and "was" prices are genuine.
- [ ] Privacy-protective defaults; clear explanation of data use where it's collected.

---

## 16. Generic look and craft floor

- [ ] No more than one tell from `anti-ai-slop.md`, and that one is deliberate.
- [ ] `scripts/slop_check.py` run on changed files; findings fixed or justified.
- [ ] Browser surfaces themed: `::selection`, `caret-color`, `scrollbar-color`, `accent-color`, focus ring, `text-underline-offset`, tabular numerals.
- [ ] Copy is specific: no generic claims, no "Not X. Y." cadence, no invented numbers.
- [ ] Every brief requirement is present and findable within seconds.
- [ ] For a scored review, use `critique-rubric.md` (heuristics /40, cognitive load, personas).

## Severity rubric

| Severity | Definition | Examples | Action |
|---|---|---|---|
| **Blocker** | Prevents task completion for some users, causes data loss, legal/compliance violation, security/privacy risk, or a dark pattern | Keyboard can't reach submit; form loses input on error; contrast 2:1 on body text; paste blocked on password; pre-checked consent; AI overwrites user content with no undo | Must fix before ship |
| **Major** | Task possible but with significant friction, frequent errors or confusion; affects core flow or many users | No loading feedback on 3s action (double submits); placeholder-only labels; 6 equal-weight CTAs; missing empty/error states; layout breaks at 375px; no dark-mode contrast check | Fix before ship unless explicitly accepted |
| **Minor** | Noticeable inconsistency or inefficiency, workaround obvious; affects non-core flows | Inconsistent button labels ("Remove" vs "Delete"); spacing off-scale; heading skips a level; hover state missing | Fix in this iteration if cheap, else ticket |
| **Polish** | Craft details that raise perceived quality (Aesthetic-Usability) | Optical alignment of icons; `text-wrap: balance`; tabular numbers; motion easing; refined empty-state illustration | Do when time allows; batch together |

Prioritize by **severity x frequency x reach**: a minor issue on the most-used screen can outrank a major issue in an admin page nobody visits.

---

## How to write a design critique (template Claude uses)

When reviewing a user's UI (screenshot, URL, code or description):

1. **Frame first (2-3 lines):** who the user is, the screen's primary job, the context assumed. State assumptions if not given.
2. **Lead with what works (1-3 bullets):** specific, so the user knows what to keep. No generic praise.
3. **Findings, ranked by severity (Blocker -> Major -> Minor -> Polish)**, each in this format:

```
[Severity] Short title
- Observation: what is on screen, specific and neutral (where, what, measurable if possible).
- Principle/Law: the law of UX, UX principle, or WCAG SC it relates to.
- Impact: what happens to which users because of it.
- Fix: concrete change, with tokens/values/code where useful.
```

4. **Quick wins:** the 3 changes with the best impact-to-effort ratio.
5. **Offer next step:** e.g. "Want me to apply the blocker and major fixes in the code?"

Rules for critiques:
- Observation before judgment; never "it looks bad". Quote exact values ("#999 on #fff = 2.8:1", "12px body text", "7 filled buttons").
- One issue per finding; group duplicates ("Applies to all 4 cards").
- Every finding has a fix; prefer fixes that use the existing design system.
- Cite at most one or two laws/principles per finding; the reasoning matters more than the name.
- Distinguish facts (contrast ratio, missing label) from judgment calls (aesthetic direction); mark the latter as "Suggestion".
- Respect the existing brand and constraints; don't redesign from scratch unless asked.
- Keep it scannable: 5-12 findings for a screen review; if more, list the rest compactly at the end.

### Example

> **Frame:** Pricing page for a B2B analytics SaaS; visitor comparing plans on desktop; primary job is choosing a plan and starting a trial.
>
> **Works well:** clear plan names; annual/monthly toggle is a proper segmented control; FAQ answers the billing questions.
>
> **[Blocker] Add-on pre-selected at checkout**
> - Observation: "Priority support (+$29/mo)" checkbox is checked by default on the plan summary.
> - Principle/Law: Trust & ethics (pre-checked boxes), Cognitive Bias (default effect).
> - Impact: users pay for something they didn't choose; refund requests, chargebacks, legal exposure under EU consumer law and FTC rules.
> - Fix: unchecked by default; show it as an optional upsell with its price.
>
> **[Major] Four equal plan cards with no recommendation**
> - Observation: 4 tiers, identical styling, 18-24 bullets each.
> - Principle/Law: Choice Overload, Von Restorff, Hick's Law.
> - Impact: slower decisions and more abandonment; users can't tell which plan fits.
> - Fix: highlight one tier (border `--primary` + "Most popular" badge); cut each card to 5 differentiating bullets; move full matrix to a "Compare all features" table below.
>
> **[Major] Secondary text fails contrast**
> - Observation: feature bullets #9CA3AF on #FFFFFF = 2.5:1 at 14px.
> - Principle/Law: WCAG 1.4.3 Contrast (Minimum), Accessibility.
> - Impact: hard to read for low-vision users and anyone on a bright screen; EAA non-compliance.
> - Fix: use `--text-2` (>= 4.5:1) and 16px.
>
> **[Minor] CTA labels are generic**
> - Observation: every card says "Get started".
> - Principle/Law: Content & microcopy, Usability (learnability).
> - Impact: users can't predict whether they'll be charged.
> - Fix: "Start 14-day free trial" / "Contact sales"; add "No card required" below if true.
>
> **[Polish] Prices don't align**
> - Observation: proportional digits cause prices to jitter when toggling monthly/annual.
> - Fix: `font-variant-numeric: tabular-nums` on prices.
>
> **Quick wins:** uncheck the add-on; recommend one plan; switch bullet text to `--text-2`.
