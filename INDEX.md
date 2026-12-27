# 技能索引

共 **135 个技能**，按实际工作场景组织，方便选择。

知道要做什么但不了解技能名称时，先看“从这里开始”；两个技能看起来相近时，查看“容易混淆的技能”；也可以使用 Ctrl-F 搜索下方完整表格。

在 Figma 中制作原型、开发 OP 管理界面或用 AI Agent 生成可交互网页时，先看[场景指南](./README.md#按任务选技能)。

在 Claude Code 中安装 designer-toolkit 后，还可以直接运行 `/designer-toolkit:start-here`，让向导推荐一个起始命令、后续两个命令和可以跳过的阶段。

技能是领域知识，由 AI 按任务调用；命令是可输入的工作流，格式为“斜杠 + 插件名 + 冒号 + 命令名”，例如 `/design-research:discover`。也可以在提示词中直接指定技能：

```
Use the form-design skill.
```

本索引中的中文仅供阅读；AI 加载的技能和命令指令保持英文。

## 从这里开始

**从零开始一个项目。**
先用 `design-brief` 明确范围，再用 `/design-research:discover` 梳理用户画像和旅程。如果对产品长期目标还有分歧，先用 `north-star-vision`。

**拿到数据看板，需要解释用户为什么流失。**
用 `behavioural-analytics` 分析数据形态，先排除埋点或统计口径问题。数据与用户研究不一致时，使用 `qual-quant-triangulation`。

**已有研究资料，但尚未提炼结论。**
单场访谈用 `summarize-interview`；多场研究用 `affinity-diagram`；分析深层动机用 `jobs-to-be-done`。

**在 Figma 里画原型，需要看清每个按钮点完去哪。**
用 `figma-flow-annotations` 随稿绘制跳转、弹窗和返回箭头。梳理业务分支时可先用 `user-flow-diagram`。[功能需求与春节 H5 示例](./docs/requirements/figma-flow-annotations.md)

**页面看着不对，却说不清原因。**
使用 `/visual-critique:critique-screen`，根据截图获得按优先级排列的修改清单。功能正常但缺少情感温度时，使用 `interfaces-that-feel`。

**用户在流程中途退出。**
表单用 `form-design`；首次使用流程用 `onboarding-design`；遭遇错误用 `error-handling-ux`。`hicks-law` 与 `millers-law` 帮助解释决策和记忆负担。

**需要确定配色。**
从头建立体系用 `color-system`；深色适配用 `dark-mode-design`；图表配色用 `data-visualization`；多品牌主题用 `theming-system`。

**需要处理无障碍问题。**
评估已有界面用 `accessibility-audit`；安排辅助技术用户测试用 `accessibility-test-plan`；只检查色彩对比度用 `critique-color`。

**团队反复争论同样的设计问题。**
用 `design-principles` 指导取舍，用 `design-token` 统一数值，用 `component-spec` 明确行为，用 `design-system-governance` 确定决策职责。

**需要交付研发。**
用 `handoff-spec` 编写实现规格，用 `design-qa-checklist` 验收开发结果。

**需要解释和争取设计方案。**
书面依据用 `design-rationale`；现场沟通用 `design-negotiation`；商业表达用 `business-design`；成果汇报用 `design-impact-reporting`。

**只有一个方案，想先探索其他可能。**
用 `parallel-concepts` 生成用户行为上有差异的方案，再用 `concept-selection` 根据事先约定的标准做选择。`/prototyping-testing:explore-options` 可以串联完成两步。

## 容易混淆的技能

下表说明相近技能的边界；每个技能自身的英文描述也保留了这些区分。

| 相近技能或命令 | 何时使用前者 | 何时使用后者 |
| --- | --- | --- |
| `color-system` / `/ui-design:color-palette` | 理解色阶、语义角色和对比度规则 | 完整执行配色流程并输出方案 |
| `accessibility-audit` / `accessibility-test-plan` | 评估已有设计或实现 | 安排真实辅助技术用户参与测试 |
| `data-visualization` / `color-system` | 选择图表类型和信息编码 | 定义图表使用的基础色阶 |
| `visual-hierarchy` / `critique-visual-hierarchy` | 组织新设计的视觉层级 | 评审已有页面 |
| `design-token` / `design-token-audit` | 建立设计变量体系 | 检查已有变量是否被绕过 |
| `journey-map` / `experience-map` | 描述一类用户的一条完整路径 | 梳理跨产品或跨渠道体验 |
| `experience-map` / `service-blueprint` | 只描述用户可见层 | 同时涉及员工和后台运营 |
| `usability-test-plan` / `test-scenario` | 规划整体研究 | 编写研究中的具体任务 |
| `form-design` / `error-handling-ux` | 设计一个表单 | 规划产品级错误策略 |
| `design-brief` / `north-star-vision` | 启动某个具体项目 | 确定跨项目的长期愿景 |
| `design-critique` / `heuristic-evaluation` | 组织多人设计评审 | 专家依据启发式原则独立评估 |
| `parallel-concepts` / `prototype-strategy` | 确定探索多少方向、方向如何不同 | 确定原型保真度和制作方法 |
| `concept-selection` / `opportunity-framework` | 在同一问题的多个方案间选择 | 选择值得解决的问题 |
| `concept-selection` / `a-b-test-design` | 制作前按预设标准做选择 | 通过线上流量验证可发布改动 |
| `behavioural-analytics` / `metrics-definition` | 解读已有数据 | 在采集前决定衡量什么 |
| `behavioural-analytics` / `a-b-test-design` | 从数据中定位问题 | 验证具体改动是否产生因果效果 |
| `behavioural-analytics` / `design-impact-reporting` | 理解数据含义 | 向相关方说明结果 |
| `qual-quant-triangulation` / `affinity-diagram` | 处理数据与研究证据的冲突 | 单独综合定性资料 |
| `qual-quant-triangulation` / `behavioural-analytics` | 数据和研究结论冲突 | 只需解读数据 |

## 按阶段查找全部技能

每个阶段内按英文技能标识排序。保留英文名称，方便直接定位文件和调用技能。

<!-- BEGIN GENERATED INDEX -->

### 发现 (14)

理解用户、使用场景和真实问题。

| 适用场景 | 技能 | 插件 |
| --- | --- | --- |
| 需要综合多次研究或多个来源 | `affinity-diagram` | design-research |
| 接手已有产品数据，需要解释用户流失 | `behavioural-analytics` | design-research |
| 已经完成卡片分类研究 | `card-sort-analysis` | design-research |
| 需要观察持续数天或数周的行为 | `diary-study-plan` | design-research |
| 需要快速共享对用户的理解 | `empathy-map` | design-research |
| 即将开展用户访谈 | `interview-script` | design-research |
| 需要围绕用户动机重新思考功能 | `jobs-to-be-done` | design-research |
| 需要改善已有用户体验 | `journey-map` | design-research |
| 行为数据与用户研究结论不一致 | `qual-quant-triangulation` | design-research |
| 相同研究被反复开展 | `research-repository` | design-research |
| 刚结束一场访谈 | `summarize-interview` | design-research |
| 需要较大范围的定量调研 | `survey-design` | design-research |
| 需要规划完整的可用性研究 | `usability-test-plan` | design-research |
| 设计决策需要统一的用户参照 | `user-persona` | design-research |

### 定义 (12)

明确问题、确立方向，并确定优先事项。

| 适用场景 | 技能 | 插件 |
| --- | --- | --- |
| 需要与业务相关方沟通设计价值 | `business-design` | ux-strategy |
| 需要了解其他产品的实际做法 | `competitive-analysis` | ux-strategy |
| 问题主要在内容本身 | `content-strategy` | ux-strategy |
| 需要启动某个具体项目 | `design-brief` | ux-strategy |
| 相同设计取舍被反复争论 | `design-principles` | ux-strategy |
| 体验跨越多个产品或渠道 | `experience-map` | ux-strategy |
| 需要整理已有内容结构 | `information-architecture` | ux-strategy |
| 需要决定衡量什么 | `metrics-definition` | ux-strategy |
| 长期方向缺失或存在争议 | `north-star-vision` | ux-strategy |
| 想法多于可投入的资源 | `opportunity-framework` | ux-strategy |
| 体验涉及员工协作或后台运营 | `service-blueprint` | ux-strategy |
| 需要协调不同相关方的目标 | `stakeholder-alignment` | ux-strategy |

### 设计 (45)

设计布局、交互、动效和文案。

| 适用场景 | 技能 | 插件 |
| --- | --- | --- |
| 需要解释外观与感知易用性的关系 | `aesthetic-usability` | ui-design |
| 需要调整具体动画的表现 | `animation-principles` | interaction-design |
| 需要建立完整配色体系 | `color-system` | ui-design |
| 通过语音或对话进行交互 | `conversational-ux` | interaction-design |
| 已有浅色配色，需要适配深色模式 | `dark-mode-design` | ui-design |
| 需要选择图表及信息编码方式 | `data-visualization` | ui-design |
| 需要排查迟缓感或制定性能预算 | `doherty-threshold` | interaction-design |
| 需要处理多个流程中的错误体验 | `error-handling-ux` | interaction-design |
| 系统需要确认操作成功或状态变化 | `feedback-patterns` | interaction-design |
| 需要确定控件尺寸和位置，尤其是触摸操作 | `fitts-law` | interaction-design |
| 需要设计一个完整表单 | `form-design` | interaction-design |
| 操作依赖滑动、拖拽或长按等手势 | `gesture-patterns` | interaction-design |
| 页面同时呈现过多选项 | `hicks-law` | interaction-design |
| 需要统一插画风格 | `illustration-style` | ui-design |
| 设计功能合格，但体验缺乏情感温度 | `interfaces-that-feel` | interaction-design |
| 需要判断是否改变用户熟悉的交互模式 | `jakobs-law` | interaction-design |
| 需要减少边框或通过留白暗示结构 | `law-of-closure` | ui-design |
| 需要通过容器边界表达分组 | `law-of-common-region` | ui-design |
| 需要组织步骤、对齐内容或设计轮播和时间轴 | `law-of-continuity` | ui-design |
| 需要设计弹窗、遮罩或层次深度 | `law-of-figure-ground` | ui-design |
| 需要仅通过间距表达分组 | `law-of-proximity` | ui-design |
| 需要通过一致外观表达关联 | `law-of-similarity` | ui-design |
| 需要建立页面结构 | `layout-grid` | ui-design |
| 内容或操作结果需要等待 | `loading-states` | interaction-design |
| 需要向研发交付单项交互 | `micro-interaction-spec` | interaction-design |
| 需要给字段、菜单或步骤分组 | `millers-law` | interaction-design |
| 需要按已有设计规范画 App 页面或调整列表细节 | `mobile-app-foundation` | ui-design |
| 需要确定移动端弹层的尺寸、焦点、键盘和返回状态 | `mobile-app-overlays` | interaction-design |
| 需要决定用户如何在各部分之间移动 | `navigation-patterns` | interaction-design |
| 需要设计用户首次使用体验 | `onboarding-design` | interaction-design |
| 需要把后台管理需求画成可编辑的页面与确认弹窗 | `op-admin-design` | ui-design |
| 需要设计完成、庆祝或取消的时刻 | `peak-end-rule` | interaction-design |
| 需要交付原生移动应用 | `platform-conventions` | ui-design |
| 需要调整正文行长和阅读舒适度 | `readable-measure` | ui-design |
| 需要适配多个屏幕尺寸 | `responsive-design` | ui-design |
| 用户需要检索，而非浏览内容 | `search-ux` | interaction-design |
| 需要安排菜单、列表或步骤的顺序 | `serial-position-effect` | interaction-design |
| 需要统一组件内部和组件之间的间距 | `spacing-system` | ui-design |
| 组件有多个相互关联且需穷尽的状态 | `state-machine` | interaction-design |
| 需要决定由系统还是用户承担复杂性 | `teslers-law` | interaction-design |
| 需要建立字体层级体系 | `typography-scale` | ui-design |
| 新界面缺少统一视觉方向，或明确要求重新设计 | `ui-art-direction` | ui-design |
| 需要组织新页面的视觉优先级 | `visual-hierarchy` | ui-design |
| 需要突出一个主要操作 | `von-restorff-effect` | ui-design |
| 需要设计进度、草稿保存或回访提示 | `zeigarnik-effect` | interaction-design |

### 系统化 (11)

把重复的设计决策沉淀为组件、设计变量（Token）和规范。

| 适用场景 | 技能 | 插件 |
| --- | --- | --- |
| 需要评估现有设计或实现的无障碍表现 | `accessibility-audit` | design-systems |
| 需要定义组件库中的单个组件 | `component-spec` | design-systems |
| 多个团队共同维护设计系统 | `design-system-governance` | design-systems |
| 需要建立设计变量体系 | `design-token` | design-systems |
| 需要统一设计系统文档结构 | `documentation-template` | design-systems |
| 需要统一图标规范 | `icon-system` | design-systems |
| 产品需要面向多种语言或地区 | `localization-design` | design-systems |
| 需要统一产品动效规范 | `motion-system` | design-systems |
| 命名不一致，或需要从头制定规则 | `naming-convention` | design-systems |
| 需要记录反复出现的解决方案 | `pattern-library` | design-systems |
| 同一设计系统需要支持多个主题 | `theming-system` | design-systems |

### 验证 (37)

通过用户测试、启发式评估和视觉评审检查设计效果。

| 适用场景 | 技能 | 插件 |
| --- | --- | --- |
| 改动可以通过较大规模的定量数据衡量 | `a-b-test-design` | prototyping-testing |
| 需要邀请真实辅助技术用户参与测试 | `accessibility-test-plan` | prototyping-testing |
| 玩法没有现成模板，需要按规则实现交互 | `business-logic-design` | prototyping-testing |
| 营销 H5 需要素材规划 | `campaign-asset-planning` | prototyping-testing |
| 营销 H5 需要创意方向 | `campaign-creative-concept` | prototyping-testing |
| 活动原型需要升级为商业化 H5 体验 | `campaign-h5-art-direction` | prototyping-testing |
| 营销 H5 需要操作反馈 | `campaign-interaction-feel` | prototyping-testing |
| 营销 H5 需要活动主视觉 | `campaign-key-visual` | prototyping-testing |
| 营销 H5 需要活动动效 | `campaign-motion-design` | prototyping-testing |
| 营销 H5 需要营销视觉验收 | `campaign-visual-review` | prototyping-testing |
| 需要验证用户是否能找到入口 | `click-test-plan` | prototyping-testing |
| 需要在同一问题的多个方案中做选择 | `concept-selection` | prototyping-testing |
| 需要检查现有页面的操作是否易发现 | `critique-affordance` | visual-critique |
| 已有品牌文件，需要检查页面是否符合规范 | `critique-brand-consistency` | visual-critique |
| 需要评审单个页面的配色 | `critique-color` | visual-critique |
| 视觉层级合理，但布局仍不协调 | `critique-composition` | visual-critique |
| 页面信息过载，难以理解 | `critique-information-density` | visual-critique |
| 需要检查页面字体排版 | `critique-typography` | visual-critique |
| 用户注意力落在了错误位置 | `critique-visual-hierarchy` | visual-critique |
| 已有 APP 规范或参考设计稿，需要用于后续设计 | `design-reference-intake` | prototyping-testing |
| 绘制或更新 Figma 原型，需要说明按钮、弹窗和页面如何流转 | `figma-flow-annotations` | prototyping-testing |
| 将已确定的设计方案绘制或精修到 Figma | `figma-native-ui` | prototyping-testing |
| 新建 Figma 原型，或为现有原型补充需求背景、需求文档与评审说明 | `figma-prototype-documentation` | prototyping-testing |
| 需要专家依据通用原则评估界面 | `heuristic-evaluation` | prototyping-testing |
| 可点击的网页需要逐条验证操作结果 | `interaction-verification` | prototyping-testing |
| 需要在浏览器体验 H5、移动网页或已有原型，并核对状态变化 | `interactive-html-preview` | prototyping-testing |
| 要把原型和业务规则实现成可运行的独立网页 | `interactive-web-implementation` | prototyping-testing |
| 原型只有信息结构，预览需要重新设计视觉层次 | `mobile-web-art-direction` | prototyping-testing |
| 需演示跨页数据联动、边界条件或失败重试 | `mock-data-design` | prototyping-testing |
| 需要可查询、编辑和批量移除的 OP 后台交互预览 | `op-html-preview` | prototyping-testing |
| 团队只有一个方向，正准备直接细化 | `parallel-concepts` | prototyping-testing |
| 需要选择新建、局部修改、纯原型或彩色 UI 的工作流程 | `prototype-strategy` | prototyping-testing |
| 需要将已有原型转为可交互的移动页面 | `prototype-to-ui` | prototyping-testing |
| 已有研究计划，需要编写具体测试任务 | `test-scenario` | prototyping-testing |
| 需要绘制页面级路径和分支 | `user-flow-diagram` | prototyping-testing |
| 需要检查移动网页是否达到设计图效果 | `visual-quality-review` | prototyping-testing |
| 需要在视觉细化前明确页面结构 | `wireframe-spec` | prototyping-testing |

### 交付与沟通 (16)

交付设计、衡量成果，并说明设计价值。

| 适用场景 | 技能 | 插件 |
| --- | --- | --- |
| 需要向外部读者讲述项目成果 | `case-study` | designer-toolkit |
| 需要组织团队设计评审 | `design-critique` | design-ops |
| 长期积累了设计不一致问题 | `design-debt-audit` | design-ops |
| 需要向管理层汇报设计成果 | `design-impact-reporting` | design-ops |
| 需要与伙伴或领导讨论设计取舍 | `design-negotiation` | designer-toolkit |
| 需要验收开发实现 | `design-qa-checklist` | design-ops |
| 需要书面解释设计决策 | `design-rationale` | designer-toolkit |
| 交付过程缺少一致的评审机制 | `design-review-process` | design-ops |
| 需要在数天内完成集中探索 | `design-sprint-plan` | design-ops |
| 已有设计系统，但团队使用不足 | `design-system-adoption` | designer-toolkit |
| 已有设计变量，但怀疑实现绕过了它们 | `design-token-audit` | designer-toolkit |
| 需要向研发交付设计 | `handoff-spec` | design-ops |
| 需要进行内部设计汇报 | `presentation-deck` | designer-toolkit |
| 需要规范日常协作节奏 | `team-workflow` | design-ops |
| 需要交付界面文案 | `ux-writing` | designer-toolkit |
| 设计文件历史与版本管理混乱 | `version-control-strategy` | design-ops |

<!-- END GENERATED INDEX -->
