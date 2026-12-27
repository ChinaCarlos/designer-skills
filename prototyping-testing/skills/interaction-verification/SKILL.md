---
name: interaction-verification
description: Verify working web flows by exercising controls and inspecting actual visible changes. Use for browser demo acceptance.
metadata:
  studio-stages: "review"
  studio-keywords: "验收, 流程自测, 交互测试, browser, verify"
---
# Interaction Verification

Create independent paths with fresh fixtures. Give each path one meaningful end condition. Prefer exact values on a result, updated summary, affected row or inventory. A click or open dialog alone cannot prove a commit. Check cancel, exhausted or invalid inputs, error recovery and rapid repeated actions where applicable. Verify the same value after leaving and re-entering the page.

## Evidence

Use authorized browser interactions when available. Record version, executed steps and observed value. A mapping check, successful compile, screenshot and live interaction establish different facts. Report their status separately. For a failed target, inspect visibility, disabled state, overlay and timing before changing expectations. Re-run affected and neighboring flows after a repair.
