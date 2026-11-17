# Components and Patterns

For each component: anatomy, sizes, states, behaviour rules, accessibility, and a compact snippet. Snippets assume `assets/tokens.css`. Every interactive component needs these states: default, hover, focus-visible, active/pressed, disabled, loading (if async), error (if input), selected (if selectable).

Universal rules:
- Native element first (`button`, `a`, `input`, `select`, `dialog`, `details`, `[popover]`), ARIA only for gaps.
- Hit area >= 24x24 (WCAG 2.5.8), >= 44 on touch. Visual size may be smaller if padding expands the hit area.
- Labels are sentence case and verb-first for actions.

---

## 1. Buttons

**Anatomy:** container, optional leading icon, label, optional trailing icon/chevron, optional loading spinner.

**Hierarchy**

| Level | Style | Use | Per view |
|---|---|---|---|
| Primary | Filled `--primary`, `--on-primary` text | The one main action | 1 (per region) |
| Secondary | Outline or tonal (`--surface-2` / `--primary-soft`) | Alternatives (Cancel, Save draft) | 1-3 |
| Tertiary / ghost | Text only, hover background | Low-emphasis, toolbars | Any |
| Link | Underlined text | Navigation inline in text | Any |
| Destructive | Filled `--danger` (only in confirm step) or outline danger | Delete, remove, revoke | Rare |

**Sizes**

| Size | Height | Padding-x | Font | Icon | Use |
|---|---|---|---|---|---|
| sm | 32px | 12px | 13-14px | 16px | Dense tables, toolbars (desktop only) |
| md | 40px | 16px | 14-15px | 18-20px | Default |
| lg | 48px | 20-24px | 16px | 20px | Mobile primary, marketing CTA, forms on touch |

**Rules**
- Labels: specific verb + object ("Create invoice"). Never "Submit", "OK", "Yes".
- Loading: keep width (no layout jump), show spinner, keep label or switch to "Saving...", set `aria-busy="true"`, block double submit. Do not use `disabled` while loading if it would drop focus; use `aria-disabled="true"`.
- Disabled buttons are invisible to many users; prefer enabled button + validation message explaining what is missing. If disabled, explain why nearby.
- Button order: primary at the end (right) on desktop dialogs/forms for web (follow platform: Windows puts primary left; follow your OS/design system). Mobile: full-width stacked, primary on top or bottom consistently.
- `<button>` for actions, `<a href>` for navigation, even if styled the same.
- Icon-only: `aria-label`, tooltip, 40-44px square.

```html
<button class="btn btn-primary" type="submit">Create project</button>
<button class="btn btn-secondary" type="button">Cancel</button>
<button class="btn btn-primary" aria-busy="true" aria-disabled="true"><span class="spinner" aria-hidden="true"></span><span>Saving</span></button>
```

```css
.btn {
  --h: 40px;
  display: inline-flex; align-items: center; justify-content: center; gap: var(--s-2);
  min-block-size: var(--h); padding-inline: var(--s-4);
  border: 1px solid transparent; border-radius: var(--r-md);
  font-weight: 550; line-height: 1; cursor: pointer; white-space: nowrap;
  transition: background-color var(--dur-2) var(--ease-out), transform var(--dur-1) var(--ease-out);
}
.btn:active { transform: scale(0.98); }
.btn-primary { background: var(--primary); color: var(--on-primary); }
.btn-primary:hover { background: var(--primary-hover); }
.btn-secondary { background: var(--surface); color: var(--text); border-color: var(--border-strong); }
.btn-secondary:hover { background: var(--surface-2); }
.btn-ghost { background: transparent; color: var(--text); }
.btn-ghost:hover { background: var(--surface-2); }
.btn-danger { background: var(--danger); color: #fff; }
.btn[aria-disabled="true"], .btn:disabled { opacity: .55; cursor: not-allowed; }
.btn[aria-busy="true"] { position: relative; }
.btn-sm { --h: 32px; padding-inline: var(--s-3); font-size: var(--step--1); }
.btn-lg { --h: 48px; padding-inline: var(--s-6); }
.spinner { inline-size: 1em; block-size: 1em; border: 2px solid currentColor; border-right-color: transparent; border-radius: 50%; animation: spin .7s linear infinite; }
@keyframes spin { to { transform: rotate(1turn); } }
```

---

## 2. Inputs and forms

**Anatomy:** label (always visible), optional "(optional)" marker, input, help text, error text (replaces or sits below help), optional prefix/suffix (currency, unit, icon), character count.

**Sizes:** 32 (dense desktop), 40 (default), 48 (touch/mobile). Font >= 16px on mobile (prevents iOS zoom).

**States:** default, hover (border darker), focus (ring), filled, disabled, read-only (looks like text, still selectable), invalid, valid (only show success for things users care about, e.g. username available).

**Rules**
- Label above input (fastest scanning). Never placeholder-only labels; placeholders for format examples only.
- Mark the minority: if most fields are required, mark optional ones "(optional)"; otherwise mark required with `*` plus legend.
- Single column. Group related fields (`fieldset` + `legend`). Field width hints expected length (ZIP short, address long).
- Validation timing:
  - On blur (after the user leaves a field) for format errors. Use `:user-invalid` (Baseline 2023) which only matches after interaction.
  - Re-validate on input once a field is in error, so the error clears as soon as fixed.
  - On submit: summarise errors at top (linked list), move focus to the summary or first invalid field.
  - Never validate on first keystroke; never disable submit to hide errors.
