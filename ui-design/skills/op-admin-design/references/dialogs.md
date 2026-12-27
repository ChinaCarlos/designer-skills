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

## Form geometry and validation

For a short form start at 520–560 px wide with 20 px vertical and 24 px horizontal padding. Prefer horizontal rows at 56 px pitch with a 32 px control. Size height to content. Use a single 64 px or taller summary frame for a 40 px avatar plus name and ID. Omit invented identities on create. Align footer right with 8 px between actions. Check validation text does not overlap the next row.

Measure every label with its unit. Use the longest glyph width plus 40 px for required mark, colon and clearance. Round up to 8 px with a minimum of 96 px. A 14 px CJK label like 优惠金额（元） needs a 144 px column. Right-align the group. Keep one line. If less than 240 px remains for inputs, switch the entire group to top labels. Preserve units. Place a separate #FF4D4F star 2–4 px before the first visible glyph, aligned to the same baseline. Keep labels plain and pass required as control metadata. Check one real invalid submission and a corrected retry.
