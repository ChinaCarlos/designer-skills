# Rendering contract preflight

Use the active host's tool schema as the authority. Color formats, opacity fields, node identifiers and payload limits differ across Figma integrations; do not transfer one tool's accepted format to another.

Before writing, check every nested node as well as screen-level fields. For a tool that accepts only six-digit RGB, `#38221EB3` is invalid: preserve `#38221E` and express alpha as `179 / 255` through a supported opacity field or a supported follow-up property edit. Do not silently discard alpha and deliver an opaque scrim. If the host cannot express transparency, disclose that limitation and choose an appropriate supported composition. Apply scrim opacity to its rectangle only, so modal text and controls remain opaque.

Use actual node IDs returned by the host for property edits; stable design keys and Figma node IDs are different. A saved design specification may not contain later primitive edits: inspect live nodes and screenshots to verify them. Check these properties again after regenerating the screen.

Respect the host's payload and aggregate-design limits. Measure UTF-8 bytes when the host limits bytes; Chinese text is not one byte per character. Leave headroom, simplify unnecessary repeated detail, and keep coherent small screen batches. Splitting a batch does not bypass a limit on the complete merged design.

On schema rejection, fix all instances of the reported violation before retrying. On a timeout or a possible partial write, read the canvas before retrying with stable keys. If the same corrected operation still fails, inspect the actual error and reduce or revise the payload; do not loop on unchanged arguments or claim success without a tool result.

Use host-provided automatic permission only within the user's authorized artifact. Reuse existing authorization for routine styling edits when the host supports it. Do not change global approval settings, fabricate call records, or interpret a scope denial as permission to bypass the boundary. Required approvals for unrelated or destructive operations remain host-controlled.
