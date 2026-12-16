---
name: interactive-html-preview
description: Turn a brief or selected Figma screens into an interactive HTML prototype with mock data. Use for HTML 交互预览, clickable pages, browser demos, H5 or mobile web flows, form behavior and local data changes. Supports standalone coding agents and Figma Agent Studio.
metadata:
  studio-stages: "preview"
  studio-keywords: "HTML, H5, 模拟数据, 假数据, 网页预览, 可点击, mock, preview"
---
# Interactive HTML preview

First identify the user action that proves the prototype works. For each requested path specify trigger, starting data, visible response, mutation, exit and failure. Choose the delivery environment before creating anything.

Choose this skill when the goal is a usable browser demo, including tasks described through actual form entry, validation and retry. Skip it for visual-only deliverables, static arrows and planning. Existing preview history alone does not request another preview.

## Workflow

- **Studio preview tools available and requested** — read [Studio rules](references/studio-rules.md). Preserve the original Figma file and page. A read-only preview task never authorizes a canvas edit. For admin workflows discover op-html-preview.
- **Coding agent with file access** — read [standalone HTML rules](references/html-rules.md). Deliver a working local preview in the requested project or a separate self-contained file. Do not require Figma when a complete brief is enough.
- **Planning or review only** — supply the interaction map, proposed state and evidence gaps. Respect the requested scope.

Use fictional data, display the important states, and separate a working mock from real integration. Preserve supplied tokens and assets where authorized. Follow [verification rules](references/verification.md) before reporting results. A static flow annotation explains navigation in a design and only executable controls implement it in a browser.


## Delivery checks

- List the requested actions in the public plan. For Studio HTML deliveries set plan.requiredActions to the requested supported interactions. Compare the binding report with every action, including actions inside aggregate controls. Fix missing bindings before saving.
- Filter reset clears input, selection, date range and pagination while preserving saved rows. Treat it separately from resetting all demo data. Check it with results, no matches and after adding a row.
- A validated binding is static evidence only. Claim browser verification only after exercising controls and checking resulting values. Report anything not tested.
