# Laws of UX: applied reference

Source: https://lawsofux.com/ (Jon Yablonski). All 30 laws, rewritten as build rules.
Each law has: **Definition**, **Why it matters**, **Apply it** (concrete rules), **Violation looks like**, and sometimes a snippet.
Tokens referenced (`--s-*`, `--step-*`, `--dur-*`, `--ease-*`, `--primary`, `--surface`, `--border`, `--text-2`, `--tap-min`) come from `assets/tokens.css`.

Use this file in two ways:
1. **Building**: look up the design decision in the table below, then read only those laws.
2. **Reviewing**: cite the law by name in critiques ("Hick's Law: 9 equal top-level nav items; cut to 5").

---

## Quick lookup: design decision -> laws to apply

| Design decision | Laws to apply (in priority order) |
|---|---|
| Top navigation / sidebar | Jakob's, Hick's, Serial Position, Chunking, Mental Model, Fitts's, Proximity |
| Pricing page / plan picker | Choice Overload, Von Restorff, Hick's, Cognitive Bias (anchoring, decoy), Serial Position, Common Region, Peak-End |
| Forms / checkout | Tesler's, Postel's, Cognitive Load, Chunking, Goal-Gradient, Zeigarnik, Working Memory, Fitts's, Redundant entry (see accessibility.md) |
| Onboarding / first run | Paradox of the Active User, Goal-Gradient, Zeigarnik, Peak-End, Cognitive Load, Occam's Razor, Flow |
| Dashboards / data-dense views | Pareto, Chunking, Common Region, Prägnanz, Selective Attention, Von Restorff, Miller's, Similarity |
| Primary CTA / buttons | Fitts's, Von Restorff, Hick's, Aesthetic-Usability, Similarity |
| Loading / latency / async | Doherty Threshold, Flow, Peak-End, Zeigarnik, Selective Attention (change blindness) |
| Search / filters / settings | Hick's, Choice Overload, Pareto, Tesler's, Postel's, Chunking |
| Empty / error states | Peak-End, Postel's, Cognitive Load, Mental Model, Tesler's |
| Marketing landing page | Aesthetic-Usability, Serial Position, Von Restorff, Selective Attention (banner blindness), Prägnanz, Jakob's |
| Lists, cards, grids | Proximity, Common Region, Similarity, Uniform Connectedness, Chunking, Prägnanz |
| Notifications / alerts | Selective Attention, Von Restorff, Cognitive Load, Doherty |
| Multi-step flows / wizards | Goal-Gradient, Zeigarnik, Working Memory, Chunking, Parkinson's, Peak-End |
| Mobile layout | Fitts's, Jakob's, Hick's, Pareto, Context (principles-2026.md) |
| AI / agent features | Mental Model, Tesler's, Doherty, Flow, Cognitive Bias (automation bias), Peak-End, Postel's |
| Feature scoping / roadmap | Pareto, Occam's Razor, Tesler's, Paradox of the Active User, Parkinson's |

## Laws by category

| Category | Laws |
|---|---|
| A. Perception and grouping (Gestalt) | Law of Proximity, Law of Common Region, Law of Similarity, Law of Uniform Connectedness, Law of Prägnanz, Von Restorff Effect, Aesthetic-Usability Effect |
| B. Memory and cognition | Cognitive Load, Working Memory, Miller's Law, Chunking, Serial Position Effect, Zeigarnik Effect, Mental Model, Selective Attention, Cognitive Bias, Peak-End Rule |
| C. Decision-making and choice | Hick's Law, Choice Overload, Occam's Razor, Pareto Principle, Tesler's Law |
| D. Interaction and motor | Fitts's Law, Doherty Threshold, Postel's Law, Jakob's Law |
| E. Motivation, behaviour and time | Goal-Gradient Effect, Flow, Paradox of the Active User, Parkinson's Law |

---

# A. Perception and grouping

## 1. Law of Proximity

**Definition:** Objects that are near each other are perceived as a group.

**Why it matters:** Spacing is the cheapest, quietest grouping tool you have. It replaces borders, boxes and dividers, and it tells users which label belongs to which field.

