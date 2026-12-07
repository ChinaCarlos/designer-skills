# design-ops

通过设计评审、交付规范、冲刺计划和团队流程，提高设计协作与交付效率。

## 技能（9）

- **design-critique** — 组织结构化的团队设计评审，明确讨论范围、反馈规则和可执行结论。适合多人参与的评审会议；个人专家评估使用 `heuristic-evaluation` (prototyping-testing)。
- **design-debt-audit** — 盘点产品中积累的设计不一致问题并确定修复优先级。设计变量覆盖检查使用 `design-token-audit` (designer-toolkit)；WCAG 问题使用 `accessibility-audit` (design-systems)。
- **design-impact-reporting** — 用业务相关方能理解的语言，说明设计对业务和用户体验的贡献。若要先确定衡量指标，使用 `metrics-definition` (ux-strategy)。
- **design-qa-checklist** — 制定检查清单，验证实现是否符合设计。开发前的交付规格使用 `handoff-spec`。
- **design-review-process** — 建立评审标准、检查节点和审批流程。若只需组织一次评审会议，使用 `design-critique`。
- **design-sprint-plan** — 规划从问题界定到原型测试的设计冲刺。持续性的团队工作节奏使用 `team-workflow`。
- **handoff-spec** — 编写尺寸、行为、素材、状态及边界情况等交付规格。实现验收使用 `design-qa-checklist`；通用组件库规格使用 `component-spec` (design-systems)。
- **team-workflow** — 设计任务管理、协作机制和工具使用流程。限时设计冲刺使用 `design-sprint-plan`。
- **version-control-strategy** — 制定设计文件、组件和资源库的分支、命名及发布规则。设计系统的贡献规则使用 `design-system-governance` (design-systems)。

## 命令（3）

- `/handoff` — 完成设计交付流程，整理规格、尺寸、素材、状态和 QA 清单，形成研发可用的交付包。
- `/plan-sprint` — 完成从问题界定、日程与练习安排到原型测试计划的设计冲刺规划。
- `/setup-workflow` — 建立团队工作机制，涵盖协作节奏、任务流、工具、评审节点和版本管理。

