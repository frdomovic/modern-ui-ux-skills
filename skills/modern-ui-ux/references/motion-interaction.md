# Motion and Interaction

Motion is functional: it explains what happened, where things came from, and what to do next. Tokens from `assets/tokens.css`: `--dur-1` 100ms, `--dur-2` 180ms, `--dur-3` 260ms, `--dur-4` 400ms; `--ease-out`, `--ease-in`, `--ease-in-out`, `--ease-spring`.

---

## 1. Purpose of motion

| Purpose | What it does | Examples |
|---|---|---|
| Feedback | Confirms input was received | Button press scale, switch thumb, checkmark draw, field shake (gentle) on error |
| Continuity / spatial orientation | Shows where something came from and went | Card expands into detail view, sheet slides from bottom, item flies into cart, shared-element view transitions |
| Hierarchy / attention | Directs the eye to what matters, in order | Staggered list entrance, new item highlight fade, badge pulse once |
| Status | Communicates progress and system state | Skeleton shimmer, progress bar, streaming text, typing indicator |
| Delight / brand | Personality at moments that matter | Success celebration after first payment, playful empty state |

Rule: if a motion does not serve one of the first four, it should be rare, short, and skippable. Delight belongs at milestones, not on every click.

---

## 2. Duration

| Element / change | Duration | Token |
|---|---|---|
| Press, toggle, checkbox, colour change | 80-120ms | `--dur-1` |
| Hover, focus ring, tooltip fade, small reveal | 150-200ms | `--dur-2` |
| Dropdown, popover, menu, toast, accordion | 200-280ms | `--dur-3` |
| Modal, drawer, bottom sheet, card expand | 280-400ms | `--dur-3`..`--dur-4` |
| Page / route transition, large layout shift | 300-450ms | `--dur-4` |
| Complex choreography (onboarding, celebration) | 500-800ms total | custom, rare |

Guidelines:
- Bigger distance or area = longer duration (a 40px menu: 180ms; a full-screen sheet: 350ms).
- Exits are 20-30% faster than entrances (users want it gone).
- Mobile can be ~20% faster than desktop for small things; tablets ~30% slower for large travel (Material guidance).
- Nothing in direct-manipulation flow should exceed 400ms (Doherty Threshold). Repeated actions (opening the same menu 50 times a day) should be 150ms or less, or instant.
- Hover delays: tooltip 300-500ms in, 0-100ms out; menus open on click, not hover (except mega-menus with intent delay ~150ms).

---

## 3. Easing

| Easing | Use | Token / value |
|---|---|---|
| Ease-out (decelerate) | Entering, appearing, responding to user input | `--ease-out` cubic-bezier(0.22, 1, 0.36, 1) |
| Ease-in (accelerate) | Exiting, leaving the screen | `--ease-in` cubic-bezier(0.55, 0, 1, 0.45) |
| Ease-in-out | Moving on-screen from A to B, morphs | `--ease-in-out` cubic-bezier(0.65, 0, 0.35, 1) |
| Linear | Progress bars, spinners, colour cycling, scroll-linked | `linear` |
| Spring | Gestures, drag release, playful UI, toggles, Material Expressive / iOS | `--ease-spring` via `linear()` |

`linear()` (Baseline 2023) lets CSS express springs and bounces. Generate with tools such as the "linear() easing generator" (Jake Archibald / Adam Argyle). In JS (Motion, Framer Motion, React Spring, SwiftUI, Compose) prefer physics springs parameterised by stiffness/damping or duration/bounce:

| Spring feel | iOS-style (duration, bounce) | Use |
|---|---|---|
| Snappy | 0.25s, 0 | Default UI response |
| Smooth | 0.35s, 0 | Sheets, navigation |
| Bouncy | 0.4s, 0.2-0.3 | Playful confirmations, Expressive UI |

Do not overshoot on everything. Bounce only where physicality helps (drag release, toggles, success).

---

## 4. Choreography and stagger

- Stagger list/grid items 30-50ms each; cap total stagger at ~300ms (after ~8 items, animate the rest together).
- Animate in reading order (top-left to bottom-right).
- Parent first, then children: container fades/scales, content follows 50-80ms later.
- One focal motion at a time; secondary elements use simpler fades.
- Shared axis: related screens move along the same axis (forward = slide left, back = slide right; drill-down = scale/zoom).

