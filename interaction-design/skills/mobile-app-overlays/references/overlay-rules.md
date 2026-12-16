# Overlay rules

Use measured product variants first. These dimensions are adjustable examples for a 375 px phone.

- Center confirmation. Try a 300 px panel, 24 px top and body insets, 19 px centered title and 15 px body at 1.5 line height. Leave 10 px after the title. Center short copy and left-align long paragraphs. Allow content height to grow. Separate actions by 16 px with 20 px horizontal insets, leaving 122 px per button. Stack meaningful long labels, with the secondary action below the primary. Keep danger wording specific.
- Bottom sheet. Use a title region near 50 px high, a search row when relevant, a list that scrolls independently and a measured bottom safe area. Keep the final item visible above the sticky action or keyboard. Preserve selection and search text through a secondary confirmation.
- Transitions. Enter a sheet from the bottom and a drawer from its opening edge. Respect reduced motion. Do not make animation completion the only way to save or exit. While a modal is open the background is inactive. Restore the opening control and previous scroll position on cancel.
- Error recovery. Empty results keep a clear action. Retry failed submission without losing the draft. Prevent duplicate actions while saving. Return the new value to the correct parent on success.
