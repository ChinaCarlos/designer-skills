# 扩展系列目录

本项目的 Claude Code 技能市场收录了以下四个系列。选择与你的任务相符的插件，在 Claude Code 中添加一次市场，再按插件标识安装。例如，要设计 AI 将任务交还给用户时的交互，可以使用以下命令。

```
/plugin marketplace add ChinaCarlos/designer-skills
/plugin install model-interaction-design@designer-skills
```

安装其他插件时，将第二行的 `model-interaction-design` 换成表中对应的插件标识。安装时，Claude Code 会从各系列的独立仓库读取插件源码。具体来源见[技能市场清单](../.claude-plugin/marketplace.json)。常规产品研究、UI 设计与原型测试见[设计实践插件列表](../README.md#插件列表)。

## AI 产品设计

| 设计任务 | 插件标识 |
| --- | --- |
| 设计用户与 AI 轮流主导的流程，明确何时交还控制权，以及出错时如何表达。 | `model-interaction-design` |
| 识别模型行为与用户意图之间的偏差，预判可能造成的伤害。 | `ai-alignment-reasoning` |
| 定义系统的默认行为、限制和拒绝方式。 | `system-behavior-shaping` |
| 评估智能体的行为，分析失败案例，判断用户对结果的信任是否恰当。 | `evaluation` |
| 设计多个智能体如何分工与交接，以及用户如何了解工作进度。 | `design-agent-orchestration` |
| 组织提示词和上下文，明确模型在完成任务时需要哪些信息。 | `prompt-architecture` |

## UX 项目管理

| 项目任务 | 插件标识 |
| --- | --- |
| 制定 UX 路线图，梳理依赖关系，按团队产能排定优先级。 | `program-planning` |
| 识别利益相关方，准备进度汇报、共识会议与问题升级沟通。 | `stakeholder-comms` |
| 跟进交付周期，处理风险和阻塞，检查上线准备并组织复盘。 | `delivery-execution` |
| 约定跨团队的需求入口、职责分工、决策记录及共同目标。 | `cross-functional-alignment` |
| 选择项目健康指标，用仪表盘和影响报告跟踪设计投入与成效。 | `measurement-ops` |
| 设计团队工作流程，明确治理方式、例会安排和规模扩大后的协作规则。 | `process-design` |

## 设计领导力

| 管理任务 | 插件标识 |
| --- | --- |
| 准备一对一沟通、反馈、绩效评估和个人成长计划。 | `people-management` |
| 规划招聘和作品集评审，帮助新人融入团队，建立心理安全感。 | `team-building` |
| 定义设计愿景和组织级原则，论证投入并安排项目优先级。 | `design-strategy` |
| 向管理层说明设计价值，争取资源并推动跨组织支持。 | `org-influence` |
| 安排多团队设计评审和规划周期，明确决策与授权方式。 | `operating-cadence` |
| 在团队变革、冲突调解和人才辅导中选择合适的领导方式。 | `leadership-craft` |

## 包容性设计

| 设计任务 | 插件标识 |
| --- | --- |
| 降低认知负担，改善寻路、注意力、记忆与错误恢复体验。 | `cognitive-accessibility` |
| 为不同的行动、感知和沟通方式提供多种交互途径。 | `inclusive-interaction` |
| 编写适合屏幕阅读器、不同认知需求和阅读水平的内容。 | `accessible-content` |
| 在用户故事、画像和使用场景中纳入残障用户的需求。 | `inclusive-personas` |
| 设计能响应个人偏好和使用需求的自适应界面。 | `adaptive-interfaces` |
| 记录无障碍设计决策及理由，帮助不同团队持续维护。 | `accessibility-decisions` |
