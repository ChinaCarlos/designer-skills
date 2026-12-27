---
name: campaign-interaction-feel
description: Design the feedback and state transitions of a promotional H5 action. Use for multi-screen unlocks, redemptions or other consequential interactions.
metadata:
  studio-stages: "interaction"
  studio-match: "营销活动,活动页,双十一,活动 H5,周年庆,音乐节,抽奖,campaign,festival,promotion,操作反馈"
  studio-keywords: "操作反馈,营销活动,H5,interaction,feel"
---
# interaction feel

Read the product rule before inventing motion. Express each action as precondition, immediate press feedback, pending cue, single commit, visible change, escape and recovery. Attach the cue to the actual object or control. Rewarding a successful action should leave a visible trace when the modal closes. On a declined action show a useful next move.

Keep a single owner of shared state. Check the same identifier in the list, confirmation, result, collection, history and original source. Pending actions cannot charge twice, including during fast navigation or a double tap. Reopening past results is read only. A failed attempt keeps the original assets, makes cancellation possible and can be retried.

## Implementation checks

Write flows that start from a fresh app. Traverse real pages and verify exact before and after values. Include cancellation, repeated submission, exhausted state and recovery where applicable. Avoid changing the product rules just to create a dramatic reveal.
