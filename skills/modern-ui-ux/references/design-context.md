# Design context: surface modes, project files, refine vs redesign

Good output starts from context, not from a style. This file covers the three decisions to make before
touching pixels: which **mode** the surface is in, what the project already **knows about itself**, and whether
the task is a **refinement** or a **redesign**.

## 1. Surface modes

Choose the mode from the *surface* in front of you, not from the product. One product has several modes: a
SaaS has a Persuade landing page, an Operate dashboard and a Read docs site.

| Mode | Surfaces | What the user is doing | Where ambition goes |
|---|---|---|---|
| **Persuade** | Landing, marketing, pricing, launch pages | Deciding whether to act | Bold, committed art direction; real imagery and real proof; one clear call to action |
| **Operate** | Apps, dashboards, admin, tools, settings | Getting work done repeatedly | Precision and restraint: scanability, density, consistency, keyboard paths, the real usage scene |
| **Read** | Docs, articles, help, changelogs | Understanding | Structure for comprehension: measure, hierarchy, navigation, code and table styling |
| **Experience** | Portfolios, galleries, showcases, games | Enjoying the work itself | The content leads; chrome recedes; motion and layout can be expressive |

Persuade and Experience get full commitment to a look. Operate and Read show their quality through restraint:
a perfect table beats a gradient.

## 2. Project context files

Two short markdown files in the project root keep every future design task consistent. Commit both.

### PRODUCT.md: who and why (rarely changes)

```markdown
# Product
## Users            - who they are, their context (device, environment, urgency), expertise
## Purpose          - the job the product does; the one outcome that matters
## Voice            - 3-5 adjectives plus words we use and words we never use
## Accessibility    - target level (WCAG 2.2 AA minimum), known user needs
## Platform         - web | ios | android | adaptive; supported sizes
## Brand commitments - non-negotiables (logo use, colours, claims we may and may not make)
## Anti-references  - looks we explicitly don't want
```

### DESIGN.md: the visual system (generated from code, then curated)

```markdown
# Design system
## Colour   - tokens with roles (bg, surface, text, text-2, primary, border, status), light + dark
## Type     - families, scale, weights, tracking, line heights
## Space    - scale and density rules
## Shape    - radii, borders, shadows (elevation declared once)
## Motion   - durations, easings, the one signature moment
## Components - inventory, variants, where each is used
```

When a `DESIGN.md` exists, anything outside it (a new font, a raw hex, an off-scale radius or font size) is a
finding. Either use the system or extend the system on purpose.

### Bootstrapping

- **No PRODUCT.md**: read the code, README and existing copy first; ask only what you can't infer (audience,
  purpose, hard constraints), then write it. Don't interrogate the user for things the repo already says.
- **No DESIGN.md**: extract it from the existing CSS/tokens/components (`document` in `design-commands.md`).
  A missing DESIGN.md does **not** mean the project is a blank slate.
- **Small refinement with no context files**: proceed on the existing code, and offer to write the files after.

## 3. Refine vs redesign

| | Refine (polish, fix, extend) | Redesign (new look) |
|---|---|---|
| Identity | Preserve the incumbent look, copy and behaviour | The old look becomes an anti-reference |
| Copy | Keep; ask before rewriting factual copy or adding claims | Rewrite freely within PRODUCT.md |
| DESIGN.md | Extend | Replace |
| Failure mode | Quietly restyling things nobody asked to change | Splitting the difference: polishing the look you were asked to discard |

## 4. Rules of engagement

- **The brief wins.** Pinned fonts, palettes or aesthetics override any warning in `anti-ai-slop.md`.
- **Finish the job.** Don't hand back half-done work with hedges; batch the fixes and verify.
- **Verify rendered output** at the sizes you ship (375px, 768px, 1440px), light and dark, before calling it done.
  Screenshots beat reading CSS.
- **Use supplied truth.** Numbers, testimonials, customer logos and feature claims come from the user or the
  repo. Illustrative values are labelled as examples.
- **Plan before big builds.** For a new surface: write a short plan (mode, primary job, hierarchy, direction,
  2-3 anti-references, the one signature moment), then build. See `shape` in `design-commands.md`.
