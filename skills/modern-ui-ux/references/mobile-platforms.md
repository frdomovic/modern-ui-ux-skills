# Mobile and Platforms

Touch ergonomics, iOS and Android essentials, responsive web on phones, PWAs, foldables, offline, notifications, and when to go native vs custom. Tokens from `assets/tokens.css` (`--tap-min: 44px`).

---

## 1. Touch ergonomics

### 1.1 Thumb zones

Around 49% of people hold phones one-handed; most use the thumb. On 6-6.9" phones the top third is hard to reach one-handed.

| Zone | Location (portrait, one-handed) | Put here |
|---|---|---|
| Easy | Bottom-centre, lower-middle | Primary actions, tab bar, FAB, main CTA, compose |
| Stretch | Middle, bottom corners (opposite side) | Content, secondary actions, list rows |
| Hard | Top corners, top bar | Infrequent actions: settings, profile, edit, destructive actions (reduces accidental taps) |

Implications: bottom navigation, bottom sheets for actions, search field at the bottom (Safari, Chrome iOS option), sticky bottom CTAs on checkout, pull-down to reveal top-of-screen content (iOS reachability).

### 1.2 Target sizes

| Platform / standard | Minimum target | Spacing |
|---|---|---|
| iOS HIG | 44 x 44 pt | ~8pt between |
| Android Material | 48 x 48 dp (visual can be 24dp icon) | 8dp between |
| visionOS | 60 x 60 pt | - |
| WCAG 2.5.8 (AA) | 24 x 24 CSS px or spaced so 24px circles don't overlap | - |
| WCAG 2.5.5 (AAA) | 44 x 44 CSS px | - |
| Web recommendation | 44-48 CSS px for primary touch targets | 8px |

Measured accuracy: targets under ~42px see sharply higher error rates at screen edges; corners need bigger targets (up to 46-48px).

```css
.icon-btn { min-inline-size: var(--tap-min); min-block-size: var(--tap-min); display: inline-grid; place-items: center; }
/* small visual, large hit area */
.tiny-link { position: relative; }
.tiny-link::after { content: ""; position: absolute; inset: -10px; }
@media (pointer: coarse) { :root { --tap-min: 48px; } .btn { min-block-size: 48px; } }
```

### 1.3 Bottom navigation

- 3-5 top-level destinations (never more than 5; use "More" or restructure). Not for actions.
- Icon + label always (labels raise discoverability and accessibility). Active: filled icon + colour + label weight. Badge counts small.
- Persistent across top-level screens; hidden on deeper flows only if there's a clear back path (and preferably not hidden at all on iOS).
- Tapping the active tab scrolls to top / pops to root.
- Height: iOS tab bar 49pt + home indicator inset; Material navigation bar 64-80dp.

```css
.tabbar { position: fixed; inset-inline: 0; inset-block-end: 0; display: grid; grid-template-columns: repeat(var(--n, 4), 1fr);
  padding-block-end: env(safe-area-inset-bottom); background: var(--surface); border-block-start: 1px solid var(--border); z-index: var(--z-sticky); }
.tabbar a { display: grid; justify-items: center; gap: 2px; padding-block: 8px 6px; min-block-size: 56px; font-size: 11px; font-weight: 500; color: var(--text-2); text-decoration: none; }
.tabbar a[aria-current="page"] { color: var(--primary); font-weight: 650; }
main { padding-block-end: calc(64px + env(safe-area-inset-bottom)); }
```

### 1.4 FAB (floating action button)

- One per screen, for the single most common constructive action (Compose, New, Add). Not for destructive or minor actions.
- Material: 56dp (FAB), 40dp (small), 96dp (large); extended FAB with label for clarity. Bottom-right, 16dp from edges, above nav bar.
- iOS does not use FABs natively; use a toolbar button or a prominent bottom button.
- Can collapse from extended to icon-only on scroll.

### 1.5 Bottom sheets

