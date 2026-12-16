# Dialog rules

Distinguish a short confirmation from a form. Use the existing component width first. A compact decision can use the platform confirm. A rich confirmation can use a 500 px panel and a longer form can start at 700 px. Adapt for available width. Wrap content before truncating an action.

## Frame structure

- A dedicated overlay frame contains one white panel root sized to the component. Keep presentation padding, canvas background, arrows and examples outside that panel. If showing the full page, use one scrim behind the opaque panel. Never darken the panel along with the background.
- Use a 16 px semibold title, aligned icon and accessible close control. Set 24 px horizontal body padding, 16 px gaps and a separated right-aligned footer with 8 px between actions. A warning about the affected content belongs before it.
- Give cancel a neutral outline, submit a solid primary treatment, removal an explicit danger treatment. Draw the whole 32 px control with its stroke and centered label. Provide a close target larger than its icon.
- Show an identity as one 40 px circular avatar and two lines, 12 px apart horizontally. Use 14 px semibold name and a muted 13 px ID with 4 px vertical separation. Preserve leading zeros. Copy only the ID, support keyboard access and stop row navigation. Avoid fake profile links or invented identity matches.

## Transition checks

For edit, prefill the selected record, keep a separate draft, validate required fields and date order, commit once on success and retain edits on failure. For cancel or Escape discard the draft and restore focus to the opener.

For batch removal, hide or disable confirmation on an empty selection. Resolve affected IDs at click time. Show the live count and the actual impact. Explain whether data or only access changes. Show a bounded list, scroll if necessary. Do not use fixed example people or a decorative comparison layout. Cancel preserves rows and selection. Confirm changes only the indicated records, keeps failed items recoverable if partial results exist, refreshes the count, and clamps the last page to a valid index.