```css
.list > li { animation: rise var(--dur-3) var(--ease-out) both; animation-delay: calc(min(var(--i, 0), 8) * 40ms); }
@keyframes rise { from { opacity: 0; translate: 0 6px; } }
```

```html
<li style="--i:0">...</li><li style="--i:1">...</li>
```

`sibling-index()` (Chrome 138+) removes the need for `--i`: `animation-delay: calc(min(sibling-index(), 8) * 40ms)`. Use with fallback.

---

## 5. Micro-interactions anatomy (Dan Saffer)

| Part | Question | Example: "Like" button |
|---|---|---|
| Trigger | What starts it? (user or system) | Tap on heart; or system: new message arrives |
| Rules | What happens, in what order, with what constraints? | Toggle liked state, increment count, send request optimistically |
| Feedback | How does the user know? (visual, audio, haptic) | Heart fills with spring scale 1 -> 1.2 -> 1, count ticks, light haptic |
| Loops and modes | What changes over time or repetition? | After 3 rapid taps no extra animation; failed request reverts state with toast |

Design checklist for each micro-interaction: is the trigger discoverable? Is feedback within 100ms? Is there an error path? Does it degrade under reduced motion? Does it stay pleasant on the 100th use?

---

## 6. Hover, press, focus

```css
.interactive {
  transition:
    background-color var(--dur-2) var(--ease-out),
    border-color var(--dur-2) var(--ease-out),
    box-shadow var(--dur-2) var(--ease-out),
    scale var(--dur-1) var(--ease-out);
}
@media (hover: hover) and (pointer: fine) {
  .interactive:hover { background: var(--surface-2); }          /* hover only for real hover devices */
}
.interactive:active { scale: 0.98; transition-duration: 60ms; }   /* press: fast, small */
.interactive:focus-visible { outline: 2px solid var(--primary); outline-offset: 2px; }
.card-link:hover { translate: 0 -2px; box-shadow: var(--shadow-2); }  /* lift only clickable surfaces */
```

Rules:
- Hover is enhancement only. Never put essential info or actions behind hover (touch has no hover).
- Press state for every tappable element (scale 0.96-0.98 or darker fill). Touch devices need it most: hover never fires.
- Focus-visible always visible, never animated away; may transition in 100ms.
- Don't transition `all`; list properties.
- `@media (hover: hover)` prevents sticky hover on touch after tap.

---

## 7. View Transitions API

### 7.1 Same-document (SPA) - Baseline 2025 (Chrome 111, Safari 18, Firefox 144)

```js
function navigate(update) {
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) return update();
  document.startViewTransition(() => update());     // update() mutates the DOM (sync or returns a promise)
}
```

```css
/* default is a cross-fade of the whole page; tune it */
::view-transition-old(root), ::view-transition-new(root) { animation-duration: var(--dur-3); animation-timing-function: var(--ease-out); }

/* shared element: same name on the thumbnail (before) and hero (after) */
.thumb.active { view-transition-name: product-hero; }
.detail-hero  { view-transition-name: product-hero; }
::view-transition-group(product-hero) { animation-duration: var(--dur-4); animation-timing-function: var(--ease-in-out); }

/* many items: auto-name (Chrome 137+, Safari 18.2) */
.card { view-transition-name: match-element; view-transition-class: card; }
::view-transition-group(.card) { animation-duration: var(--dur-3); }
```

Rules: each `view-transition-name` must be unique in the DOM at a time; keep transitions <= 400ms; avoid during typing; make the DOM update fast (the page is frozen during capture).

### 7.2 Cross-document (MPA) - Chrome 126+, Safari 18.2+, Firefox not yet

```css
@view-transition { navigation: auto; }    /* opt in on BOTH pages, same origin */

/* directional slide using types */
@view-transition { navigation: auto; types: slide; }
html:active-view-transition-type(slide) {
  &::view-transition-old(root) { animation: var(--dur-3) var(--ease-in) both slide-out; }
  &::view-transition-new(root) { animation: var(--dur-3) var(--ease-out) both slide-in; }
}
@keyframes slide-out { to { translate: -30px 0; opacity: 0; } }
@keyframes slide-in { from { translate: 30px 0; opacity: 0; } }

@media (prefers-reduced-motion: reduce) {
  @view-transition { navigation: none; }
}
```

