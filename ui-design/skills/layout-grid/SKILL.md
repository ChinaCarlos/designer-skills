---
name: layout-grid
description: Resolve screen composition, alignment, grouping and density for the current viewport. Use when layout is undecided or a visible spacing/alignment defect needs correction; preserve the established visual direction.
metadata:
  studio-stages: "structure"
  studio-keywords: "栅格, 间距, 布局, layout, spacing"
  studio-recommends: "visual-hierarchy"
---
# Layout and Grid

## Apply to the current task

Start with content priority and the actual viewport. Establish outer insets, a few alignment anchors, related-content spacing and section separation. A column grid is useful when content needs it; do not impose a desktop 12-column grid on every mobile screen.

Use proximity before adding containers. Group related text and controls tightly, then distinguish sections with larger separation. Prefer shared horizontal anchors over manually scattered coordinates. Vary the size of regions according to their importance instead of creating a stack of identical cards.

Lay out realistic longest labels, empty values and relevant error text. Account for navigation, safe areas when applicable, scrolling and sticky actions without inventing OS chrome. Make the principal action reachable and avoid making secondary controls compete with it.

In Figma, choose appropriate fixed, hug-content or fill behavior where supported. Repeated rows and content containers benefit from Auto Layout; intentional artwork overlaps may need absolute placement. Read back the result after changing layout mode because it can move children.

Review at intended scale: outer alignment, section rhythm, target size, text clipping and unintended overlap. Distinguish deliberate decorative overlap from collisions that obstruct information. Change the smallest set of constraints needed to fix the observed problem; preserve approved typography and color roles.
