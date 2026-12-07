# design-systems

构建、记录并维护可扩展的设计系统，涵盖设计变量（Token）、组件、无障碍和主题。

## 技能（11）

- **accessibility-audit** — 依据 WCAG 评估界面，输出问题严重程度和整改建议。与辅助技术用户开展测试的计划使用 `accessibility-test-plan` (prototyping-testing)。
- **component-spec** — 明确组件属性、状态、变体、无障碍和使用规则。通用文档模板使用 `documentation-template`；重复问题的解决模式使用 `pattern-library`。
- **design-system-governance** — 定义贡献、版本、弃用和变更管理机制。推广使用 `design-system-adoption` (designer-toolkit)；设计文件历史管理使用 `version-control-strategy` (design-ops)。
- **design-token** — 定义颜色、间距、字体和层级等设计变量（Token），制定命名与使用规则。检查已有使用情况使用 `design-token-audit` (designer-toolkit)；多品牌映射使用 `theming-system`。
- **documentation-template** — 为组件、模式和规范建立可复用的文档框架。编写单个组件的具体规格使用 `component-spec`。
- **icon-system** — 明确图标网格、尺寸、线条粗细、命名、分类及实现方式。更广泛的插画风格使用 `illustration-style` (ui-design)。
- **localization-design** — 处理文本膨胀、从右向左排版（RTL）、地区格式和文化差异。具体界面文案使用 `ux-writing` (designer-toolkit)。
- **motion-system** — 定义时长、缓动及减少动态效果等动效变量。制作具体动画使用 `animation-principles` (interaction-design)。
- **naming-convention** — 通过规则和示例统一组件、设计变量和图层的命名。设计变量的具体内容使用 `design-token`。
- **pattern-library** — 编写包含问题背景、解决方案、示例和相关模式的条目。单个组件的 API 规格使用 `component-spec`。
- **theming-system** — 通过设计变量分层组织多品牌、深色和高对比度主题。单一配色使用 `color-system` (ui-design)；深色模式细节使用 `dark-mode-design` (ui-design)。

## 命令（3）

- `/audit-system` — 全面检查已有设计系统的一致性、完整性和无障碍表现。
- `/create-component` — 编写完整组件规格，涵盖属性、状态、变体、无障碍和文档。
- `/tokenize` — 从已有设计或样式表提取设计变量（Token），整理命名、结构和主题映射。

