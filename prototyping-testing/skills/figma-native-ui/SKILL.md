---
name: figma-native-ui
description: Construct and refine editable Figma UI using the actual connected tool capabilities, typography, layout and targeted property edits. Use at the canvas-building stage, including precise edits to existing screens.
metadata:
  studio-stages: "figma"
  studio-keywords: "可编辑, 画布, native, auto layout"
  studio-recommends: "component-spec"
---
# Figma Native UI

Translate the agreed design contract into editable Figma layers. Inspect the actual tool schemas and target scope; skills written for another MCP runtime do not add its APIs to this one.

## Read before writing

Inspect the target and relevant existing nodes/components/styles. Preserve user-authored content. Use explicit real node IDs for edits, and stable keys for generated screens. Follow the host's selected-reference boundary; do not regenerate a screen for a local text, color or spacing edit.

Use native text, frames and vectors for UI. Decorative photographs and illustrations may be raster assets; keep headings, controls and important metadata editable. Never flatten an entire interface as the final design. Prefer verified native components and variables where the connected tools support them; do not claim bindings that were not created.

## Use the Figma Agent Studio bridge deliberately

`apply_design` is a bounded composition format, not the full Plugin API:
- It accepts frame, text, rectangle, ellipse and vector nodes. Its colors are six-digit `#RRGGBB`; it has no image, gradient, effect, font-family or auto-layout fields.
- Its text defaults to an available Inter/regular family, a boolean bold choice, fixed text boxes and 145% line height. Do not assume the requested Chinese font, text alignment or type rhythm was rendered by this call.
- After creating a small batch, use `read_design` to resolve actual IDs, then finish typography through `set_text_properties` (family/style, lineHeight, letterSpacing, alignment), fills via `set_gradient_fill` or `set_solid_fill`, effects via `set_effects`, and layout via `set_auto_layout` where appropriate. Inspect supported fields before sending them.
- Use normal content layout for repeated rows and text containers; allow absolute positioning for intentional illustration/decorative overlays. Auto Layout should not displace those overlays.
- `set_node_properties` supports geometry, name and opacity here; do not assume arbitrary Plugin API fields such as raw `fills` or `imageHash` work just because the input schema is permissive. Use dedicated tools and verify the returned property.
- `create_image` accepts actual image bytes through its supported schema. A path, an image description or a screenshot of the complete UI is not an image asset. Creation primitives may require the host's existing approval; a skill cannot change that policy. Imported/duplicated asset nodes are not automatically marked as generated nodes. Prepare their destination layout before insertion, provide geometry at creation where supported, and do not repeatedly retry scoped property edits rejected for ownership. Keep source originals intact.
- SVG icons in `apply_design` use local-coordinate path data, not full SVG markup. Prefer explicit M/L/C/Q/Z commands; convert arc A/a commands to supported curves before sending because the native vector parser may reject them even when the JSON schema accepts the string. Keep stroke weight and optical size consistent.

Before a write, recursively check every descendant against the live schema: `fontSize` is 8–160 and `strokeWidth` is 0.5–20 canvas pixels in this bridge. These are bridge bounds, not Figma's native limits. Miniature book covers, badges and scaled illustrations are common sources of invalid values: omit nonessential microcopy, use a readable label, or use a filled shape instead of an invalid hairline. Omit stroke fields for no border. Every node key must be unique throughout its screen, across nested containers. Give repeated parts stable instance prefixes (`friend_01_title`, `friend_02_title`), not repeated generic `title` keys. Repair all reported invalid values and affected flow endpoints before retrying; do not rename unrelated existing keys.

Apply typography to all related text nodes, not just the first heading. Use an installed font that supports the content; if a requested face fails to load, choose a verified available alternative and report the substitution. Check Chinese punctuation, mixed digits, long labels and actual text bounds. Do not repeatedly guess unavailable fonts.

For translucent overlays, create the scrim then apply `set_node_properties.opacity` to the scrim only. Never lower the opacity of the parent holding modal text. The stored `read_design` specification does not capture subsequent primitive edits; inspect live nodes and screenshots. Request `get_node` with `includeStyles=true` for representative nodes if the schema supports it. A response with `styleDetailsVersion: 1` includes exact available typography, paints, radii and layout properties under `style`; mixed text has bounded runs. Older plugins return only geometry/text/fill summaries. Verify only returned properties; exact omitted properties or truncated runs are not independently verified. Style/variable IDs do not prove a published component binding. Re-rendering changed screens can reset typography/fills. Finalize structure first, patch visual details afterward, and recheck them after any regeneration.

## Batch, inspect and recover

Keep batches small and within the live schema limits. In this bridge, both the patch and merged design must fit 70,000 UTF-8 bytes, with at most 1,200 nodes and 20 screen/overlay frames. Splitting a patch does not bypass aggregate limits. If the requested deliverable cannot fit, report the constraint and propose an explicitly scoped continuation rather than dropping states silently.

After a rejected payload, correct all invalid fields. After a timeout or partial write, read actual state before retrying; do not assume atomic rollback. Use readback for parentage, geometry and properties, then screenshot the representative screen at a readable scale. For an existing screen, preserve its existing direction and verify the targeted difference.

Keep flow annotations outside screen interiors. Load the flow-annotation method only when required and after the layout is stable; use the shared Section and lock only the annotation group.


## Acceptance evidence

- Keep data-only edits scoped to the existing preview. Skip unrelated visual and canvas methods.
- Compare the requested content and actions with the actual readback. Derive character counters and table totals from displayed data. Separate canvas readback, static bindings, and observed browser interactions in the final summary.
