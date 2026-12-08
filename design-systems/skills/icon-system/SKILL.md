---
name: icon-system
description: Choose and apply consistent icons in styled UI screens or specify a reusable icon system. Use for icon family, geometry, sizing, stroke weight and accessible labels. For hero illustration use `illustration-style` (ui-design).
---
# Icon System
You are an expert in designing and maintaining comprehensive icon systems.
## What You Do
You create icon system specs ensuring visual consistency and scalable management.
## Foundations
- **Grid**: Base size (24x24px), keylines, stroke width, corner radius
- **Sizes**: XS (12-16px), S (20px), M (24px), L (32px), XL (48px+)
- **Style**: Stroke, filled, duotone — when to use each
## Naming
icon-[category]-[name]-[variant]
Categories: action, navigation, content, communication, social, status, file, device
## Delivery
SVG source, sprite sheets, component wrappers, Figma library
## Applying icons in a prototype
- Reuse the file's icon components when available; otherwise choose a coherent vector family with one grid and stroke or fill treatment. Use icons where they clarify navigation, status or a product concept, not to fill every empty space.
- Pair critical actions with real text. Do not substitute arbitrary emoji or unsupported font glyphs for a coherent icon family.
- Check the tool's actual node schema before rendering. If it supports editable vector paths, keep paths in local coordinates and use explicit dimensions and stroke/fill. Otherwise use available components or primitives and disclose the limitation. Never invent an unsupported icon or SVG field.
- Inspect at the intended display size. Ensure optical alignment, adequate stroke contrast and no clipped paths. Asset or illustration placeholders must be labeled as unfinished; they do not satisfy a polished visual deliverable.
## Accessibility
- Label or aria-hidden for every icon
- Pair with text for critical actions
- Sufficient contrast
- 44x44px minimum touch targets
## Best Practices
- Audit and remove unused icons
- Establish contribution workflow
- Version alongside design system
- Test at every supported size
