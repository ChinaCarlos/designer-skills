---
name: op-html-preview
description: Build and review an OP HTML preview with interactive admin tables, forms, filters and dialogs. Use for 后台交互预览, 运营后台 HTML, Ant Design component behavior and editable Figma selections. Supports Studio bindings and standalone mock pages.
---
# OP HTML preview

Use for operator-facing workflows. Prefer verified project rules over example tokens. If a team-specific OP skill is present, use its theme and feature exceptions. Preserve the supplied design. Avoid changing a pinned canvas.

In a conversation with several projects, match the requested feature to its name, source and latest version. For a new independent admin feature, keep previous previews intact. For a combined design and demo, verify Figma before binding the new screens. Use this skill only for the interactive stage.

## Workflow

- For Figma Agent Studio, read [binding rules](references/bindings.md) and compare the [sample patch](references/example.json) against the current tool schema. Use real keys. For standalone code use the existing stack, or semantic HTML and local state if none is present. The interactive-html-preview skill has general HTML and verification rules when available.
- Apply [component rules](references/components.md) to the requested controls. Keep layout geometry consistent with the design. Confirm that menus, options and dates use the same theme in floating layers.
- Start with the normal list. Check one known ID, no matches, tab and filter reset, invalid input, cancel and commit. Test removal with one and multiple records. Prove that the right IDs changed. State whether the result is a proposed binding, a saved preview or a browser-tested flow.
