# Designer Skills

给产品、运营、设计师和开发者使用的 AI 设计方法库。你可以在 [Figma Agent Studio](https://github.com/ChinaCarlos/figma-agent-studio) 里从需求生成可编辑原型，也可以让日常使用的 AI Agent 写交互规格、制作 HTML 演示或检查现有界面。

**本仓库包含 135 个技能、34 个命令，分属 9 个插件。** [按任务查找全部技能](INDEX.md) · [Figma 插件与本地服务](https://github.com/ChinaCarlos/figma-agent-studio) · [独立 HTML 开发规则](prototyping-testing/skills/interactive-html-preview/references/html-rules.md)

## 按任务选技能

| 想完成的事 | 建议入口 | 交付物 |
| --- | --- | --- |
| 先把产品想法画清楚 | [prototype-strategy](prototyping-testing/skills/prototype-strategy/SKILL.md)、[wireframe-spec](prototyping-testing/skills/wireframe-spec/SKILL.md) | 页面结构、主要操作与异常分支 |
| 生成彩色 UI | [ui-art-direction](ui-design/skills/ui-art-direction/SKILL.md)、[figma-native-ui](prototyping-testing/skills/figma-native-ui/SKILL.md) | 带真实文案、组件状态和图标的可编辑画板 |
| 给总原型补充产品说明 | [figma-prototype-documentation](prototyping-testing/skills/figma-prototype-documentation/SKILL.md) | 上方的需求背景与需求文档，下方的备注、待确认问题和注意事项 |
| 在画板旁标注交互 | [figma-flow-annotations](prototyping-testing/skills/figma-flow-annotations/SKILL.md) | 触发条件、方向箭头和返回路径 |
| 设计运营后台 | [op-admin-design](ui-design/skills/op-admin-design/SKILL.md) | Ant Design 6 默认主题、导航、筛选、表格和弹窗 |
| 演示后台实际操作 | [op-html-preview](prototyping-testing/skills/op-html-preview/SKILL.md) | 可查询、分页、编辑、取消、移除的模拟数据 |
| 设计日常 App 页面 | [mobile-app-foundation](ui-design/skills/mobile-app-foundation/SKILL.md)、[mobile-app-overlays](interaction-design/skills/mobile-app-overlays/SKILL.md) | 明暗主题、列表、底部面板、弹窗与返回状态 |
| 开发可点击的 H5 或移动网页 | [interactive-html-preview](prototyping-testing/skills/interactive-html-preview/SKILL.md) | 可运行 HTML、模拟状态和[交互验收清单](prototyping-testing/skills/interactive-html-preview/references/verification.md) |

## 在 Figma Agent Studio 中使用

1. 按 [Studio 快速开始](https://github.com/ChinaCarlos/figma-agent-studio/blob/main/docs/quick-start.md) 启动本地服务并打开插件。写入 Figma 前确认 Bridge 已连接。
2. 打开「设置 → Skills 技能库」。看到「内置基础技能」就可以直接使用通用、OP 和 H5 方法。需要扩展时，已有仓库点「更新索引」，首次添加填入 `https://github.com/ChinaCarlos/designer-skills`，选择主分支 `main` 并建立索引。
3. 在需求里说明交付物，例如“只画 App 灰度线框，不需要 HTML”或“给运营后台增加可点击的 HTML 预览，支持查询、重置和新增”。Studio 根据任务选择步骤，具体能力取决于所安装的版本和可用工具。
4. 查看任务里的技能读取记录。Studio 先读取轻量入口，再根据需要检索正文和参考文件。可以手动下载或更新。已经启动的任务继续使用原版本。市场还包含[外部集合](docs/collections.md)，界面的总数可能高于本仓库数量。

### 同一项目的样式怎么延续

支持项目设计规范的 Studio 会把本轮选定的颜色、字体、间距、圆角和组件状态交给后续步骤使用。先确认已有项目和交付范围，再按需读技能。没有安装品牌规范或第三方扩展时，也可以使用基础值。UI UX Pro Max 属于可选扩展。

| 需求 | 对应方法 | 验证重点 |
| --- | --- | --- |
| 参考选中画板继续设计 | `design-reference-intake`、`ui-art-direction` | 区分实际读取值、截图估计与推断 |
| 补一页详情，沿用原列表 | `prototype-strategy`、`component-spec`、`figma-native-ui` | 先检查代表组件，保留原图层和手工修改 |
| OP 列表和弹窗同步生成预览 | `interactive-html-preview`、`op-html-preview` | 校对主色、聚焦和禁用态，实际测试表单流程 |
| 只改网页里的模拟数据 | 读已有预览，按需查交互规则 | 保持原主题和画布不变 |

在同一个项目里，可以先要求“设计一页会员列表和新增弹窗，主色用紫色”，接着要求“只把新增按钮改为创建会员”，再要求“恢复上一版配色，保留新文案”。恢复设计规范只涉及对应参数。网页预览有自己的版本号。没有项目工具的助手可以在上下文中传递相同约定，无法据此承诺已写入或恢复文件。

### Studio 内置库与本地调试

[基础清单](foundation.json)由 Studio 固定到一个公开提交。通用设计 15 项，OP / Ant Design 6 共 2 项，移动与营销 H5 共 14 项。内置正文随 Runtime 更新，普通使用无需导入 ZIP。同名技能优先采用最近导入的本地版本，其次使用内置版本，最后按 GitHub 来源顺序选择。

旧版 Studio 或试验未发布修改时，在本仓库根目录运行 `python3 scripts/package-foundation.py --output designer-foundation-skills.zip`。在 Studio 的 Skills 设置里上传 ZIP。测试结束后卸载该副本，避免覆盖后续内置更新。营销 H5 的 7 项专项方法按需检索，覆盖创意、主视觉、素材、反馈、动效与评审。详细流程见 [营销活动设计](docs/campaign-design.md)。

基础技能通过 `studio-keywords` 和 `studio-stages` 提示常见说法与适用阶段，部分技能还声明可搭配或替代的方法。自定义技能仍可只提供名称、描述和正文。更新 GitHub 来源后重新建立索引，本地包则上传新版本。可先停用旧包，在「技能匹配测试」中核对来源和版本。只有实际读取才会出现在任务的技能读取记录里。

### 已经有一套 Figma 原型

移动预览按需组合 `prototype-to-ui`、`mobile-web-art-direction`、`business-logic-design`、`mock-data-design`、`interactive-web-implementation`、`interaction-verification` 和 `visual-quality-review`。需要动效时可参考已有的 `motion-system`。UI UX Pro Max 是可选扩展。要求精确还原时保留布局，需要美化时提取原型逻辑，重新组织视觉。

在原文件里选中一个 Section，或同时选择列表、表单和弹窗等多个 Frame。点「添加当前 Figma 选区」后检查引用。在支持选区预览的 Studio 版本中，新对话也可复用其他对话的画板。首次生成 HTML，后续如果只希望修改网页，在提示中写明「仅修改预览」。

```text
Use the pinned Figma frames as a read-only source. Create an interactive OP HTML
preview with fictional rows. Keep filters and pagination visible during loading.
Show an empty result, retry a failed query, edit a row and confirm batch removal
using the selected names and count. Cancel must preserve the original records.
```

浏览器里先用正常流程操作，再从页面和场景菜单直达弹窗、加载中、空态或失败状态。画布上的流程箭头用于评审。网页中的模拟操作只影响预览。详见 [Studio 预览调用顺序](prototyping-testing/skills/interactive-html-preview/references/studio-rules.md) 和 [OP 绑定示例](prototyping-testing/skills/op-html-preview/references/example.json)。

## 在日常 AI Agent 中使用

### Codex、Cursor 和其他支持读取文件的助手

将仓库放入助手可以访问的工作区。可以直接引用下方文件路径。支持安装 Skills 的工具也可按其约定导入单个技能的完整目录，保留 `SKILL.md` 和 `references/` 的相对位置。只克隆仓库不会自动改变全局配置。

```bash
git clone https://github.com/ChinaCarlos/designer-skills.git
cd designer-skills
```

让编程 Agent 生成一个能直接打开的本地演示时，可以这样说。

```text
Read prototyping-testing/skills/interactive-html-preview/SKILL.md and its
standalone HTML rules. Build a self-contained mobile event demo in preview.html.
Start with three attempts, update the counter and reward history together,
handle zero attempts and provide reset. Keep all data local and use Chinese UI.
Report the interactions you actually tested.
```

只想评审现有界面时，可以把截图和下面的请求一起发给助手。

```text
Read ui-design/skills/op-admin-design/SKILL.md. Review this admin screen
against the component checklist. Prioritize the three issues that most affect
task completion. Explain how to reproduce and verify each issue. Do not edit files.
```

### Claude Code 与 Gemini CLI

Claude Code 可先添加技能市场，再按需安装插件。

```text
/plugin marketplace add ChinaCarlos/designer-skills
/plugin install prototyping-testing@designer-skills
/plugin install ui-design@designer-skills
```

Gemini CLI 可以使用 [.gemini/extensions](.gemini/extensions) 中对应的扩展目录。需要配套规则时保留完整仓库。各宿主支持的命令和读取范围不同。没有 Figma 工具时仍可输出设计规格或本地网页。

## 团队规范与规则

- [后台原型与 Ant Design 规范](ui-design/skills/op-admin-design/references/layout-and-theme.md) · [组件检查表](ui-design/skills/op-admin-design/references/component-review.md) · [弹窗规则](ui-design/skills/op-admin-design/references/dialogs.md)
- [移动端页面](ui-design/skills/mobile-app-foundation/references/screen-rules.md) · [弹层与返回](interaction-design/skills/mobile-app-overlays/references/overlay-rules.md)
- [OP 交互绑定](prototyping-testing/skills/op-html-preview/references/bindings.md) · [组件实现](prototyping-testing/skills/op-html-preview/references/components.md) · [网页开发](prototyping-testing/skills/interactive-html-preview/references/html-rules.md)

规则随对应的技能目录提供，按任务读取。已有团队规范时优先使用团队版本。示例配色可替换。UI UX Pro Max 属于可选扩展。请把内部文件地址、真实用户数据和访问凭证保留在私有环境。

### 插件列表

| 插件 | 技能数 | 命令数 | 适用任务 |
| --- | --- | --- | --- |
| design-research | 14 | 4 | 用户研究、访谈与可用性测试 |
| ux-strategy | 12 | 3 | 产品定位、优先级与信息架构 |
| ui-design | 22 | 5 | 视觉方向、后台和移动端布局 |
| interaction-design | 23 | 5 | 表单、交互状态与移动弹层 |
| design-systems | 11 | 3 | 组件、图标、主题和变量 |
| prototyping-testing | 30 | 5 | Figma 原型、流程标注和 HTML 演示 |
| visual-critique | 7 | 2 | 视觉评审和问题定位 |
| design-ops | 9 | 3 | 协作、交付规格与评审 |
| designer-toolkit | 7 | 4 | 任务选择、文案与沟通 |

## 维护与授权

人读文档使用简体中文，供 Agent 读取的指令和示例提示词使用英文。新增技能、更新索引和运行检查请参考[贡献指南](CONTRIBUTING.md)。项目遵循 [MIT 许可证](LICENSE)，保留原作者 MC Dean 的版权声明。