**Apply it**
- Inner spacing < outer spacing, always. Rule of thumb: gap between groups >= 2x gap within a group (e.g. `--s-2` label-to-input, `--s-6` field-to-field, `--s-12` section-to-section).
- Label sits closer to its own input (4-8px) than to the previous field (20-32px).
- Card padding (16-24px) must be smaller than the gap separating cards only if cards have no visible container; with borders/backgrounds, gap can be 12-24px.
- Group related buttons together (Save + Cancel), but keep destructive actions spatially separated (>= 24px or opposite side).
- Headings get more space above (e.g. `--s-10`) than below (`--s-3`) so they bind to the content they introduce.

```css
.field { display: grid; gap: var(--s-2); }          /* label <-> input */
.form  { display: grid; gap: var(--s-6); }          /* field <-> field */
.form-section + .form-section { margin-top: var(--s-12); }
h2 { margin-block: var(--s-10) var(--s-3); }
```

**Violation looks like:** Uniform 16px spacing everywhere so a heading floats equidistant between two sections; helper text closer to the next field than its own.

## 2. Law of Common Region

**Definition:** Elements inside a shared, clearly bounded area are perceived as a group.

**Why it matters:** When proximity alone is ambiguous (dense dashboards, settings, pricing tiers), a container makes grouping unmistakable.

**Apply it**
- Use a container (`--surface` on `--bg`, 1px `--border`, `--r-lg`) for a group of controls that act on the same object.
- Prefer a subtle surface step or 1px border over heavy shadows; only one level of nesting inside a card. Cards inside cards inside cards = noise.
- Pricing tiers: each plan in its own region; the recommended plan region gets an extra cue (border in `--primary`, badge) - see Von Restorff.
- Table rows: zebra striping or row hover background to make each row a region in wide tables (> 5 columns).
- Don't box everything: if spacing already groups it, a border adds nothing.

```css
.panel { background: var(--surface); border: 1px solid var(--border); border-radius: var(--r-lg); padding: var(--s-6); }
```

**Violation looks like:** Settings page where "Danger zone" actions share the same box as profile fields; or 4 nested bordered boxes.

## 3. Law of Similarity

**Definition:** Elements that look similar (colour, shape, size, style) are perceived as related or as having the same function.

**Why it matters:** Users learn "this style = this behaviour". Inconsistent styling breaks that learned mapping.

**Apply it**
- One visual style per function: all links look like links (colour + underline in body text), all primary buttons identical, all secondary identical.
- Never style non-interactive text like a link or button (blue text, pill shapes on static tags that look clickable).
- Status colours reserved for status: if `--danger` red also decorates a brand illustration, error states lose meaning.
- Same-level items in a list/grid: identical size, alignment, typography. Vary only to signal a real difference.
- Icons from one set, one stroke width (1.5 or 2px), one size per context (16/20/24).

**Violation looks like:** Three button styles for the same "secondary" role across screens; tags that look like buttons but do nothing.

## 4. Law of Uniform Connectedness

**Definition:** Elements visually connected (lines, shared backgrounds, arrows) are perceived as more related than elements not connected.

**Why it matters:** Connection is stronger than proximity and similarity. Use it for steps, timelines, relationships, and selected states.

**Apply it**
- Steppers: connect steps with a line; completed segment in `--primary`, remaining in `--border`.
- Segmented controls: a shared track background connects the options as one control.
- Selected tab connects to its panel (shared background or the active indicator touches the panel edge).
- Timelines/activity logs: vertical connector line between events.
- Grouping avatars or chips: overlapping or shared pill background.

```html
<ol class="stepper" aria-label="Checkout progress">
  <li aria-current="step">Shipping</li><li>Payment</li><li>Review</li>
</ol>
```

**Violation looks like:** A tab bar floating 24px above its content with no visual tie, so users don't realize the content changed with the tab.

## 5. Law of Prägnanz (simplicity)

**Definition:** People perceive and interpret ambiguous or complex images in the simplest form possible.

**Why it matters:** The brain spends effort resolving complexity. Simple shapes, clear alignment and few edges reduce that effort and read faster.

**Apply it**
- Align everything to a grid; limit distinct left edges on a screen (aim for <= 3-4 alignment lines).
- Use simple geometric icons and shapes; avoid decorative outlines + shadows + gradients on the same element.
- Reduce the number of distinct visual treatments: <= 3 font sizes per component, <= 2 weights in body UI, one radius family.
- Charts: remove chart junk (heavy gridlines, 3D, borders); direct-label lines instead of legends where possible.
- Logos/illustrations: recognisable at 16px.

