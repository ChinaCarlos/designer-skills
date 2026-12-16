# Mobile screen rules

For a new example, start with a 375 px viewport and 16 px side insets. The remaining 343 px is the width of a full-row search or action surface. Adapt to the real device and text scale. Preserve OS insets once. Never infer a fixed status bar or bottom inset from presentation whitespace.

| Role | Light example | Dark example |
| --- | --- | --- |
| Main surface | #FFFFFF | #19191E |
| Inset region | #F8F8F8 | #28282F |
| Strong text | #191919 | #FFFFFF |
| Secondary text | #666666 | #E5E7EC |
| Divider | #F0F0F0 | #2A2A31 |
| Main action | #FA4925 | #D63E1F |

Treat the palette as an example. Check foreground contrast at the final size. Use emphasis, text and disabled state in addition to hue. Keep a button's touch area distinct from its visible shape. Use consistent 14–16 px body text and a 17–20 px heading when there is no supplied typography scale. Choose a fallback font with the required glyphs and recheck wrapping.

For a person picker start with a 36 px search field, 18 px radius and 70 px rows. Keep avatar crops circular with initials as fallback. Reserve trailing action width before measuring the name. Communicate selected state independently of color. Make a full row accessible without intercepting a separate trailing control. Test long names, mixed scripts, no results and the last item above the keyboard.