Use `pageswap` / `pagereveal` events to set types or names dynamically. Use `<link rel="expect" href="#hero" blocking="render">` to avoid transitioning before key content is parsed. Unsupported browsers just navigate normally (perfect progressive enhancement).

---

## 8. Scroll-driven animations

Chrome 115+, Safari 26+; Firefox behind flag. Always wrap in `@supports` and keep content visible without it.

```css
/* reading progress bar */
.progress { position: fixed; inset: 0 0 auto; block-size: 3px; background: var(--primary); transform-origin: 0 50%; scale: 0 1; }
@supports (animation-timeline: scroll()) {
  .progress { animation: grow linear both; animation-timeline: scroll(root block); }
}
@keyframes grow { to { scale: 1 1; } }

/* reveal on enter (no IntersectionObserver) */
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .reveal { animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% cover 30%; }
  }
}
@keyframes reveal { from { opacity: 0; translate: 0 24px; } }

/* header shrinks after scrolling 120px */
@supports (animation-timeline: scroll()) {
  .site-header { animation: compact linear both; animation-timeline: scroll(); animation-range: 0 120px; }
}
@keyframes compact { to { padding-block: var(--s-2); box-shadow: var(--shadow-2); } }
```

Rules: scroll-linked effects should be subtle (opacity, small translate, scale); never hijack scroll speed or direction; never hide content until animated in if the animation might not run (fill `both` with `from` keyframe only, inside `@supports`). Runs off the main thread when animating transform/opacity.

Scroll-state container queries (`container-type: scroll-state; @container scroll-state(stuck: top)`, Chrome 133+) style sticky headers when stuck without JS.

---

## 9. Entry/exit for popovers and dialogs (@starting-style)

Baseline 2024 (`@starting-style`, `transition-behavior: allow-discrete`). Lets `display:none` elements animate in and out with pure CSS.

```css
[popover], dialog {
  opacity: 0; translate: 0 -4px; scale: 0.98;
  transition:
    opacity var(--dur-2) var(--ease-in), translate var(--dur-2) var(--ease-in), scale var(--dur-2) var(--ease-in),
    overlay var(--dur-2) allow-discrete, display var(--dur-2) allow-discrete;
}
[popover]:popover-open, dialog[open] {
  opacity: 1; translate: 0 0; scale: 1;
  transition-timing-function: var(--ease-out); transition-duration: var(--dur-3);
}
@starting-style {
  [popover]:popover-open, dialog[open] { opacity: 0; translate: 0 -4px; scale: 0.98; }
}
dialog::backdrop { background: transparent; transition: background var(--dur-3), overlay var(--dur-3) allow-discrete, display var(--dur-3) allow-discrete; }
dialog[open]::backdrop { background: var(--scrim); }
@starting-style { dialog[open]::backdrop { background: transparent; } }

/* bottom sheet variant */
dialog.sheet { margin: auto 0 0; inline-size: 100%; max-inline-size: none; border-radius: var(--r-2xl) var(--r-2xl) 0 0; translate: 0 100%; }
dialog.sheet[open] { translate: 0 0; transition-duration: 350ms; transition-timing-function: var(--ease-spring); }
@starting-style { dialog.sheet[open] { translate: 0 100%; } }
```

`interpolate-size: allow-keywords` (Chrome 129+) animates to `height: auto`:

```css
:root { interpolate-size: allow-keywords; }
details::details-content { block-size: 0; overflow: clip; transition: block-size var(--dur-3) var(--ease-out), content-visibility var(--dur-3) allow-discrete; }
details[open]::details-content { block-size: auto; }
```

Fallback in other browsers: instant open, which is fine.

---

## 10. Optimistic UI

Update the UI immediately as if the request succeeded; reconcile when the server responds.

| Use optimistic | Don't |
|---|---|
| Likes, stars, reactions, follows | Payments, transfers, purchases |
| Toggling settings, marking read/done | Irreversible deletes (use soft delete + undo instead) |
| Sending chat messages (show "sending" tick) | Actions with high failure rates or server-assigned results the user needs |
| Reordering, renaming, moving items | Anything with legal/financial consequence |