- Errors: what is wrong + how to fix ("Enter a date after 1 Jan 2026"), icon + colour + text, `aria-invalid="true"`, `aria-describedby` to the message.
- Preserve input on error. Never clear the form; only a password field may be cleared after a failed sign-in.
- Accept flexible input (spaces in card numbers, phone formats); normalise silently.
- `field-sizing: content` for auto-growing textareas (Chrome 123+, Safari 26; fallback fixed rows).

**Input types and autocomplete**

| Field | type | inputmode | autocomplete |
|---|---|---|---|
| Email | email | - | email |
| Phone | tel | - | tel |
| One-time code | text | numeric | one-time-code |
| Card number | text | numeric | cc-number |
| Expiry | text | numeric | cc-exp |
| Amount | text | decimal | transaction-amount |
| Postal code | text | (numeric only if region is numeric) | postal-code |
| New password | password | - | new-password |
| Current password | password | - | current-password |
| Passkey-enabled username | text | - | username webauthn |
| Name | text | - | name / given-name / family-name |
| Address | text | - | street-address / address-line1 / address-level2 / country |
| Search | search | - | off |
| URL | url | - | url |
| Date of birth | date or 3 text fields | numeric | bday |

Do not use `type="number"` for things that are not quantities (card, phone, ZIP): it adds spinners and drops leading zeros.

**Multi-step forms**
- Use when > ~7-10 fields or naturally separate topics. 3-5 steps.
- Show progress ("Step 2 of 4" + step names), allow going back without data loss, save drafts.
- Ask easy questions first (commitment and consistency, goal-gradient).
- Review step before irreversible submit.
- Each step validates on "Continue"; focus moves to the step heading.

```html
<div class="field">
  <label for="email">Work email</label>
  <input id="email" name="email" type="email" autocomplete="email" required aria-describedby="email-help email-err">
  <p id="email-help" class="help">We send the invite here.</p>
  <p id="email-err" class="error" hidden>Enter an email like name@company.com</p>
</div>
```

```css
.field { display: grid; gap: var(--s-1); }
.field label { font-weight: 550; font-size: var(--step--1); }
.field input, .field textarea, .field select {
  min-block-size: 40px; padding: var(--s-2) var(--s-3);
  background: var(--surface); border: 1px solid var(--border-strong); border-radius: var(--r-sm);
}
.field input:hover { border-color: var(--n-400); }
.field input:focus-visible { outline: 2px solid var(--primary); outline-offset: 1px; }
.field input:user-invalid { border-color: var(--danger); }
.field:has(input:user-invalid) .error { display: block; }
.help { color: var(--text-2); font-size: var(--step--1); }
.error { color: var(--danger); font-size: var(--step--1); display: none; }
textarea { field-sizing: content; min-block-size: 3lh; max-block-size: 12lh; }
@media (pointer: coarse) { .field input { font-size: max(16px, 1rem); min-block-size: 48px; } }
```

---

## 3. Select and combobox

| Need | Use |
|---|---|
| < 7 options, visible comparison matters | Radio group or segmented control |
| 7-15 options | Native `<select>` |
| > 15 options, or searchable | Combobox (filter as you type) |
| Multiple selection, few options | Checkboxes |
| Multiple selection, many options | Multi-select combobox with chips |
| Free text with suggestions | `<input list>` + `<datalist>` or combobox with "Create X" |

- Native `<select>` is now stylable: `appearance: base-select` with `::picker(select)` (Chrome 135+; progressive, falls back to native).
- Custom combobox: follow the ARIA APG combobox pattern (`role="combobox"`, `aria-expanded`, `aria-controls`, `aria-activedescendant`, listbox with options). Arrow keys move, Enter selects, Esc closes, Home/End.
- Show the selected value(s) clearly; multi-select shows chips with remove buttons and "Clear all".
- Async options: loading row, "No results for 'x'", min chars before search (1-2), debounce 150-250ms.
- Group long lists with headings; put recent/frequent on top.

```css
select { appearance: base-select; }           /* opt-in customisable select, Chrome 135+ */
select::picker(select) { border: 1px solid var(--border); border-radius: var(--r-md); box-shadow: var(--shadow-3); }
```

---

## 4. Checkbox, radio, switch

| Control | Meaning | Applies | Use when |
|---|---|---|---|
| Checkbox | Select independent options, or agree | On submit/save | Multiple choices, lists, terms |
| Radio | Pick exactly one from a set | On submit/save | 2-6 mutually exclusive options, all visible |
| Switch | Turn a setting on/off | Immediately | Settings that take effect instantly |
| Segmented control | Pick one view/mode | Immediately | 2-5 short options that change a view |

Rules:
- Switch must take effect immediately (no Save button). If it needs Save, use a checkbox.
- Switch label describes the thing being turned on ("Email notifications"), not the state; do not change label between on/off.
- Radio groups always have a default unless choosing nothing is meaningful.
- Indeterminate checkbox for "some children selected" (set via JS `el.indeterminate = true`).
- Whole row/label clickable. Hit target >= 24px, 44px on touch.
- Use `accent-color: var(--primary)` for quick native styling.

```html
<label class="switch">
  <input type="checkbox" role="switch" checked>
  <span>Email notifications</span>
</label>
```

