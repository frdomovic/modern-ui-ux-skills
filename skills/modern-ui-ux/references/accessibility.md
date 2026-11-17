# Accessibility: WCAG 2.2 AA practical guide

Target: **WCAG 2.2 Level AA** for everything Claude builds. It is a superset of 2.1 AA (except 4.1.1 Parsing, which 2.2 removed as obsolete), so meeting 2.2 AA satisfies laws that reference 2.1 AA.
Spec: https://www.w3.org/TR/WCAG22/ - Understanding docs: https://www.w3.org/WAI/WCAG22/Understanding/ - ARIA patterns: https://www.w3.org/WAI/ARIA/apg/

Rule zero: **semantic HTML first, ARIA second.** No ARIA is better than bad ARIA. A native `<button>`, `<a href>`, `<label>`, `<dialog>`, `<details>`, `<fieldset>`, `<select>` gives you keyboard, focus, role and state for free.

---

## 1. Legal landscape (2026)

| Law / standard | Scope | Technical standard | Status |
|---|---|---|---|
| **European Accessibility Act (EAA)**, Directive (EU) 2019/882 | Private-sector products and services sold in the EU: e-commerce, banking, e-books, transport ticketing, telecoms, consumer devices, OS | **EN 301 549** (currently v3.2.1, which embeds WCAG 2.1 AA; an update aligning to WCAG 2.2 is in progress) | Applies since **28 June 2025**. Microenterprises (< 10 staff and <= EUR 2M turnover) providing services are exempt. Existing service contracts have transition until 2030. Enforcement by national market-surveillance authorities; fines set per member state. |
| **EU Web Accessibility Directive** | Public-sector websites and apps in the EU | EN 301 549 | In force; accessibility statements required |
| **ADA Title II final rule** (US DOJ, April 2024) | State and local government web content and mobile apps (incl. public universities, transit, courts) | **WCAG 2.1 AA** | Compliance dates: **24 April 2026** for entities serving populations >= 50,000; **26 April 2027** for smaller entities and special districts. Check DOJ for any later amendments. |
| **ADA Title III** (US) | Private "places of public accommodation" | No codified standard; courts and DOJ reference WCAG 2.1/2.2 AA | Thousands of lawsuits per year; e-commerce most targeted |
| **Section 508** (US) | Federal agencies and their ICT vendors | WCAG 2.0 AA (2017 refresh), via harmonized rules | Procurement requirement (VPAT / ACR) |
| Others | UK Equality Act + PSBAR, Canada ACA/AODA, Australia DDA, Japan JIS X 8341-3, Israel IS 5568 | Mostly WCAG 2.1/2.2 AA | |

**Practical rule:** build to WCAG 2.2 AA everywhere. It satisfies all of the above.

**Future, not for compliance:** **WCAG 3** (W3C Working Draft, new outcome-based model with bronze/silver/gold) and **APCA** (Advanced Perceptual Contrast Algorithm, Lc values) are drafts. You may use APCA as an *additional* check for perceptual readability (e.g. thin text in dark mode), but compliance claims must use WCAG 2.x contrast ratios.

---

## 2. What's new in WCAG 2.2 (all 9 new criteria)

| SC | Name | Level | Requirement in one line |
|---|---|---|---|
| 2.4.11 | Focus Not Obscured (Minimum) | AA | Focused element is not *entirely* hidden by author content (sticky headers/footers, cookie banners, chat widgets) |
| 2.4.12 | Focus Not Obscured (Enhanced) | AAA | No part of the focused element is hidden |
| 2.4.13 | Focus Appearance | AAA | Focus indicator >= 2px perimeter area, >= 3:1 contrast change between focused/unfocused |
| 2.5.7 | Dragging Movements | AA | Any drag action has a single-pointer, non-drag alternative |
| 2.5.8 | Target Size (Minimum) | AA | Pointer targets >= 24x24 CSS px, or spaced so a 24px circle around each doesn't overlap others |
| 3.2.6 | Consistent Help | A | Help mechanisms (contact, chat, FAQ link) appear in the same relative order across pages |
| 3.3.7 | Redundant Entry | A | Don't make users re-enter info already provided in the same process; auto-populate or offer to select it |
| 3.3.8 | Accessible Authentication (Minimum) | AA | No cognitive function test (remember password, solve puzzle, transcribe) unless an alternative or assist exists |
| 3.3.9 | Accessible Authentication (Enhanced) | AAA | Same, without the object/personal-content recognition exceptions |

