# visual-critique

从视觉层级、品牌一致性、构图、字体排版、色彩、操作暗示和信息密度七个维度评审页面，输出按优先级排列的修改清单。

## 技能（7）

- **critique-affordance** — 评审可点击暗示、状态可见性和主要操作的清晰度。新设计中的目标尺寸与位置使用 `fitts-law` (interaction-design)。
- **critique-brand-consistency** — 对照 mood.md、voice.md 和 tokens.md 评审页面。定义视觉语言使用 `illustration-style` (ui-design)。
- **critique-color** — 检查对比度、配色一致性和语义颜色。产品级 WCAG 评估使用 `accessibility-audit` (design-systems)；构建配色使用 `color-system` (ui-design)。
- **critique-composition** — 评审平衡、留白、节奏和格式塔分组。注意力与视线路径使用 `critique-visual-hierarchy`。
- **critique-information-density** — 检查认知负荷、内容优先级、浏览方式和渐进式展示。选项数量的理论依据使用 `hicks-law` (interaction-design)。
- **critique-typography** — 评审字体层级使用、可读性、一致性和设计变量合规性。定义字体体系使用 `typography-scale` (ui-design)。
- **critique-visual-hierarchy** — 评审视线入口、浏览路径、视觉权重和强调方式。新设计建立层级使用 `visual-hierarchy` (ui-design)。

## 命令（2）

- `/critique-screen` — 从七个维度完整评审页面，输出按优先级排列的修改清单。
- `/critique-ux` — 聚焦操作暗示、信息密度和视觉层级开展 UX 评审，输出修改优先级。

## 使用示例

完整评审一个页面：

```
/critique-screen onboarding step 2
```

只评审 UX 关键问题（更快，不包含视觉细节打磨）：

```
/critique-ux checkout step 3
```

也可以点名单项技能，获得针对性反馈：

```
Use the critique-affordance skill on this screen.
```
