# ui-design

通过布局网格、色彩体系、字体层级、响应式布局和视觉层级，设计清晰一致的用户界面。

## 技能（22）

- **aesthetic-usability** — 运用审美可用性效应，讨论视觉质量如何影响易用性感知。改善情感共鸣使用 `interfaces-that-feel` (interaction-design)。
- **color-system** — 建立色阶、语义角色和对比度规范。深色适配使用 `dark-mode-design`；图表配色使用 `data-visualization`；多品牌变量架构使用 `theming-system` (design-systems)。
- **dark-mode-design** — 调整表面层级、对比度与饱和度，将已有配色适配深色模式。先建立基础配色使用 `color-system`。
- **data-visualization** — 根据数据关系选择图表、视觉编码和配色。基础色阶体系使用 `color-system`。
- **illustration-style** — 定义形状、色彩、线条、质感和使用规则。图标规范使用 `icon-system` (design-systems)。
- **law-of-closure** — 运用闭合原则，让用户根据局部轮廓识别完整形状。显式容器分组使用 `law-of-common-region`。
- **law-of-common-region** — 运用共同区域原则，通过卡片、边框或背景关联元素。仅靠间距分组使用 `law-of-proximity`。
- **law-of-continuity** — 运用连续性原则，通过对齐和连贯路径引导视线。分组而非排序的问题使用 `law-of-proximity`。
- **law-of-figure-ground** — 区分可操作的前景与背景。突出同层级中的某个元素使用 `von-restorff-effect`。
- **law-of-proximity** — 运用接近原则，让相关元素靠近、无关元素分离。容器分组使用 `law-of-common-region`；通过一致外观分组使用 `law-of-similarity`。
- **law-of-similarity** — 运用相似原则，通过色彩、形状和大小表示同类元素。间距分组使用 `law-of-proximity`。
- **layout-grid** — 定义列数、栏间距、外边距及断点行为。组件内部间距使用 `spacing-system`；跨设备适配使用 `responsive-design`。
- **mobile-app-foundation** — 把移动端规范应用到页面、列表、按钮、头像及明暗主题。
- **op-admin-design** — 用 Ant Design 6 默认主题制作可编辑的后台原型，检查菜单、筛选、表格和弹窗。
- **platform-conventions** — 遵循 iOS 与 Android 的平台规范，明确差异及可统一之处。断点适配使用 `responsive-design`；沿用熟悉的产品模式使用 `jakobs-law` (interaction-design)。
- **readable-measure** — 规划适合阅读的文本行长与容器宽度。字体大小和行高体系使用 `typography-scale`。
- **responsive-design** — 设计适应不同屏幕尺寸和输入方式的布局与交互。列网格使用 `layout-grid`；平台专属模式使用 `platform-conventions`。
- **spacing-system** — 建立基准单位、间距尺度及使用规则。页面列网格使用 `layout-grid`。
- **typography-scale** — 建立字号、字重和行高的比例关系。只调整行长使用 `readable-measure`；评审已有页面字体使用 `critique-typography` (visual-critique)。
- **ui-art-direction** — 为新界面确定产品相关的视觉方向、构图、字体、色彩角色与素材计划；先完善代表页面，再按需调用专项技能。
- **visual-hierarchy** — 通过大小、字重、颜色、间距和位置引导注意力。评审已有页面使用 `critique-visual-hierarchy` (visual-critique)。
- **von-restorff-effect** — 运用冯·雷斯托夫效应，让与周围不同的元素更容易被记住。整体视觉优先级使用 `visual-hierarchy`。

## 命令（5）

- `/color-palette` — 定义色阶、语义映射、对比度、深色模式和图表颜色，输出带说明的配色方案。
- `/design-screen` — 根据描述或需求设计完整页面布局。
- `/platform-audit` — 检查设计是否符合 iOS 和 Android 的导航、控件、字体与平台规范。
- `/responsive-audit` — 检查各断点下的布局、触摸目标和内容重排。
- `/type-system` — 建立字号、字重、行高、行长和响应式字体体系。

