---
name: op-admin-design
description: Design or review desktop OP admin consoles, data tables, filters, forms, batch actions and confirmation dialogs in Figma or a design specification. Use for 运营后台, 后台管理, 操作台 and 管理列表. For a working OP HTML preview use op-html-preview.
---
# OP admin design

Identify the operator, the object being changed and the decision on this page. A consumer buying an item belongs to a different flow from an operator editing its price. Start with a real task and its riskiest transition.

## Workflow

1. Use the user's design system and supplied screens first. For a new console without a defined system, use [layout and theme rules](references/layout-and-theme.md). Preserve an existing shell when changing a local control.
2. Map submitted filters, active tab, page, selected record IDs, record state, permissions and pending edits separately. For the relevant UI family read [component checks](references/component-review.md). Choose a representative list and one meaningful state before drawing variants.
3. For a form or destructive action use [dialog rules](references/dialogs.md). Specify data before and after, side effects, success, validation, failure and exit. Use fictional data and stable identifiers. Mark uncertain permissions and server behavior explicitly.
4. When authorized to draw, create editable frames with semantic keys for menu, tabs, filters, table and dialogs. Keep decorative annotations separate from interactive hit regions. For static arrows use the host's flow annotation method. For HTML pass the semantic regions to op-html-preview.
5. Inspect the rendered table at target width. Check clipping, dense Chinese labels, disabled actions, focus, empty rows, the last page and modal visibility. Report what was observed and what remains proposed. Without a canvas tool provide a layout and transition spec.
