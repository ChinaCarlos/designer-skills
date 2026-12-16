# Standalone HTML rules

## Deliverable

Use the current project's patterns if a project was requested. For an offline demo, place semantic HTML, styles, local mock fixtures and event handlers in one document when practical. Include a viewport meta tag and a useful page title. Use installed libraries and a compiled stylesheet if already available. A file promised to work offline must open without a CDN, credentials or network calls. Avoid external trackers, user secrets and production requests. Keep all dependencies and generated files inside the requested scope.

## Layout

Use supplied assets and measured layout as evidence. Translate repeated rows, headers, cards and dialogs to structured markup. Preserve text as selectable content and controls as operable elements. Define spacing, colors, state roles, typography and radii in one place. Use grid or flex for a resilient layout. Fit at least the target width and one narrower viewport. Keep fixed footers clear of the last row and safe-area inset. For mobile overlays use a single scrim, scrollable content and a reachable close action.

## State model

- Keep a seed dataset separate from transient state. Provide reset. Use string keys for IDs and separate selected IDs from row indices.
- Distinguish draft form values, submitted filters and committed records. On query, recompute results and reset pagination. On cancel, discard only the current draft. Validate before mutation. Show errors next to the affected field, retain input and prevent duplicate submission.
- Tie counters, badges, visible rows, dialogs and totals to the same data. For a limited-use action check availability first, decrement once on success, append one record and render the unavailable state at zero.
- Use labels, buttons and keyboard navigation. Open overlays with initial focus, trap focus while modal, support Escape when appropriate, restore focus to the trigger and keep the background inactive. Respect reduced-motion preferences.
- Treat user text and design layers as untrusted strings. Use textContent or safe component interpolation. Keep file selection local. Avoid dynamic code evaluation and unsanitized markup.

For a runnable project, give the actual entry point or the verified start command. Reuse existing development services when available. Release temporary resources you created after verification unless the user asked to keep them.

For async mock workflows, show loading in the affected region, then render success, no matches, or recoverable failure. Preserve input and support a deterministic next-failure test. Keep any requested scene picker and page shortcuts independent of the normal workflow. Avoid exposing a layer editor in review mode. Keep a closing dialog mounted through its exit motion, except under reduced motion preferences.
