---
name: design-reference-intake
description: Read supplied app standards, Figma components and reference screens to identify reusable visual rules and scope-specific exceptions. Use when references exist; do not fabricate a brand system from a single screenshot.
metadata:
  studio-stages: "plan, visual"
  studio-keywords: "品牌规范, 参考稿, design reference"
---
# Design Reference Intake

Turn supplied design evidence into a compact, reusable contract before creating new UI. Start with explicitly supplied standards and designated reference nodes; inspect only relevant surrounding content.

## Keep evidence separate from inference

For each useful finding, retain its source (document section, Figma node/component/variable, or image) and scope. Distinguish:
- Explicit rules: documented brand tokens, platform decisions or named components.
- Repeated observations: typography, spacing, density and shapes recurring across supplied screens.
- Local exceptions: a special state, feature, experiment or campaign treatment.
- Proposals: choices needed to fill gaps in the reference material.

A screenshot demonstrates appearance, not actual tokens, Auto Layout, component bindings or behavior. Inspect editable nodes when available. Do not infer a universal spacing scale from one gap, or mix unrelated app versions into a single system. If sources conflict, prefer the user's designated current standard and identify the conflict.

Compare labeled tokens with actual swatch fills and component values. Keep a conflict table when the hex label, paint or examples disagree; do not silently convert the nearest color into a canonical token. Prefer a more recent, explicitly scoped component specification for that component, without overwriting older general rules elsewhere. Distinguish a documentation-board scale from the actual mobile viewport. A 1920px-wide guideline board is not an app-screen size. Record native measurements and text wrapping at the target viewport.

## Inspect the parts needed by this task

Read relevant screen geometry, text styles and available fonts, color variables/modes, component instances and state variants. Crop or inspect reference regions at readable scale. For many screens, group by platform/version and repeated module; sample representative screens rather than loading all images at once.

Record the main composition, density, type roles, semantic color roles, spacing/radius choices, icon/asset language, component slots and important states. Preserve verified component/variable identifiers for reuse, but do not invent identifiers or copy irrelevant decorative elements.

For a design-quality deliverable, record which visual assets materially define the product: portraits, mascot, badges, room backgrounds and custom fonts. Inspect available originals and reuse within the authorized artifact using supported tools. A flat color palette plus placeholder circles does not reproduce an asset-rich product. If the assets or licensed font cannot be accessed, explicitly label the substitution and scope the preview accordingly.

## Handoff to generation

When provided by Studio, use inspect_design_styles on the bound source to identify repeated values. A common color is only a candidate. Compare its role in a heading, selected item and disabled control before choosing a token. Check live text runs if the selected layers contain multiple weights. A saved source supplies a snapshot only. Do not query the canvas in a saved-only task. A new empty project has no canvas evidence to inspect.

Stage a small layer of confirmed values with update_design_contract. Use source reference for measured node values. Mark screenshot estimates and inferred substitutions separately. Keep unobserved states at the existing project value or a consistent fallback. When the host lacks these tools, pass the same evidence and uncertainty to the next step in context.

Provide the small subset of rules and assets needed for the requested screen, with explicit exceptions and missing evidence. Existing native components/styles should be reused when the active bridge supports them; otherwise report the limitation and reproduce the verified structure with editable nodes. An empty file does not require a published component library before any useful design can begin.

Do not persist a new company-wide skill merely because reference material was read. Distill a reusable brand/app skill when the user asks, retaining evidence and confidence instead of asserting guessed values as facts.
