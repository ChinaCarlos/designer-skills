---
name: business-logic-design
description: Derive custom interaction logic from product rules for a working demo. Use when product rules require novel mechanics or transactions.
metadata:
  studio-stages: "interaction"
  studio-keywords: "玩法, 业务规则, 交互逻辑, state, interaction"
---
# Business Logic Design

For each consequential action trace the source, precondition, event, in-flight state, commit, observable result, cancel and failure. Resolve an ambiguous rule with the smallest disclosed demonstration assumption. Keep mechanics in domain functions independent of drawing. Do not force unrelated actions into an existing enum.

## Resource ownership

Choose a single owner per resource. Separate spendable amounts, cumulative scores, eligibility and inventory. Compute a proposed transition before mutating. Reject invalid input and duplicate submissions. Commit interdependent updates together. Keep canceled actions and failed attempts reversible and free of side effects. Verify downstream counters, records and return navigation. Support accessible alternatives to gesture-only controls.
