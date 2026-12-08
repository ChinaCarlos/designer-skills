# Readable screen-flow routing

Use this reference for multi-screen prototypes, overlays and branching flows. Keep the logical transition inventory separate from its visual presentation.

## Layout and endpoints

- Place the main path left to right or top to bottom. Put sibling outcomes in a predictable order; keep an overlay near its invoking screen. On a new canvas, reserve roughly 200–280 px between mobile screens for labels and separate lanes; adjust for actual label size. Preserve manually moved existing screens unless rearrangement is requested.
- Attach paths to screen edges, not interior buttons. Include the control label and outcome in the annotation, for example `Tap “Buy” · sufficient balance → Success`. Use the design's language. Preserve the source control ID/key in data so refreshing can recover the real trigger.
- Choose facing edges for adjacent screens; use top/bottom edges for vertical branches. Fan separate transitions out to distinct edge ports. Avoid routing all actions through the same point.

## Routing and labels

- Treat screens, overlays, unrelated notes and existing label boxes as obstacles. Orthogonal routes may touch the assigned endpoints but must not cross any screen interior. Leave about 24 px clearance from other screen edges and 16–24 px between parallel lanes.
- Route around obstacles before minimizing path length. Avoid shared segments or crossing unrelated arrows; if a clear route is unavailable, use a paired reference rather than piling paths into a narrow gutter. Do not hide a missing branch to make the diagram look clean.
- Place one short label beside a sufficiently long segment; prefer horizontal segments. Keep it outside all screens and away from other labels/lines. Use readable 12–14 px type and a subtle opaque background where needed. A label floating at the arithmetic midpoint of two screens is not necessarily attached to its path.
- Put condition and trigger in the same short label. Move long business explanations to a nearby numbered legend. Do not shrink text to fit crowded routes.

## Returns and dense branches

- Close, back and retry paths often double the line density. Use matching reference badges, e.g. `R03 · Close → Activity home` beside the overlay and `R03 · Return from Rules` beside the destination. Both ends must be visible, name their screens, and belong to the same transition. This is a documented connection, not an omitted interaction.
- Keep a short direct arrow when it is clearer. Use paired references for self-loops, distant returns, or paths with no collision-free route. If a tool falls back automatically, expose the reference pairs and the reason in its result.
- For many transitions, split by user goal into neighboring groups with cross-references. Preserve every decision condition and return state in the inventory. Label numbering must remain consistent after refresh.

## Tool adaptation

Inspect the actual tool schema. With Figma Agent Studio `apply_design`, keep `from.node` and `to.node` as bare stable node keys; the renderer projects them to screen edges. Set `presentation: "reference"` on close/back/retry transitions when long arrows would add noise. The renderer returns routing warnings and reference counts; read them and inspect the overview. Other Figma tools may require explicit connector points or manually placed reference badges. Do not send unsupported fields.

Screens and annotations belong to the same shared Section. Group and lock only annotation vectors/labels; leave screen frames and their contents selectable. Refresh from live bounds after a screen moves. An unlocked screen plus a locked top-level full-canvas overlay does not satisfy the shared-parent requirement.

## Verification

Compare the rendered transitions against the inventory: each source/control, condition and destination must exist. Check no line or label crosses screen content, each arrowhead points at its destination, and reference IDs appear at both ends. If checks fail, adjust gutters, ports or presentation; do not claim the flow is verified from tool success alone. Report checks that could not be performed without editing a protected artifact.
