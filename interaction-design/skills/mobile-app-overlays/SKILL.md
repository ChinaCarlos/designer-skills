---
name: mobile-app-overlays
description: Specify mobile dialogs, bottom sheets, drawers, search pickers and dismissal behavior including 中心弹窗, 底部弹层 and 选择列表. Use for mobile overlay geometry, focus, keyboard, return states and static Figma transitions.
metadata:
  studio-stages: "interaction, figma"
  studio-keywords: "弹窗, 对话框, 头像弹窗, 弹层, dialog, modal"
---
# Mobile app overlays

Reuse the current app foundation. Choose a centered dialog for a short decision, a bottom sheet for selection or search, and a drawer only when lateral navigation is intentional. Use [overlay rules](references/overlay-rules.md) when sizing or reviewing the transition.

## Workflow

Record the opener, current data, visible change, commit, failure and return state. Include dismissal by close, back, Escape, mask or swipe only where supported. Protect unsaved work. Keep a single topmost scrim when a confirmation covers another overlay. Make panel content opaque.

For Figma, preserve the underlying screen and keep the panel editable. For HTML, implement focus movement and background isolation. Check long translations, keyboard overlap, scroll position, interrupted actions and repeated open/close cycles.