Pattern:
1. Snapshot previous state.
2. Apply change locally, show subtle pending indicator if latency is noticeable (message clock icon, 60% opacity).
3. Send request; on success, swap pending -> confirmed silently.
4. On failure: roll back with a visible explanation and retry ("Couldn't archive. Retry"), never silently.
5. Make concurrent edits idempotent (client IDs).

```js
async function toggleStar(item) {
  const prev = item.starred;
  render({ ...item, starred: !prev, pending: true });
  try { await api.star(item.id, !prev); render({ ...item, starred: !prev, pending: false }); }
  catch { render({ ...item, starred: prev, pending: false }); toast('Couldn\'t update star', { action: 'Retry' }); }
}
```

React 19: `useOptimistic`. TanStack Query: `onMutate` + rollback in `onError`.

---

## 11. Skeleton shimmer

```css
.skeleton {
  --base: var(--surface-2);
  --shine: color-mix(in oklch, var(--surface-2), var(--surface) 70%);
  background: linear-gradient(90deg, var(--base) 0 40%, var(--shine) 50%, var(--base) 60% 100%) 0 0 / 300% 100%;
  border-radius: var(--r-sm);
  animation: shimmer 1.4s linear infinite;
  color: transparent;
}
.skeleton.text   { block-size: 1em; margin-block: 0.25em; inline-size: var(--w, 100%); }
.skeleton.avatar { inline-size: 40px; block-size: 40px; border-radius: 50%; }
@keyframes shimmer { from { background-position: 100% 0; } to { background-position: 0 0; } }
@media (prefers-reduced-motion: reduce) { .skeleton { animation: pulse 2s ease-in-out infinite; background: var(--base); } }
@keyframes pulse { 50% { opacity: .6; } }
```

```html
<div aria-busy="true" aria-label="Loading projects">
  <div class="skeleton avatar"></div>
  <div class="skeleton text" style="--w: 60%"></div>
  <div class="skeleton text" style="--w: 40%"></div>
</div>
```

Rules: skeleton mirrors final layout (same sizes, so no layout shift), vary line widths, show at most ~1-2 screens worth, replace progressively as data arrives, fade content in over 150ms. Don't skeleton buttons or nav that are static.

---

## 12. Perceived performance

| Threshold | Meaning | Design response |
|---|---|---|
| 0-100ms | Feels instant | Direct feedback (press state, toggle) must land here |
| 100-400ms | Noticeable but flowing (Doherty Threshold ~400ms) | Optimistic UI, prefetch, quick transitions |
| 400ms-1s | User notices the wait, flow holds | Inline spinner/skeleton after ~300ms delay |
| 1-10s | Attention wanders | Skeleton or progress with message; keep UI usable |
| > 10s | User leaves or task-switches | Determinate progress, ETA, cancel, background + notify |

Techniques:
- Prefetch/prerender on hover/intent: Speculation Rules API (`<script type="speculationrules">` with `"eagerness": "moderate"`; Chrome 121+).
- Render the shell instantly, stream data (React Server Components, streaming SSR).
- Cache and show stale data with a "Updating..." hint (stale-while-revalidate).
- Delay spinners ~300ms so fast responses show nothing; once shown, keep >= 400ms to avoid flicker.
- Progress bars that start fast and slow at the end feel quicker than linear ones.
- Do work during "dead time" (start upload as soon as the file is chosen, before the user hits Submit).
- Core Web Vitals: INP < 200ms means event handlers must yield (`scheduler.yield()`, Chrome 129+), and visual feedback must paint before heavy work.

---

## 13. Haptics (mobile)

| Event | iOS (UIFeedbackGenerator / SwiftUI `.sensoryFeedback`) | Android (HapticFeedbackConstants) |
|---|---|---|
| Toggle, selection change in picker | `.selection` | `CLOCK_TICK` / `SEGMENT_TICK` |
| Button confirm, snap to position | `.impact(.light)` | `CONFIRM`, `VIRTUAL_KEY` |
| Drag lift / drop | `.impact(.medium)` | `GESTURE_START` / `GESTURE_END` |
| Success | `.success` | `CONFIRM` |
| Warning / error | `.warning` / `.error` | `REJECT` |
| Long press menu | `.impact(.medium)` | `LONG_PRESS` |

