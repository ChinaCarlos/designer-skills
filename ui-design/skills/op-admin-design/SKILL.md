---
name: op-admin-design
description: Plan editable Ant Design 6 desktop admin prototypes and review operational flows in Figma. Use for OP, 后台管理, 管理列表, 运营后台, backoffice and admin CRUD. Use op-html-preview for live browser interaction.
metadata:
  studio-stages: "structure, figma, review"
  studio-keywords: "OP, 后台, 后台原型, 运营后台, 管理系统, 管理台, admin, backoffice, Ant Design"
---
# Ant Design admin prototype

Identify the operator, the object being changed and the decision on this page. A consumer buying an item belongs to a different flow from an operator editing its price. Start with a real task and its riskiest transition.

## Workflow

1. Use Ant Design 6 default light components and matching Ant Design icons across all consoles. Treat product names as context for vocabulary and workflows. Skip branding and high-fidelity art direction. For sizing, states and official API guidance read [layout and theme rules](references/layout-and-theme.md). Preserve an existing shell when changing a local control.
2. Map submitted filters, active tab, page, selected record IDs, record state, permissions and pending edits separately. For the relevant UI family read [component checks](references/component-review.md). Choose a representative list and one meaningful state before drawing variants.
3. For a form or destructive action use [dialog rules](references/dialogs.md). Specify data before and after, side effects, success, validation, failure and exit. Use fictional data and stable identifiers. Mark uncertain permissions and server behavior explicitly.
4. When authorized to draw, create editable frames with semantic keys for menu, tabs, filters, table and dialogs. Keep decorative annotations separate from interactive hit regions. For static arrows use the host's flow annotation method. For HTML pass the semantic regions to op-html-preview. Keep input frames identifiable with their original labels and widths. A static sample of table rows does not decide the preview page size.
5. Inspect the rendered table at target width. Check clipping, dense Chinese labels, disabled actions, focus, empty rows, the last page and modal visibility. Report what was observed and what remains proposed. Without a canvas tool provide a layout and transition spec.

## Acceptance before handoff

Use the component checks for each visible control, including labels, padding, validation and feedback. Inspect an actual list and a filled form at 1x. Follow the compact shell convention in the layout reference. Include labeled static transitions by default for connected screens and dialogs. Respect explicit opt-outs, standalone screens, HTML-only requests and scoped edits. Verify the rendered annotation count and visually inspect routing before delivery.
