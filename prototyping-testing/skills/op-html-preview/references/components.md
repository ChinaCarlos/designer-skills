# OP component rules

Use the installed component library and its native semantics. Where the host supplies Ant Design 4, use its form, picker, modal, confirmation and table behavior. Keep one outer focus ring, 32 px controls and 2 px corners. Use an indigo solid primary, orange navigation and field focus, warm selection indicators and distinct danger actions if the team supplies no theme. Check contrast and disabled colors. Verify body-mounted portals inherit the theme.

| Region | Interaction and review |
| --- | --- |
| Menu and tabs | Expand a group without losing its current item. Make tabs change the dataset or target page. Clear stale filters and selections on scope changes. |
| Filters | Wrap each label with its field. Right-align search on the final row. Apply draft criteria on submit. Keep the ID a string. Use the correct locale for weekdays, month names and footer. Validate inclusive date ranges. |
| Table | Keep add and batch actions at top right. Show actual records. Keep editing and danger actions on one line. Keep total and page controls together at bottom left. Reset to page one after a query. |
| Dialog | Render only the actual panel. Exclude pale presentation margins. Use one mask, warning near the top, editable data, live identities and a separate action footer. Cancel never saves. After commit show updated records. |
| Feedback | Distinguish disabled, loading, empty, denied and failed states. Provide a real retry path. Show inline errors without closing the form. Use transient feedback for success. |

Use textarea, number, autocomplete, multiple, radio, checkbox, switch, time, date, range, datetime, slider and upload where supported. Supply options for choices. Studio represents multiple selections with the separator 、 and range values as YYYY-MM-DD / YYYY-MM-DD. Upload only selects a local file in this preview. Never send user files to a server.

Use tone for status, message for alert, collapse, tooltip, popover or popconfirm, action for confirmation, and options for dropdown. Connect slider and progress via field. A badge or tag is display-only. Check keyboard activation and Escape. Explain any unsupported complex controls or missing data.

## Runtime feedback and direct inspection

Keep navigation, filters and table context mounted. Query and submit should visibly enter a pending state, prevent a duplicate request and resolve to a real data change or recoverable failure. Preserve the draft on failure. Allow deterministic failure of the next request when supported. Empty results offer clear or retry. Direct scene and page selectors are shortcuts for reviewers. Keep ordinary button paths working independently. Give direct edit and removal previews a valid mock selection. A comparison board may show loading, empty and error together with full-size, aligned controls. Never use a board of disconnected placeholders as the only feedback.

Use the host's complete Ant Design 4 library and matching icon set if supplied. Preserve entrance and exit motion until the modal transition finishes. Respect reduced motion. Do not add a layer editing toolbar to the demo. Keep business editing, mock data and version controls independent.
