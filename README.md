# Modern UI/UX Skills

A Claude Code skill that runs a modern (2026/2027) UI/UX design process whenever you ask Claude to design, build, restyle or review an interface.

It packages the **30 Laws of UX**, the **7 fundamental UX principles (2026)**, **WCAG 2.2 AA and the European Accessibility Act**, **agentic-AI UX patterns**, **2026-2027 visual trends**, **anti-"AI slop" rules with a source scanner**, **named design moves** for vague requests (bolder, quieter, distill, polish, harden...), a **scored critique rubric**, a set of **OKLCH design tokens** and **10 production-grade HTML reference designs** into one skill. Claude follows it the way a senior product designer would.

![Laws of UX visual explainer](skills/modern-ui-ux/images/laws-of-ux-visual.png)

## Install

### Option A: Claude Code plugin marketplace

```text
/plugin marketplace add frdomovic/modern-ui-ux-skills
/plugin install modern-ui-ux@modern-ui-ux-skills
```

### Option B: personal skill (symlink, updates with `git pull`)

```bash
git clone https://github.com/frdomovic/modern-ui-ux-skills.git
cd modern-ui-ux-skills
./install.sh --always
```

- `./install.sh` symlinks the skill into `~/.claude/skills/modern-ui-ux`.
- `--always` also adds a short rule to `~/.claude/CLAUDE.md` so Claude loads the skill for **every** design or UI task, not only when the description matches.
- Other flags: `--copy` copies instead of symlinking, and `--uninstall` removes the skill and the rule.

Start a new Claude Code session and run `/skills` to confirm it's loaded. To install for a single project, copy `skills/modern-ui-ux` into `<project>/.claude/skills/`.

## What Claude does with it

1. **Frame**: identifies the user, the context and the screen's one primary job, and respects any existing design system.
2. **Structure before style**: sets the hierarchy, chunking and the single primary action (Hick, Pareto, Proximity).
3. **Pick a direction**: chooses an intentional aesthetic instead of the generic "AI default" look.
4. **Build on tokens**: uses semantic colour, type and spacing tokens, with no magic numbers.
5. **Design every state**: hover, focus, active, disabled, loading, empty, error, success and offline.
6. **Accessibility while building**: contrast, keyboard, focus, 44 px targets, reduced motion.
7. **Motion with purpose**: 100-400 ms, ease-out, respects `prefers-reduced-motion`.
8. **Self-review**: checks the result against the pre-ship checklist at 375 px and 1440 px, in light and dark.

## Contents

```
skills/modern-ui-ux/
├── SKILL.md                      # entry point: workflow, non-negotiables, anti-patterns
├── references/
│   ├── laws-of-ux.md             # all 30 laws: apply-it rules, violations, snippets
│   ├── principles-2026.md        # 7 principles + Nielsen heuristics + AI/multimodal
│   ├── visual-foundations.md     # colour (OKLCH), type, spacing, grids, tokens (DTCG)
│   ├── components-patterns.md    # 30+ components: anatomy, states, a11y, code
│   ├── motion-interaction.md     # durations, easing, View Transitions, scroll-driven
│   ├── accessibility.md          # WCAG 2.2 AA, EAA, ADA, ARIA patterns, testing
│   ├── ai-agent-ux.md            # chat, copilots, agentic patterns, generative UI
│   ├── trends-2026-2027.md       # 24 trends: when to use, when not, CSS recipes
│   ├── mobile-platforms.md       # touch, iOS 26 / Liquid Glass, Material 3 Expressive
│   ├── review-checklist.md       # pre-ship checklist + critique template
│   ├── anti-ai-slop.md           # generic-AI design tells, fixes, the Craft floor
│   ├── design-context.md         # surface modes, PRODUCT.md / DESIGN.md, refine vs redesign
│   ├── design-commands.md        # "make it pop" -> bolder, quieter, distill, polish, harden...
│   └── critique-rubric.md        # heuristics /40, cognitive load, personas, P0-P3
├── assets/tokens.css             # drop-in tokens: OKLCH, fluid type, dark mode, motion
├── examples/                     # 10 self-contained HTML reference designs
├── images/                       # screenshots of every example (light, dark, mobile)
└── scripts/
    ├── contrast.py               # WCAG contrast checker (hex / rgb / oklch)
    ├── slop_check.py             # scan source for generic-AI design tells
    └── screenshot.sh             # regenerate screenshots with headless Chrome
```

## Reference designs

Open `skills/modern-ui-ux/examples/index.html` in a browser. Every page supports `?theme=dark`.

| | |
|---|---|
| **SaaS dashboard**: app shell, KPIs, chart, table with bulk actions, loading and empty states ![](skills/modern-ui-ux/images/saas-dashboard.png) | **AI agent workspace**: intent preview, autonomy dial, activity log with undo, confidence ![](skills/modern-ui-ux/images/ai-agent-workspace-dark.png) |
| **Landing page**: editorial, type-first, bento grid, pricing ![](skills/modern-ui-ux/images/landing-page.png) | **Forms and validation**: stepper, inline validation, passkeys, error summary ![](skills/modern-ui-ux/images/forms-and-validation.png) |
| **Mobile app**: thumb zone, tab bar, bottom sheet ![](skills/modern-ui-ux/images/mobile-app.png) | **Components showcase**: tokens with live contrast, every component state ![](skills/modern-ui-ux/images/components-showcase.png) |
| **Glass / spatial**: Liquid Glass done accessibly ![](skills/modern-ui-ux/images/glass-spatial.png) | **Do / Don't**: 14 live side-by-side comparisons ![](skills/modern-ui-ux/images/do-dont.png) |

## Tools

```bash
python3 skills/modern-ui-ux/scripts/contrast.py "oklch(53% 0.016 262)" "#ffffff"
python3 skills/modern-ui-ux/scripts/slop_check.py src/   # generic-look tells (exit 2 = findings)
./skills/modern-ui-ux/scripts/screenshot.sh            # all pages
./skills/modern-ui-ux/scripts/screenshot.sh landing-page
```

## Sources

- [Laws of UX](https://lawsofux.com/), Jon Yablonski
- [7 fundamental UX design principles (2026)](https://www.uxdesigninstitute.com/blog/ux-design-principles-2026/), UX Design Institute
- [Designing for agentic AI: practical UX patterns](https://smashingmagazine.com/2026/02/designing-agentic-ai-practical-ux-patterns/), Smashing Magazine
- [18 UI design trends for 2026](https://trends.daisyui.com/ui-design-trends-2026/), daisyUI
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/), W3C
- Trend roundups from UXPin, Tubik, Mockflow and Fireart (linked in `references/trends-2026-2027.md`)

The reference designs use fictional brands. Verify legal deadlines (ADA, EAA, EU AI Act) against primary sources before relying on them for compliance.

## License

MIT