**Violation looks like:** Each card has a different radius, shadow and accent; icons mixing filled, outlined and duotone.

## 6. Von Restorff Effect (isolation effect)

**Definition:** When multiple similar objects are present, the one that differs from the rest is most likely to be remembered.

**Why it matters:** It's how you make the primary action, the recommended plan or the critical alert stand out. It only works if you isolate *one* thing.

**Apply it**
- One filled `--primary` button per view (or per independent region). Everything else outline/ghost/link.
- Recommended pricing tier: one cue set (border `--primary` + "Most popular" badge), not three.
- Don't rely on colour only: combine colour + size/weight + position + icon or label (colour-blind users, WCAG 1.4.1).
- Keep motion for emphasis rare: one pulsing badge max; never animate ads-like elements near content (banner blindness).
- Audit: if > 20% of a screen is "highlighted", nothing is.

```css
.btn-primary { background: var(--primary); color: var(--on-primary); }
.btn-secondary { background: transparent; border: 1px solid var(--border-strong); color: var(--text); }
```

**Violation looks like:** Five brand-coloured buttons in a toolbar; every KPI card with a red/green badge; "NEW" tags on half the menu.

## 7. Aesthetic-Usability Effect

**Definition:** Users often perceive aesthetically pleasing design as more usable.

**Why it matters:** Polish buys tolerance for minor friction and increases trust (especially for payments, health, AI). It also masks usability problems in tests, so don't confuse "they liked it" with "it works".

**Apply it**
- Polish the details users touch: consistent spacing rhythm, aligned baselines, crisp icons, real content (no lorem ipsum in reviews).
- Invest in first impression surfaces (landing, onboarding, empty states, checkout) - trust forms in ~50ms.
- Never trade accessibility for looks: contrast >= 4.5:1 stays even on glass/gradient.
- In usability tests, measure task success/time, not just satisfaction comments; pretty designs hide failures.
- Consistent illustration/icon style beats more illustrations.

**Violation looks like:** Functional but visually inconsistent UI (misaligned, mixed fonts) that users rate "buggy" even when it isn't; or a gorgeous UI where tests show 40% task failure and nobody noticed because people said "looks great".

---

# B. Memory and cognition

## 8. Cognitive Load

**Definition:** The amount of mental resources needed to understand and interact with an interface.

**Why it matters:** Intrinsic load (the task itself) is fixed; extraneous load (caused by the UI) is your fault. When load exceeds capacity, users slow down, make errors or quit.

