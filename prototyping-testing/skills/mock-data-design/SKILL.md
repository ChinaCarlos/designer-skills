---
name: mock-data-design
description: Design repeatable fictional datasets for an interactive prototype. Use when modeling linked state, boundaries or recovery.
metadata:
  studio-stages: "interaction"
  studio-keywords: "mock, 模拟数据, 库存, 余额, 重试, 状态"
---
# Mock Data Design

Build the smallest fictional dataset that proves the requested paths. Put editable facts, stable IDs, units and boundary examples in a data file. Use integer minor units where precision matters. Derive totals and eligibility from shared state. Keep deterministic results for repeatable acceptance checks. Treat randomness as an injectable choice.

## Recovery

Have the normal action exercise pending and result states. A failure shortcut must allow recovery without a duplicate commit. Keep the scenario selector separate from the in-product flow. Reset restores initial data. State exact starting and ending values for at least one meaningful action. For a data-only revision preserve markup and logic and reconcile dependent fixtures and acceptance expectations.
