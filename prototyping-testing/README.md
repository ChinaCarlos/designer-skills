# prototyping-testing

通过原型策略、可用性测试、启发式评估和 A/B 实验，规划并验证设计方案。

## 技能（15）

- **a-b-test-design** — 制定 A/B 实验的假设、变体、主要指标和样本量。定性观察行为使用 `test-scenario`。
- **accessibility-test-plan** — 规划辅助技术、参与者标准、WCAG 覆盖和测试流程。专家自行评估设计使用 `accessibility-audit` (design-systems)。
- **click-test-plan** — 规划点击测试，包括截图、任务、成功区域和指标。完整的主持式研究使用 `test-scenario`。
- **concept-selection** — 依据预先确定的标准比较、筛选方案并记录取舍。决定解决哪个问题使用 `opportunity-framework` (ux-strategy)；线上实验使用 `a-b-test-design`。
- **design-reference-intake** — 读取用户提供的 APP 规范、Figma 组件和参考稿，区分明确规则、重复特征、局部例外与推测。
- **figma-flow-annotations** — 在 Figma 原型和流程图上，用可编辑箭头和文字标明控件、触发条件与目标页面或弹窗。优先与原型同组，独立标注组需锁定。
- **figma-native-ui** — 按真实工具能力构建可编辑 Figma UI，补齐字体、渐变、布局等属性并检查实际画面；不假设其他 MCP 的接口可用。
- **heuristic-evaluation** — 根据启发式原则评估设计，标注问题严重程度并给出建议。团队讨论式评审使用 `design-critique` (design-ops)。
- **interactive-html-preview** — 从需求或 Figma 选区生成可操作的 HTML 预览，区分 Studio 工具和独立网页交付。
- **op-html-preview** — 用 Ant Design 6、配套图标和 Day.js 实现后台 HTML 交互，验证筛选、编辑和批量操作。
- **parallel-concepts** — 针对同一问题并行探索多种方案，让差异体现在用户行动而非仅换视觉风格。后续方案选择使用 `concept-selection`。
- **prototype-strategy** — 按任务、保真度和阶段选择技能，仅预读轻量调度入口；专项方法按需读取，不再固定加载整组技能。
- **test-scenario** — 编写场景、任务、成功标准和观察要点。整体研究规划使用 `usability-test-plan` (design-research)。
- **user-flow-diagram** — 绘制入口、操作、决策节点和结果组成的用户流程。更广泛的用户情绪和触点使用 `journey-map` (design-research)。
- **wireframe-spec** — 编写页面布局、内容优先级和关键交互的线框规格。完整视觉设计使用 `layout-grid` (ui-design) 等技能。

## 命令（5）

- `/evaluate` — 依据启发式原则开展专家评估，输出严重程度和修复建议。
- `/experiment` — 制定 A/B 实验的假设、变体、主要指标和样本量。
- `/explore-options` — 明确决策问题，探索行为上不同的多个方案，逐一检验并记录最终取舍。
- `/prototype-plan` — 为设计项目制定原型制作与测试计划。
- `/test-plan` — 选择测试方法，并规划任务场景、点击测试和无障碍覆盖。

