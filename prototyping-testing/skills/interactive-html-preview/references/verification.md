# Browser verification rules

Choose checks that can disprove the behavior. Record the initial value, action and observed result.

| Flow | Test |
| --- | --- |
| List | Filter a known ID, try an absent ID, clear filters and confirm the total. Change tab and page. Verify selection scope. |
| Edit | Open the second row and check its values. Cancel a change. Reopen, fail validation, correct and save. Confirm only the selected record changed. |
| Removal | Verify zero, one and several selections. Compare the title and IDs in the modal to the selection. Cancel and confirm separately. |
| Mobile | Complete the main path at narrow width. Check back, overlay dismissal, final scroll position, remaining count and exhausted state. |
| Access and feedback | Check keyboard focus, disabled, loading, empty and error recovery. Confirm sensitive actions remain unavailable when denied. |
| Export | Reopen the exported artifact, confirm assets and interactions work and no private identifiers or live service links were included. |

Use an authorized browser when available. A screenshot supports visual findings only. State which actions ran, which checks were structural and which flows remain untested. When browser execution is unavailable, give the exact artifact and a short reproducible checklist.

For app previews run each path from a clean fixture. Compare distinct resource balances and inventory across screens. Check cancel, double submission, recovery and a second visit. Confirm the first screen and modal at 375px. The built-in flow test reports executed DOM assertions only. Record visual evidence separately.
