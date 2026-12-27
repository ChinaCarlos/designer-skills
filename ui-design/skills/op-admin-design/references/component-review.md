# Component review

Inspect only the families used by this task. Separate visual inspection from executed browser interactions.

| Component | Rules for drawings and working previews | Verify |
| --- | --- | --- |
| Menu, tabs, dropdown | Use an inline Menu and mark the selected item. Let groups expand. Use Tabs for alternate views. Keep the list and toolbar aligned to the same outer inset. | Switch group and tab, keep the right records and clear stale selections. Scope out unimplemented destinations explicitly. |
| Filter, text, autocomplete, multiline, number | Use 32 px controls, 6 px radius, label and control as one wrap unit, 8 px gap. Query is the final right-aligned item. Keep numeric identifiers as strings. Textarea may span multiple lines. | Clear the field, submit an unknown ID, test zero and minimum, one focus halo. Reset page on query. |
| Single/multiple select, date, date range, time | Use matching option values and mock records. Localize month, weekday and calendar footer. Accent the active day and range. Allow overlays to escape cards. | Test open, choose, clear, keyboard exit, reversed interval and empty result. Check both endpoints after saving. |
| Checkbox, switch, radio, slider | Use the default checked, active and hover states. Show an indeterminate header for partial selection. | Compare unchecked, checked, disabled, focus and hover. Tie a slider to the displayed value. |
| Buttons, table, pagination | Use normal 32 px buttons. Use link-style row actions and a primary query or submit. Remove uses outlined danger. Default cancel has a visible border. Keep operations together at the right. Use ellipsis on long cells. Use the Table default bottom-end pagination and keep the total with the pager. | Verify the final page, mixed selection, query reset, active and disabled controls, empty states and refresh after mutation. |
| Form, modal form, confirmation | Use the rules below. Keep save, cancel, close and recovery reachable. Preserve draft data after validation errors. | Required fields, successful submit, cancel, duplicate actions and save of edited values. |
| Upload, image and avatar | Show local file selection, file name and removal. Indicate whether an image is a sample. Use a fallback avatar or first glyph. Never request credentials, upload to a server or load production assets. | Remove a file and confirm the old selection is dropped. Do not claim a server upload. |
| Messages, notification, spin, empty, result, alert | Use transient feedback for immediate outcomes, contextual alerts above affected content, inline errors at fields. Provide distinct pending, empty, error and denied states. | Keep prior rows after cancel or failure. Never expose a write while denied. |
| Tag, badge, progress, card, descriptions | Express meaning with text and semantic color. Avoid repeated cards. Use unbordered key/value content for read-only facts. Identity uses a separate presentation. | Long names wrap. Numeric progress agrees with the field. |
| Popover, tooltip, popconfirm, collapse | Tooltip is short, supports focus. Popover may hold longer help. Collapse retains a readable header. A destructive action uses a full confirmation with affected scope. | Never put the only explanation inside hover. Check close and cancel without mutation. |
| Layout, divider, icons, space, typography | Use actual vectors, editable labels, restrained neutral separators and consistent alignment. Keep unrelated controls out of the page. | Inspect at actual size and reduced width. Check the right edge and popup clipping. |

## Figma and HTML comparison at 1x

| Family | Prototype geometry | Verify in the preview |
| --- | --- | --- |
| Menu, tabs, breadcrumb | 40 px menu row, selected background, one heading, tab ink aligned to label | Correct active destination and keyboard focus, all tab clears filter |
| Buttons and links | 24/32/40 px heights, 4/6/8 radii, default 16 px horizontal inset including border, 8 px action gap | Distinct neutral, primary and danger. Disable repeat submits |
| Input, number, autocomplete, select | 32 px tall, text starts 12 px inside, 14/22 type, reserve clear and suffix icons | Input validation, options, numeric bounds, clear, long values |
| Text area, multi-select, upload | Grow for content, reserve room for chips, names and errors | Clearing, selection overflow, removal, no actual upload |
| Date, time and ranges | 152 px date, 200 px date-time, 260 px range as starting widths | Calendar opens unclipped, valid order, reset clears both bounds |
| Checkbox, radio, switch, slider | 16 px choices, 44 × 22 switch, group spacing 8–16 px | Keyboard, selection, disabled state, meaningful limits |
| Table, pagination | Normal single line 55 px with 16 px cell padding. Middle 47 px with 12 px vertical and 8 px horizontal. Pager 32 px with 8 px gaps | Match density, page reset, selection, long cells, counts and empty results |
| Tag, badge, progress | Short labels with text and stable status colors | Include state in text and handle zero |
| Tooltip, dropdown, popover, collapse | Anchor to visible controls and allow space to expand | Hover, click, focus, escape and scrolling |
| Form, modal, confirmation | Use dialog rules, one mask, aligned footer and full row for inline validation | Focus the first invalid field, prefill selected record, cancel without mutation, retry retains draft |
| Message, Alert, Result, Spin, Empty | Keep feedback local to the affected region | One transient message, persistent recovery action, no duplicate notifications |