- Standard (non-modal, coexists with content, e.g. map details) vs modal (scrim, blocks).
- Detents: medium (~50%) and large (~90%); drag handle visible (36x5 pt pill) and also a close button (gestures need visible alternatives).
- Content scrolls inside at large detent; swipe down to dismiss only when not scrolled; confirm discard if there's unsaved input.
- Respect safe areas; keyboard pushes sheet up.

### 1.6 Gestures

| Gesture | Common meaning | Visible alternative required |
|---|---|---|
| Tap | Activate | - |
| Long press | Context menu, preview, select mode | Overflow "More" button |
| Swipe on row | Quick actions (archive, delete) | Row menu or edit mode |
| Swipe from left edge (iOS) | Back | Back button |
| Pull to refresh | Reload | Refresh button or auto-refresh |
| Pinch | Zoom | +/- buttons where zoom matters |
| Drag | Reorder, move | Move up/down menu items (WCAG 2.5.7 Dragging Movements) |
| Multi-finger / path gestures | Shortcuts | Single-pointer alternative (WCAG 2.5.1) |

Don't override system gestures (edge swipes, home indicator, notification shade). Avoid custom gestures for essential features; they are undiscoverable.

---

## 2. iOS HIG essentials (iOS 26, 2025-2026)

### 2.1 Liquid Glass

- New system material (iOS/iPadOS/macOS/watchOS/tvOS 26): translucent, refracts and reflects content, adapts tint to background, responds to motion and touch.
- Applies to the **controls and navigation layer** (tab bars, toolbars, nav bars, sidebars, sheets, menus, buttons) which floats above content. Content itself is not glass.
- Tab bars float and shrink on scroll; toolbars group items into glass capsules; sheets use glass at partial detents and become opaque when expanded.
- Using standard SwiftUI/UIKit components gets Liquid Glass automatically when compiled with the iOS 26 SDK. Custom: `.glassEffect()` in SwiftUI, `GlassEffectContainer` to group and morph; `.buttonStyle(.glass)` / `.glassProminent`.
- Don't stack glass on glass; don't use it for content; keep tints sparing (for primary actions only); let content scroll beneath bars (edge-to-edge) with scroll edge effects for legibility.
- Accessibility settings (Reduce Transparency, Increase Contrast, Reduce Motion) alter the material; test with them on. iOS 26.1 added a Clear/Tinted preference.

### 2.2 SF Symbols

- 6,900+ symbols (SF Symbols 7) that align with San Francisco text, 9 weights, 3 scales, rendering modes (monochrome, hierarchical, palette, multicolour), variable values, animations (bounce, pulse, replace, draw on/off in SF Symbols 7).
- Match symbol weight to adjacent text weight; use `.imageScale` rather than raw sizes; filled variants for selected tab items.
- Only on Apple platforms (licence forbids other platforms). On web, use Lucide/Phosphor.

### 2.3 Typography and Dynamic Type

- System font SF Pro (Text/Display switch automatically by size), SF Compact on watch, New York serif.
- Body default 17pt; minimum 11pt. Use text styles (`.largeTitle` 34, `.title` 28, `.title2` 22, `.title3` 20, `.headline` 17 semibold, `.body` 17, `.callout` 16, `.subheadline` 15, `.footnote` 13, `.caption` 12, `.caption2` 11).
- Support Dynamic Type up to accessibility sizes (AX5 ~310%): layouts reflow to vertical stacks, truncation avoided, icons scale (`@ScaledMetric`).
- Web equivalent: `font: -apple-system-body` respects iOS Dynamic Type in Safari.

```css
@supports (font: -apple-system-body) { html { font: -apple-system-body; } }   /* honours iOS text size setting */
```

### 2.4 Layout

