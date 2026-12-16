---
name: figma-flow-annotations
description: Add editable, labeled transition arrows when creating or updating a Figma prototype or user flow diagram. Use when a control or decision leads to a screen, overlay, return path, or state change. For mapping the logical paths first, use `user-flow-diagram`.
metadata:
  studio-stages: "figma, interaction"
  studio-keywords: "流程箭头, 跳转, 文字标注, 流转, connector"
  studio-recommends: "user-flow-diagram"
---
# Figma Flow Annotations

## What You Do

While drawing a prototype or flow diagram in the requested Figma file, annotate its transitions as part of the same deliverable. For an existing design, inspect the target frames, controls, overlays and reactions before adding marks. For a planning-only request, describe the transitions in the plan.

## Start each arrow at the action

Map each specified transition to a source control (or decision node), trigger, condition if relevant, action and destination. Trace overlay dismissals back to the invoking screen and state. Use requirements, existing labels and reactions to resolve the target. Flag a missing destination or conflicting behavior for review instead of inventing a branch.

Draw an editable arrow with a clear head at its destination. Use a short label in the design's language naming the trigger and outcome. For screen prototypes, connect at the screen boundary and identify the real control in the label or a numbered reference; do not draw a line from an interior button through the screen content. For a flowchart, use its existing nodes as endpoints. Preserve existing prototype reactions. Treat requests for interactions or flow directions as requests for static canvas arrows and labels by default. Add native reactions and a playback start only when the user explicitly asks for a clickable prototype.

## Plan routes before drawing

For multiple screens or branching flows, read [references/routing.md](references/routing.md) before positioning screens or emitting annotations. Plan primary paths, branch lanes, return references and label space together. Treat every screen, overlay and label as an obstacle. No connector may cross screen interiors; separate overlapping routes and place labels beside their own segments. If the tool cannot honor routing constraints, use explicit paired references and report the limitation instead of drawing misleading lines.

Keep all required transitions even when using compact references for return paths. Styling belongs to the selected prototype profile; annotations should remain visually secondary to the UI and must not force the screens to be grayscale.

## Keep editing and movement predictable

Scope marks to the smallest suitable shared parent on the canvas. Keep screen-local labels with the screen they describe. Place cross-screen arrows beside the participating frames inside their common section or group. Use attached endpoints where supported. For loose lines, recompute their endpoints when updating the flow after a frame moves. Keep labels and arrowheads editable. Avoid clipping, auto-layout shifts and transparent hit areas over controls. Preserve instance structure and existing screen coordinates.

If the marks must live in a separate layer, group just the arrows and labels by flow, name the group, lock it and read back its lock state. Keep the prototype and its parent unlocked. If locking is unsupported, put marks in a clear gutter outside selectable content and report the remaining lock check. Use the available Figma editing connection for canvas writes. With read-only access, return the transition list and identify the pending canvas work.

## Best Practices

- Match existing generated annotations by source, trigger, condition and action on each update. Change their destination and wording in place. Preserve unrelated user-authored notes.
- Read back arrow targets, label text and parentage. Inspect the overview for crossings, labels over screens, ambiguous returns and unreadably small text. When authorized to edit the artifact, check a representative button can still be selected and moving the owning container carries its marks; restore its position after a move check. Do not mutate an existing test artifact during a skill-only improvement task.
- Distinguish verified editor selection, verified preview behavior and any checks the available tool could not perform.