```css
input[type="checkbox"], input[type="radio"] { accent-color: var(--primary); inline-size: 1.125rem; block-size: 1.125rem; }
.switch { display: inline-flex; align-items: center; gap: var(--s-3); cursor: pointer; min-block-size: 44px; }
.switch input {
  appearance: none; inline-size: 40px; block-size: 24px; border-radius: var(--r-full);
  background: var(--n-300); position: relative; transition: background var(--dur-2) var(--ease-out); margin: 0;
}
.switch input::before {
  content: ""; position: absolute; inset-block-start: 2px; inset-inline-start: 2px; inline-size: 20px; block-size: 20px;
  border-radius: 50%; background: #fff; box-shadow: var(--shadow-1); transition: translate var(--dur-2) var(--ease-spring);
}
.switch input:checked { background: var(--primary); }
.switch input:checked::before { translate: 16px 0; }
.switch input:focus-visible { outline: 2px solid var(--primary); outline-offset: 2px; }
```

---

## 5. Navigation

| Pattern | When | Rules |
|---|---|---|
| Top nav (header) | Marketing sites, apps with <= 7 sections | Logo left -> home; 3-7 items; current page `aria-current="page"`; collapse to menu < 768px |
| Sidebar | Apps with many sections, deep hierarchy | 220-280px; collapsible to 56-72px icon rail with tooltips; group with headings; max 2 levels |
| Bottom tab bar (mobile) | Mobile apps, 3-5 top destinations | <= 5 items, icon + label always, active = filled icon + colour; never for actions |
| Navigation rail | Tablet / medium widths | 3-7 destinations, 80px wide |
| Breadcrumbs | Hierarchy >= 3 levels | `nav aria-label="Breadcrumb"`, last item `aria-current="page"` not linked; truncate middle on mobile |
| Command palette (Cmd/Ctrl+K) | Power-user apps | Fuzzy search actions + nav + recent; show shortcuts; also reachable by visible search button |
| Hamburger | Only on small screens | Never hide primary nav behind it on desktop |

