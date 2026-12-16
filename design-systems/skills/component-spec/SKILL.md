---
name: component-spec
description: Specify reusable UI components through content slots, layout, states and verified design tokens. Use for repeated elements or component changes; do not build a full design system for a one-off screen.
metadata:
  studio-stages: "structure, interaction, figma"
  studio-keywords: "按钮, 弹窗, 组件, 确认按钮, button, dialog, components"
---
# Component Contract

## Apply to the current task

When the bound host exposes get_component_specs, inspect the resolved role defaults. Give containers and their labels separate roles such as button and buttonLabel. Keep variant and state consistent on both. Use the project controlHeight for geometry when appropriate. Explicit fill and radius values override future role changes. Reserve literals for local exceptions. Keep each layer key stable and unique within its screen. A role does not create a native component, instance or variable binding.

Identify repeated elements in the requested scope. Reuse verified existing components and variants when available. Otherwise define a compact contract for each important family: purpose, content slots, layout rules, visual roles, supported states and interaction outcomes.

Keep components proportional to the task. A three-screen UI may need one button family, one row/card family and one modal family; it does not require a complete published library. Distinguish content variants from state variants. Define only relevant loading, disabled, selected, empty, success and error behavior.

Use the shared visual contract for typography, spacing, radius, borders, elevation and colors. Test realistic long labels and variable content. Content changes should not require independently redrawing the component on every screen.

Where the tool supports native instances/variables, preserve real bindings. Where it supports only editable frames, reproduce the same contract with consistent keys and properties, and report that these are repeated structures rather than native linked components. Do not claim componentization just because several rectangles look similar.

Verify at least the default and consequential state in the actual rendered screen. On updates, change the shared rule and inspect every affected instance instead of silently drifting individual variants.