### 2.4.11 Focus Not Obscured (Minimum) - AA
- Sticky headers/footers and overlays must not cover the focused element.
- Fix with `scroll-padding` equal to sticky bar heights; non-modal overlays (cookie banner, chat bubble) must not cover focusable content, or must be dismissible and not reappear.

```css
html { scroll-padding-block: 72px 88px; } /* sticky header 64px + 8, sticky footer 80px + 8 */
```

### 2.4.13 Focus Appearance - AAA (recommended as default)
- Indicator at least as large as a 2px-thick perimeter of the component, contrast change >= 3:1 against unfocused state and adjacent colours.
- Default for this skill: 2px solid outline + 2px offset, high-contrast colour. Never `outline: none` without replacement.

### 2.5.7 Dragging Movements - AA
- Sortable lists: provide "Move up/Move down" buttons or a menu "Move to...".
- Sliders: native `<input type="range">` supports click-to-position and arrow keys; custom sliders must too, plus ideally a number input.
- Kanban: card menu with "Move to column".
- Maps: zoom +/- buttons, pan buttons or keyboard.
- File upload: drop zone must also be a button that opens the file picker.

### 2.5.8 Target Size (Minimum) - AA
- Minimum 24x24 CSS px. Exceptions: inline links in text, spacing-based (24px circles don't overlap), equivalent control elsewhere, user-agent default controls, essential presentation.
- Skill default is **44x44** (`--tap-min`), 48 on Android; 24 is the legal floor, not a target.

### 3.2.6 Consistent Help - A
- If you offer help (contact details, chat, help link, self-help FAQ), keep it in the same relative position on every page (e.g. always the last header item or always bottom-right). Does not require you to add help.

### 3.3.7 Redundant Entry - A
- Checkout: "Billing address same as shipping" checkbox (checked by default if appropriate) or pre-filled.
- Multi-step forms: carry earlier answers forward; show them for confirmation instead of re-asking.
- Exceptions: re-entry essential (re-type a password for security is allowed but discouraged), info no longer valid.

### 3.3.8 Accessible Authentication (Minimum) - AA
- **Allow paste** into username, password and code fields; never block it. Support password managers (`autocomplete="username"`, `current-password`, `new-password`, `one-time-code`).
- Support **passkeys** (WebAuthn) and/or magic links / email/SMS codes with autofill.
- No cognitive puzzles: no "type these distorted characters", no math puzzles, no "remember which picture you chose". If CAPTCHA is unavoidable, use non-cognitive options (invisible risk scoring, Turnstile-style checks) or provide an alternative. Object recognition ("select all bikes") is allowed at AA but excluded at AAA; avoid it anyway.
- "Show password" toggle helps users verify input.

```html
<label for="email">Email</label>
<input id="email" type="email" autocomplete="username webauthn" required>
<label for="pw">Password</label>
<input id="pw" type="password" autocomplete="current-password" required>
<button type="button" aria-pressed="false" aria-controls="pw">Show password</button>
<!-- Never: onpaste="return false" -->
```

---

## 3. Most commonly failed criteria (fix these first)

WebAIM Million reports year after year: ~95% of home pages have detectable failures; top issues are low-contrast text, missing alt text, missing form labels, empty links, empty buttons, missing document language.

| SC | Name | Level | Requirement | How to pass |
|---|---|---|---|---|
| 1.1.1 | Non-text Content | A | Images, icons, charts have text alternatives | Meaningful `alt`; decorative `alt=""`; icon buttons `aria-label`; charts with summary + data table |
| 1.3.1 | Info and Relationships | A | Structure conveyed visually is in markup | Headings, lists, tables with `<th scope>`, `<fieldset>/<legend>`, labels |
| 1.3.5 | Identify Input Purpose | AA | Personal-data inputs expose purpose | `autocomplete` tokens (`name`, `email`, `tel`, `street-address`, `postal-code`, `cc-number`) |
| 1.4.1 | Use of Colour | A | Colour not the only means | Icon + text with status colours; underline links in body text |
| 1.4.3 | Contrast (Minimum) | AA | Text >= 4.5:1; large text (>= 24px, or >= 18.66px bold) >= 3:1 | Use `--text`/`--text-2` on `--surface`/`--bg`; check placeholders, disabled-looking-but-active text, text on images |
| 1.4.4 | Resize Text | AA | Text resizable to 200% without loss | `rem` units, no fixed-height text containers, never `user-scalable=no` / `maximum-scale=1` |
| 1.4.10 | Reflow | AA | No 2D scroll at 320 CSS px width (= 1280px at 400% zoom) | Fluid layouts, `minmax(0,1fr)`, wrap long strings; exceptions: data tables, maps, editors |
| 1.4.11 | Non-text Contrast | AA | UI component boundaries, states, focus indicators, meaningful graphics >= 3:1 | Input borders `--border-strong` or darker; checkbox outlines; chart lines vs background |
| 1.4.12 | Text Spacing | AA | No loss when user sets line-height 1.5, paragraph spacing 2x, letter 0.12em, word 0.16em | No fixed heights on text containers; allow wrapping |
| 1.4.13 | Content on Hover or Focus | AA | Tooltips/popovers dismissible (Esc), hoverable, persistent | Don't hide tooltip when pointer moves onto it; Esc closes |
| 2.1.1 | Keyboard | A | Everything operable by keyboard | Native controls; custom widgets follow APG keyboard patterns |
| 2.1.2 | No Keyboard Trap | A | Focus can always move away | Modals trap intentionally but close with Esc |
| 2.4.1 | Bypass Blocks | A | Skip repeated content | Skip link + landmarks |
| 2.4.3 | Focus Order | A | Order preserves meaning | DOM order = visual order; avoid positive `tabindex`; careful with CSS `order`/grid placement |
| 2.4.4 | Link Purpose (In Context) | A | Link text says where it goes | No bare "Click here"/"Read more" without context; use `aria-describedby` or visually hidden text |
| 2.4.6 | Headings and Labels | AA | Descriptive headings/labels | Labels describe purpose |
| 2.4.7 | Focus Visible | AA | Keyboard focus visible | `:focus-visible` styles everywhere |
| 3.1.1 | Language of Page | A | `lang` attribute | `<html lang="en">`; `lang` on foreign phrases (3.1.2) |
| 3.3.1 | Error Identification | A | Errors identified in text | Message names the field and problem |
| 3.3.2 | Labels or Instructions | A | Inputs have visible labels | Visible `<label>`; placeholder is not a label |
| 3.3.3 | Error Suggestion | AA | Suggest a fix | "Enter a date like 14/03/2026" |
| 4.1.2 | Name, Role, Value | A | Custom controls expose name, role, state | Native elements, or correct `role` + `aria-*` state updated by JS |
| 4.1.3 | Status Messages | AA | Status updates announced without focus move | `role="status"` / `aria-live="polite"`; `role="alert"` for urgent errors |
| 2.2.1 | Timing Adjustable | A | Time limits can be turned off/adjusted/extended | Warn >= 20s before expiry, allow extend (x10) |
| 2.2.2 | Pause, Stop, Hide | A | Auto-moving content > 5s can be paused | Carousels, tickers, animated backgrounds need pause |
| 2.3.1 | Three Flashes | A | Nothing flashes > 3 times/second | |

### Contrast quick reference

| Element | Min ratio (AA) | Skill tokens that pass |
|---|---|---|
| Body text (< 24px regular) | 4.5:1 | `--text`, `--text-2` on `--surface`/`--bg` |
| Large text (>= 24px, or >= 18.66px bold) | 3:1 | `--text-3` acceptable here only |
| Input borders, toggles, checkbox outlines | 3:1 vs adjacent | `--border-strong` may be too light on white for inputs; check with `scripts/contrast.py`, darken to `--n-400`/`--n-500` if needed |
| Focus indicator | 3:1 vs adjacent | `--primary` outline |
| Placeholder text | 4.5:1 if it conveys info | Prefer helper text instead |
| Disabled controls | Exempt | Still make them recognisable; prefer not disabling (explain why instead) |
| Logos / pure decoration | Exempt | |

```bash
python3 scripts/contrast.py "#5b5bd6" "#ffffff"
```

---

## 4. ARIA and markup patterns

### 4.1 Button vs div

```html
<!-- Wrong: not focusable, no role, no Enter/Space -->
<div class="btn" onclick="save()">Save</div>

<!-- Right -->
<button type="button" class="btn" onclick="save()">Save</button>

<!-- Navigation is a link, action is a button -->
<a href="/settings">Settings</a>
<button type="button">Delete</button>
```
Rules: `<a href>` navigates (new URL), `<button>` acts. Never `<a href="#">` for actions. Always set `type="button"` on non-submit buttons inside forms.

### 4.2 Icon-only button

```html
<button type="button" class="icon-btn" aria-label="Close dialog">
  <svg aria-hidden="true" focusable="false" width="20" height="20"><!-- lucide x --></svg>
</button>

<!-- Toggle button: name stays constant, state changes -->
<button type="button" aria-pressed="false" aria-label="Mute">...</button>
```
Add a visible tooltip for non-universal icons. The `aria-label` must match/contain any visible text (2.5.3 Label in Name).

### 4.3 Form field with hint and error

```html
<div class="field">
  <label for="email">Email address</label>
  <p id="email-hint" class="hint">We'll send the receipt here.</p>
  <input id="email" name="email" type="email" autocomplete="email"
         aria-describedby="email-hint email-error" aria-invalid="true" required>
  <p id="email-error" class="error">
    <svg aria-hidden="true"><!-- alert icon --></svg>
    Enter an email address like name@example.com
  </p>
</div>
```
- Set `aria-invalid="true"` only after validation fails (on blur or submit), not on initial load.
- Error text: what's wrong + how to fix. Icon + text, not colour only.
- On submit with errors: show an error summary at the top (`role="alert"` or focus it, `tabindex="-1"`) listing errors as links to fields; move focus to it.
- Required: use `required` and a visible indicator; explain the convention once ("All fields required unless marked optional" - mark the minority).
- Group radios/checkboxes with `<fieldset><legend>`.

```html
<div class="error-summary" role="alert" tabindex="-1">
  <h2>There are 2 problems</h2>
  <ul><li><a href="#email">Enter a valid email address</a></li><li><a href="#zip">Enter a postcode</a></li></ul>
</div>
```

### 4.4 Live region toast / status messages

```html
<!-- Present in DOM at load, empty; inject text later -->
<div id="toast-region" class="toast-region" role="status" aria-live="polite" aria-atomic="true"></div>
<div id="alert-region" role="alert"></div> <!-- assertive: only urgent errors -->
```
```js
function toast(msg) {
  const r = document.getElementById('toast-region');
  r.textContent = '';                 // reset so repeat messages re-announce
  requestAnimationFrame(() => { r.textContent = msg; });
}
```
- Live region must exist before content changes; screen readers ignore regions injected along with their content.
- Toasts with actions (Undo): stay >= 6-10s, pause on hover/focus, reachable by keyboard (e.g. F6 or a "Notifications" landmark), or move the Undo also to a persistent place. Never auto-dismiss errors.
- Use for: "Saved", "3 results", "Copied", search result counts, AI "Generating... / Done".

### 4.5 Modal with native `<dialog>`

```html
<button type="button" id="open-del">Delete project</button>

<dialog id="del-dialog" aria-labelledby="del-title" aria-describedby="del-desc">
  <form method="dialog">
    <h2 id="del-title">Delete project "Atlas"?</h2>
    <p id="del-desc">23 files will be permanently deleted. This can't be undone.</p>
    <div class="actions">
      <button value="cancel" autofocus>Cancel</button>
      <button value="confirm" class="btn-danger">Delete project</button>
    </div>
  </form>
</dialog>
```
```js
const dlg = document.getElementById('del-dialog');
const opener = document.getElementById('open-del');
opener.addEventListener('click', () => dlg.showModal());   // traps focus, Esc closes, inert background
dlg.addEventListener('close', () => {
  if (dlg.returnValue === 'confirm') deleteProject();
  opener.focus();                                           // return focus to trigger
});
```
```css
dialog::backdrop { background: var(--scrim); }
dialog { border: 0; border-radius: var(--r-xl); padding: var(--s-6); background: var(--surface); color: var(--text); max-inline-size: min(32rem, 100vw - 2rem); box-shadow: var(--shadow-4); }
```
- Use `showModal()` (not `show()`) for modal behaviour. Initial focus: the safest action for destructive dialogs, or the first field for forms.
- Prevent background scroll: `body:has(dialog[open]) { overflow: hidden; }`.
- Non-modal popovers: the `popover` attribute (light dismiss, top layer) with a `<button popovertarget>`.

### 4.6 Disclosure (show/hide)

```html
<!-- Preferred: native -->
<details><summary>Shipping details</summary><p>...</p></details>

<!-- Custom -->
<button type="button" aria-expanded="false" aria-controls="filters">Filters</button>
<div id="filters" hidden>...</div>
<script>
  btn.addEventListener('click', () => {
    const open = btn.getAttribute('aria-expanded') === 'true';
    btn.setAttribute('aria-expanded', String(!open));
    panel.hidden = open;
  });
</script>
```

### 4.7 Tabs with roving tabindex

```html
<div class="tabs">
  <div role="tablist" aria-label="Account settings">
    <button role="tab" id="t-1" aria-selected="true"  aria-controls="p-1" tabindex="0">Profile</button>
    <button role="tab" id="t-2" aria-selected="false" aria-controls="p-2" tabindex="-1">Security</button>
    <button role="tab" id="t-3" aria-selected="false" aria-controls="p-3" tabindex="-1">Billing</button>
  </div>
  <div role="tabpanel" id="p-1" aria-labelledby="t-1" tabindex="0">...</div>
  <div role="tabpanel" id="p-2" aria-labelledby="t-2" tabindex="0" hidden>...</div>
  <div role="tabpanel" id="p-3" aria-labelledby="t-3" tabindex="0" hidden>...</div>
</div>
```
```js
const tabs = [...document.querySelectorAll('[role=tab]')];
function select(tab) {
  tabs.forEach(t => {
    const on = t === tab;
    t.setAttribute('aria-selected', on);
    t.tabIndex = on ? 0 : -1;
    document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
  });
  tab.focus();
}
tabs.forEach((t, i) => {
  t.addEventListener('click', () => select(t));
  t.addEventListener('keydown', e => {
    const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (k) select(tabs[(i + k + tabs.length) % tabs.length]);
    if (e.key === 'Home') select(tabs[0]);
    if (e.key === 'End') select(tabs.at(-1));
  });
});
```
- Tab moves into the tablist (to the selected tab) and then out to the panel; arrows move between tabs.
- If tabs change the URL/page, they're navigation: use `<nav>` with links and `aria-current="page"`, not `role="tab"`.

### 4.8 Skip link and landmarks

```html
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <header>...<nav aria-label="Main">...</nav></header>
  <main id="main" tabindex="-1">...</main>
  <footer>...</footer>
</body>
```
```css
.skip-link { position: absolute; inset-inline-start: var(--s-4); inset-block-start: var(--s-4); transform: translateY(-200%); background: var(--surface); color: var(--text); padding: var(--s-2) var(--s-4); border-radius: var(--r-sm); z-index: var(--z-toast); }
.skip-link:focus { transform: none; }
```
One `<main>`, one `<h1>`; label multiple `<nav>`s (`aria-label="Main"`, `"Breadcrumb"`). Current page link: `aria-current="page"`.

### 4.9 Combobox / autocomplete (note)
- Hardest common widget; use a tested library (Radix, React Aria, Headless UI, Ariakit, Downshift) or native `<input list>` + `<datalist>` / `<select>` when sufficient.
- If custom: input has `role="combobox"`, `aria-expanded`, `aria-controls` -> `role="listbox"`, `aria-activedescendant` pointing at the highlighted `role="option"`; focus stays in the input; Up/Down move, Enter selects, Esc closes; announce result counts via a polite live region.
- Customizable `<select>` (`appearance: base-select`) is arriving in browsers; prefer it when supported.

### 4.10 Other quick patterns
- **Images:** informative `alt` describes purpose ("Bar chart: revenue up 12% in Q3"); decorative `alt=""`; complex charts get a data table or text summary.
- **Tables:** `<caption>`, `<th scope="col|row">`; sortable headers are buttons inside `<th>` with `aria-sort` on the `<th>`.
- **Loading:** container `aria-busy="true"` while loading; announce "Loaded 24 results" via status region.
- **Switch:** `<button role="switch" aria-checked="true">` or `<input type="checkbox" role="switch">`; effect immediate.
- **Visually hidden text:** `.visually-hidden` from tokens.css.
- **SVG icons:** `aria-hidden="true" focusable="false"`; meaningful standalone SVG: `role="img"` + `<title>`.

---

## 5. CSS for accessibility

### Focus ring

```css
:focus-visible {
  outline: 2px solid var(--primary);
  outline-offset: 2px;
  border-radius: var(--r-xs);
}
/* On coloured/primary backgrounds use a two-tone ring that works on any surface */
.btn-primary:focus-visible {
  outline: 2px solid var(--primary);
  outline-offset: 2px;
  box-shadow: 0 0 0 2px var(--surface); /* gap ring between button and outline */
}
/* Never */
/* *:focus { outline: none; } */
```
Use `:focus-visible` (keyboard) rather than `:focus` so mouse clicks don't show rings, but never remove focus styles without a replacement.

### Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}
/* Better: opt-in motion */
@media (prefers-reduced-motion: no-preference) {
  .card { transition: transform var(--dur-2) var(--ease-out); }
  .card:hover { transform: translateY(-2px); }
}
```
Reduced motion = remove parallax, large translations, zooms, autoplay video; keep opacity fades and essential state changes. Provide a pause control for any animation > 5s (2.2.2).

### Forced colours (Windows High Contrast)

```css
@media (forced-colors: active) {
  .btn, .input, .card { border: 1px solid CanvasText; }    /* backgrounds are removed, borders survive */
  :focus-visible { outline: 2px solid Highlight; }
  .icon { forced-color-adjust: auto; }
  .badge-status { border: 1px solid CanvasText; }           /* colour-only cues vanish: ensure text/icon */
}
```
Rules: don't rely on `background-color` or `box-shadow` to show boundaries or focus (they're stripped); use `border`/`outline`, transparent borders work (`border: 1px solid transparent` becomes visible). SVG icons: use `currentColor`.

### Increased contrast

```css
@media (prefers-contrast: more) {
  :root { --text-2: var(--n-800); --text-3: var(--n-700); --border: var(--n-500); --border-strong: var(--n-700); }
}
@media (prefers-contrast: more) and (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { --text-2: var(--n-200); --border: var(--n-400); }
}
```
Also reduce transparency/glass effects under `prefers-reduced-transparency: reduce` where supported.

### Reflow, resize, text spacing

```css
html { font-size: 100%; }                    /* never fix px on root */
.container { inline-size: min(100% - 2 * var(--gutter), 72rem); margin-inline: auto; }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(16rem, 100%), 1fr)); gap: var(--s-4); }
.text-block { overflow-wrap: anywhere; }      /* long URLs, emails */
.card { min-block-size: 0; }                  /* never fixed height on text containers */
.table-wrap { overflow-x: auto; }             /* data tables may scroll in 1D */
```
```html
<meta name="viewport" content="width=device-width, initial-scale=1"> <!-- no maximum-scale, no user-scalable=no -->
```

---

## 6. Cognitive accessibility

Covers learning disabilities, ADHD, dementia, brain injury, low literacy, non-native speakers, stress and fatigue (everyone sometimes). See W3C "Making Content Usable for People with Cognitive and Learning Disabilities" (COGA).

- **Plain language:** short sentences (<= 20 words), common words, active voice, one idea per paragraph; explain jargon and abbreviations on first use. Aim for reading age ~12-14 in consumer UI.
- **Consistent navigation and layout:** same nav in the same place, same order (3.2.3), same names for the same functions (3.2.4), help in the same place (3.2.6).
- **Clear purpose for every page:** descriptive `<title>` ("Payment - Step 3 of 4 - Shop") and `h1`.
- **Time limits:** avoid; if necessary, warn before expiry and allow at least 10x extension with one action; save progress so session timeout doesn't lose data.
- **No auto-advancing carousels.** If a carousel must exist: no autoplay (or pause button + pause on hover/focus), visible prev/next, slide indicators, and all key content also available elsewhere. Better: a static grid or one hero.
- **No unexpected changes of context** on focus or input (3.2.1/3.2.2): selecting a dropdown option shouldn't navigate; opening new windows warns ("opens in new tab" icon + text).
- **Error prevention:** confirm/review step for legal, financial and data-deleting submissions (3.3.4); undo.
- **Reduce memory demands:** no info carried in the head across steps (3.3.7), recognition over recall, persistent instructions.
- **Distraction control:** no autoplay media with sound, minimal moving elements, focus modes for long tasks.
- **Support multiple formats:** text + icons, captions, transcripts, diagrams with text summaries.

---

## 7. Testing procedure (run before declaring a UI done)

### 7.1 Automated (catches ~30-40% of issues)
- **axe DevTools** browser extension or `@axe-core/playwright` / `jest-axe` in tests; target zero violations.
- **Lighthouse** accessibility audit (score is a smoke signal, not compliance).
- **WAVE** for a visual overlay of structure and errors.
- Lint: `eslint-plugin-jsx-a11y`, `eslint-plugin-vuejs-accessibility`, `svelte-check` a11y warnings.
- Contrast: `scripts/contrast.py` for token pairs, both themes.

```js
// Playwright + axe
import AxeBuilder from '@axe-core/playwright';
const results = await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21aa','wcag22aa']).analyze();
expect(results.violations).toEqual([]);
```

### 7.2 Keyboard-only pass (5 minutes, every screen)
1. Unplug the mouse mentally. Press Tab from the URL bar.
2. First stop is the skip link; it works.
3. Every interactive element is reachable, in visual order, with a clearly visible focus ring that's never hidden behind sticky UI (2.4.11).
4. Enter/Space activate buttons; Enter follows links; arrows work inside tabs, menus, radios, listboxes, sliders.
5. Esc closes dialogs, menus, popovers, tooltips; focus returns to the trigger.
6. No traps; no focus landing on hidden/off-screen elements.
7. Drag interactions have a click/keyboard alternative (2.5.7).

### 7.3 Screen readers
| Platform | Reader | Browser | Quick keys |
|---|---|---|---|
| macOS | VoiceOver (Cmd+F5) | Safari | VO = Ctrl+Option; VO+U rotor (headings, links, landmarks, form controls); VO+Right arrow read next |
| Windows | NVDA (free) | Firefox or Chrome | H next heading, D landmark, F form field, Tab, Insert+F7 elements list |
| Windows | JAWS | Chrome/Edge | Similar to NVDA |
| iOS | VoiceOver | Safari | Swipe right/left, rotor with two-finger twist |
| Android | TalkBack | Chrome | Swipe right/left |

Check: page title read on load, heading outline makes sense, landmarks present, every control announces name + role + state ("Mute, toggle button, not pressed"), form errors announced, live updates (toasts, results counts, AI streaming completion) announced once and not spammed, images described appropriately.

### 7.4 Zoom and reflow
- Browser zoom **200%**: no clipped/overlapping text, all functionality available.
- Browser zoom **400%** at 1280px window (= 320 CSS px): single column, no horizontal scroll except data tables/maps (1.4.10).
- Text spacing bookmarklet (1.4.12): nothing cut off.
- OS-level large text on mobile (Dynamic Type / font scale 200%).

### 7.5 Colour and vision
- Chrome DevTools > Rendering > Emulate vision deficiencies: protanopia, deuteranopia, tritanopia, achromatopsia, blurred vision. Status, charts and links still distinguishable.
- Toggle `prefers-color-scheme`, `prefers-contrast`, `forced-colors`, `prefers-reduced-motion` in DevTools Rendering panel.
- Grayscale screenshot: hierarchy still reads.

### 7.6 Manual content checks
- Alt text quality, link text out of context, heading order, error message quality, plain language, consistent help location, authentication flow allows paste + password manager + passkey.

### 7.7 Reporting
Record each issue as: SC number + level, location, what fails, who it affects, fix. Prioritize by severity (see `review-checklist.md`). For EAA/Section 508 deliverables, produce an accessibility statement / ACR (VPAT 2.5 INT edition covers WCAG, EN 301 549 and 508).

---

## 8. Accessibility in AI and dynamic UI

- Streaming text: don't announce every token. Keep the streaming container `aria-live="off"` (or `aria-busy="true"`) and announce "Response ready" via a status region on completion; let users navigate the finished answer.
- Agent progress steps: announce step changes politely, at most every few seconds.
- Generated UI components: render from an accessible component catalogue; validate generated forms have labels.
- Voice/multimodal: every voice action has a visible/keyboard equivalent and vice versa.
- AI image descriptions as alt text: offer them as editable suggestions, not final.
- Chat inputs: labelled textarea, Enter to send with Shift+Enter newline documented, send button with accessible name, "Stop generating" reachable by keyboard.
