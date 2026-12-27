---
name: interactive-web-implementation
description: Implement an interactive mobile web app with React TSX, Tailwind, local mock data and custom behavior from prototypes. Use for enhanced or creative HTML previews.
metadata:
  studio-stages: "preview"
  studio-keywords: "HTML, H5, app, 交互预览, React, Tailwind, TSX"
---
# Interactive Web Implementation

Check the host schema first. If Studio supports app.files and returned enhanced or creative, write a self-contained App.tsx default component receiving {mock,scenario}, mock.json and optional flat .ts/.tsx/.json modules imported via ./Name. CSS files are auto-loaded. Use React, lucide-react, inline SVG and literal Tailwind classes. Keep all code and data local. Never rely on network, browser storage, dynamic imports, configuration files, document navigation or unsafe HTML.

## Interaction contract

Describe direction, preserve, evidence, screens and flows in app. Use stable literal data-testid attributes on real targets. Each flow starts fresh and includes source, action, trigger, mutation, exit, failure and steps. Each step pairs target with one of click:true, input or expect. End with exact visible result text. Match declared requiredActions, using custom IDs for other behavior. Validate before saving and keep the previous version on errors. Replace only changed files on update. For OP or faithful mode use host bindings. For a standalone project follow its actual framework and provide the same observable flows.

Use render_preview_draft if offered for a new creative direction. Send the source map, one complete executable primary path and all files it needs. It returns a temporary offline HTML file. Inspect the actual render when permitted before expanding to secondary destinations. Drafts replace each other and never become a saved base. Supply the full app on first save. Preserve existing artDirection and unrelated files on later edits.
