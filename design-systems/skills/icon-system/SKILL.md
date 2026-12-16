---
name: icon-system
description: Choose and apply a consistent UI icon family, optical sizing and state treatment. Use when an interface needs icons or existing icons are inconsistent; product illustrations are a separate asset decision.
metadata:
  studio-stages: "visual, figma"
  studio-keywords: "图标, 图形, pictogram, icon"
---
# UI Icon System

## Apply to the current task

Prefer the product's existing icon family. Otherwise choose one family with a common grid, stroke weight, corner treatment and filled/outline convention appropriate to the interface. Use real icon assets or verified vector paths rather than arbitrary emoji or text glyphs.

Match optical size as well as bounding boxes. Thin and dense icons can look different at equal dimensions; adjust within a consistent target area. Align icons with adjacent type and keep recognizable shapes at the intended scale. Use labels when a symbol would be ambiguous.

Use semantic colors for status and established text/action colors for ordinary controls. A contrasting decorative color is not a reason to recolor every utility icon. Communicate selected/disabled/error states with more than hue when needed.

In Figma Agent Studio, vector nodes accept path data in local coordinates, not SVG markup. Prefer explicit M/L/C/Q/Z paths; convert SVG arcs to compatible curves before sending to the native vector parser. Use the declared stroke/strokeWidth and inspect actual scaling. The `apply_design` strokeWidth range is 0.5–20; simplify a miniature icon or use a filled path instead of scaling strokes below 0.5. Reuse a verified path across matching controls with unique instance-prefixed node keys; do not approximate a new shape independently on every page. Product imagery, mascots and hero illustrations need their own asset plan and should not be replaced with unrelated interface icons.