Rules:
- Users must always know where they are (active state), where they can go, and how to get back.
- Keep nav position and order stable across pages (Jakob's Law, Consistency).
- Skip link as first focusable element: `<a class="skip" href="#main">Skip to content</a>`.

```html
<a class="skip visually-hidden-focusable" href="#main">Skip to content</a>
<nav aria-label="Primary" class="sidenav">
  <a href="/inbox" aria-current="page"><svg aria-hidden="true">...</svg>Inbox <span class="count">12</span></a>
  <a href="/projects"><svg aria-hidden="true">...</svg>Projects</a>
</nav>
```

```css
.sidenav a { display: flex; align-items: center; gap: var(--s-3); min-block-size: 36px; padding-inline: var(--s-3);
  border-radius: var(--r-sm); color: var(--text-2); text-decoration: none; }
.sidenav a:hover { background: var(--surface-2); color: var(--text); }
.sidenav a[aria-current="page"] { background: var(--primary-soft); color: var(--primary); font-weight: 600; }
.sidenav .count { margin-inline-start: auto; font-size: var(--step--1); font-variant-numeric: tabular-nums; }
```

**Command palette essentials:** opens on Cmd/Ctrl+K and `/`; input autofocused; results grouped (Recent, Navigation, Actions, Docs); arrow keys + Enter; Esc closes and restores focus; shows shortcut hints right-aligned; empty query shows recent + suggested; implemented as a modal `<dialog>` with combobox inside.

---

## 6. Tabs vs segmented control

| | Tabs | Segmented control |
|---|---|---|
| Purpose | Switch between sibling content panels | Switch view/mode/filter of the same content |
| Look | Underline indicator, text labels | Pill group with sliding thumb |
| Count | 2-7 (scroll beyond) | 2-5 |
| ARIA | `tablist` / `tab` / `tabpanel`, arrow keys move, roving tabindex | Radio group (`role="radiogroup"`) or buttons with `aria-pressed` |
| URL | Often deep-linkable (`?tab=`) | Usually state only |

Do not use tabs for sequential steps (use a stepper), or when users need to compare panel content side by side.

```css
.tabs [role="tab"] { padding: var(--s-2) var(--s-3); border-block-end: 2px solid transparent; color: var(--text-2); }
.tabs [role="tab"][aria-selected="true"] { color: var(--text); border-color: var(--primary); font-weight: 600; }
.segmented { display: inline-flex; padding: 3px; background: var(--surface-2); border-radius: var(--r-md); }
.segmented button { padding: var(--s-1) var(--s-3); border-radius: calc(var(--r-md) - 3px); }
.segmented button[aria-pressed="true"] { background: var(--surface); box-shadow: var(--shadow-1); }
```

---

## 7. Cards

**Anatomy:** optional media, header (title, meta, overflow menu), body, footer (actions/metadata).

Rules:
- A card is one entity or one idea. Don't nest cards in cards (use sections or dividers).
- Whole-card click: put the link on the title and stretch it with `::after { content:""; position:absolute; inset:0 }`; secondary buttons get `position: relative; z-index: 1`. Do not wrap a card in `<a>` containing buttons.
- Consistent padding (16 mobile, 20-24 desktop), radius, and title line clamp (2 lines).
- Use subgrid for aligned footers across a row.
- Hover lift only on clickable cards (`--shadow-2`, translateY(-2px)).

```css
.card { position: relative; background: var(--surface); border: 1px solid var(--border); border-radius: var(--r-lg); padding: var(--s-5); }
.card h3 a { color: inherit; text-decoration: none; }
.card h3 a::after { content: ""; position: absolute; inset: 0; border-radius: inherit; }
.card:has(a:hover) { box-shadow: var(--shadow-2); border-color: var(--border-strong); }
.card:has(a:focus-visible) { outline: 2px solid var(--primary); outline-offset: 2px; }
.card .title { display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
```

---

## 8. Tables and data grids

**Anatomy:** toolbar (search, filters, view options, bulk actions), header row, body rows, optional row selection column, row actions, footer (pagination, totals, row count).

**Alignment**

| Data | Align |
|---|---|
| Text | Left |
| Numbers, currency, percentages | Right, tabular numerals, same decimals |
| Dates | Left (or right if compared numerically), consistent format |
| Status | Left, badge with icon + text |
| Actions | Right |
| Header | Same alignment as its column |

**Density:** compact 32-36px rows, default 44-48px, comfortable 56px. Offer a toggle in data-heavy products.

**Rules**
- Sticky header (`position: sticky; top: 0`) and sticky first column for wide tables.
- Sorting: clickable header buttons, `aria-sort="ascending|descending"` on the `th`, show arrow on sorted column only (others on hover).
- Row actions: 1-2 visible inline icons + overflow "More" menu. Do not hide all actions behind hover (touch, keyboard).
- Bulk actions: checkbox column; selecting shows a bulk bar with count ("3 selected") and actions; header checkbox with indeterminate state; "Select all 1,240" link.
- Zebra striping optional; prefer subtle row dividers + hover highlight.
- Truncate long text with tooltip/full text on expand; never wrap numbers.
- Empty, loading (skeleton rows), and error states inside the table frame.
- Responsive: (1) horizontal scroll inside a container with sticky first column, (2) hide low-priority columns, (3) transform rows into stacked cards on < 640px, (4) master-detail (list -> detail view). Pick based on whether comparison across rows matters (scroll) or reading single records matters (cards).
- Use real `<table>` semantics; `<caption>` (can be visually hidden); `scope="col"`.

```html
<div class="table-wrap" tabindex="0" role="region" aria-label="Invoices">
  <table class="table">
    <caption class="visually-hidden">Invoices, sorted by date</caption>
    <thead><tr>
      <th scope="col"><input type="checkbox" aria-label="Select all"></th>
      <th scope="col">Customer</th>
      <th scope="col" aria-sort="descending"><button>Date</button></th>
      <th scope="col" class="num">Amount</th>
      <th scope="col"><span class="visually-hidden">Actions</span></th>
    </tr></thead>
    <tbody><tr>
      <td><input type="checkbox" aria-label="Select Acme invoice"></td>
      <td>Acme Ltd</td><td>12 Nov 2026</td><td class="num">EUR 1,240.00</td>
      <td class="actions"><button class="icon-btn" aria-label="More actions for Acme invoice">...</button></td>
    </tr></tbody>
  </table>
</div>
```

```css
.table-wrap { overflow: auto; max-block-size: 70vh; border: 1px solid var(--border); border-radius: var(--r-lg); }
.table { inline-size: 100%; border-collapse: separate; border-spacing: 0; font-size: var(--step--1); }
.table th { position: sticky; top: 0; background: var(--surface-2); text-align: start; font-weight: 600; color: var(--text-2); }
.table th, .table td { padding: var(--s-3) var(--s-4); border-block-end: 1px solid var(--border); white-space: nowrap; }
.table tbody tr:hover { background: color-mix(in oklch, var(--primary) 4%, var(--surface)); }
.table .num { text-align: end; font-variant-numeric: tabular-nums; }
.table td:first-child, .table th:first-child { position: sticky; left: 0; background: inherit; }
```

---

## 9. Lists

- Row anatomy: leading (avatar/icon/checkbox), primary text, secondary text (1 line, `--text-2`), trailing (meta, badge, chevron, action).
- Heights: 1-line 40-48px, 2-line 56-64px, 3-line 72-88px.
- Use `<ul>/<ol>` semantics; for selectable lists use `listbox` pattern or checkboxes.
- Dividers inset to align with text, not full-bleed, unless separating groups.
- Long lists: virtualise beyond ~500 rows; keep `content-visibility: auto` with `contain-intrinsic-size` for cheap rendering.
- Swipe actions on mobile must have a visible alternative (menu button or long-press menu).

```css
.list > li { display: flex; align-items: center; gap: var(--s-3); padding: var(--s-3) var(--s-4); min-block-size: 56px;
  content-visibility: auto; contain-intrinsic-size: auto 56px; }
.list > li + li { border-block-start: 1px solid var(--border); }
```

---

## 10. Modals, drawers, sheets, popovers

| Pattern | Blocks page? | Use for | Avoid for |
|---|---|---|---|
| Modal dialog | Yes | Critical confirmation, short focused task (<= 5 fields), required decision | Long forms, browsing, info that could be inline, on page load |
| Non-modal dialog | No | Persistent tool palette, chat widget | Must-answer questions |
| Drawer / side sheet (desktop) | Optional | Detail view, edit record while keeping list context, filters | Simple confirms |
| Bottom sheet (mobile) | Optional (modal or standard) | Mobile actions, pickers, secondary detail | Desktop primary flows |
| Popover | No (light dismiss) | Small contextual content: menus, pickers, rich previews | Forms with many fields, critical info |
| Tooltip | No | Short label/hint on hover/focus | Anything interactive or essential |
| Full-screen page | - | Complex multi-step tasks, mobile editors | - |

Rules:
- Use `<dialog>` with `showModal()`: gives focus trap, `inert` background, Esc to close, top layer. Return focus to the trigger on close.
- Title in `<h2>`, linked with `aria-labelledby`. Close button top-right + Cancel in footer.
- Light dismiss (click scrim) for non-destructive dialogs; not for forms with unsaved data (confirm discard).
- Width: 400 (confirm), 560 (form), 800 (complex). Max-height 85dvh with scrolling body and sticky footer.
- Do not stack modals. Do not open modals on page load.
- Popover API (`popover` attribute, Baseline 2024) handles top layer, light dismiss and Esc. Position with CSS anchor positioning (Chrome 125+, Safari 26; fallback: JS positioning or Floating UI).
- `closedby="any"` on dialog enables light dismiss natively (Chrome 134+).

```html
<button commandfor="confirm" command="show-modal">Delete project</button>   <!-- Invoker commands: Chrome 135+, fallback onclick -->
<dialog id="confirm" aria-labelledby="confirm-title" closedby="closerequest">
  <form method="dialog">
    <h2 id="confirm-title">Delete "Atlas"?</h2>
    <p>This deletes 24 files and 3 automations. You can't undo this.</p>
    <footer><button value="cancel" class="btn btn-secondary" autofocus>Cancel</button>
      <button value="delete" class="btn btn-danger">Delete project</button></footer>
  </form>
</dialog>
```

```css
dialog { border: 0; border-radius: var(--r-xl); padding: var(--s-6); inline-size: min(560px, 100% - 2 * var(--s-4));
  background: var(--surface); color: var(--text); box-shadow: var(--shadow-4); }
dialog::backdrop { background: var(--scrim); }
dialog[open] { opacity: 1; scale: 1; transition: opacity var(--dur-3) var(--ease-out), scale var(--dur-3) var(--ease-out), overlay var(--dur-3) allow-discrete, display var(--dur-3) allow-discrete; }
@starting-style { dialog[open] { opacity: 0; scale: .96; } }
dialog footer { display: flex; justify-content: flex-end; gap: var(--s-2); margin-block-start: var(--s-6); }

[popover].menu { position-anchor: --menu-btn; position-area: block-end span-inline-end; margin-block-start: var(--s-1);
  position-try-fallbacks: flip-block; border: 1px solid var(--border); border-radius: var(--r-md); box-shadow: var(--shadow-3); padding: var(--s-1); }
```

---

## 11. Toasts / snackbars

- For brief, non-critical confirmation of something the user just did ("Message archived").
- Timing: 4-8s (approx 1s per 15 words + 2s), pause on hover/focus; 10s+ or persistent when it contains an action. WCAG 2.2.1: users must be able to extend time-limited content with actions - make Undo also available elsewhere (e.g. history, trash).
- Include Undo for destructive or bulk actions (preferred over confirm dialogs).
- Not for errors that need action, form validation, or critical info (use inline errors or banners).
- Position: bottom-centre on mobile (above bottom nav), bottom-right or top-centre on desktop; consistent. Stack max 3, newest on top.
- `role="status"` (polite) for info; `role="alert"` only for urgent. Do not steal focus.
- One line, <= 2 actions, a close button.

```html
<div class="toast-region" aria-live="polite" aria-atomic="false">
  <div class="toast" role="status">
    <span>3 messages archived</span>
    <button class="btn btn-ghost btn-sm">Undo</button>
    <button class="icon-btn" aria-label="Dismiss">x</button>
  </div>
</div>
```

```css
.toast-region { position: fixed; inset-block-end: max(var(--s-4), env(safe-area-inset-bottom)); inset-inline: 0; display: grid; justify-items: center; gap: var(--s-2); z-index: var(--z-toast); pointer-events: none; }
.toast { pointer-events: auto; display: flex; align-items: center; gap: var(--s-3); padding: var(--s-2) var(--s-2) var(--s-2) var(--s-4);
  background: var(--n-900); color: var(--n-50); border-radius: var(--r-md); box-shadow: var(--shadow-3);
  animation: toast-in var(--dur-3) var(--ease-out); }
@keyframes toast-in { from { opacity: 0; translate: 0 8px; } }
```

---

## 12. Banners and alerts

| Type | Scope | Persistence | Example |
|---|---|---|---|
| Inline alert | Section / form | Until resolved | "2 fields need attention" |
| Page banner | Whole page/app | Dismissible or until resolved | "Your trial ends in 3 days" |
| System banner | All pages, top | Persistent while true | "You're offline. Changes will sync." |

- Variants: info, success, warning, danger - each with icon + title + text + optional action. Never colour alone.
- Max one system banner at once; don't use banners for marketing nagging.
- `role="alert"` only if it appears dynamically and is urgent; static banners need no live role.

```css
.alert { display: grid; grid-template-columns: auto 1fr auto; gap: var(--s-3); padding: var(--s-3) var(--s-4);
  border-radius: var(--r-md); border: 1px solid color-mix(in oklch, var(--tone) 35%, var(--surface));
  background: color-mix(in oklch, var(--tone) 10%, var(--surface)); }
.alert-danger { --tone: var(--danger); } .alert-warn { --tone: var(--warn); } .alert-info { --tone: var(--info); } .alert-ok { --tone: var(--ok); }
.alert svg { color: var(--tone); }
```

---

## 13. Tooltips

- Short supplementary label (<= 1 line, ~80 chars). Never essential info, never interactive content (use popover/toggletip).
- Show on hover after 300-500ms delay and immediately on keyboard focus; hide on Esc, blur, mouse leave (with ~100ms grace so pointer can move onto it - WCAG 1.4.13 hoverable, dismissible, persistent).
- Not on touch: touch has no hover. Use visible labels or a toggletip (info button that opens a popover on tap).
- Icon-only buttons: `aria-label` is the accessible name; tooltip mirrors it visually (`aria-hidden` on tooltip or use `aria-describedby` for extra description).
- `popover="hint"` + `interestfor` (Chrome 2025+, experimental) will make this native; until then, popover + anchor positioning or a small lib.

```css
.tip { position: absolute; padding: var(--s-1) var(--s-2); background: var(--n-900); color: var(--n-50); font-size: var(--step--1);
  border-radius: var(--r-xs); pointer-events: none; opacity: 0; transition: opacity var(--dur-2) var(--ease-out) 400ms; }
.has-tip:hover .tip, .has-tip:focus-visible .tip { opacity: 1; }
@media (hover: none) { .tip { display: none; } }
```

---

## 14. Empty states

| Type | Situation | Content |
|---|---|---|
| First-use | Nothing created yet | What this is for (1 line), primary action ("Create your first project"), optional sample data/template/import, small illustration or icon |
| No results | Search/filter returned nothing | Echo query, suggestions (check spelling, remove filters with one click), "Clear filters" button, related items |
| Cleared / done | User finished everything (inbox zero) | Positive confirmation, next step or rest, no action required |
| Error-empty | Data failed to load | Covered in Error states: explain + retry |
| No permission | User can't see it | Who to ask, "Request access" |

Rules: keep the layout frame (headers, filters) visible; one primary CTA; no giant illustration pushing the CTA below the fold; illustrations from the same set.

```html
<section class="empty" aria-labelledby="empty-title">
  <svg aria-hidden="true" class="empty-icon">...</svg>
  <h2 id="empty-title">No invoices yet</h2>
  <p>Invoices you send appear here with their payment status.</p>
  <div class="row"><a class="btn btn-primary" href="/invoices/new">Create invoice</a><a class="btn btn-ghost" href="/import">Import from CSV</a></div>
</section>
```

```css
.empty { display: grid; justify-items: center; text-align: center; gap: var(--s-3); padding: var(--s-12) var(--s-6); max-inline-size: 44ch; margin-inline: auto; }
.empty p { color: var(--text-2); }
.empty-icon { inline-size: 48px; block-size: 48px; color: var(--text-3); }
```

---

## 15. Loading

| Expected wait | Pattern |
|---|---|
| < 100ms | Nothing |
| 100ms - 1s | Optimistic update or subtle inline indicator; avoid flashing spinners (delay spinner ~300ms) |
| 1-3s, layout known | Skeleton matching final layout |
| 1-3s, small element (button, field) | Inline spinner in the element |
| 3-10s | Skeleton or progress + text of what is happening |
| > 10s, measurable | Determinate progress bar + percentage/time remaining + cancel |
| > 10s, unmeasurable | Step list ("Uploading... Processing... Indexing") + let user leave and notify on completion |
| Background job | Non-blocking indicator + notification when done |

| Indicator | Use | Avoid |
|---|---|---|
| Skeleton | Content areas, lists, cards on first load | Tiny elements, actions, when layout unknown |
| Spinner | Small scoped actions, unknown short wait | Full-page loads, > 3s |
| Progress bar | Uploads, installs, exports, multi-step | Unknown duration (unless indeterminate) |
| Optimistic UI | Likes, toggles, sends, reorders | Payments, irreversible actions |

Rules: show the minimum time ~400ms once shown (avoid flicker), `aria-busy="true"` on the region, announce completion politely if it matters. Progressive loading: render shell + cached data first, stream the rest.

Skeleton CSS lives in `motion-interaction.md`.

---

## 16. Error states and pages

**Inline errors:** next to the cause, what happened + how to fix, keep user data.

**Component errors:** "Couldn't load activity. Retry" inside the widget frame; the rest of the page keeps working.

**Pages**

| Page | Content |
|---|---|
| 404 | "We can't find that page." Search box, links to home and top destinations, report broken link. Keep global nav. No blame, no jokes that hide the way out |
| 403 | Why (no access), who owns it, "Request access", switch account |
| 500 / 503 | "Something went wrong on our side." Retry, status page link, error ID for support, auto-retry for 503 with countdown |
| Offline | Banner "You're offline. Showing saved data; changes sync when you're back." Queue actions, disable only what truly needs network |
| Session expired | Re-auth in place (modal) preserving the user's work |
| Rate limited | When they can try again |

Copy: plain language, no codes as headings (put "Error 500" small), no blame ("You entered an invalid..." -> "Enter a date like 12/31/2026").

---

## 17. Pagination vs infinite scroll vs load more

| Pattern | Use | Pros | Cons |
|---|---|---|---|
| Pagination | Search results, tables, goal-directed finding, SEO content | Position memory, footer reachable, shareable URLs | Interruptions |
| Load more button | Product grids, feeds with footers | User control, footer reachable, accessible | Long DOM |
| Infinite scroll | Social feeds, discovery, chronological streams | Effortless browsing | Footer unreachable, lost position, bad for a11y and finding specific items |
| Virtual scrolling | Huge lists/tables in apps | Performance | Ctrl+F breaks; needs careful a11y |

Rules: preserve scroll position on back navigation; reflect page in URL (`?page=3`); announce new items loaded (`aria-live="polite"` "20 more results loaded"); move focus to first new item on Load more; show total count where possible. Pagination: prev/next + numbered with ellipsis, current page `aria-current="page"`, page size selector for tables (25/50/100).

---

## 18. Search

- Placement: top of the page/app, wide enough for typical queries (>= 27 chars visible), magnifier icon, `type="search"`, `role="search"` landmark (or `<search>` element, Baseline 2023).
- Shortcut `/` or Cmd/Ctrl+K to focus.
- Instant results: debounce 150-250ms, show top 5-8 grouped by type, highlight matched text, keyboard navigable.
- Empty focus state: recent searches (removable), popular/suggested.
- Tolerate typos, synonyms, plurals; never return "0 results" without suggestions.
- Results page: count, sort, facets (left sidebar desktop, filter sheet on mobile), active filters as removable chips + "Clear all".
- Facets show counts; disable/hide zero-count options; apply instantly on desktop, "Show 42 results" button in mobile sheet.
- Keep the query in the input and in the URL.

```html
<search>
  <form role="search" action="/search">
    <label for="q" class="visually-hidden">Search</label>
    <input id="q" name="q" type="search" placeholder="Search projects, people, docs" autocomplete="off" enterkeyhint="search">
  </form>
</search>
<ul class="chips" aria-label="Active filters">
  <li><button class="chip" aria-label="Remove filter: Status Open">Status: Open <span aria-hidden="true">x</span></button></li>
</ul>
```

---

## 19. Onboarding

- Get users to the first "aha" moment fast: let them do the real thing, not watch.
- Progressive onboarding: teach features in context, when first relevant (contextual hints, empty states).
- Setup checklist: 3-7 tasks, show progress ("2 of 5"), pre-complete one item (account created) - goal-gradient effect makes people more likely to finish; unfinished tasks are remembered (Zeigarnik). Dismissible, persists until done.
- Ask only what changes the experience (role, goal); explain why you ask; allow skip.
- Avoid: multi-screen product tours on first load, carousels of feature slides, forced tutorials, tooltips pointing at 8 things. If you need a tour, keep it <= 3 steps, user-initiated, skippable.
- Templates and sample data beat blank canvases.
- Sign-up: defer account creation until value is shown when possible; passkeys + social sign-in; no email confirmation before first use.

```html
<section class="checklist" aria-labelledby="cl-title">
  <h2 id="cl-title">Get set up <span class="muted">2 of 5</span></h2>
  <progress max="5" value="2">2 of 5</progress>
  <ol>
    <li data-done><s>Create your workspace</s></li>
    <li data-done><s>Invite a teammate</s></li>
    <li><a href="/connect">Connect your calendar</a> <span class="muted">2 min</span></li>
  </ol>
</section>
```

---

## 20. Settings pages

- Group by user mental model (Account, Workspace, Notifications, Billing, Security, Integrations), left nav on desktop, list -> detail on mobile.
- Each setting: label, one-line description, control. Two-column row on desktop (label/description left, control right).
- Save model: instant-apply (switches, selects) with "Saved" feedback; or explicit Save for forms with a sticky save bar appearing only when dirty ("Unsaved changes - Discard / Save"). Don't mix in one section.
- Search settings when > ~30 options.
- Danger zone at the bottom, visually separated, requires typing the name for irreversible deletion.
- Show current values, defaults, and "Reset to default".

---

## 21. Pricing tables

- 2-4 tiers; highlight one recommended (border + badge "Most popular"), position it centre or second.
- Monthly/annual toggle with savings shown ("Save 20%"); show the price for the selected period clearly, include currency and tax info.
- Each tier: name, who it's for (1 line), price, primary CTA, 4-8 key features with check icons; full comparison table below with sticky header.
- Same features in the same order across tiers; use "Everything in Pro, plus:" pattern.
- Enterprise tier: "Contact sales", list what is included.
- No hidden fees, no pre-selected add-ons, clear cancellation terms (EU DSA/consumer law; FTC click-to-cancel).
- Free trial: state whether a card is needed.
- Tabular numerals; large price `--step-4`, period small `--text-2`.

---

## 22. Dashboards

- Purpose first: what decision does this dashboard support? Answer "Is everything OK? What changed? What should I do?"
- Layout: top row 3-5 KPI cards; then main chart; then supporting widgets and tables. Most important at top-left (F/Z scan pattern).
- 5-9 widgets per view (Miller's law territory); more = tabs or drill-down.
- KPI card: label, value (large, tabular), delta vs period (arrow icon + colour + text "+12% vs last week"), sparkline, optional target.
- Consistent time range control at top that applies to all widgets; show "Last updated" time.
- Each widget: title, info tooltip for definition, empty/loading/error states, link to detail.
- Don't use gauges and 3D charts; avoid pie charts with > 5 slices.

```html
<article class="kpi">
  <h3>Monthly revenue</h3>
  <p class="value">EUR 48,210</p>
  <p class="delta up"><svg aria-hidden="true">...</svg>+12.4% <span>vs Oct</span></p>
  <svg class="spark" viewBox="0 0 100 24" role="img" aria-label="Revenue trend, rising over 30 days"><polyline points="0,20 20,16 40,18 60,10 80,8 100,4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>
</article>
```

```css
.kpi { display: grid; gap: var(--s-1); padding: var(--s-5); background: var(--surface); border: 1px solid var(--border); border-radius: var(--r-lg); }
.kpi h3 { font-size: var(--step--1); font-weight: 500; color: var(--text-2); letter-spacing: 0; }
.kpi .value { font-size: var(--step-3); font-weight: 650; font-variant-numeric: tabular-nums; letter-spacing: -0.02em; }
.kpi .delta.up { color: var(--ok); } .kpi .delta.down { color: var(--danger); }
.kpi .delta span { color: var(--text-2); }
.kpi .spark { color: var(--primary); block-size: 24px; }
```

---

## 23. Notifications center

- Bell icon top-right with unread count badge (cap at "99+"); opens a popover/panel, not a new page on desktop.
- Tabs or filters: All / Mentions / Unread; group by Today / Earlier.
- Each item: actor avatar, sentence ("Ana commented on Q4 plan"), time, unread dot, inline action where useful (Approve, Reply).
- Mark as read on open/click, "Mark all as read"; settings link to granular preferences (per type, per channel).
- Batch and digest low-priority notifications; never use them for marketing without opt-in.
- Live updates via `aria-live="polite"` count change, not announcing every item.

---

## 24. Avatars and badges

**Avatars:** sizes 20/24/32/40/48/64/96. Circle for people, rounded square for orgs/workspaces/bots. Fallback initials (1-2 letters) on a deterministic colour from the name hash with >= 4.5:1 text contrast. `alt` = person's name, or `alt=""` if the name is adjacent. Avatar groups: overlap -8px with a 2px ring in `--surface`, max 3-5 then "+12". Presence dot bottom-right with ring, plus text for status.

**Badges:** count badges (min 16-20px, pill), status badges (dot/icon + text), tags (removable chips). Status badge colours from status tokens (soft background + dark text). Never colour-only status.

```css
.avatar { inline-size: var(--size, 32px); block-size: var(--size, 32px); border-radius: 50%; object-fit: cover; background: var(--surface-2); }
.avatar-stack > * + * { margin-inline-start: -8px; box-shadow: 0 0 0 2px var(--surface); }
.badge { display: inline-flex; align-items: center; gap: var(--s-1); padding: 2px var(--s-2); border-radius: var(--r-full);
  font-size: 12px; font-weight: 550; background: color-mix(in oklch, var(--tone, var(--n-500)) 14%, var(--surface));
  color: color-mix(in oklch, var(--tone, var(--n-500)) 70%, var(--text)); }
```

---

## 25. Date pickers

- Known dates far in the past (birthday): three text fields or a single text field with format hint, not a calendar.
- Near dates (booking, scheduling): calendar picker plus typed input that accepts flexible formats.
- Ranges: two-month view on desktop, presets ("Last 7 days", "This month", "Custom").
- Show format in the label/help ("DD/MM/YYYY") and locale-aware first day of week.
- Native `<input type="date">` is acceptable and accessible on mobile; custom pickers must follow the APG date picker dialog pattern (grid, arrow keys, PageUp/Down for months).
- Disable unavailable dates with explanation; show time zone for times.

---

## 26. File upload

**Anatomy:** dropzone (dashed border, icon, "Drag files here or browse"), constraints text (types, max size, count), file list with name, size, progress, status, remove/retry.

- Both drag-and-drop and click (a real `<input type="file">` inside a label). Mobile: just a button (camera/library choice via `accept` and `capture`).
- Validate before upload (type, size) with specific errors ("design.psd is 120 MB. Max is 50 MB.").
- Per-file progress bar, cancel, retry on failure; overall progress for batches.
- Dropzone highlights on dragover (border `--primary`, background `--primary-soft`); whole page can be a drop target in file-centric apps.
- Image uploads: preview thumbnails, crop/rotate if relevant.
- Large files: resumable/chunked; keep working while uploading.

```html
<label class="dropzone">
  <input type="file" multiple accept=".pdf,.png,.jpg" class="visually-hidden">
  <svg aria-hidden="true">...</svg>
  <span><strong>Drag files here</strong> or <u>browse</u></span>
  <span class="help">PDF, PNG or JPG, up to 50 MB each</span>
</label>
```

```css
.dropzone { display: grid; justify-items: center; gap: var(--s-2); padding: var(--s-8); text-align: center; cursor: pointer;
  border: 2px dashed var(--border-strong); border-radius: var(--r-lg); background: var(--surface); }
.dropzone:has(input:focus-visible) { outline: 2px solid var(--primary); outline-offset: 2px; }
.dropzone.is-dragover { border-color: var(--primary); background: var(--primary-soft); }
```

---

## 27. Charts basics

| Question | Chart |
|---|---|
| Change over time | Line (continuous), column (discrete periods) |
| Compare categories | Horizontal bar (sorted), especially with long labels |
| Part of whole | Stacked bar, 100% bar; pie/donut only for 2-5 parts |
| Distribution | Histogram, box plot |
| Relationship | Scatter |
| Single value vs target | Bullet chart, KPI + progress |
| Small trend inline | Sparkline |

Rules:
- Start bar axes at zero; line charts may zoom if labelled.
- Direct-label series; legends only when necessary, in series order.
- Gridlines faint (`--border`), axes minimal, no 3D, no heavy borders.
- Colour: neutral for context, accent for the focus series; CVD-safe palette (see visual-foundations 1.8).
- Tooltips on hover AND keyboard focus; on touch, tap to show.
- Accessible: `role="img"` + `aria-label` summary, or a visually hidden data table / "View as table" toggle.
- Tabular numerals, units in axis titles, abbreviate large numbers (12.4k).
- Show empty/loading/error states within the chart frame.
- See the `dataviz` skill for deeper chart guidance if available.
