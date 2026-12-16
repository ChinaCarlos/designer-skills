---
name: typography-scale
description: Choose or repair UI text hierarchy, font support, line height and alignment, including Chinese and mixed-script content. Use for a new type contract or visible typography defects; preserve existing brand typography when supplied.
metadata:
  studio-stages: "visual, review"
  studio-keywords: "字号, 字体, 行高, typography"
---
# UI Typography

## Apply to the current task

Use the product's verified font and available styles. For Chinese content, verify a Chinese-capable font rather than assuming Inter determines Chinese glyph rendering. Do not prescribe a fashionable font unavailable in the target document.

Define only the type roles this interface needs: display/title, section title, body/control and supporting metadata. Set size, style, line height and color by role; avoid slightly different sizes for every text node. Distinguish hierarchy with spacing and weight as well as size. Dense product screens and editorial screens require different scales.

Base text boxes on real content. Allow Chinese punctuation and mixed digits to fit; use predictable wrapping for long names. Keep price, eligibility, error and primary action text legible at the intended viewport. Avoid tiny critical copy or oversized decorative headings that push the primary task below the useful region.

In Figma Agent Studio use semantic text roles when supported. Verify the chosen fontFamily, numeric fontWeight, lineHeight, letterSpacing, align and verticalAlign against the project system. Keep repeated roles token-driven. Check returned fontFallbacks. On a legacy bridge use supported fields, resolve real IDs and apply `set_text_properties` for the remaining typography. Verify live text properties where returned and inspect screenshots, not only the saved design specification. If the bridge omits font metadata, a successful font operation and readable screenshot verify the applied visual change, not an independent font-property audit; report that limit. Preserve these choices when revising the screen.

Request `get_node(includeStyles=true)` when supported and confirm `styleDetailsVersion: 1` before using its actual font, size, line-height or mixed-run evidence. `apply_design.fontSize` cannot be below 8; remove nonessential miniature labels instead of repeatedly submitting invalid sizes. This technical minimum is not a recommendation for readable body text.

Judge the rendered result: heading rhythm, baseline/optical alignment, line endings, wrapping and clipping. Do not claim glyph support or typography verification solely because a font name was written in a plan.
