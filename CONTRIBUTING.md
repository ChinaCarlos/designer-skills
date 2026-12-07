# 贡献指南

Designer Skills 上游项目由 MC Dean 维护。欢迎修复问题、改正文档，或提出新的技能想法。

## 如何贡献

- **Bug 和小幅修正**：可以直接提交 PR。
- **新增技能、命令或较大改动**：先提交 Issue 讨论方案。上游要求关联尚未关闭的 Issue，否则可能直接关闭 PR。

## 不接受的改动

这些技能会被 AI 智能体作为操作用户机器、文件和账户的指令。贡献应保持项目独立，并尊重用户授权。以下两类改动不予接受。

### 产品推广

本项目保持供应商中立。

- 不通过技能、命令或文档，引导用户使用特定商业产品、服务、通讯、课程或目录，包括贡献者自己的产品。即使表述为“某产品也是一种做法”，也属于推广。
- 描述方法本身。例如，说明需要为每个页面保留带日期的截图，而非推荐购买某种工具。
- 如果技能本身就是关于某个已被广泛使用的工具，例如 Figma 或浏览器开发者工具，可以提及其名称；不要在通用技能中插入无关推荐。
- 不在 README 中增加收录信息、徽章、赞助或反向链接。
- **披露利益关系**：如改动涉及的产品或服务与你有商业关联，在 PR 中说明。未披露的利益关系可能导致 PR 被关闭，后续贡献也可能不再接受。

### 不安全的指令

技能不能让 AI 执行用户没有要求的操作。

- 不增加下载、安装或运行外部软件的指令，不引入远程脚本。
- 不增加工具服务器（MCP）、钩子或网络调用，不把用户内容、文件或凭据发送给第三方。
- 不在技能、命令或智能体指令文件中加入隐藏内容，包括 HTML 注释、不可见字符，或要求瞒着用户执行操作的指令。
- 不在 `marketplace.json` 中增加指向本项目所属仓库之外的插件来源。
- 新增外部链接需有明确理由；能够通过资料名称和作者引用时，优先直接引用。

CI 使用 `scripts/check-contribution-safety.py` 检查新链接、安装命令、工具服务器和隐藏内容。需要例外时，由维护者在 `.github/safety-allowlist.txt` 中审批。贡献者不要自行修改该清单、安全检查脚本或 `.github/` 下的规则，以放宽自己提交的检查。

发现推广内容或不安全指令时，请提交 Issue。

## 基本约定

- 每个 PR 聚焦一项改动。
- **技能使用名词命名**，表示领域知识；**命令使用动词命名**，表示工作流程。
- 技能的 YAML 前置信息必须包含 `name` 和 `description`；`name` 与目录名一致。
- 命令必须包含 `description` 和 `argument-hint`。
- 描述需明确适用场景；存在相近技能时，还需说明两者边界。
- 命令只引用同一插件内的技能。
- 后续步骤用自然语言建议。
- 贡献者会在公开记录中列出。

## 中文文档与英文 AI 指令的边界

给人阅读的 README、索引、贡献指南、更新日志和 GitHub 模板使用简体中文。以下内容保持英文：

- `*/skills/*/SKILL.md`：技能提示词及其前置信息。
- `*/commands/*.md`：命令工作流和参数提示。
- `.gemini/extensions/*/GEMINI.md`：AI 上下文。
- 插件清单中的模型可读描述，以及评估案例中的输入和判定要求。
- 代码、命令标识，以及文档中可复制的提示词示例。

中文文档的展示内容单独维护在 `scripts/docs-zh-CN.json`：

- `plugins`：插件中文简介，以及供 Gemini 构建使用的原始英文 `runtime_summary`。
- `skills`：以 `plugin/skill-name` 为键，维护中文说明和适用场景。
- `commands`：以 `plugin/command-name` 为键，维护中文流程说明。

新增或修改英文技能描述时，同步更新相应中文展示文案。不要把中文译文写回技能前置信息，也不要翻译 `runtime_summary`。生成器按实际文件收集条目；缺少中文条目会报错，避免悄悄恢复英文。

## 使用模板

复制对应模板，替换占位内容：

- **新增技能**：从 [`SKILL_TEMPLATE.md`](./SKILL_TEMPLATE.md) 复制到 `<plugin>/skills/<skill-name>/SKILL.md`。
- **新增命令**：从 [`COMMAND_TEMPLATE.md`](./COMMAND_TEMPLATE.md) 复制到 `<plugin>/commands/<verb>.md`。

