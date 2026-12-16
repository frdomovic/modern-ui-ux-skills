# Critique rubric: scored, repeatable design reviews

Use this for "review / critique / what's wrong with this UI". It produces a score that can be compared between
rounds, a ranked list of problems, and a check from several kinds of user. Pair with `review-checklist.md`
(technical pass) and `anti-ai-slop.md` (generic-look pass).

## 1. Heuristic score (0-4 each, 40 total)

Score each of Nielsen's 10 heuristics. A **4 means genuinely excellent**, not "nothing obviously broken".

| # | Heuristic | 0 | 2 | 4 |
|---|---|---|---|---|
| 1 | Visibility of system status | User can't tell what's happening | Status for main actions only | Every action acknowledged within 100ms; long work shows progress |
| 2 | Match with the real world | Internal jargon, system terms | Mostly plain, some jargon | The users' own words and mental models throughout |
| 3 | User control and freedom | Traps, no undo, no cancel | Cancel exists, undo rare | Undo for destructive actions, Esc closes, easy exits everywhere |
| 4 | Consistency and standards | Same thing looks/works differently | Minor drift | One pattern per job, platform conventions respected |
| 5 | Error prevention | Easy to make costly mistakes | Validation after submit | Constraints, smart defaults, confirmation only where irreversible |
| 6 | Recognition over recall | Must remember info between screens | Some carry-over | Everything needed is visible or one step away |
| 7 | Flexibility and efficiency | One slow path only | Some shortcuts | Keyboard paths, bulk actions, remembered preferences for experts |
| 8 | Aesthetic and minimalist design | Noise competes with content | Some clutter | Every element earns its place; clear single focus |
| 9 | Error recognition and recovery | Codes, blame, dead ends | Generic messages | Says what went wrong, why, and the fix; input preserved |
| 10 | Help and documentation | None | Separate docs only | Contextual help where questions arise, searchable |

Bands: **36-40** excellent, **28-35** good, **20-27** needs work, **< 20** rework.

## 2. Cognitive load check (8 items)

Mark each pass/fail:

1. **Single focus**: one primary job per screen.
2. **Chunking**: groups of <= 4 items.
3. **Grouping**: related things are visually grouped (proximity, common region).
4. **Hierarchy**: one primary element, 2-3 secondary, the rest muted.
5. **One thing at a time**: no simultaneous tasks demanded.
6. **Minimal choices**: <= 4 visible options at a decision point; the rest disclosed.
7. **Working memory**: nothing must be remembered from a previous screen.
8. **Progressive disclosure**: advanced options hidden until needed.

0-1 fails = low load, 2-3 = moderate, 4+ = high (fix before anything cosmetic).
Items held in mind at once: <= 4 fine, 5-7 borderline, 8+ overloaded.

Common violations to name explicitly: wall of options, memory bridge (copy this code from the other tab),
hidden navigation, jargon barrier, visual noise floor, inconsistent pattern, multi-task demand, context switch.

## 3. Persona walkthroughs

Run the 2-3 most relevant for the interface. If `PRODUCT.md` describes real users, derive personas from it instead.

| Persona | Test | Red flags |
|---|---|---|
| **Power user** (impatient, keyboard-first) | Core task in < 60s without the mouse | No shortcuts, Esc doesn't close, confirmation on every action, slow animations |
| **First-timer** | Knows the first action within 5s | Empty screen with no guidance, jargon, three equal CTAs |
| **Assistive-tech user** (screen reader, keyboard, 200% zoom) | Complete the core task with keyboard and screen reader only | Unlabelled icons, focus lost after modal, contrast < 4.5:1, layout breaks at 200% |
| **Stress tester** | Long names, empty data, 10k rows, slow network, double clicks, back button | Overflow, layout shift, duplicate submissions, lost input |
| **Mobile, one hand** | Core task on a 375px screen, thumb only, flaky 3G | Targets < 44px, actions at the top, hover-only affordances, state lost on refresh |

| Interface | Personas |
|---|---|
| Landing / marketing | First-timer, mobile, assistive-tech |
| Dashboard / tool | Power user, stress tester, assistive-tech |
| Form / checkout / onboarding | First-timer, mobile, stress tester |
| Docs / content | First-timer, assistive-tech, mobile |

## 4. Severity

| Level | Meaning | Example |
|---|---|---|
| **P0** blocking | Task can't be completed, or legal/a11y failure | Submit button unreachable by keyboard |
| **P1** major | Task completed with significant friction or error risk | No undo on delete |
| **P2** minor | Noticeable, workaround is obvious | Inconsistent button labels |
| **P3** polish | Taste and finish | Straggler word in a heading |

## 5. Report format

```markdown
## Critique: <screen>
Mode: Operate · Score: 27/40 (needs work) · Cognitive load: moderate (3 fails) · Generic-look tells: 2

### What works (keep)
- ...

### Problems (ranked)
1. [P0] <problem> - <who it hurts, evidence> → <specific fix>
2. [P1] ...

### Persona notes
- Power user: ...
- Mobile: ...

### Next step
The one change with the biggest effect.
```

Rules: lead with what works; every problem has evidence and a concrete fix; no more than ~10 items; rescore
after fixing so progress is visible.
