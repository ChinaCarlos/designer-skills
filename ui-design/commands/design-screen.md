---
description: Design a complete screen layout from a description or requirements.
argument-hint: "[screen description, e.g., 'user profile settings page' or 'e-commerce product listing']"
---
# /design-screen
Design a complete screen layout from a description.
## Steps
Honor explicit fidelity first. For a grayscale wireframe request, use `prototype-strategy` and `wireframe-spec` instead of applying the full visual workflow below. Calling a visual prototype a prototype does not make it grayscale.

1. **Structure** — Define layout grid using `layout-grid` skill.
2. **Hierarchy** — Establish visual priority using `visual-hierarchy` skill.
3. **Typography** — Apply type styles using `typography-scale` skill.
4. **Color** — Apply color system using `color-system` skill.
5. **Spacing** — Apply consistent spacing using `spacing-system` skill.
6. **Icons** — Apply a consistent icon family using `icon-system` when needed; use `illustration-style` for a campaign hero when appropriate.
7. **Responsive** — Define required breakpoint behavior using `responsive-design`; do not add unrequested device variants.
8. **Dark mode** — Use `dark-mode-design` when dark mode is part of the scope.
9. **Review** — Inspect the rendered composition using `critique-composition`. For multi-screen Figma deliverables, apply `figma-flow-annotations` and its routing reference.
## Output
Complete screen specification with layout, hierarchy, typography, color, spacing, responsive behavior, and dark mode.
Consider following up with `/responsive-audit` to verify the design.
