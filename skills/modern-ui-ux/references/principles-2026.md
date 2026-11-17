# The 7 fundamental UX principles (2026)

Framework source: UX Design Institute, "UX design principles 2026" - https://www.uxdesigninstitute.com/blog/ux-design-principles-2026/
Summarized and extended into build rules for Claude. Laws referenced live in `laws-of-ux.md`; accessibility detail in `accessibility.md`; AI patterns in `ai-agent-ux.md`.

| # | Principle | One-line test |
|---|---|---|
| 1 | User-Centricity | Does this serve the user's goal, or ours? |
| 2 | Consistency | Does it behave like the rest of the product and like what users already know? |
| 3 | Hierarchy | Is the most important thing the first thing seen and the easiest thing found? |
| 4 | Context | Does it fit the device, environment, situation and state the user is in? |
| 5 | User Control | Can the user change their mind, stop, undo, and understand what will happen? |
| 6 | Accessibility | Can people with permanent, temporary or situational impairments use it? |
| 7 | Usability | Is it learnable, efficient, memorable, error-tolerant and satisfying? |

The core message of the 2026 framing: AI, multimodal and adaptive interfaces don't need a new rulebook. They need these principles applied more strictly, because the system now acts and changes on its own.

---

## 1. User-Centricity

**What it means:** Design decisions start from real user needs, goals, contexts and pain points (research, data, testing), not from business assumptions, technical convenience or what's trendy. Business goals are met *through* user goals.

**Examples**
- **Google Docs AI suggestions:** AI-generated rewrites appear as suggestions the user must explicitly accept. The tool helps, but the user's document stays the user's. User-centric AI augments rather than overrides.
- **Heinz upside-down bottle:** Users were shaking and tapping glass bottles to get ketchup out. The fix came from observing behaviour: store the bottle cap-down so ketchup is always ready. The product was reshaped around how people actually use it.

**How Claude applies this when building UI**
- Start every task by stating the user, their context and the screen's one primary job (SKILL.md workflow step 1). If unknown, infer from the product and say the assumption.
- Write copy in the user's vocabulary (from the request, existing UI, domain), not internal system names.
- Order content by user task frequency, not by org chart or database schema.
- AI output is always a suggestion: render Accept / Edit / Discard; never overwrite user content silently.
- Remove features the user didn't need for this job instead of adding "nice to have" panels.
- Use real-looking content in mockups (realistic names, lengths, numbers), so the design is tested against reality.

**Questions to ask**
- Who exactly uses this, and what are they trying to get done in this moment?
- What do they do today without this feature (workaround = the real requirement)?
- Which element here exists for the business and not the user? Can it be justified to the user?
- What would a first-time user misunderstand? What would a daily user find slow?
- Have we validated with users, or only with stakeholders?

---

## 2. Consistency

