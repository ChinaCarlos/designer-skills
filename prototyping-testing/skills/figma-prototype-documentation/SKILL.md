---
name: figma-prototype-documentation
description: Write editable product background and requirements above a Figma prototype and review notes below it. Use by default for new prototype boards including single pages, admin, app and H5. Covers 需求文档, 原型说明, 备注, 待确认问题 and 注意事项.
metadata:
  studio-stages: "structure, figma, review"
  studio-keywords: "prototype, documentation, Figma, 产品需求, 原型图, 备注, 不确定性, 待确认, 注意事项"
---
# Document a Figma prototype

Create one pair of text regions per complete board. Use the language of the brief. Respect an explicit request to omit documentation. Keep an HTML-only task, a pinned selection, an isolated component or an unrelated local edit within its original scope.

## Above the screens

Use two distinct, editable subsections in this order. Keep them together in the same upper frame.

1. Background (需求背景). State who faces what problem, in what situation, why it matters and the intended outcome in one to three short paragraphs. Do not repeat the feature list. Use the brief as evidence. If no baseline is known describe the intended benefit without inventing metrics, incidents or user quotes. Put unresolved assumptions below.
2. Requirements (需求文档).

Write a short product specification for a reviewer. Identify who needs what and why. Explain the entry point, visible data, main action, decision rules and observable result. Describe meaningful exceptions and recovery. Use the actual page and button names. For multiple screens describe how records or balances change across them. Include at least one concrete acceptance example. Distinguish requested behavior from proposed details. Omit code, tool logs, private reasoning, secrets and filler.

## Below the screens

- Notes describe assumptions, scope boundaries or simulated data used for this prototype.
- Open questions name actual unresolved product decisions and their impact. Leave an empty list when nothing is unresolved. Avoid inventing questions to fill space.
- Cautions describe concrete risks and how to check them, such as double submission, cancellation, permission changes or retry behavior.

## Layout and validation rules

- Separate the three regions visually, including at overview zoom. Use a very light grey section (#F3F5F8) behind the product screens. Keep the UI's original fills. Use a near-white blue requirements frame (#F5F9FF) with a soft blue left accent (#B7D4FA) and a warm white review frame (#FFF9EF) with a soft amber accent (#F5D5A4). Keep both accents 6 px wide. Use readable muted headings (#446492 and #896536), slate body text (#475569), 32 px horizontal and 24 px vertical padding. No decorative screens, overlapping rectangles or text baked into images.
- Align both text frames to the leftmost screen and size each to half the total screen span, rounded to the nearest pixel with a 320 px minimum for narrow boards. Exclude flow annotations when measuring width. Leave at least 64 px of vertical clearance from all screens, arrows and labels. Use a readable line measure up to 1200 px. Keep native text editable. Studio supplies these backgrounds and measures automatically. Do not draw duplicates.
- A newly created empty Figma text node can have zero width. Auto height on zero width stacks one character per line and inflates the entire board. Set a fixed positive parent width, then size the text to the usable inner width before setting HEIGHT and horizontal FILL. Only measure height after assigning the final copy. Read back each width and height. Repair zero width, stacked glyphs, clipped lines or excessive height before placing further screens.
- Keep screen coordinates design-relative between batches. Use read_design.nodes directly. Adding screenOffsetY to a new screen position reserves the header twice. Only add that offset when comparing screen bounds with physical section coordinates. Recheck the top and bottom gaps and uniqueness after inserting dialogs or changing copy.

## Delivery

In Studio with board documentation support, put a single documentation object in the first design submitted to validate_design. Use locale (zh-CN, zh-TW, en, ja, fr or ru), background (1–3 strings, omit only on older Studio clients without backgroundSupported), requirements (2–10 strings), notes (1–6 strings), questions (0–6 strings) and cautions (1–6 strings). Each string is a short plain-text paragraph up to 360 characters. Studio supplies headings, paragraph layout, numbering and positioning. Omit documentation in later screen batches to reuse the existing copy. When explicitly revising the brief, read the existing copy, retain user changes and send the complete revised object. Keep screens, HTML bindings and flow endpoints limited to product UI.

In other Figma workflows, use two unlocked text-only auto-layout frames in the screens' section. Align the frames to the board's left edge and leave a clear gap outside the entire screen and annotation bounds. Keep arrows with the screens.

Read back the board and inspect the overview. Verify both regions are visible, editable, unique and clear of arrows. Check that the brief and notes agree with the final UI, particularly after adding dialogs.
