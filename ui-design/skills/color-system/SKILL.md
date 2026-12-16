---
name: color-system
description: Define or repair semantic UI color roles and contrast within an established visual direction. Use when a palette decision is missing or the rendered screen has color hierarchy/readability defects.
metadata:
  studio-stages: "visual, review"
  studio-keywords: "色彩, 配色, 调色板, palette"
---
# Semantic UI Color

## Apply to the current task

Begin with supplied brand colors and the product's desired tone. Assign roles before picking extra shades: canvas, surface, primary action, primary/secondary text, border, selection and semantic status. Keep status meanings consistent even when the brand palette changes.

Vivid, restrained, light and dark palettes are all valid. Concentrate saturation where emphasis is useful, leaving readable regions for content. Do not randomly spread every accent across the screen, turn every surface into a tinted card, or ban gradients/purple/neon independent of the brief. More colors do not create a stronger hierarchy.

Verify text against its actual composited background, including transparent fills and gradients. Use roughly 4.5:1 for normal text and 3:1 for large text and meaningful non-text controls as applicable; do not claim complete accessibility compliance from a few contrast measurements. White text is often unsuitable on bright yellow, lime and orange; use a darker text/action variant when needed.

An optional design-data search can suggest candidates when brand information is absent. Evaluate product/platform fit and select one coherent palette; do not mix the top result from unrelated searches. Preserve explicit user preferences over generic suggestions.

Map the chosen roles to the actual rendered nodes or verified Figma variables. Inspect the screenshot for muddiness, excessive saturation, low-contrast disabled states and competing actions. Check error/selected states with labels or shapes as well as hue. Keep the agreed typography and composition while repairing color.
