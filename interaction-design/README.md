# interaction-design

设计微动效、状态机、手势、错误处理和反馈，让交互清晰、连贯且易于理解。

## 技能（23）

- **animation-principles** — 运用缓动、分阶段呈现及跟随动作等动画原则。全产品动效变量使用 `motion-system` (design-systems)；完整交互规格使用 `micro-interaction-spec`。
- **conversational-ux** — 设计对话流程、错误恢复和角色风格。图形界面的信息输入使用 `form-design`。
- **doherty-threshold** — 运用多赫蒂阈值，将系统响应控制在 400 毫秒以内以维持操作流畅。无法避免等待时的呈现使用 `loading-states`。
- **error-handling-ux** — 设计错误预防、检测和恢复，包括提示内容、位置和退出路径。单个表单的校验使用 `form-design`。
- **feedback-patterns** — 设计确认、状态更新和通知，让用户知道操作已被响应。等待状态使用 `loading-states`；失败状态使用 `error-handling-ux`。
- **fitts-law** — 运用菲茨定律，根据目标大小和距离优化操作。控制同时呈现的选项数量使用 `hicks-law`。
- **form-design** — 规划字段顺序、分组、校验和完成流程。产品级错误策略使用 `error-handling-ux`；首次注册体验使用 `onboarding-design`。
- **gesture-patterns** — 设计触摸和指针手势，并考虑用户如何发现这些操作。iOS 与 Android 标准手势使用 `platform-conventions` (ui-design)。
- **hicks-law** — 运用希克定律，减少选项数量带来的决策负担。工作记忆的信息容量使用 `millers-law`。
- **interfaces-that-feel** — 从文案、动效和交互层面改善情感共鸣。外观与感知易用性的关系使用 `aesthetic-usability` (ui-design)。
- **jakobs-law** — 运用雅各布定律，考虑用户对其他产品的既有经验。操作系统的具体规范使用 `platform-conventions` (ui-design)。
- **loading-states** — 设计加载指示、骨架屏、乐观更新和逐步呈现。延迟预算使用 `doherty-threshold`；成功确认使用 `feedback-patterns`。
- **micro-interaction-spec** — 完整说明触发条件、规则、反馈、循环和模式。纯动画表现使用 `animation-principles`；多状态组件使用 `state-machine`。
- **millers-law** — 运用米勒定律，将信息组织为约四项一组，以适应工作记忆。减少可选项使用 `hicks-law`。
- **mobile-app-overlays** — 设计确认框、底部面板、抽屉、遮罩和关闭返回行为。
- **navigation-patterns** — 根据产品结构和用户任务选择标签页、抽屉、层级或枢纽导航。底层内容结构使用 `information-architecture` (ux-strategy)。
- **onboarding-design** — 规划激活路径、渐进式展示和首次获得价值的时机。注册表单本身使用 `form-design`。
- **peak-end-rule** — 运用峰终定律，关注最强烈的体验节点和结束时刻。维持流程中的参与感使用 `zeigarnik-effect`。
- **search-ux** — 设计搜索输入、无结果、筛选和结果展示。浏览结构使用 `navigation-patterns`。
- **serial-position-effect** — 运用序列位置效应，考虑首尾项目更容易被记住。突出某个项目使用 `von-restorff-effect` (ui-design)。
- **state-machine** — 用状态、事件和转换建模组件行为。单项交互的反馈和感受使用 `micro-interaction-spec`。
- **teslers-law** — 运用泰斯勒定律，识别流程中不可消除的复杂性及其承担方。减少表面上的选择负担使用 `hicks-law`。
- **zeigarnik-effect** — 运用蔡格尼克效应，考虑未完成任务在记忆中的持续影响。结束时刻的情感体验使用 `peak-end-rule`。

## 命令（5）

- `/design-form` — 完整设计表单的结构、决策点、分组、校验、错误处理及完成流程。
- `/design-interaction` — 为功能或组件设计完整交互流程。
- `/design-onboarding` — 设计首次使用体验，包括激活路径、渐进式展示和首次获得价值的时机。
- `/error-flow` — 规划错误预防、发现、提示及恢复路径。
- `/map-states` — 梳理组件状态、事件、转换条件和边界情况。