Rules: haptics confirm a user action or state change; never for ambient events or every scroll tick; pair with visual feedback (haptics may be off); respect system settings; keep them light. Web: `navigator.vibrate()` is Android-only and crude; don't rely on it (Safari has no support).

---

## 14. Reduced motion strategy

`prefers-reduced-motion: reduce` means "reduce motion", not "remove all feedback". Vestibular disorders are triggered by large movement, parallax, zoom and spinning, not by opacity fades.

| Instead of | Use under reduced motion |
|---|---|
| Slide/scale page transitions | Cross-fade (opacity) 150-200ms, or instant |
| Parallax, scroll-linked movement | Static |
| Zoom/shared-element morph | Cross-fade |
| Bouncy springs | Short ease-out without overshoot |
| Auto-playing video / carousels | Paused with play control |
| Shimmer skeleton | Static or gentle opacity pulse |
| Spinners | Keep (they convey status) but can slow down |
| Animated illustrations | Static frame |

```css
/* author for no-preference; motion is opt-in */
@media (prefers-reduced-motion: no-preference) {
  .sheet { transition: translate 350ms var(--ease-spring); }
}
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 150ms linear; }
  .reveal { animation: none; opacity: 1; }
}
```

tokens.css includes a global safety net that near-zeroes durations; still design proper alternatives for important transitions (state changes must remain perceivable). Also: provide an in-app "Reduce motion" setting; any animation > 5s or looping must have pause/stop (WCAG 2.2.2); nothing flashes more than 3 times per second (WCAG 2.3.1).

---

## 15. Performance

- Animate only `transform` (`translate`, `scale`, `rotate`) and `opacity` (compositor-only). `filter` and `clip-path` are usually OK on small elements.
- Avoid animating `width`, `height`, `top`, `left`, `margin`, `box-shadow` on large or many elements (layout/paint each frame). For shadows, animate the opacity of a pseudo-element that has the shadow.
- `will-change: transform` only right before/while animating and on few elements; remove afterwards. Overuse wastes GPU memory.
- `backdrop-filter` is expensive: keep blurred areas small and static; avoid stacking several.
- Use `content-visibility: auto` for long off-screen sections.
- JS animation: Web Animations API (`el.animate()`) or Motion; avoid `setTimeout` loops; use `requestAnimationFrame`.
- Test on a mid-range Android device at 4x CPU throttle; target 60fps (16.7ms/frame), 120fps on ProMotion where possible.

```css
.shadow-hover { position: relative; }
.shadow-hover::after { content: ""; position: absolute; inset: 0; border-radius: inherit; box-shadow: var(--shadow-3); opacity: 0; transition: opacity var(--dur-2) var(--ease-out); pointer-events: none; }
.shadow-hover:hover::after { opacity: 1; }
```

---

## 16. What not to do

| Anti-pattern | Why | Instead |
|---|---|---|
| Parallax on every section | Vestibular trigger, jank, distracts from content | One subtle hero depth effect, disabled under reduced motion |
| Scroll-jacking (custom scroll speed, snapping full pages) | Breaks expectations, trackpads, accessibility | Native scroll; `scroll-snap` only for carousels |
| Long page loaders / splash animations | Delays content; users leave | Show content progressively; brand moment <= 1s, only on cold start |
| Animating everything on page load | Noise, slows LCP perception | Animate one focal element, rest static |
| Infinite looping decorative animation | Distracting, battery, WCAG 2.2.2 | Play once, or on interaction; pause control |
| Bounce/overshoot on every element | Feels toy-like, slower | Springs only for gestures and key moments |
| Slow transitions > 500ms on frequent actions | Feels sluggish | 150-250ms |
| Motion that hides content until JS runs | Blank page if JS fails or animation unsupported | Content visible by default, animation as enhancement |
| Typing animations on headlines | Delays reading | Static text |
| Auto-advancing carousels | Users miss content, can't read in time | Manual control, or pause on hover/focus with visible controls |
