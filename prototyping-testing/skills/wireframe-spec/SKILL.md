---
name: wireframe-spec
description: Create a readable grayscale structural prototype with real content, task hierarchy and relevant states. Use for explicit wireframe requests; do not impose placeholder or grayscale conventions on visual UI.
metadata:
  studio-stages: "structure, figma"
  studio-keywords: "灰度, 线框, 原型, wireframe"
  studio-recommends: "layout-grid"
---
# Structural Wireframe

## Apply to the current task

Represent the user's task with clear editable structure. Determine the viewport, content priority, navigation, principal action and required states before drawing. Use real labels and plausible content rather than generic placeholders that hide layout problems.

Use grayscale, consistent type roles and enough contrast to distinguish primary/secondary actions. Avoid decorative artwork, but preserve deliberate alignment, whitespace, density and a clear focal task. A wireframe should still be readable and carefully composed; it is not an excuse for uneven spacing or clipped text.

Show only relevant empty, loading, error, success and confirmation states. Separate full pages from overlays or local state changes; do not invent extra pages solely to increase the deliverable. Use `user-flow-diagram` for branching logic and `figma-flow-annotations` when static flow labels are requested.

Inspect the rendered structure at intended size. Verify text fit, accessible control sizes appropriate to the platform, destinations and return paths. Keep the same parent Section as its flow annotations and lock only annotation groups. If the user asks for visual UI, route to art direction instead of adding color to this layout without reconsidering its composition and assets.