**Apply it**
- Remove extraneous load: decorative elements that don't inform, duplicated info, jargon, unclear icons without labels.
- Progressive disclosure: show 3-5 most-used options, put the rest behind "More options" / `<details>`.
- Smart defaults pre-filled for 80% case (country from locale, today's date, last-used workspace).
- Show, don't make them recall: recently used items, autocomplete, visible state ("Filters: 3 active").
- One task per screen on mobile; one primary action per view.
- Plain language at ~8th grade reading level for consumer UI.

```html
<details>
  <summary>Advanced settings</summary>
  <!-- rarely used options -->
</details>
```

**Violation looks like:** A settings page with 40 toggles on one scroll, unlabelled icon toolbar, error codes ("ERR_4012") instead of explanations.

## 9. Working Memory

**Definition:** A cognitive system that temporarily holds and manipulates information needed to complete tasks; it is small (roughly 4 +/- 1 chunks) and decays in ~20 seconds without rehearsal.

**Why it matters:** Anything you make users carry between screens or steps will be forgotten or wrong.

**Apply it**
- Never require users to remember info from a previous screen: carry it forward (order summary visible in checkout, selected items shown in a tray).
- Comparisons: provide side-by-side compare views instead of "open each product and remember".
- Show codes/IDs alongside where they're needed; offer copy buttons; autofill OTP (`autocomplete="one-time-code"`).
- Visited links styled differently; breadcrumbs show where you are.
- Recognition over recall: menus, chips and recents over blank inputs.

```html
<input name="otp" inputmode="numeric" autocomplete="one-time-code" pattern="\d{6}">
```

**Violation looks like:** "Enter the 8-character code shown on the previous page"; a wizard that hides earlier choices on step 4 that affect step 4.

## 10. Miller's Law

**Definition:** The average person can only keep about 7 (+/- 2) items in working memory (modern research suggests closer to 4 chunks).

**Why it matters:** It's an argument for **chunking** and for not depending on memory, not a rule about how many items a menu may contain.

**Common misuse - do not do this:** Don't use Miller's Law to justify arbitrary "max 7 items" limits on navigation, lists or menus. Users *scan* visible menus; they don't memorize them. A 12-item well-grouped menu can beat a 7-item vague one. Miller himself was cautious about the number.

**Apply it**
- Chunk long strings: phone `+44 20 7946 0958`, card `4242 4242 4242 4242`, IBAN in groups of 4.
- Group long lists into labelled sections rather than truncating them.
- Limit what users must *hold in mind simultaneously* (e.g. password rules shown live, not listed once and hidden).
- For nav, use Hick's/Pareto/clarity to decide item count, not "7".

**Violation looks like:** Hiding useful nav items behind "More" just to hit 7; a 16-digit number displayed as one unbroken string.

## 11. Chunking

**Definition:** Individual pieces of information are broken down and grouped into a meaningful whole.

**Why it matters:** Chunked content is faster to scan, easier to remember, and less intimidating.

**Apply it**
- Content: headings every 3-5 paragraphs; paragraphs <= 4 lines on mobile; bulleted lists for 3+ parallel items.
- Forms: group into labelled fieldsets (Contact, Shipping, Payment) of 3-6 fields; long forms become steps of one topic each.
- Data: format numbers (`1,284,000` or `1.28M`), dates (`Mar 4, 2026`), and codes in groups.
- Dashboards: group KPIs by question they answer ("Revenue", "Retention"), each in a common region.
- Use `font-variant-numeric: tabular-nums` so chunked numbers align in columns.

```html
<fieldset><legend>Shipping address</legend> ... </fieldset>
<fieldset><legend>Payment</legend> ... </fieldset>
```

**Violation looks like:** A wall of text with no headings; a 20-field form with no grouping.

## 12. Serial Position Effect

**Definition:** Users best remember the first and last items in a series (primacy and recency).

**Why it matters:** Positions at the ends of lists/navs get more attention and recall. The middle is for less important items.

**Apply it**
- Navigation: most important item first (Home/Dashboard), key action or account last (e.g. "Sign up", profile).
- Bottom tab bars (3-5 items): primary destinations on the ends, or centre for a single "create" action.
- Landing page: key value proposition at top, strong CTA repeated at the bottom.
- Lists of benefits/features: lead and end with the strongest two.
- Onboarding checklists: start with the quickest win, end with the most valuable step.

**Violation looks like:** "Pricing" buried as item 5 of 9 in the nav; the sign-up CTA only appearing mid-page.

## 13. Zeigarnik Effect

**Definition:** People remember uncompleted or interrupted tasks better than completed tasks.

**Why it matters:** Visible incompleteness motivates return and completion; it can also nag. Use it ethically.

**Apply it**
- Progress indicators for profiles/onboarding: "3 of 5 complete" with the next step as a clear action.
- Save drafts automatically and surface them ("Continue your draft from Tuesday").
- Resume where they left off (scroll position, step, filters) after reload or re-login.
- Don't fake incompleteness (a "profile 80% complete" bar that can never reach 100%) - dark pattern.
- Let users dismiss checklists permanently.

```html
<div role="progressbar" aria-valuemin="0" aria-valuemax="5" aria-valuenow="3" aria-valuetext="3 of 5 steps done"></div>
```

**Violation looks like:** Losing form input on navigation; a permanent setup nag with no dismiss.

## 14. Mental Model

**Definition:** A compressed model, based on what we think we know about a system and how it works.

**Why it matters:** Users predict behaviour from prior experience. When the UI matches their model, it feels intuitive; when it doesn't, they make errors even if the UI is "logical".

**Apply it**
- Use domain language users already use (from support tickets/search logs), not internal names ("Workspaces" vs "Tenants").
- Map controls to real-world expectations: toggle = immediate effect; checkbox + Save = deferred effect. Don't mix.
- Trash/archive should be recoverable (users' model of "delete" in apps includes undo).
- For AI: set the model explicitly - what it can see, whether it remembers, whether it acts on its own. State it in the UI, not only docs.
- Card sort / tree test new IA with 5-15 users before committing.

**Violation looks like:** A toggle that requires pressing "Save" afterwards; "Sync" that actually overwrites remote data.

## 15. Selective Attention

**Definition:** The process of focusing attention on a subset of stimuli in an environment, usually those related to our goals.

**Why it matters:** Users filter out what looks irrelevant. Two failure modes:
- **Banner blindness:** anything that looks like an ad (boxed, colourful, in sidebars/top banners, animated) is ignored, even if important.
- **Change blindness:** changes that happen outside the focus area, or during a visual disruption (page reload, scroll), go unnoticed.

**Apply it**
- Put critical messages inline, near where the user is acting (error next to the field, not a top banner).
- Don't style important content like ads: avoid rectangular colourful boxes in right rails, avoid stock-photo + promo copy treatment for real features.
- Signal changes at the point of focus: highlight changed rows briefly (bg fade over `--dur-4`), update count badges, move focus or announce via `aria-live`.
- When content changes after an action (added to cart), show feedback where the user clicked plus a persistent indicator.
- Minimize competing motion: one animation at a time in the viewport.

```css
@keyframes flash { from { background: var(--primary-soft); } to { background: transparent; } }
.row[data-updated] { animation: flash 1.2s var(--ease-out); }
```

**Violation looks like:** "Your session will expire" in a sidebar banner nobody sees; cart count changes in the header while user is looking at the product, no other feedback.

## 16. Cognitive Bias

**Definition:** A systematic error of thinking or rationality in judgment that influences our perception of the world and decision-making.

**Why it matters:** Biases (anchoring, defaults, framing, social proof, loss aversion, confirmation bias, automation bias) shape every choice in your UI. Use them to help users, never to trick them - exploitation is a dark pattern and often illegal (EU DSA, FTC).

**Apply it**
- **Default effect:** Defaults are chosen 70-90% of the time. Default to the option best for the user (privacy-protective, cheaper monthly vs. annual only if honest). Never pre-check consent or add-ons.
- **Anchoring:** Showing a higher reference price first changes perception. Only show genuine comparisons ("was" prices must be real).
- **Framing:** "Saves 2 hours/week" > "Reduces time by 5%". Be accurate.
- **Social proof:** Real counts and testimonials only; no fabricated "12 people viewing this".
- **Automation bias (AI):** Users over-trust AI output. Show confidence/sources, require explicit acceptance for consequential outputs, make verification easy.
- **Confirmation bias (your own):** test with real users; don't validate designs only with teammates.

**Violation looks like:** Pre-ticked insurance add-on; fake countdown timers; AI answers presented with identical certainty whether right or wrong.

## 17. Peak-End Rule

**Definition:** People judge an experience largely based on how they felt at its peak and at its end, rather than the total sum or average of every moment.

**Why it matters:** You can't make every moment delightful, but you can design the most intense moments (peaks, including pain points) and the ending.

**Apply it**
- Identify the emotional peak (first successful result, payment, publishing, error during a critical task) and over-invest there.
- Design the end: confirmation screens that confirm clearly what happened and what's next ("Order #1042 confirmed. Arrives Thu, Mar 12. Track order").
- Celebrate meaningful completions sparingly (subtle success animation <= `--dur-4`, respect reduced motion); never celebrate trivial actions.
- Make the worst moments less bad: helpful errors, preserved input, human support link, apology tone when it's your fault.
- Offboarding/cancellation: end gracefully (easy, confirms, offers data export). The last impression is a cancellation.

**Violation looks like:** Checkout success page that's a bare "Success" with no order details; cancellation flow with 5 guilt screens.

---

# C. Decision-making and choice

## 18. Hick's Law

**Definition:** The time it takes to make a decision increases with the number and complexity of choices.

**Why it matters:** Each extra option slows every user, every time. Matters most when speed is critical (nav, primary flows, CTAs).

**Apply it**
- One primary action per view; 2-4 secondary.
- Top-level nav: as few clear items as the IA allows (typically 4-7 on desktop, 3-5 on mobile bottom bars) - decided by Pareto + user tasks, not a magic number.
- Break complex tasks into steps; each step asks one question.
- Highlight a recommended option to shortcut the decision (Von Restorff).
- Search/command palette (Cmd/Ctrl+K) for large option spaces instead of giant menus.
- Don't oversimplify into abstraction: hiding everything behind vague icons increases decision time.

**Violation looks like:** A modal ending with "Save", "Save as draft", "Save and close", "Publish", "Schedule", "Cancel" all equal weight.

## 19. Choice Overload

**Definition:** The tendency for people to get overwhelmed when presented with a large number of options, often used interchangeably with the paradox of choice.

**Why it matters:** Too many options reduce conversion and satisfaction, and increase regret. Distinct from Hick's (time); this is about paralysis and abandonment.

**Apply it**
- Pricing: 3 plans (max 4) with one recommended; put the full feature matrix below as "Compare all features".
- Provide filters, sorting, and "best for X" labels for large catalogues; default sort = most relevant.
- Comparison tools for >= 3 similar items.
- Curate: "Top picks", "Recommended for you" before the full list.
- Templates gallery: show 6-9 with categories, not 200 at once.

**Violation looks like:** 6 plan cards with 30 bullets each and no recommendation; a template picker showing 150 thumbnails.

## 20. Occam's Razor

**Definition:** Among competing hypotheses that predict equally well, the one with the fewest assumptions should be selected. In design: the simplest solution that works is best.

**Why it matters:** Every element added has a cost (load, maintenance, inconsistency). Removal is a design tool.

**Apply it**
- For every element, ask "What breaks if I remove it?" If nothing, remove it.
- Prefer one flexible component over three near-duplicates.
- Fewer screens: inline edit instead of an edit page when the object has < 6 fields.
- Avoid features "for completeness"; ship the core flow first.
- Copy: cut 30-50% of first-draft microcopy.

**Violation looks like:** Explanatory paragraph + tooltip + help icon + modal for a single setting.

## 21. Pareto Principle

**Definition:** For many events, roughly 80% of the effects come from 20% of the causes.

**Why it matters:** A small set of features, pages and flows drives most usage and most problems. Prioritize ruthlessly.

**Apply it**
- Put the 20% most-used actions in primary positions (toolbar, nav, home); move the rest to menus/settings.
- Fix the top 20% of usability issues first (by frequency x severity).
- Design and test the 2-3 core flows to a high standard before edge flows.
- Use analytics to verify: if a nav item gets < 1% clicks over 90 days, demote it.
- Accessibility: the most common failures (contrast, labels, keyboard) cover most real barriers.

**Violation looks like:** Equal visual weight for "Export to XML" and "Create invoice".

## 22. Tesler's Law (conservation of complexity)

**Definition:** For any system there is a certain amount of complexity which cannot be reduced.

**Why it matters:** Complexity must live somewhere: in the system (designers/engineers) or the user. Move it to the system.

**Apply it**
- Infer instead of ask: detect card type from number, city from postcode, timezone from browser, currency from locale.
- Parse flexible input (Postel's) so users don't format.
- Sensible defaults for advanced options; expose them only when needed.
- AI: the agent absorbs complexity (planning, tool selection), but must surface a readable plan and let users intervene (see principles-2026.md, User Control).
- Don't oversimplify to the point of removing necessary control; hidden complexity resurfaces as support tickets.

**Violation looks like:** Asking for "Card type" when it can be detected; a date field requiring `YYYY-MM-DD`.

---

# D. Interaction and motor

## 23. Fitts's Law

**Definition:** The time to acquire a target is a function of the distance to and size of the target.

**Why it matters:** Small and far targets are slow and error-prone, especially on touch and for users with motor impairments.

**Apply it**
- Touch targets >= 44x44px (Apple) / 48x48dp (Material); absolute floor 24x24 CSS px with spacing (WCAG 2.5.8).
- Make the whole row/card clickable when it represents one destination (but avoid nested interactive elements).
- Place primary actions near where attention already is: submit button directly under the last field; on mobile, bottom of screen in thumb zone.
- Screen edges and corners are "infinite" targets on desktop (menu bars, docked panels).
- Space destructive and frequent actions apart (>= 8px between targets, more for destructive).
- Extend hit area without changing visuals:

```css
.icon-btn { position: relative; inline-size: 32px; block-size: 32px; }
.icon-btn::after { content: ""; position: absolute; inset: -6px; } /* 44px hit area */
.btn { min-block-size: var(--tap-min); padding-inline: var(--s-4); }
```

**Violation looks like:** 16px close "x" in a modal corner on mobile; "Submit" at the top-right far from the last field.

## 24. Doherty Threshold

**Definition:** Productivity soars when a computer and its users interact at a pace (< 400ms) that ensures neither has to wait on the other.

**Why it matters:** Above ~400ms users lose flow and attention drifts. Perceived speed matters as much as actual speed.

**Apply it**
- Response budget: < 100ms feels instant (press feedback, toggles); 100-400ms OK with subtle feedback; > 400ms needs a skeleton/progress; > 1s needs explicit loading state; > 10s needs determinate progress + cancel + allow leaving.
- Optimistic UI for low-risk mutations (like, rename, reorder): update immediately, reconcile, roll back with message on failure.
- Skeletons that match final layout (no CLS) over spinners for content.
- Stream AI output token-by-token; show first token < 1s; show steps for agents.
- Don't make UI artificially fast where users need to trust work happened (a 50ms "security scan" feels fake) - a short purposeful delay (~600ms-1s) can increase perceived value, but never pad real waits.
- Defer non-critical work; target INP < 200ms.

```css
.skeleton { background: linear-gradient(90deg, var(--surface-2), var(--surface), var(--surface-2)); background-size: 200% 100%; animation: shimmer 1.4s linear infinite; border-radius: var(--r-sm); }
@keyframes shimmer { to { background-position: -200% 0; } }
```

**Violation looks like:** Button click with no visual response for 1.5s, users double-submit; full-page spinner for 4s on every navigation.

## 25. Postel's Law (robustness principle)

**Definition:** Be liberal in what you accept, and conservative in what you send.

**Why it matters:** Users type in their own formats; rejecting valid intent is friction that feels like the product's fault.

**Apply it**
- Accept phone numbers with spaces, dashes, brackets, `+`; normalize on save.
- Accept dates in multiple formats or use a good date input; accept "tomorrow", "next fri" in natural-language fields.
- Trim whitespace; case-insensitive emails/usernames for matching; accept pasted card numbers with spaces.
- Never block paste (passwords, codes) - also WCAG 3.3.8.
- Output consistently: display data in one canonical, locale-correct format.
- Handle edge cases in content: long names, RTL, emoji in user input, 0 and 10,000 items.

```html
<input type="tel" autocomplete="tel" inputmode="tel" name="phone">
<!-- server/JS: phone.replace(/[^\d+]/g, '') -->
```

**Violation looks like:** "Invalid phone number" because of a space; password field blocking paste.

## 26. Jakob's Law

**Definition:** Users spend most of their time on other sites, so they prefer your site to work the same way as all the other sites they already know.

**Why it matters:** Conventions are free learnability. Innovation in standard patterns costs users time and trust.

**Apply it**
- Keep conventions: logo top-left links home; search top/center or top-right; account/avatar top-right; cart top-right; primary nav top or left.
- Links underlined in body text; buttons look like buttons.
- Platform conventions on native/mobile: iOS back swipe and top-left back; Android system back; bottom tab bar for 3-5 top destinations.
- Standard patterns for standard tasks: checkout, login, settings, tables (sortable headers, checkbox select).
- If you must change a convention, do it in one place, with a reason, and migrate users (opt-in preview, tooltip tour, revert period).

**Violation looks like:** Hamburger menu on desktop with only 4 items; custom scrollbars that hijack scroll; logo that doesn't link home.

---

# E. Motivation, behaviour and time

## 27. Goal-Gradient Effect

**Definition:** The tendency to approach a goal increases with proximity to the goal.

**Why it matters:** People speed up and are less likely to abandon when they can see they're close.

**Apply it**
- Show progress in multi-step flows: "Step 2 of 4" + progress bar.
- Give artificial head start honestly: count already-completed steps (account created = step 1 done).
- Put the shortest steps first to build momentum; keep the last step quick.
- Loyalty/onboarding checklists: show what's left and the reward.
- Avoid progress bars that slow down near the end; they cause abandonment.

```html
<p id="step-label">Step 2 of 4: Payment</p>
<progress max="4" value="2" aria-labelledby="step-label"></progress>
```

**Violation looks like:** A 6-screen signup with no indication of length; a progress bar that stalls at 90%.

## 28. Flow

**Definition:** The mental state in which a person performing an activity is fully immersed in a feeling of energized focus, full involvement and enjoyment.

**Why it matters:** Flow happens when challenge matches skill and feedback is immediate. Interruptions and friction break it; recovering costs minutes.

**Apply it**
- Remove interruptions during focused tasks: no modals, upsells, or tours mid-task. Queue non-urgent notifications.
- Immediate feedback for each action (Doherty).
- Offer progressive skill paths: simple defaults for novices, keyboard shortcuts and command palette for experts (show shortcuts in tooltips/menus).
- Autosave instead of manual save prompts.
- Focus/zen modes for editing tools; keep the canvas dominant.

**Violation looks like:** "Rate our app!" dialog while composing; editor that steals focus to show a release-notes popover.

## 29. Paradox of the Active User

**Definition:** Users never read manuals but start using the software immediately.

**Why it matters:** Users want to get something done now. They skip tours, docs and onboarding slides. Learning must happen in context.

**Apply it**
- Skip upfront multi-slide tours; use contextual hints at the moment of need (1 sentence, dismissible, shown once).
- Empty states teach: explain what goes here and give the action ("No projects yet. Create your first project" + button, or a template).
- Inline help: helper text under fields, tooltips on non-obvious icons, examples in placeholders *in addition to* labels.
- Let users do real work immediately; ask for profile/preferences later (progressive onboarding).
- Make undo cheap so exploration is safe.

**Violation looks like:** 5-slide carousel before first use; a blank dashboard with no guidance.

## 30. Parkinson's Law

**Definition:** Any task will inflate until all of the available time is spent.

**Why it matters:** Users take as long as the UI lets them; reducing the time a task *needs* (not imposing artificial pressure) increases completion.

**Apply it**
- Shorten tasks: autofill (`autocomplete` attributes), saved payment, passkeys, one-tap sign-in.
- Show estimated time honestly ("Takes about 2 minutes") to set expectation.
- Reduce fields: every optional field you remove reduces completion time ~5-10%.
- Never invent deadlines or countdowns to pressure (fake urgency is a dark pattern). If there is a real time limit, warn and allow extension (WCAG 2.2.1).
- In product planning: timebox design exploration; ship the core first.

```html
<input name="email" type="email" autocomplete="email">
<input name="cc-number" autocomplete="cc-number" inputmode="numeric">
```

**Violation looks like:** "Only 9:59 left to claim this price!" that resets on reload; checkout without autofill support.

---

## Laws that work together (common combos)

| Goal | Combine | Pattern |
|---|---|---|
| Make the right action obvious | Von Restorff + Fitts's + Hick's | One large, high-contrast primary button near the user's focus; fewer competing actions |
| Make a long form finishable | Chunking + Goal-Gradient + Zeigarnik + Tesler's | Grouped steps, progress, autosave drafts, inferred fields |
| Make a dashboard scannable | Pareto + Common Region + Prägnanz + Selective Attention | 3-5 key KPIs top-left in cards, aligned grid, anomalies highlighted inline |
| Make AI feel fast and trustworthy | Doherty + Mental Model + Cognitive Bias + Peak-End | Stream output, state capabilities, show sources/confidence, clear final summary with undo |
| Make pricing convert honestly | Choice Overload + Von Restorff + Cognitive Bias + Serial Position | 3 tiers, recommended middle, real anchors, no pre-checked add-ons |
| Make onboarding stick | Paradox of the Active User + Goal-Gradient + Peak-End | Real work first, checklist with head start, celebrate the first real success |

## Review phrasing

When critiquing, use: **Observation -> Law -> Impact -> Fix**. Example:
> The header has 9 equal-weight nav items and two filled buttons. (Hick's Law, Von Restorff) Users take longer to find "Projects" and can't tell which button is primary. Fix: group into 5 top-level items, move "Changelog/Docs/Status" to the footer, keep one filled "New project" button.

See `review-checklist.md` for the full critique template and severity rubric.
