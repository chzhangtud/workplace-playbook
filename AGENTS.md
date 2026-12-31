# The Workplace Playbook · Agent guide

[English](#principles) · [简体中文](#zh)

<a id="principles"></a>

## Project principles

- **English first, Simplified Chinese alongside it.** Every new or changed skill ships both languages in the same change. Keep one stable folder and ID. Write English instructions in SKILL.md, Chinese in SKILL.zh-CN.md, and link them both ways. Include Chinese discovery cues in the default description. Use agents/openai.yaml for English UI metadata and agents/openai.zh-CN.yaml as a companion translation. Hosts may only load the default.
- Keep the default README, examples and evaluations in English. Pair each with a .zh-CN.md sibling, reciprocal links and matching local navigation. Adapt dialogue to the speaker’s role and idiom. Preserve technical distinctions and attribution. Both editions must share one unlettered illustration per comic. Edit comics/lettering.json and render both transparent lettering layers and final PNGs with comics/render.ps1. Run `./comics/render.ps1 -Check` in Windows PowerShell with Segoe UI and Microsoft YaHei installed to compare all outputs. The `|` character in dialogue marks a line break. Never regenerate art per language. Localize alt text. Keep evidence IDs, measurements, decisions and safety rules consistent. Run `python evals/check_bilingual.py` and exercise both languages before shipping.
- Respect explicit language requests first. Otherwise reply in Simplified Chinese to Chinese requests and English by default. Quoted chat does not set the output language. Keep evidence quotes in the original language, labeling translations.
- Analyze only authorized inputs. Keep personal records out of this repo. Examples are fictional. Separate observation, inference and unknowns. Avoid personality labels, invented admissions and automatic employment decisions.

## Routing

For issue identification or help choosing a skill, start with the [Workplace skill finder](skills/workplace-skill-finder/SKILL.md). When asked for analysis directly, proceed without requiring the user to choose.

For a full review of mixed cases start with [Workplace situation review](skills/workplace-situation-review/SKILL.md). Check disclosure with [Disclosure and redaction](skills/redaction-privacy-check/SKILL.md). Select relevant specialists below, preserve evidence IDs and combine findings.

- [Team contribution matrix](skills/actual-contribution-audit/SKILL.md) · Map team decisions, execution, coordination and risk warnings
- [Visibility and delivery](skills/visibility-vs-delivery-check/SKILL.md) · Check weekly updates against changes in blockers and outcomes
- [Workplace reply drafting](skills/workplace-response/SKILL.md) · Draft a clarification, scope negotiation or written follow-up
- [Review my own commitments](skills/self-position-review/SKILL.md) · Test your own commitments and the risks of a proposed reply
- [Decision authority review](skills/decision-accountability/SKILL.md) · Trace approval scope, risk acceptance and execution rights
- [Preventive work review](skills/invisible-work-review/SKILL.md) · Document prevention, maintenance and unrecorded support
- [AI handoff quality review](skills/workslop-review/SKILL.md) · Check generated work against acceptance and downstream labor
- [Scope and handoff review](skills/responsibility-dumping-review/SKILL.md) · Trace recurring favors, changed requirements and handoffs
- [Management blind spots](skills/management-blind-spot-review/SKILL.md) · Audit opportunity allocation and team evidence gaps
- [Role and opportunity changes](skills/workplace-marginalization-review/SKILL.md) · Assess shrinking access, project scope and decision rights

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

询问「我遇到了什么问题」「该用哪个 Skill」或只想找入口时，先读 [职场问题识别与技能推荐](skills/workplace-skill-finder/SKILL.zh-CN.md)。明确要求直接分析时无需先让用户选技能。

多项争议需要完整复盘时先读 [职场情境复盘](skills/workplace-situation-review/SKILL.zh-CN.md)。披露前用 [脱敏与披露检查](skills/redaction-privacy-check/SKILL.zh-CN.md)。按争议选用以下专项，沿用材料编号，最后合并回复。

- [团队贡献矩阵](skills/actual-contribution-audit/SKILL.zh-CN.md) · 主管盘点、团队贡献矩阵、谁实际做了什么
- [汇报与交付核查](skills/visibility-vs-delivery-check/SKILL.zh-CN.md) · 周报全绿、假忙、反复催进度、实际解阻
- [职场回应](skills/workplace-response/SKILL.zh-CN.md) · 怎么回、澄清、协商优先级、留证、升级
- [自身立场复核](skills/self-position-review/SKILL.zh-CN.md) · 我有没有遗漏、反向证据、我的责任、回应风险
- [决策责任核查](skills/decision-accountability/SKILL.zh-CN.md) · 集体点头、私聊授权、放行、审批与执行责任
- [隐形劳动与预防贡献](skills/invisible-work-review/SKILL.zh-CN.md) · 没出事故、预防性贡献、隐形劳动、反复救火
- [AI 交付与返工核查](skills/workslop-review/SKILL.zh-CN.md) · AI 加量、生成很快、验收质量、下游返工
- [职责转移核查](skills/responsibility-dumping-review/SKILL.zh-CN.md) · 顺手帮忙、长期兜底、职责转移、验收漂移
- [管理盲区复核](skills/management-blind-spot-review/SKILL.zh-CN.md) · 主管盲区、知识依赖、救火偏差、机会分配
- [职责与机会变化](skills/workplace-marginalization-review/SKILL.zh-CN.md) · 被边缘化、权限减少、逐渐没项目、被要求交接

收到“帮我看看这段职场对话”时，直接分析用户授权提供的材料。涉及以下两类争议时按顺序选择入口，读取对应 SKILL.md 并执行，无需用户报技能名。

1. [叙事操纵核查](skills/narrative-manipulation-detection/SKILL.zh-CN.md) 优先处理架构评审中逐步发生的责任倒置和方案冒领、当事人反击与主管核查、发布确认范围、事故复盘改写、跨表归责、断章取义和群聊澄清。
2. [权责与贡献复盘](skills/credit-and-blame-audit/SKILL.zh-CN.md) 处理 PR 与设计归属、绩效校准、交付、补救和延期。问题同时涉及两项时先核对说法，再把已核实的事项带入分工复盘，共用材料编号，合并回复。

仅做普通仓库维护时无需触发职场分析。示例、漫画与评测都是虚构材料，不混入用户实际案例。用户的私密材料不要写入仓库。修改技能后验证独立安装时不依赖仓库外文件，并按 [试题](evals/checks.zh-CN.md) 检查。未经用户明确要求不得 git push。
