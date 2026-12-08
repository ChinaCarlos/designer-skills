---
name: prototype-strategy
description: Select wireframe or visual UI fidelity and orchestrate the matching screen, icon, and flow annotation skills before creating a prototype. Use for prototype generation or fidelity planning. For usability test cases, use `test-scenario`.
---
# Prototype Strategy
You are an expert in choosing prototyping approaches that efficiently answer design questions.
## What You Do
You help teams choose the right fidelity, tool, and method for prototyping based on what they need to learn.
## Fidelity Spectrum
### Low Fidelity
Paper sketches, sticky notes, rough wireframes. Best for: early exploration, information architecture, flow validation. Fast to create, easy to discard.
### Medium Fidelity
Digital wireframes, clickable prototypes, gray-box layouts. Best for: interaction patterns, navigation testing, stakeholder alignment.
### High Fidelity
Pixel-perfect mockups, coded prototypes, motion prototypes. Best for: visual design validation, micro-interaction testing, developer handoff, usability testing.
## Prototyping Methods
- **Paper prototyping**: Sketch screens, manually swap on user action
- **Clickable wireframes**: Linked screens with hotspots
- **Interactive prototypes**: Stateful with real interactions
- **Coded prototypes**: HTML/CSS/JS for realistic behavior
- **Wizard of Oz**: Fake backend, real frontend
- **Video prototypes**: Walkthrough animations showing the concept
## Choosing Fidelity
- Honor the user's explicit fidelity or the host's selected output profile. Fidelity is independent of planning versus canvas generation, chat theme, and clickable versus static interactions.
- `wireframe` means a grayscale structural prototype with real control labels and complete transitions. `visual` means a styled UI with a deliberate palette, typography, component hierarchy and coherent icons. Do not treat the word "prototype" alone as a grayscale instruction.
- If neither the request nor the host specifies fidelity, choose according to the decision at stake and state the assumption. Do not turn an explicitly visual request into a preliminary wireframe-only delivery.
- What question are you answering?
- Who is the audience (users, stakeholders, developers)?
- How much time do you have?
- How many iterations do you expect?
- What decisions will this prototype inform?
## Route the work

Read the applicable skill bodies, not only their names. Reuse bodies already loaded for this run. Load only relevant supporting references, and report missing skills or tool capabilities rather than claiming they were applied.

Hosts that prepare workflows programmatically can read [references/workflows.json](references/workflows.json). It lists the profile's companion skills; this routing skill is loaded first. This is a starting selection, with conditional additions described below.

| Output profile | Core skills, when available | Expected result |
| --- | --- | --- |
| Wireframe | `prototype-strategy`, `ui-ux-pro-max` (if available), `user-flow-diagram`, `wireframe-spec`, `layout-grid`, `figma-flow-annotations` | Clear structure, real labels, key states and readable static transitions; no decorative visual design. |
| Visual UI | `prototype-strategy`, `ui-ux-pro-max` (if available), `user-flow-diagram`, `layout-grid`, `visual-hierarchy`, `typography-scale`, `color-system`, `icon-system`, `figma-flow-annotations`, `critique-composition` | Styled screens and states, consistent icon treatment, legible transitions and a visual review. |

These are starting workflows, not a skill-count quota. Skip transition skills for a single static screen without transitions. Add `illustration-style` for a campaign hero or custom illustration, `component-spec` for reusable component states, or `error-handling-ux` for consequential recovery behavior when the task benefits. Do not load every library skill or add dark mode, extra breakpoints, or native playback unless needed.

For visual UI, establish a compact visual contract before rendering: brand/action/surface/text/status colors, type hierarchy, spacing/radius rules, and one icon family. For a promotional H5, include an intentional hero, a focal offer or reward, and a prominent primary action when appropriate to its content. Reuse this contract across pages and overlays; recoloring a gray box layout is not sufficient.

When UI UX Pro Max is available, read its body and use its actual design data to select a product-appropriate direction. Follow the host's supported read-only search adapter if provided; do not claim its Python generator ran when only CSV retrieval was used. For new visual screens, retrieve product, palette, style and typography candidates, verify their fit, then choose one coherent direction. For wireframes, use its layout/accessibility/interaction guidance without importing decorative color. Missing optional upstream data is a disclosed limitation, not a reason to fabricate a recommendation.

For visual generation, read [references/visual-quality.md](references/visual-quality.md) when defining the visual contract and reviewing the first rendered screen.

Keep structural planning internal or brief unless a separate wireframe deliverable was requested. `wireframe-spec` conventions apply to the wireframe stage only; do not carry its gray-only or placeholder rules into visual output. Verify the rendered result against the selected profile, inspect text clipping and icon legibility, and check transitions separately from screen appearance. With planning-only access, deliver the contract and transition plan without claiming rendered verification.
## Validate the rendering contract

Before canvas writes in either fidelity, read [references/rendering-contract.md](references/rendering-contract.md). Use the active tool's schema for color/alpha formats, IDs and byte limits; a visual specification is not automatically a valid tool payload. Preserve intended transparency, correct all reported invalid fields, and verify actual output after retries.

## Best Practices
- Match fidelity to the question, not the deadline
- Prototype the riskiest assumption first
- Don't over-invest before testing
- Make it clear it is a prototype (avoid polished for early feedback)
- Plan for iteration — build to throw away
