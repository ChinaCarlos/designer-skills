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

Use for operator-facing workflows. Use Ant Design 6 default light controls and Ant Design Icons for every admin prototype. Project names never activate custom palettes. Preserve the supplied design. Avoid changing a pinned canvas.

In a conversation with several projects, match the requested feature to its name, source and latest version. For a new independent admin feature, keep previous previews intact. For a combined design and demo, verify Figma before binding the new screens. Use this skill only for the interactive stage.

## Responsive layout

Apply [responsive layout rules](references/responsive-layout.md) to list screens. Keep filters and tables in natural page flow. Default to 10 records per page. Preserve the source prototype and any explicit page size.

## Workflow

Follow Ant Design for Agents. Check the current component API and design defaults before generating code. Use native defaults for components and popups. Compare primary and hover colors, menu selection, input focus, body font and line height, table header, row height, disabled controls, danger actions, modal corners and mask with the rendered design. Check portals outside the main page container. Explicit local exceptions stay local. Verify target controls with browser computed styles where available and report any untested states separately.

- For Figma Agent Studio, read [binding rules](references/bindings.md) and compare the [sample patch](references/example.json) against the current tool schema. Use real keys. For standalone React prototypes use antd 6, @ant-design/icons 6 and Day.js. Use Menu and Tabs items, Select options, Table pagination.placement, Modal open and destroyOnHidden, and Alert title. Avoid legacy selector overrides. The interactive-html-preview skill has general HTML and verification rules when available.
- Apply [component rules](references/components.md) to the requested controls. Keep layout geometry consistent with the design. Confirm that menus, options and dates use the same theme in floating layers.
- Start with the normal list. Check one known ID, no matches, tab and filter reset, invalid input, cancel and commit. Test removal with one and multiple records. Prove that the right IDs changed. State whether the result is a proposed binding, a saved preview or a browser-tested flow.


## Delivery checks

- List the requested actions in the public plan. For Studio HTML deliveries set plan.requiredActions to the requested supported interactions. Compare the binding report with every action, including actions inside aggregate controls. Fix missing bindings before saving.
- Filter reset clears input, selection, date range and pagination while preserving saved rows. Treat it separately from resetting all demo data. Check it with results, no matches and after adding a row.
- A validated binding is static evidence only. Claim browser verification only after exercising controls and checking resulting values. Report anything not tested.

## Required admin preview review

Use the component reference to compare each bound region with the source. Render each title and each inset once. Keep ordinary form labels including units on one line. Verify prefill, validation, cancel, failure and retry on actual mock data. Distinguish schema validation, DOM tests and browser observations.
