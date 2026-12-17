# OP component rules

Use native Ant Design 6 components in the default light theme, including controls portalled to the document body. Use Day.js values for pickers. Map cleared values to empty filters. Keep a single focus ring, default 32 px control height and 6 px corners. Use ConfigProvider locale and matching Day.js locale. Use Ant Design Icons with text labels for critical actions. Only bind operations the host supports.

| Region | Interaction and review |
| --- | --- |
| Menu and tabs | Expand a group without losing its current item. Make tabs change the dataset or target page. Clear stale filters and selections on scope changes. |
| Filters | Wrap each label with its field. Right-align search on the final row. Apply draft criteria on submit. Keep the ID a string. Use the correct locale for weekdays, month names and footer. Validate inclusive date ranges. |
| Table | Keep add and batch actions at top right. Show actual records. Keep editing and danger actions on one line. Keep the total and page controls together at the default bottom end. Reset to page one after a query. |
| Dialog | Render only the actual panel. Exclude pale presentation margins. Use one mask, warning near the top, editable data, live identities and a separate action footer. Cancel never saves. After commit show updated records. |
| Feedback | Distinguish disabled, loading, empty, denied and failed states. Provide a real retry path. Show inline errors without closing the form. Use transient feedback for success. |

Use textarea, number, autocomplete, multiple, radio, checkbox, switch, time, date, range, datetime, slider and upload where supported. Supply options for choices. Studio represents multiple selections with the separator 、 and range values as YYYY-MM-DD / YYYY-MM-DD. Upload only selects a local file in this preview. Never send user files to a server.

Use tone for status, message for alert, collapse, tooltip, popover or popconfirm, action for confirmation, and options for dropdown. Connect slider and progress via field. A badge or tag is display-only. Check keyboard activation and Escape. Explain any unsupported complex controls or missing data.

## Runtime feedback and direct inspection

Use the Ant Design App provider inside ConfigProvider. Obtain message and modal via App.useApp(). Use message.success, message.info, message.warning or message.error for short outcomes such as query, save, delete and copy. Avoid custom toast boxes or duplicate messages. Prefer Form.Item errors for invalid fields, Alert or Result for persistent errors with recovery, and Modal or Popconfirm for decisions. For Studio bindings the host renders these components automatically.

Keep navigation, filters and table context mounted. Query and submit should visibly enter a pending state, prevent a duplicate request and resolve to a real data change or recoverable failure. Preserve the draft on failure. Allow deterministic failure of the next request when supported. Empty results offer clear or retry. Direct scene and page selectors are shortcuts for reviewers. Keep ordinary button paths working independently. Give direct edit and removal previews a valid mock selection. A comparison board may show loading, empty and error together with full-size, aligned controls. Never use a board of disconnected placeholders as the only feedback.

Use the host's complete Ant Design 6 library and matching icon set if supplied. Preserve entrance and exit motion until the modal transition finishes. Respect reduced motion. Do not add a layer editing toolbar to the demo. Keep business editing, mock data and version controls independent.
