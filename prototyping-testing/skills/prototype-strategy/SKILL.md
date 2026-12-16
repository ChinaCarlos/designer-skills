---
name: prototype-strategy
description: Route UI and prototype tasks by fidelity, scope and stage; select only the methods needed for the next design decision. Use before creating or revising screens, not as a fixed bundle of skills.
metadata:
  studio-stages: "plan"
  studio-keywords: "需求梳理, 任务拆解, fidelity, scope"
  studio-recommends: "design-reference-intake"
---
# Prototype Strategy

Choose the smallest workflow that can produce the requested result. The selected fidelity, user references, platform and current edit scope are independent inputs; the word "prototype" alone does not mean grayscale.

## Route by the actual task

| Task | Next useful methods, when available | Stop expanding when |
| --- | --- | --- |
| New visual UI | `ui-art-direction`, then `figma-native-ui`, then `critique-composition` | The requested screens and relevant states pass review |
| Structural wireframe | `wireframe-spec`; `user-flow-diagram` for branching behavior | Hierarchy, labels and transitions answer the product question |
| Existing screen, local change | Inspect the target; load only the relevant layout, typography, color or icon specialty | The requested defect is corrected without restyling unrelated content |
| User provides app standards or reference screens | `design-reference-intake` before choosing new styling | Reusable rules and exceptions are distinguished from assumptions |
| Repeated components or several screens | `component-spec` when shared structure/states need a contract | Shared elements remain consistent across the requested set |
| Static flow annotations requested | `figma-flow-annotations` after screen geometry is stable | Every required transition has a legible arrow or paired reference |
| OP admin page or form | Discover the team-specific console rules first, then `op-admin-design` for uncovered decisions | The list, action states and dialogs follow one system |
| Mobile app page or overlay | `mobile-app-foundation` for everyday pages, `mobile-app-overlays` for sheets and dialogs | Screen and return states are clear |
| A hands-on browser demo is useful or requested | `op-html-preview` for operating consoles, `interactive-html-preview` for general web or mobile workflows | The delivered preview has verifiable state changes |
| Plan only | Relevant product/structure/visual methods | The plan answers the request; do not inspect or modify Figma if the host prohibits it |

## Decide the deliverable for this turn

For Figma writes select style wireframe for structural review or visual for a finished UI. Explicit user intent takes precedence, then the reference design, then a general preference. With automatic style, choose based on the design goal. Never require the user to pick a mode. Infer the outcome from the user's goal, current attachments and relevant prior work. Advice or planning needs no mutations. Static flow arrows alone do not imply a browser demo. A request to try a search, submit a form or demonstrate a failure in a browser may call for a working preview even without the word HTML. Honor exclusions and avoid unrelated work.

In Studio when begin_design_task is available, first list projects with get_preview_status. Choose exactly once before mutations. Use source new for an independent feature, design plus its projectId to continue a managed project, selection for attached frames, or saved plus its projectId for preview-only edits. Use output figma, figma_and_html or html. Creating a new membership dashboard after previewing a whitelist requires a new project. The earlier selection does not restrict the new dashboard. For both outputs verify the actual design write before binding controls. Do not request an enable switch. If only one target fits, continue with it. Ask a short question when several match equally well.

For a pinned preview, prioritize the selected frames over the originating conversation and leave the canvas unchanged. Preview-only edits use the saved project. Treat UI UX Pro Max as an optional extension only when enabled and relevant.

These are conditional routes, not a preload list. Discover by name and description, read the selected body before using it, and follow only relevant supporting references. Reuse already-read content at the same revision. Never claim a catalog entry or cached download was applied. If a method is unavailable, use the host's supported capabilities and disclose the specific gap.

## Carry one shared design contract

On Studio hosts with project tools, bind the task once. Reuse the returned designSystem. Use get_design_contract for the current revision, sources and available history. Keep the contract revision separate from the HTML preview version. For a new project choose an appropriate platform (op, web, app, h5). Read just enough evidence to close real gaps. Stage only needed overrides with update_design_contract using the returned base. For a restore, send base and restore alone. The returned revision remains a draft until the requested output is written. For other hosts keep a concise equivalent in context.

Use explicit instructions for user values, verified standards for skill values, inspected source nodes for reference values, image estimates for screenshot values and generated choices for inferred values. Only cite a skill using the exact name read this turn. A prior project choice stays in force until superseded by clear instructions. When values conflict, inspect the resolved field, flag meaningful differences and avoid relabeling an estimate as user intent. Skip style changes entirely on data-only turns.

For a new screen, briefly establish the audience, primary task, platform, fidelity, reference basis, composition, typography, palette roles, component treatment and asset needs. Keep this contract concise and preserve it across stages. Specialist skills resolve a concrete question inside that direction; they do not each select a new style. Brand or app-specific skills supplied by the user take precedence over generic aesthetic suggestions.

Choose one art-direction method. Do not stack frontend-design, Impeccable, Oil UI and UI UX Pro Max as competing global instructions. Use Pro Max's data only for a missing palette/type/product decision. Do not force marketing heroes, dashboards, gradients, minimalist white cards, or a particular font onto unrelated products.

When a named product, brand or supplied standard is present, search the configured skill catalog for that name before selecting generic styling. Read a matching product foundation and only the component references needed for this task. Do not apply a previously used company's rules to an unrelated product. Product rules constrain the shared contract; generic art direction must not replace verified tokens or component recipes.

For a multi-screen visual task, create one representative screen and a consequential state when useful, inspect the actual rendered result, fix its largest defects, and only then extend the established system. This is a quality checkpoint, not a mandatory user approval. For a one-property edit, inspect that property instead of repeating discovery and art direction.

## Finish with evidence

Separate structural verification from visual review and from actual interaction execution. A successful write does not prove quality. Report what was inspected, the concrete changes made, unresolved limits and actual skill sources. Do not promise perfection or increase skill count as a substitute for improving the result.


## Acceptance evidence

- Keep data-only edits scoped to the existing preview. Skip unrelated visual and canvas methods.
- Compare the requested content and actions with the actual readback. Derive character counters and table totals from displayed data. Separate canvas readback, static bindings, and observed browser interactions in the final summary.