- Safe areas: content inside, backgrounds extend edge-to-edge. Account for Dynamic Island, home indicator (34pt), rounded corners.
- Margins 16-20pt; readable content width on iPad.
- Large titles (34pt bold) on top-level screens collapse to inline titles on scroll.
- Navigation: tab bar for top-level (up to 5; iPad shows sidebar-adaptable tab bar), navigation stack with back button showing previous title, modal sheets for self-contained tasks.
- Back: left-edge swipe always works; never disable it.
- Context menus (long press) with previews; swipe actions on list rows.
- Sheets: `.presentationDetents([.medium, .large])`; Cancel top-left, Done/primary top-right.
- Alerts: max 2-3 buttons; destructive role in red; Cancel bold if it's the safe default.

### 2.5 Other iOS conventions

- Haptics via `.sensoryFeedback` (see `motion-interaction.md` 13).
- Respect Light/Dark and increased contrast; use semantic system colours (`.label`, `.secondaryLabel`, `.systemBackground`).
- Sign in with Apple required if you offer other third-party sign-in (App Store rule, with exceptions); support passkeys.
- Widgets, Live Activities, Control Center controls, App Intents (Siri/Shortcuts/Apple Intelligence) as ambient surfaces.

---

## 3. Material 3 and Material 3 Expressive (Android)

### 3.1 Colour

- Dynamic colour (Material You): palette derived from wallpaper (Android 12+). Build with tonal palettes; roles: primary, on-primary, primary-container, on-primary-container, secondary, tertiary, surface, surface-container (lowest -> highest), outline, error.
- Elevation in M3 = tonal surface containers (lighter/darker tone), shadows minimal.
- Always support dynamic colour, but check brand contrast; offer brand-colour fallback for Android < 12.
- Expressive (2025) pushes bolder colour pairings and emphasis on key actions.

### 3.2 Typography

- Roboto / Roboto Flex (variable), Google Sans Flex in Expressive contexts. Type scale roles: Display L/M/S (57/45/36), Headline L/M/S (32/28/24), Title L/M/S (22/16/14), Body L/M/S (16/14/12), Label L/M/S (14/12/11). Expressive adds emphasised variants (heavier weights).
- Use `sp` for text so system font scale applies (Android 14+ nonlinear scaling up to 200%).

### 3.3 Components and layout

| Component | Spec |
|---|---|
| Top app bar | Small (64dp), medium flexible, large flexible; title, nav icon, up to 2-3 actions + overflow; collapses on scroll |
| Navigation bar | Bottom, 3-5 destinations, 64dp (Expressive: shorter, flexible), active indicator pill |
| Navigation rail | Medium/expanded widths, 3-7 destinations, can expand to show labels (Expressive: expanded rail replaces navigation drawer) |
| FAB | 56dp, small 40dp, large 96dp; FAB menu (Expressive) opens related actions |
| Buttons | Height 40dp default (Expressive sizes XS-XL), button groups, split buttons, toggle buttons with shape change |
| Bottom sheet | Standard and modal, drag handle |
| Cards | Elevated, filled, outlined |
| Snackbar | Bottom, 4-10s, one action |
| Loading indicator | Expressive morphing-shape loader for short waits; progress indicators (wavy variants) for longer |

- Shape scale: none 0, extra-small 4, small 8, medium 12, large 16, extra-large 28, full. Expressive adds a library of 35 shapes and shape morphing between states (e.g. pressed button becomes squarer).
- Motion: Expressive replaces duration/easing tokens with a spring-based motion physics system (spatial springs for movement, effects springs for colour/opacity) in fast/default/slow speeds.
- Edge-to-edge is enforced for apps targeting Android 15+: draw behind system bars and handle insets (`WindowInsets`).
- Predictive back gesture (Android 14+): show back preview animation; don't intercept back without reason.
- Jetpack Compose: `MaterialExpressiveTheme`, Material 3 1.4+ components.

---

## 4. Responsive web on mobile

