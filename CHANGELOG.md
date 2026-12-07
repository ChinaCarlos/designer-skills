# 更新日志

记录本技能包的重要变更。历史版本和日期沿用上游记录。

---

## [1.0.1] — 2026-07-12

### 修复

- 为命令 YAML 前置信息中的 `argument-hint` 值添加引号，使 Copilot CLI ≥ 1.0.65 能正确解析并加载全部技能（[修复提交 440e222](https://github.com/ChinaCarlos/designer-skills/commit/440e222184ca0c67a8d01aefd24fa65f0d17c06c)）。

---

## [1.0.0] — 2026-06-11

首个稳定版本。将当时 main 分支的状态标记为 v1.0.0，方便集成方固定版本。

### 设计实践系列

- 当时包含 9 个插件、97 个技能和 30 个命令。
- 插件：design-research、design-systems、ux-strategy、ui-design、interaction-design、prototyping-testing、design-ops、designer-toolkit、visual-critique。
- 全部插件支持 Gemini CLI 扩展。

### visual-critique：从 4 个技能扩展为 7 个

新增三个评审维度和第二个命令：

- **critique-color**：对比度、配色一致性、语义颜色和色彩无障碍。
- **critique-affordance**：可点击暗示、状态可见性、主要操作清晰度和操作可发现性。
- **critique-information-density**：认知负荷、内容优先级、浏览方式和渐进式展示。
- `/critique-ux`：聚焦视觉层级、操作暗示和信息密度，适合快速迭代与产品经理主持的评审。
- `/critique-screen`：更新为覆盖全部七个维度。

### 仓库

- 添加 `.gitattributes`，使 GitHub 将 Markdown 识别为主要语言。
- 添加 `CHANGELOG.md`。
- 在 `README.md` 添加快速入门、三种任务起点、交付物查询表、推荐安装组合和使用顺序。

---

## 正式发布前的历史

| 时间 | 变更 |
| --- | --- |
| 2026-06 | 项目从 Skills Suite 更名为 Skills Pack。 |
| 2026-05 | 将完整设计师技能系列汇集到一个技能市场。 |
| 2026-05 | 添加 Gemini CLI 扩展支持。 |
| 2026-04 | 添加 visual-critique 插件，最初包含 4 个技能和 1 个命令。 |
| 2026-04 | 补充 15 个技能，填补各设计插件的覆盖空白。 |
| 2026-04 | 在 ui-design 和 interaction-design 中添加 9 个 UX 设计原则技能。 |
| 2026-03 | 首次发布：6 个设计插件、53 个技能和 23 个命令。 |
