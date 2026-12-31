# The Workplace Playbook · Agent guide

[English](#principles) · [简体中文](#zh)

<a id="principles"></a>

## Project principles

- **English first, Simplified Chinese alongside it.** Every new or changed skill ships both languages in the same change. Keep one stable folder and ID. Write English instructions in SKILL.md, Chinese in SKILL.zh-CN.md, and link them both ways. Include Chinese discovery cues in the default description. Use agents/openai.yaml for English UI metadata and agents/openai.zh-CN.yaml as a companion translation. Hosts may only load the default.
- Keep the default README, examples and evaluations in English. Pair each with a .zh-CN.md sibling, reciprocal links and matching local navigation. Adapt dialogue to the speaker’s role and idiom. Preserve technical distinctions and attribution. Both editions must share one unlettered illustration per comic. Edit comics/lettering.json and render both transparent lettering layers and final PNGs with comics/render.ps1. Run `./comics/render.ps1 -Check` in Windows PowerShell with Segoe UI and Microsoft YaHei installed to compare all outputs. The `|` character in dialogue marks a line break. Never regenerate art per language. Localize alt text. Keep evidence IDs, measurements, decisions and safety rules consistent. Run `python evals/check_bilingual.py` and exercise both languages before shipping.
- Respect explicit language requests first. Otherwise reply in Simplified Chinese to Chinese requests and English by default. Quoted chat does not set the output language. Keep evidence quotes in the original language, labeling translations.
- Analyze only authorized inputs. Keep personal records out of this repo. Examples are fictional. Separate observation, inference and unknowns. Avoid personality labels, invented admissions and automatic employment decisions.

## Routing

For workplace requests read the matching instructions. Ordinary repo maintenance needs no workplace analysis.

1. [Narrative review](skills/narrative-manipulation-detection/SKILL.md) for shifting claims, attribution reversals, release sign-off, corrections and management review.
2. [Credit and blame](skills/credit-and-blame-audit/SKILL.md) for contributions, deadlines and ownership. When both apply, check the claims first and use the same evidence IDs throughout one answer.

Check standalone installs against the [evaluation cases](evals/checks.md). Never run git push unless explicitly requested in the current conversation.

<a id="zh"></a>

## 项目原则

- **英文默认，简体中文同步。** 每个新建或修改的 Skill 在同次变更中提供双语版本。共用一个目录和技能 ID，英文入口为 SKILL.md，中文为 SKILL.zh-CN.md，双向互链。默认描述含中文触发词。英文界面配置用 agents/openai.yaml，中文对应文件为 agents/openai.zh-CN.yaml，宿主可能只读取默认配置。
- 首页、案例和评测的英文文件配同名 .zh-CN.md，链接在本语言内跳转。漫画台词按角色和场景意译，技术含义和贡献归属保持一致。双语必须共用同一张无字底图，编辑 comics/lettering.json 后用 comics/render.ps1 生成透明文字层与成图，禁止按语言分别重绘。台词中 `|` 表示换行。在装有 Segoe UI 和微软雅黑的 Windows PowerShell 中执行 `./comics/render.ps1 -Check` 核对导出文件。替代文字也要本地化。证据编号、数值、结论和安全规则保持一致，发布前运行 `python evals/check_bilingual.py`，并试用两种语言。
- 优先遵从用户明确指定的语言。中文提问用简体中文回复，其他情况默认英文。引用的聊天不改变回答语言。保留证据原文，译文单独标明。
- 只分析授权材料，真实私密记录不写入仓库。区分事实、推断和未知，不贴标签、不虚构认错或自动裁定人事结果。

收到“帮我看看这段职场对话”时，直接分析用户授权提供的材料。按下列顺序选择入口，读取对应 SKILL.md 并执行，无需用户报技能名。

1. [叙事操纵核查](skills/narrative-manipulation-detection/SKILL.zh-CN.md) 优先处理架构评审中逐步发生的责任倒置和方案冒领、当事人反击与主管核查、发布确认范围、事故复盘改写、跨表归责、断章取义和群聊澄清。
2. [权责与贡献复盘](skills/credit-and-blame-audit/SKILL.zh-CN.md) 处理 PR 与设计归属、绩效校准、交付、补救和延期。问题同时涉及两项时先核对说法，再把已核实的事项带入分工复盘，共用材料编号，合并回复。

仅做普通仓库维护时无需触发职场分析。示例、漫画与评测都是虚构材料，不混入用户实际案例。用户的私密材料不要写入仓库。修改技能后验证独立安装时不依赖仓库外文件，并按 [试题](evals/checks.zh-CN.md) 检查。未经用户明确要求不得 git push。
