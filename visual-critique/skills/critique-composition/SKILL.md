---
name: critique-composition
description: Review a rendered screen for composition, hierarchy, typography, assets and visual consistency, then prioritize concrete fixes. Use screenshots plus live structure; a plan or successful tool call is not visual evidence.
metadata:
  studio-stages: "review"
  studio-keywords: "评审, 截图, 视觉检查, composition, review"
---
# Review and Refine the Rendered UI

Review the result against the user's brief and the agreed visual contract. Do not substitute personal style preferences or a generic "premium" aesthetic. Compare with supplied references when available, preserving intentional differences in content and viewport.

## Gather useful evidence

Inspect the representative screen at a readable scale and use detail crops where required. Read live text/geometry/style properties for suspected defects. A screenshot can show appearance; it cannot prove component bindings, behavior or every off-screen state. If the current model cannot see images, state that visual review is unavailable and complete structural checks without claiming a visual pass.

## Prioritize visible defects

1. Blocking: clipped/obscured meaningful content, illegible controls, a missing primary action, or a UI flattened into one image.
2. Composition: unclear focal region, equal-weight sections, unnecessary containers, weak grouping or awkward density.
3. Typography/color: inconsistent text roles, poor line breaks, inadequate contrast, muddy surfaces or competing accent colors.
4. Assets/details: mixed icon families, inconsistent scale/strokes, placeholder imagery presented as finished art, or unrelated modal styling.

Record the concrete affected node/region, observed problem and proposed correction. Keep the top few issues actionable; a long generic checklist or self-assigned beauty score is not evidence. Preserve aspects already working.

## Repair and verify

Make targeted changes within the authorized scope, then inspect the same region again. For new multi-screen work, resolve blocking defects on the representative screen before copying its pattern. Use a bounded review loop (normally up to two repair passes); stop with an honest remaining-issues list if further work needs new assets, a different capability or a user decision.

Review screen appearance separately from the full flow overview. Check consistency across shared components and important states after expansion. Static arrows establish documented intent, not executed interactions. Completion should identify what was read/rendered/inspected and any unverified item; never infer quality from the number of loaded skills.