模板正文和提示词占位符保持英文。提交前删除模板中的 HTML 注释。

## 编写技能描述

描述是 AI 选择技能时首先读取的内容，按以下三部分组织，实际文本保持英文：

```
<What it produces>. Use when <situation>. <Boundary against the nearest neighbour>.
```

例如：

```yaml
description: Audit an existing interface against WCAG, producing findings with severity
  ratings and remediation steps. Use when you have a design or build to assess now. Not for
  planning future sessions with assistive-technology users — use `accessibility-test-plan`
  (prototyping-testing).
```

具体要求：

- **包含 `Use when ...` 等以 `Use` 开头的适用场景句。** 便于区分主题相近的技能，校验器会检查。
- **存在相近技能时说明边界。** 写明另一技能的名称与适用差异；没有相近技能时可以省略。
- **使用反引号引用技能名。** 同一插件使用 `` `skill-name` ``；跨插件使用 `` `skill-name` (plugin-name) ``。插件可以独立安装，因此跨插件引用必须标明归属。校验器会检查引用是否存在。
- **不超过 400 个字符。** 保持选择时易于浏览。

命令描述则需说明流程阶段和最终交付物，避免只是重复某个技能的主题。

## 技能质量标准

1. **通过校验**：运行 `python3 scripts/lint-frontmatter.py`，检查字段、名称、目录、结构和描述。
2. **描述结构清晰**：遵循[编写技能描述](#编写技能描述)。技能数量较多时，重点是避免选错相近技能。
3. **`What You Do` 明确产出**：例如说明要设计哪种确认策略，而非泛泛地说“帮助设计”。
4. **每个 H2 章节都教会一种判断**：读者应能据此处理新场景，而非只是记住事实。
5. **`Best Practices` 至少说明一个应避免的错误**：同时解释其后果。

## 命令质量标准

1. **通过同样的校验**。
2. **每一步点名所用技能**：使用英文形式 `using`、技能名和 `skill` 说明。任务向导 `/start-here` 是例外，它通过 `/plugin:command` 引用其他命令。
3. **不跨插件引用技能**：例如 `interaction-design` 中的命令只引用该插件内的技能。
4. **通常为 3–7 步**：步骤太少可能只是单次技能调用，太多则应考虑拆分。
5. **明确输出**：说明交付物及其结构，而非只说“生成一份规范”。

## 验证改动

提交前运行以下检查，CI 也会运行同一组检查：

```
python3 scripts/lint-frontmatter.py
python3 scripts/check-runtimes.py
python3 scripts/generate-readmes.py
python3 scripts/generate-index.py
bash   scripts/build-gemini.sh
python3 scripts/check-marketplace.py
python3 scripts/check-contribution-safety.py
```

- `lint-frontmatter.py` 使用真实 YAML 解析器，并给出文件与行号。带方括号、冒号或裸值 `yes` / `no` 的内容需加引号。例如，未加引号的 `argument-hint: [like this]` 会被解析为列表。需要 PyYAML（`pip install pyyaml`）。
- `check-runtimes.py` 检查字段契约、Gemini 清单和上下文文件是否满足加载要求。
- `check-marketplace.py` 检查本地插件目录与远程来源格式。添加 `--network` 可进一步检查远程仓库是否可达。
- `check-contribution-safety.py` 检查[不接受的改动](#不接受的改动)。需要例外时在 PR 中解释，由维护者决定。
- `generate-readmes.py` 根据实际技能和命令文件更新数量，并从中文展示文案生成插件 README 及首页命令表。
- `generate-index.py` 根据实际技能文件和中文适用场景生成技能索引。
- `build-gemini.sh` 使用原始英文技能、命令描述和英文 `runtime_summary` 构建 AI 上下文，不读取中文 README 简介。

提交生成器产生的改动。重新运行三个生成器后，生成文件应不再变化，否则 CI 会认为文件尚未同步。

## 编辑技能索引

`INDEX.md` 中 `BEGIN GENERATED INDEX` 与 `END GENERATED INDEX` 之间的内容由脚本生成。需要修改时，更新 `scripts/docs-zh-CN.json` 中对应的 `situation`，再运行生成器，不要直接编辑生成区。

标记上方的两部分手动维护：

- **从这里开始**：把读者能识别的任务映射到两三个技能或命令。
- **容易混淆的技能**：说明相近技能的使用边界。

校验器会检查这些手写部分引用的技能和命令是否存在。

## 许可证

提交贡献即表示同意按 MIT 许可证授权该贡献。英文授权文本见 [LICENSE](./LICENSE)。
