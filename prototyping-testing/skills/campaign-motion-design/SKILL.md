---
name: campaign-motion-design
description: Choreograph campaign motion and state changes for mobile H5. Use for animated artwork and user-initiated reveals.
metadata:
  studio-stages: "interaction"
  studio-match: "营销活动,活动页,双十一,活动 H5,周年庆,音乐节,抽奖,campaign,festival,promotion,活动动效"
  studio-keywords: "活动动效,营销活动,H5,motion,design"
---
# motion design

Pick one strongest moment. Give idle elements low-amplitude, staggered motion and pause distractions when the user acts. Show direct tactile feedback immediately. Use a short anticipatory beat only where it serves the action. Reveal a result once the state is committed. A reversal should feel lighter than an entrance.

Animate meaningful independent layers with opacity and transform. Keep hit targets fixed during the animation. Use transform-box and an explicit origin for SVG motion. Scope motion to a state and cancel timers on unmount. Keep rapid taps and re-entry deterministic. Never depend on animationend alone to unlock controls. Native dialogs need a working escape and focus return.

## Implementation checks

In prefers-reduced-motion preserve value changes, visibility and accessible announcements without movement. Check slow and failed actions and a return to the same page. Record actual motion tests separately from screenshots.
