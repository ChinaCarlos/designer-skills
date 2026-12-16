---
name: op-html-preview
description: Build and review an OP HTML preview with interactive admin tables, forms, filters and dialogs. Use for 后台交互预览, 运营后台 HTML, Ant Design component behavior and editable Figma selections. Supports Studio bindings and standalone mock pages.
metadata:
  studio-stages: "preview"
  studio-keywords: "OP, 后台, 筛选, 表格, 后台预览, admin"
  studio-recommends: "interactive-html-preview"
  studio-fallback: "interactive-html-preview"
---
# OP HTML preview

Use for operator-facing workflows. Prefer verified project rules over example tokens. If a team-specific OP skill is present, use its theme and feature exceptions. Preserve the supplied design. Avoid changing a pinned canvas.

In a conversation with several projects, match the requested feature to its name, source and latest version. For a new independent admin feature, keep previous previews intact. For a combined design and demo, verify Figma before binding the new screens. Use this skill only for the interactive stage.

## Workflow

Use the resolved project tokens for the actual Ant Design controls when the preview host supports them. Compare primary and hover colors, menu selection, input focus, body font and line height, table header, row height, disabled controls, danger actions, modal corners and mask with the rendered design. Check portals outside the main page container. Explicit local exceptions stay local. Verify target controls with browser computed styles where available and report any untested states separately.

- For Figma Agent Studio, read [binding rules](references/bindings.md) and compare the [sample patch](references/example.json) against the current tool schema. Use real keys. For standalone code use the existing stack, or semantic HTML and local state if none is present. The interactive-html-preview skill has general HTML and verification rules when available.
- Apply [component rules](references/components.md) to the requested controls. Keep layout geometry consistent with the design. Confirm that menus, options and dates use the same theme in floating layers.
- Start with the normal list. Check one known ID, no matches, tab and filter reset, invalid input, cancel and commit. Test removal with one and multiple records. Prove that the right IDs changed. State whether the result is a proposed binding, a saved preview or a browser-tested flow.


## Delivery checks

- List the requested actions in the public plan. For Studio HTML deliveries set plan.requiredActions to the requested supported interactions. Compare the binding report with every action, including actions inside aggregate controls. Fix missing bindings before saving.
- Filter reset clears input, selection, date range and pagination while preserving saved rows. Treat it separately from resetting all demo data. Check it with results, no matches and after adding a row.
- A validated binding is static evidence only. Claim browser verification only after exercising controls and checking resulting values. Report anything not tested.