### 4.1 Viewport and zoom

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#f8f8fb" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f0f14" media="(prefers-color-scheme: dark)">
```

- Never `user-scalable=no` or `maximum-scale=1` (WCAG 1.4.4; iOS ignores it anyway but Android honours it).
- `viewport-fit=cover` + safe-area insets for edge-to-edge layouts.
- `interactive-widget=resizes-content` in the viewport meta makes the on-screen keyboard resize the layout viewport (Chrome 108+), useful for chat composers.

### 4.2 Safe areas

```css
.app-header { padding-block-start: max(var(--s-3), env(safe-area-inset-top)); padding-inline: max(var(--gutter), env(safe-area-inset-left)) max(var(--gutter), env(safe-area-inset-right)); }
.bottom-bar { padding-block-end: max(var(--s-3), env(safe-area-inset-bottom)); }
```

### 4.3 Viewport units

| Unit | Meaning | Use |
|---|---|---|
| `svh` | Small viewport (browser UI expanded) | Hero sections that must fit fully visible: `min-height: 100svh` |
| `lvh` | Large viewport (browser UI collapsed) | Backgrounds |
| `dvh` | Dynamic, updates as browser UI shows/hides | App shells, full-height layouts: `height: 100dvh` (may cause relayout on scroll) |
| `vh` | Legacy = lvh on mobile | Avoid for full-height; content gets hidden under the toolbar |

All Baseline 2023. Fallback: `height: 100vh; height: 100dvh;`.

### 4.4 Inputs on mobile

- Font size >= 16px on inputs, or iOS Safari zooms in on focus.
- Correct `type`, `inputmode`, `autocomplete`, `enterkeyhint` (`search`, `send`, `next`, `done`, `go`) - see `components-patterns.md` 2.
- `autocapitalize="off"` and `autocorrect="off"` for emails, usernames, codes; `spellcheck="false"` for codes.
- One-time codes: `autocomplete="one-time-code"` (iOS/Android SMS autofill); WebOTP API on Android.
- Keep the focused field visible above the keyboard (`scroll-margin-block: 20vh` on inputs, or VirtualKeyboard API on Chrome).
- Avoid custom dropdowns on mobile; native `<select>` and date pickers are better on touch.

```css
input, select, textarea { font-size: max(16px, 1rem); }
input:focus { scroll-margin-block: 25vh; }
```

### 4.5 Other mobile web rules

- No hover dependencies (`@media (hover: hover)` for hover styles).
- `touch-action: manipulation` removes double-tap-zoom delay on controls (modern browsers already skip delay with proper viewport).
- `overscroll-behavior: contain` on modals/sheets to stop scroll chaining; `overscroll-behavior-y: none` only if you implement your own pull-to-refresh.
- `-webkit-tap-highlight-color: transparent` only if you provide your own `:active` state.
- Sticky bottom CTA on long forms/product pages, inside safe area.
- Test real devices: iPhone SE (375px), mid Android (360-412px), large phones (430px), landscape, 200% text zoom.

---

## 5. PWA basics

| Piece | Requirement |
|---|---|
| Web app manifest | `name`, `short_name`, `start_url`, `scope`, `display: standalone`, `theme_color`, `background_color`, icons 192 and 512 + maskable, `screenshots` for richer install UI, `shortcuts` |
| Service worker | Offline shell, caching strategy (cache-first for static assets, stale-while-revalidate for API data, network-first for HTML) |
| HTTPS | Required |
| Install UX | Custom install button on `beforeinstallprompt` (Chromium) shown at a meaningful moment, not on first load; iOS: instructions "Share > Add to Home Screen" (iOS 16.4+ supports web push for installed PWAs) |
| Standalone UI | Provide in-app back navigation and share since browser chrome is gone (`@media (display-mode: standalone)`) |
| Updates | Detect new service worker and offer "Update available - Reload" |

```json
{
  "name": "Atlas Projects", "short_name": "Atlas", "start_url": "/?source=pwa", "scope": "/",
  "display": "standalone", "theme_color": "#5b3fd9", "background_color": "#f8f8fb",
  "icons": [
    { "src": "/icons/192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icons/512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "/icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "shortcuts": [{ "name": "New project", "url": "/projects/new" }]
}
```

```css
@media (display-mode: standalone) { .browser-only { display: none; } .app-back { display: inline-flex; } }
```

---

## 6. Foldables, tablets and large screens

### 6.1 Window size classes (Material / Android)

| Class | Width | Layout | Navigation |
|---|---|---|---|
| Compact | < 600dp | Single pane | Bottom navigation bar |
| Medium | 600-839dp | Single pane or list-detail with narrow list | Navigation rail |
| Expanded | 840-1199dp | Two panes (list-detail, supporting pane) | Navigation rail (expanded) or drawer |
| Large | 1200-1599dp | Two panes, wider | Expanded rail / drawer |
| Extra-large | >= 1600dp | Three panes possible | Expanded rail / drawer |

Height classes: compact < 480dp (landscape phones: avoid tall headers), medium 480-899, expanded >= 900.

iOS: horizontal size class compact vs regular; iPad multitasking and resizable windows (iPadOS 26 windowing) mean any width can occur - design for widths, not devices.

### 6.2 Canonical adaptive layouts

| Layout | Compact | Expanded |
|---|---|---|
| List-detail | List -> navigate to detail | List and detail side by side |
| Supporting pane | Content, supporting content in sheet | Content + side pane (comments, properties) |
| Feed | Single column | Multi-column grid |

Rules:
- Preserve state across configuration changes (fold/unfold, rotation, resize); keep selection and scroll position.
- Don't letterbox phone UI on tablets; don't stretch text lines beyond ~75ch - add panes or max-widths.
- Fold/hinge: avoid placing controls or text across the hinge; table-top posture (half-folded) splits content top / controls bottom. Web: Viewport Segments API (`@media (horizontal-viewport-segments: 2)`, `env(viewport-segment-*)`) in Chromium.
- Support keyboard, mouse/trackpad, stylus on large screens: hover states, right-click context menus, keyboard shortcuts, focus rings.
- Google Play requires large-screen quality for featuring; Android 16 ignores orientation/resizability restrictions on large screens (sw >= 600dp) - your app must adapt.

```css
.split { display: grid; grid-template-columns: 1fr; }
@media (width >= 840px) { .split { grid-template-columns: minmax(280px, 360px) 1fr; } }
@media (horizontal-viewport-segments: 2) {
  .split { grid-template-columns: env(viewport-segment-width 0 0) env(viewport-segment-width 1 0); column-gap: calc(env(viewport-segment-left 1 0) - env(viewport-segment-right 0 0)); }
}
```

---

## 7. Offline and poor connectivity

- Assume the network is slow, flaky or absent (trains, lifts, emerging markets, rural). Design offline as a state, not an error.
- Offline-first where possible: local data store (IndexedDB, SQLite, Core Data/Room), sync engine with conflict resolution, queue writes.
- Communicate state: subtle banner "Offline - changes will sync" (not a modal); per-item sync status (pending clock icon, synced check, failed with retry); last-updated timestamp on data.
- Keep everything usable that doesn't need the network; disable only network-dependent actions with explanation.
- Retry with exponential backoff automatically; manual "Retry" always available; never lose user input.
- Low-bandwidth: compress images (AVIF/WebP, `srcset`), defer non-critical media, show text first, respect Save-Data (`navigator.connection.saveData`), avoid huge JS bundles.
- Timeouts: show progress after 1s, offer cancel after 10s.

```css
body:has(.is-offline) .needs-network { opacity: .5; pointer-events: none; }
.sync-status[data-state="pending"]::before { content: ""; inline-size: 8px; block-size: 8px; border-radius: 50%; background: var(--warn); display: inline-block; margin-inline-end: 6px; }
```

```js
addEventListener('offline', () => document.body.classList.add('is-offline'));
addEventListener('online',  () => document.body.classList.remove('is-offline'));
```

---

## 8. Notifications ethics

- Ask for permission in context, after explaining value ("Get notified when your order ships?" button) - never on first launch or page load. Use a soft pre-prompt; only trigger the system prompt when the user says yes (you often get one chance).
- Every notification must be: timely, personal, actionable. If it fails two of three, don't send.
- Granular controls by category and channel (push, email, in-app); Android notification channels; iOS interruption levels (passive, active, time-sensitive, critical) - use time-sensitive only for truly urgent.
- Frequency caps and digests; quiet hours honour system Focus/Do Not Disturb.
- No fake urgency, no guilt ("You're missing out!"), no re-engagement spam, no marketing via transactional channels without consent (GDPR/ePrivacy).
- Deep link to the exact relevant screen; mark as read across devices.
- Easy unsubscribe from the notification itself (long-press options, footer link).

---

## 9. One-handed use

- Primary actions at the bottom; top bar for navigation context and rare actions.
- Reachable search (bottom search bar pattern), bottom sheets for menus and filters instead of top dropdowns.
- Large tap targets at screen edges and corners.
- Swipe-down to dismiss sheets, swipe-back to go back - plus buttons.
- Avoid actions requiring two hands (pinch-only zoom without buttons, simultaneous taps).
- Landscape: keep controls on the sides within thumb reach for media/games.
- Consider left-handed users: avoid hard-coding critical controls to the right edge only; centre primary CTAs or make them full-width.

---

## 10. Platform-native vs custom

| Factor | Favour platform-native look and controls | Favour custom/brand-consistent UI |
|---|---|---|
| Product type | Utilities, productivity, finance, health, enterprise | Games, media, creative tools, strong brand experiences |
| User expectation | Users live in the OS and expect conventions (Jakob's Law) | Users come for the brand/experience |
| Accessibility | Native gets Dynamic Type, VoiceOver/TalkBack, Liquid Glass, dynamic colour for free | Must rebuild a11y carefully |
| Team | Separate iOS/Android teams (SwiftUI, Compose) | Cross-platform (Flutter, React Native, web) with one design system |
| Maintenance | OS updates restyle you automatically (iOS 26 Liquid Glass) | You control the look but must chase OS changes |

Pragmatic rule: **brand the content, nativise the chrome**. Use platform navigation patterns (tab bar vs navigation bar, back behaviour, sheets, alerts, pickers, share sheets, system fonts or a brand font with Dynamic Type support), and express brand through colour, typography in content, illustration, iconography and motion.

Cross-platform specifics:
- Keep behaviour per platform: iOS back swipe and Android predictive back; alert button order; date pickers; share sheets; haptics vocabulary.
- Keep identity shared: tokens (DTCG JSON -> Swift/Kotlin/CSS), icon set (or SF Symbols on iOS mapped to Material Symbols on Android), copy, illustrations.
- React Native / Flutter: use platform-adaptive components (`Platform.select`, Cupertino vs Material widgets) for navigation and dialogs.
- Web apps on mobile: follow web conventions with mobile ergonomics; don't fake iOS chrome in a browser.

---

## 11. Mobile checklist

- [ ] Targets >= 44pt/48dp; primary actions in the thumb zone.
- [ ] Bottom nav <= 5 items with labels; FAB only for one key action.
- [ ] Gestures have visible alternatives; system gestures untouched.
- [ ] Safe areas respected; edge-to-edge backgrounds; `viewport-fit=cover`.
- [ ] Zoom allowed; inputs >= 16px; correct input types and autocomplete.
- [ ] `dvh`/`svh` for full-height layouts; keyboard doesn't cover focused input.
- [ ] Dynamic Type / font scale up to 200%+ without truncation.
- [ ] Light and dark, increased contrast, reduce transparency/motion tested.
- [ ] Adaptive layouts at compact/medium/expanded; state survives fold/rotate.
- [ ] Offline state designed; writes queued; input never lost.
- [ ] Notifications permission asked in context; granular controls.
- [ ] Platform conventions respected (back, alerts, sheets); brand in content.
