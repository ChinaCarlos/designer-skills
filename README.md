# 设计师技能包（Designer Skills Pack）

把设计知识、判断方法和工作流程写成 AI 智能体可以使用的技能，覆盖从用户研究到界面、交互、评审和交付的设计过程。

本项目的技能市场汇集五个系列，合计 **279 个技能、76 个命令、33 个插件**（2026-12-10 按市场索引核对，包含外部集合），支持以下工具：

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code)
- [Gemini CLI](https://github.com/google-gemini/gemini-cli)

总数包含另外四个仓库；本仓库内的数量见下文。

**不知道该用哪个技能？先看[技能索引](./INDEX.md)。** 索引按实际任务组织，并列出了容易混淆的技能。

## 中文说明与英文指令

本项目提供简体中文使用文档。供 AI 执行的技能提示词、命令工作流、技能选择描述、Gemini 指令和代码保持英文；插件名、技能名、文件名及命令标识也保持不变。

文档中的代码块和提示词示例保留英文，方便直接复制使用。中文展示文案单独维护在 `scripts/docs-zh-CN.json`，不会替换 AI 实际加载的指令。

## 快速开始

在 Claude Code 中添加本项目的技能市场，即可按任务安装插件。

**1. 准备 Claude Code。** 安装并登录 Claude Code，具体可用方式和账户要求以官方说明为准。

**2. 添加技能市场。** 在 Claude Code 中输入：

```
/plugin marketplace add ChinaCarlos/designer-skills
```

这一步只添加技能来源，尚未安装插件。

**3. 按需安装插件。** 输入 `/plugin`，进入 **Discover** 标签页，选择需要的插件并安装。支持键盘选择的界面中，可以使用方向键移动、空格勾选、回车确认。

**4. 不确定从哪里开始时，使用任务向导。** 安装 `designer-toolkit` 后，输入 `/designer-toolkit:start-here` 并说明当前任务。它会推荐现在运行的一个命令、后续两个命令，以及可以跳过的阶段。

### 只安装设计实践相关插件

在 Discover 列表中只选择 design-research、design-systems、ui-design、interaction-design 等设计插件。无需一次安装全部内容，可以随时补充。

### 只使用某个系列

添加技能市场后，可以只安装需要的插件。例如，要检查页面文案是否适合屏幕阅读器，在 Claude Code 中输入

```
/plugin install accessible-content@designer-skills
```

其他插件的用途见[扩展系列目录](./docs/collections.md)。

### 使用 Gemini CLI

本仓库的九个设计实践插件也提供 Gemini CLI 扩展。在需要使用扩展的项目根目录执行

```
git clone https://github.com/ChinaCarlos/designer-skills /tmp/designer-skills
mkdir -p .gemini/extensions
cp -r /tmp/designer-skills/.gemini/extensions/. .gemini/extensions/
```

## 五个技能系列

| 系列 | 插件数 | 覆盖范围 |
| --- | --- | --- |
| [设计实践](#插件列表) | 9 | 用户研究、设计系统、UX 策略、UI、交互、原型与测试、设计运营、设计师工具和视觉评审。 |
| [AI 产品设计](./docs/collections.md#ai-产品设计) | 6 | 模型交互、对齐推理、系统行为、评估、智能体协作和提示词架构。 |
| [UX 项目管理](./docs/collections.md#ux-项目管理) | 6 | 规划、相关方沟通、交付、跨职能协作、度量和流程设计。 |
| [设计领导力](./docs/collections.md#设计领导力) | 6 | 人员管理、团队建设、战略、组织影响力、运作节奏和领导方法。 |
| [包容性设计](./docs/collections.md#包容性设计) | 6 | 认知无障碍、包容性交互、无障碍内容、包容性用户画像、自适应界面和无障碍决策。 |

另外四个系列分别维护在独立仓库中。本仓库的技能市场配置同时提供它们的安装入口，但它们的文件并不包含在当前仓库中。

---

## 设计实践（本仓库）

覆盖研究、策略、UI、交互、设计系统和交付。**本仓库包含 115 个技能、34 个命令，分属 9 个插件。**

### 插件列表

| 插件 | 技能数 | 命令数 | 说明 |
| --- | --- | --- | --- |
| design-research | 14 | 4 | 定性与定量用户研究，包括画像、同理心地图、旅程、访谈、可用性测试、卡片分类、问卷、行为分析与交叉验证。 |
| design-systems | 11 | 3 | 设计变量（Token）、组件、无障碍、主题、动效、治理和本地化。 |
| ux-strategy | 12 | 3 | 竞品分析、设计原则、体验地图、信息架构、内容策略和服务蓝图。 |
| ui-design | 20 | 5 | 布局网格、色彩、字体排版、响应式、数据可视化、视觉感知原则和平台规范。 |
| interaction-design | 22 | 5 | 微动效、状态机、手势、反馈、认知规律、表单、新手引导、导航、搜索和对话体验。 |
| prototyping-testing | 13 | 5 | [原型保真度与技能编排](./docs/requirements/prototype-fidelity.md)、[Figma 交互流转标注](./docs/requirements/figma-flow-annotations.md)、可用性测试、启发式评估和 A/B 实验。 |
| design-ops | 9 | 3 | 设计评审、交付规格、冲刺计划、团队流程、设计债务和成果汇报。 |
| designer-toolkit | 7 | 4 | 设计依据、演示汇报、案例、界面文案、设计系统推广和设计协商。 |
| visual-critique | 7 | 2 | 视觉层级、品牌一致性、构图、字体排版、色彩、操作暗示和信息密度评审。 |

这九个插件都位于本仓库中，没有单独的仓库。添加技能市场后，可以按名称安装，例如：

```
/plugin install ux-strategy@designer-skills
```

### 全部命令

| 命令 | 插件 | 说明 |
| --- | --- | --- |
| `/design-ops:handoff` | design-ops | 完成设计交付流程，整理规格、尺寸、素材、状态和 QA 清单，形成研发可用的交付包。 |
| `/design-ops:plan-sprint` | design-ops | 完成从问题界定、日程与练习安排到原型测试计划的设计冲刺规划。 |
| `/design-ops:setup-workflow` | design-ops | 建立团队工作机制，涵盖协作节奏、任务流、工具、评审节点和版本管理。 |
| `/design-research:discover` | design-research | 围绕产品或功能完成用户画像、同理心地图和旅程地图，形成完整的探索研究。 |
| `/design-research:interview` | design-research | 准备访谈提纲，或将访谈记录整理为结构化洞察。 |
| `/design-research:synthesize` | design-research | 将研究资料整理为亲和图、主题和可执行洞察。 |
| `/design-research:test-plan` | design-research | 制定完整可用性研究计划，包括研究问题、参与者标准、任务、指标和主持指南。 |
| `/design-systems:audit-system` | design-systems | 全面检查已有设计系统的一致性、完整性和无障碍表现。 |
| `/design-systems:create-component` | design-systems | 编写完整组件规格，涵盖属性、状态、变体、无障碍和文档。 |
| `/design-systems:tokenize` | design-systems | 从已有设计或样式表提取设计变量（Token），整理命名、结构和主题映射。 |
| `/designer-toolkit:build-presentation` | designer-toolkit | 规划设计汇报的受众、叙事结构及论证依据。 |
| `/designer-toolkit:start-here` | designer-toolkit | 根据当前任务推荐一个起始命令、后续两个命令，以及可以跳过的阶段。 |
| `/designer-toolkit:write-case-study` | designer-toolkit | 编写作品集案例，涵盖项目背景、过程、成果和配图。 |
| `/designer-toolkit:write-rationale` | designer-toolkit | 说明设计决策与用户需求、业务目标和设计原则之间的关系。 |
| `/interaction-design:design-form` | interaction-design | 完整设计表单的结构、决策点、分组、校验、错误处理及完成流程。 |
| `/interaction-design:design-interaction` | interaction-design | 为功能或组件设计完整交互流程。 |
| `/interaction-design:design-onboarding` | interaction-design | 设计首次使用体验，包括激活路径、渐进式展示和首次获得价值的时机。 |
| `/interaction-design:error-flow` | interaction-design | 规划错误预防、发现、提示及恢复路径。 |
| `/interaction-design:map-states` | interaction-design | 梳理组件状态、事件、转换条件和边界情况。 |
| `/prototyping-testing:evaluate` | prototyping-testing | 依据启发式原则开展专家评估，输出严重程度和修复建议。 |
| `/prototyping-testing:experiment` | prototyping-testing | 制定 A/B 实验的假设、变体、主要指标和样本量。 |
| `/prototyping-testing:explore-options` | prototyping-testing | 明确决策问题，探索行为上不同的多个方案，逐一检验并记录最终取舍。 |
| `/prototyping-testing:prototype-plan` | prototyping-testing | 为设计项目制定原型制作与测试计划。 |
| `/prototyping-testing:test-plan` | prototyping-testing | 选择测试方法，并规划任务场景、点击测试和无障碍覆盖。 |
| `/ui-design:color-palette` | ui-design | 定义色阶、语义映射、对比度、深色模式和图表颜色，输出带说明的配色方案。 |
| `/ui-design:design-screen` | ui-design | 根据描述或需求设计完整页面布局。 |
| `/ui-design:platform-audit` | ui-design | 检查设计是否符合 iOS 和 Android 的导航、控件、字体与平台规范。 |
| `/ui-design:responsive-audit` | ui-design | 检查各断点下的布局、触摸目标和内容重排。 |
| `/ui-design:type-system` | ui-design | 建立字号、字重、行高、行长和响应式字体体系。 |
| `/ux-strategy:benchmark` | ux-strategy | 比较多个竞品的设计模式，分析差距和机会。 |
| `/ux-strategy:frame-problem` | ux-strategy | 将模糊的设计挑战转化为明确的问题、约束和判断标准。 |
| `/ux-strategy:strategize` | ux-strategy | 为产品或功能领域制定完整 UX 策略。 |
| `/visual-critique:critique-screen` | visual-critique | 从七个维度完整评审页面，输出按优先级排列的修改清单。 |
| `/visual-critique:critique-ux` | visual-critique | 聚焦操作暗示、信息密度和视觉层级开展 UX 评审，输出修改优先级。 |

## 技能与命令有什么区别？

**技能（Skill）** 是领域知识单元，通常使用名词命名，告诉 AI 如何处理某一设计问题，例如创建用户画像、定义设计变量或编写不带诱导性的访谈问题。

**命令（Command）** 是工作流程，通常使用动词命名，将多个技能串联完成一项任务。例如，`/design-research:discover` 会组织用户画像、同理心地图和旅程地图。

日常使用通常从命令开始，由命令调用相应技能。也可以在提示词中直接指定技能。

## 根据任务选择起点

### 从零开始设计新产品

先开展研究，验证对用户和问题的理解：

```
/design-research:discover
```

说明要做的产品、目标用户和待解决的问题。AI 会帮助组织研究，并指出尚未验证的假设；真实的用户证据仍需由研究提供。

之后可依次使用：

- `/ux-strategy:frame-problem`：明确设计问题、约束和判断标准。
- `/ui-design:design-screen`：设计页面布局。
- `/interaction-design:design-interaction`：补充交互流程、状态和动效。
- `/design-systems:create-component`：把重复模式整理成组件规范。

**建议至少安装：** design-research、ux-strategy、ui-design、interaction-design。

### 优化已有产品

先评审当前页面：

```
/visual-critique:critique-screen
```

提供页面截图，获得按优先级整理的视觉层级、品牌、构图、字体等问题清单，再决定改进范围。

按需要继续：

- `/prototyping-testing:evaluate`：进行更全面的启发式评估。
- `/design-ops:handoff`：整理研发交付规格。
- `/design-systems:audit-system`：检查设计系统中的一致性和历史问题。

**建议至少安装：** visual-critique、prototyping-testing、design-ops。

### 只需要某个交付物

| 交付物 | 插件 | 命令 |
| --- | --- | --- |
| 用户画像 | design-research | — |
| 访谈提纲 | design-research | `/design-research:interview` |
| 用户旅程地图 | design-research | — |
| 竞品分析 | ux-strategy | `/ux-strategy:benchmark` |
| 配色方案 | ui-design | `/ui-design:color-palette` |
| 字体体系 | ui-design | `/ui-design:type-system` |
| 组件规格 | design-systems | `/design-systems:create-component` |
| 设计变量 | design-systems | `/design-systems:tokenize` |
| 可用性测试计划 | prototyping-testing | `/prototyping-testing:test-plan` |
| 研发交付文档 | design-ops | `/design-ops:handoff` |
| 设计依据 | designer-toolkit | `/designer-toolkit:write-rationale` |
| 作品集案例 | designer-toolkit | `/designer-toolkit:write-case-study` |

完整技能列表见[技能索引](./INDEX.md)，其中也包括没有独立命令入口的技能。

### 设计 AI 产品体验

要设计 AI 出错时的反馈，或者梳理用户何时接管任务，可以从模型交互插件开始。评估模型表现、设计智能体协作流程等任务见 [AI 产品设计目录](./docs/collections.md#ai-产品设计)。

```
/plugin install model-interaction-design@designer-skills
```

## 推荐安装组合

希望覆盖完整设计过程时，可以先安装以下五个插件：

```
/plugin install design-research@designer-skills
/plugin install ux-strategy@designer-skills
/plugin install ui-design@designer-skills
/plugin install design-ops@designer-skills
/plugin install designer-toolkit@designer-skills
```

`designer-toolkit` 提供 `/start-here` 任务向导。不确定使用哪个命令时，可以从它开始；其他插件按任务补充。

## 推荐使用顺序

这些插件可以独立使用，常见顺序为：

**design-research → ux-strategy → ui-design / interaction-design → design-systems → design-ops**

研究支撑策略，策略指导界面，重复的界面模式沉淀为组件，再进入交付与协作。如果某个阶段推进困难，可以回看前一阶段的信息是否充分。

## 为什么做这个项目？

面向人的设计知识往往依赖背景和经验。这个技能包尝试把设计判断写清楚：解决什么问题、何时适用、与相近方法有什么区别，以及应避免哪些错误，帮助 AI 更有依据地开展设计工作。

## 问题反馈

使用不符合预期，或输出不适合实际场景时，请提交 Issue，并尽可能提供使用场景和示例。

## 参与贡献

本仓库接受九个设计实践插件、中文文档和技能市场配置的改动。四个扩展系列的插件源码由各自的仓库维护，来源见[技能市场清单](./.claude-plugin/marketplace.json)。

修复或补充技能时，同步更新相关插件清单。新增技能、命令或结构性改动，先提交 Issue 讨论，再提交 PR。具体规则见[贡献指南](./CONTRIBUTING.md)。

## 社区集成

基于 designer-skills 构建的工具和插件：

| 集成 | 说明 | 维护者 |
| --- | --- | --- |
| design-library-plugin | Claude Code 插件，通过 `/design-process` 使用本技能包，并根据线框图、原型、用户研究、设计冲刺和交付等关键词触发相应流程。 | @zeta92 |

如果希望补充自己的集成，请提交 Issue。

## 许可证与作者

采用 MIT 许可证，原始授权文本见 [LICENSE](./LICENSE)，[中文参考译文](./LICENSE.zh-CN.md)仅供阅读参考。

原作者：MC Dean · [作者专栏 MC Percolates](https://marieclairedean.substack.com)
