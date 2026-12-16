---
name: mobile-app-foundation
description: Design everyday mobile app pages, lists, buttons, avatars and light or dark variants using a supplied UI system. Use for APP 页面, 移动端界面 and product version updates. Keep campaign artwork and operator consoles separate.
metadata:
  studio-stages: "structure, visual, figma"
  studio-keywords: "移动端, 手机端, 个人中心, 个人资料, iOS, Android"
  studio-recommends: "mobile-app-overlays"
---
# Mobile app foundation

Start with the user's actual platform, viewport, component library and screenshot evidence. Separate reference boards from the device screen. If the evidence is incomplete, use [screen rules](references/screen-rules.md) as an adaptable starting point. Label assumptions.

## Workflow

- Preserve the team's text styles, surface roles, navigation, safe areas and icon treatment. Choose one primary action per state and quiet repeated row actions.
- Lay out a populated screen before empty, loading, error or permission variants. Specify the state that returns after a selection or a canceled edit. Load mobile-app-overlays only for a consequential dialog, sheet or drawer.
- Keep labels, icons, controls and images individually editable in Figma. Use authorized images or clearly identified placeholders. Inspect Chinese and long translated labels at actual device width.
- Verify the smallest supported width, keyboard overlap, system insets, theme contrast and the final scrollable row. Distinguish the expected behavior from a tested interaction.