**What it means:** Two layers.
1. **Internal consistency (visual + interaction):** the same element looks and behaves the same everywhere in the product - colours, type, spacing, icons, components, terminology, gestures, feedback.
2. **External consistency (with user expectations):** the product follows platform and industry conventions users already learned elsewhere (Jakob's Law).

**Example**
- **Google Workspace:** Gmail, Docs, Sheets, Drive, Calendar share the same app bar, account menu, share dialog, comment model and visual language. Learn one, you've largely learned the others.

**How Claude applies this when building UI**
- Use the project's existing design system/tokens/components first; only fall back to `assets/tokens.css` when none exists. Read existing components before writing new ones.
- One component per role: one button system (primary/secondary/ghost/danger), one input style, one modal, one toast. Reuse, don't fork.
- Same term for the same thing everywhere ("Delete" vs "Remove" means different things - pick deliberately and stick to it).
- Consistent placement: primary action in the same position in every dialog (e.g. right-aligned, last); destructive actions always styled `danger`.
- Follow platform conventions on native/mobile (back navigation, tab bars, system share sheets).
- Consistent AI behaviour: the same prompt type yields the same response shape/format; AI surfaces share one visual marker and one control set.

**Questions to ask**
- Does a component like this already exist in the codebase or design system?
- Would a user of the rest of this product predict how this behaves?
- Does this match how the platform/industry handles the same task?
- Are labels, icons and colours used with one meaning each?
- If we break a convention, is the gain big enough and is it explained?

---

## 3. Hierarchy

**What it means:** Two layers.
1. **Information architecture:** how content and features are organized, grouped, labelled and navigated (what lives where, and how deep).
2. **Visual hierarchy:** size, weight, colour, contrast, spacing and position that tell users what to look at first, second, third.

For AI products, hierarchy means **surfacing the summary/recommendation first** and letting users drill down into detail, sources and raw output.

**Examples**
- **Stripe:** navigation and dashboard organize a very complex product (payments, billing, connect, reporting) into clear levels; the most important information (balances, recent payments) is prominent, advanced tooling sits deeper.
- **Notion AI summary on top:** the AI summary sits at the top of the page so users get the gist first, then read the full content if needed.

**How Claude applies this when building UI**
- Decide primary / secondary / tertiary before styling: 1 primary action, 2-4 secondary, the rest progressively disclosed.
- Express hierarchy with size and weight first (type scale `--step-*`), then spacing, then colour. Max 3 levels of text emphasis per view (`--text`, `--text-2`, `--text-3`).
- Page structure: one `h1`, logical `h2/h3` (also required for screen readers).
- Keep IA shallow: 2-3 levels of navigation; use breadcrumbs beyond 2.
- AI responses: lead with the answer/recommendation (1-3 sentences), then supporting detail, then sources/actions. Collapse reasoning/logs behind disclosure.
- Dashboards: top-left = most important KPI; anomalies emphasized; secondary metrics smaller.

**Questions to ask**
- What should the user see in the first 3 seconds? Is it actually what's most prominent?
- Squint test: blur the screen - what stands out? Is it the right thing?
- Is there exactly one primary action?
- Can users find any feature in <= 3 clicks/taps, and do labels predict content?
- In AI output: is the conclusion first, with detail available but not forced?

---

## 4. Context

**What it means:** Design for the circumstances in which the product is used:
- **Device:** screen size, input method (touch, mouse, keyboard, voice, controller), capabilities.
- **Environment:** lighting, noise, connectivity, public vs private space.
- **Situation and emotion:** urgency, stress, distraction, time pressure, frustration.
- **Physical state:** walking, driving, one hand busy, fatigue, temporary injury.

**Examples**
- **Google Maps driving vs walking:** driving mode gives large targets, minimal on-screen info, voice turn-by-turn; walking mode shows more map detail, transit options and orientation with the phone in hand.
- **Google Assistant:** adapts to the device and situation (voice on smart speakers, visual cards on phones, glanceable output in the car).

**How Claude applies this when building UI**
- State context in the frame step: device, environment, urgency, hands/eyes free?
- Mobile: primary actions in thumb zone (bottom), targets >= 44px, single column, `inputmode`/`autocomplete` to minimize typing.
- Poor connectivity: optimistic UI, offline/retry states, preserved input, small payloads.
- High-stress flows (payments failed, account locked, health, outages): calm tone, fewer choices, clear next step, human contact option.
- Respect system context: `prefers-color-scheme`, `prefers-reduced-motion`, `prefers-contrast`, locale, time zone, text size.
- Don't assume desktop hover; every hover affordance needs a touch/keyboard equivalent.

**Questions to ask**
- Where is the user physically, and what else are they doing?
- What device and input are they most likely using for this task?
- What emotional state are they in when they reach this screen?
- What happens on a slow or lost connection?
- What adapts automatically, and can the user override it?

---

## 5. User Control

**What it means:** Users feel in charge: they can explore safely, change their mind, undo, stop processes, and they understand consequences before acting. Includes control over automated/AI behaviour.

Key mechanisms:
- **Emergency exits:** cancel, back, close, Esc - always available, never trapping.
- **Undo** and **grace periods** for destructive or sending actions.
- **Explain destructive actions** in plain language before they happen.
- **Control over AI behaviour:** what it can access, when it acts, how much autonomy, ability to stop and revert.

**Example**
- **WhatsApp:** "Delete for everyone" lets users retract a message within a time window (a grace period); read receipts can be turned off (control over what others see about you).

**How Claude applies this when building UI**
- Every modal/drawer/sheet: Esc closes, visible close button, click-outside closes non-critical ones, focus returns to the trigger.
- Prefer Undo toast (5-10s) over "Are you sure?" for reversible destructive actions. Use confirmation dialogs only for irreversible actions, naming the object and consequence ("Delete project 'Atlas'? 23 files will be permanently removed.") with a specific danger button label ("Delete project").
- Sends/publishes: offer undo-send/scheduling window where feasible.
- Long-running tasks: Cancel/Stop button; leaving the page doesn't lose work.
- AI/agents: intent preview before multi-step or irreversible actions (Proceed / Edit / Do it myself), Stop while running, activity log with per-step undo after, autonomy settings (ask every time / ask for risky actions / auto).
- Settings that matter (privacy, notifications, AI data use) are discoverable and default to the user-protective option.

**Questions to ask**
- Can the user get out of here at any point without losing work?
- If they click this by mistake, how do they recover?
- Do they know exactly what will happen before they confirm?
- Can they stop the system (or AI) mid-action and revert its changes?
- Who controls the defaults - and do they favour the user?

---

## 6. Accessibility

**What it means:** People with disabilities can perceive, understand, navigate and interact with the product. It is a legal requirement in many markets, not a nice-to-have:
- **European Accessibility Act (EAA):** in force since **28 June 2025** for many consumer products and services in the EU (e-commerce, banking, transport, e-books, communications). Conformance is assessed against EN 301 549 (which incorporates WCAG 2.1 AA; target WCAG 2.2 AA).
- US: ADA (Title II rule for public entities, Title III litigation), Section 508. See `accessibility.md`.

Disability spectrum (Microsoft Inclusive Design framing):

| Type | Touch | Vision | Hearing | Cognitive |
|---|---|---|---|---|
| Permanent | One arm | Blind | Deaf | Learning disability |
| Temporary | Arm injury | Cataract, dilated pupils | Ear infection | Concussion, medication |
| Situational | Holding a baby | Bright sunlight | Noisy bar | Distraction, stress |

Designing for permanent disabilities improves the experience for everyone in temporary and situational contexts.

**How Claude applies this when building UI**
- Semantic HTML first; ARIA only to fill gaps. Every input labelled; every icon button named.
- Contrast: text >= 4.5:1, large text >= 3:1, UI boundaries and focus >= 3:1. Verify with `scripts/contrast.py`.
- Keyboard: everything operable, logical tab order, visible `:focus-visible`, no traps.
- Targets >= 24px minimum (44px default), no drag-only interactions.
- Meaning never by colour alone; captions/transcripts for media; reduced-motion respected.
- Reflow at 320px, text resizable to 200% without loss.
- Dynamic/AI-generated UI: announce updates via live regions, manage focus when content appears, generated components come from an accessible catalogue.

**Questions to ask**
- Can I complete the whole flow with keyboard only? With a screen reader?
- Does it work at 400% zoom / 320px width?
- Is any information conveyed only by colour, sound, position or motion?
- Are time limits, auto-advancing content or animations controllable?
- Would someone in bright sunlight, with one hand, or distracted succeed?

---

## 7. Usability

**What it means:** How effectively, efficiently and satisfyingly users can achieve their goals. Jakob Nielsen's 5 quality components:

| Component | Question | Measure |
|---|---|---|
| Learnability | How easy is it to accomplish basic tasks the first time? | First-time task success rate |
| Efficiency | Once learned, how quickly can they perform tasks? | Time on task, clicks/steps |
| Memorability | After a break, how easily do they re-establish proficiency? | Return-user success/time |
| Errors | How many errors, how severe, how easily recovered? | Error rate, recovery rate |
| Satisfaction | How pleasant is it to use? | SUS, CSAT, qualitative |

**Example**
- **Uber:** request a ride in a few taps with location detected, clear price and ETA up front, live status during the trip, and payment handled automatically at the end - learnable on first use, efficient on repeat, errors rare and recoverable.

**How Claude applies this when building UI**
- Learnability: conventional patterns, visible labels, empty states that teach.
- Efficiency: shortcuts and command palette for experts, bulk actions, sensible defaults, autofill.
- Memorability: consistent layouts and labels, visible navigation, recent items.
- Errors: prevent first (constraints, good defaults, confirmation on irreversible), then recover (inline errors with fix instructions, preserved input, undo).
- Satisfaction: polish, fast feedback (< 400ms), friendly specific microcopy, a good ending (Peak-End).
- Before handover, mentally walk the core task as a first-time user and as a 100th-time user.

**Questions to ask**
- Can a new user complete the core task without help?
- How many steps does the core task take, and which can be removed?
- What's the most likely error, and how does the UI prevent or recover from it?
- Would a returning user after 2 weeks still know where things are?
- Where would users feel friction or annoyance?

---

## Applying the principles to AI, multimodal and emerging tech

The principles extend; they are not replaced. No new rulebook - stricter application.

### AI products -> Control, Hierarchy, Consistency (for trust)
- **Control:** AI suggests, user decides. Accept/edit/reject on every output that changes user content. Stop button while generating. Undo and activity log for agent actions. Explicit autonomy levels. Clear data-use controls.
- **Hierarchy:** answer/recommendation first, then reasoning, sources and alternatives behind disclosure. Separate AI-generated content visually (consistent marker) from human content.
- **Consistency:** predictable output format for the same kind of request; AI entry points look and behave the same across the product; capabilities and limits stated in the same way everywhere. Unpredictable behaviour is the fastest way to lose trust.
- Also: User-Centricity (augment, don't replace), Usability errors component (AI makes confident mistakes - make verification easy: citations, previews, diffs).

### Multimodal (voice, vision, gesture, text) -> Context and Usability
- Pick the mode for the context: voice when hands/eyes are busy, visual when precision or comparison is needed, text in quiet/public spaces.
- Allow switching modes mid-task without losing state (start by voice, finish by touch).
- Every mode needs equivalent feedback: spoken confirmation for voice, visual state for touch, haptic where useful.
- Usability across modes: voice commands discoverable (show examples), errors recoverable ("Did you mean...?").

### Dynamic / adaptive / generative interfaces -> Accessibility
- UI that changes on its own must announce changes (`aria-live`), manage focus, and never move targets under the user's pointer/finger.
- Generated UI renders from a known, accessible component catalogue - never arbitrary markup.
- Personalization must not remove access to features; users can reset/override adaptations.
- Respect user preferences (motion, contrast, text size) in every generated variant.

### Spatial / XR / wearables
- Context dominates (physical safety, fatigue, field of view); targets larger; text short and high-contrast; always provide a seated/non-motion alternative.

---

## Nielsen's 10 usability heuristics mapped to the 7 principles

| # | Heuristic (Nielsen Norman Group) | Primary principle(s) | Build check |
|---|---|---|---|
| 1 | Visibility of system status | Usability, Context | Feedback < 100ms; loading/progress > 400ms; current location in nav |
| 2 | Match between system and the real world | User-Centricity, Consistency (external) | User vocabulary, real-world order, familiar metaphors |
| 3 | User control and freedom | User Control | Cancel/back/Esc, undo, no traps |
| 4 | Consistency and standards | Consistency | One component per role, platform conventions |
| 5 | Error prevention | Usability, User Control | Constraints, defaults, confirm irreversible, flexible input |
| 6 | Recognition rather than recall | Hierarchy, Usability | Visible options, recents, carried-over context |
| 7 | Flexibility and efficiency of use | Usability, Context | Shortcuts, bulk actions, personalization |
| 8 | Aesthetic and minimalist design | Hierarchy | Remove extraneous elements; one primary action |
| 9 | Help users recognize, diagnose and recover from errors | Usability, Accessibility | Plain-language errors near the field, how to fix, preserve input |
| 10 | Help and documentation | User-Centricity, Accessibility (3.2.6 Consistent Help) | Contextual help, consistent help location, searchable docs |

---

## Using the principles in a review

When a decision conflicts between principles, resolve in this order unless the project states otherwise:
1. **Accessibility** (legal and ethical floor - never traded away)
2. **User Control** (safety: data loss, irreversible actions, AI autonomy)
3. **User-Centricity** (is it the right thing at all?)
4. **Usability** (can they do it?)
5. **Hierarchy** (can they find it?)
6. **Context** (does it fit their situation?)
7. **Consistency** (does it match?) - break consistency only when the other principles clearly win, and do it deliberately.

Cite the principle in critiques the same way as laws: Observation -> Principle -> Impact -> Fix (see `review-checklist.md`).
