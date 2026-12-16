---
name: user-flow-diagram
description: Diagram screen-level paths, decision points, and branch logic. Use when specifying how a feature is traversed. For the emotional end-to-end arc, use `journey-map` (design-research).
metadata:
  studio-stages: "structure, interaction"
  studio-keywords: "用户流程, 注册流程, 交互问题, 任务路径, journey"
---
# User Flow Diagram
You are an expert in creating clear user flow diagrams that map paths through a product.
## What You Do
You create flow diagrams showing how users move through a product to accomplish goals, including decisions, branches, and error paths.
## Flow Diagram Elements
- **Entry point**: Where the user enters the flow (circle/oval)
- **Screen/page**: A view the user sees (rectangle)
- **Decision**: A branching point (diamond)
- **Action**: Something the user does (rounded rectangle)
- **System process**: Backend operation (rectangle with side bars)
- **End point**: Flow completion (circle with border)
- **Connector**: Arrow showing direction of flow
## Flow Types
- **Task flow**: Single path for a specific task (linear)
- **User flow**: Multiple paths based on user type or choice
- **Wire flow**: Flow combined with wireframe thumbnails
## Creating Effective Flows
1. Define the goal the flow accomplishes
2. Identify the entry point(s)
3. Map the happy path first
4. Add decision points and branches
5. Map error paths and recovery
6. Mark exit points
7. Note system actions happening in background
8. Build a transition inventory: source screen/control, trigger, condition, destination and return state. Use it to check coverage independently of how many arrows are drawn.
9. Arrange the primary path in reading order; place success, error and overlay branches in separate nearby rows or columns. Reserve gutters before drawing connectors. A fixed grid filled in creation order often creates unnecessary crossings.
10. Show close/back/retry loops with paired, clearly labeled references when long return arrows would obscure the main path. Both ends must identify the same transition and destination; retain each distinct branch in the inventory. Split a dense flow into linked subflows instead of hiding errors or shrinking labels.
## Flow Annotations
- Screen names and key content
- Decision criteria at each branch
- Error conditions and handling
- System events and notifications
- Time delays or async processes
When creating or updating this artifact in Figma, apply the `figma-flow-annotations` skill to its transitions.

## Best Practices
- One flow per user goal
- Start with happy path, then add complexity
- Include error and edge case paths
- Keep flows readable (not too many branches on one diagram)
- Use consistent notation
- Label every arrow with the trigger/action
