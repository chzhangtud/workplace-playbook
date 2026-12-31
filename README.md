<h1 align="center">🧭 The Workplace Playbook</h1>

<p align="center"><strong>Check the facts, make contributions visible and decide what to say next.</strong></p>

<p align="center"><strong>English</strong> &nbsp;|&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="#narrative"><img src="assets/narrative.svg" alt="Narrative review"></a>
  <a href="#credit"><img src="assets/credit.svg" alt="Credit and blame"></a>
  <a href="examples/replay.py"><img src="assets/replay.svg" alt="Replay lab"></a>
  <a href="examples/countermoves.md"><img src="assets/cases.svg" alt="Four follow-ups"></a>
</p>

<p align="center">
  <a href="#skills">All skills</a> ·
  <a href="#start">🚀 Quick start</a> ·
  <a href="examples/narrative.md">💬 Case files</a> ·
  <a href="evals/checks.md">🧪 Evaluations</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="AGENTS.md#principles">📖 Principles</a>
</p>

---

<a id="narrative"></a>

## 01　Narrative review · “How did you miss this in design?”

![Qing spots a stale snapshot. Cheng presents her fix as his own, and the lead blames Qing.](comics/en/01-narrative.png)

A broker runs a disaster recovery drill for its index futures desk. After a trade, the ledger shows 120 lots. The standby system shows 120 too, until a snapshot loads and the number drops to 20. Qing blocks a performance PR and proposes a fix that keeps batch writes.

> **14:13 · Lead**　Just so I’m clear, would we have lost track of those 100 lots on the old build?
>
> **14:15 · Cheng**　Look at Qing’s diagram from last week. The snapshot can come in late. That was true before I touched the loader. We need to fix this in the architecture.
>
> **14:17 · Qing**　Can we put the last step of that diagram on the slide too? Main rejects the stale write. We ran the same replay today. Only #781 ended at 20.

By the end of the day, someone else has claimed Qing’s fix. QA asks if they should move the defect off the PR and put it under her name.

**[Read all 23 messages →](examples/narrative.md)** · [Respond as Qing](examples/narrative.md#reply) · [Review as the lead](examples/narrative.md#lead) · [Open the skill](skills/narrative-manipulation-detection/SKILL.md)

**[What if speaking up changes nothing?](examples/countermoves.md)** Four follow-ups for when the lead has taken sides, the slide deck is already written, or a ticket transfer could hide a failed test.

Run `python examples/replay.py` from the repository root to compare four write strategies on [synthetic position data](examples/replay.py). Python 3 with SQLite is sufficient.

<a id="credit"></a>

## 02　Credit and blame · My PR was closed. My design shipped.

![Cheng asks Qing to close her PR. The review credits her only for load test support.](comics/en/02-credit.png)

> “I know how much time you spent on this. But the panel will click through and see Closed. If you claim design credit, how am I supposed to defend that?”

You showed why deduplicating by order ID would swallow a second refund. You reproduced a crash that could lose a ledger entry. The team adopted your design. A teammate rewrote it for a new framework and spent three nights on the migration.

The promotion panel takes merged PRs only. **You dread a side-by-side diff. Almost none of the code matches.**

[Build a defensible self-review from one design decision →](examples/credit.md) · [Open the skill](skills/credit-and-blame-audit/SKILL.md)

<a id="skills"></a>

## Find a skill

**Unsure what kind of issue you have or which skill to use?** Try the [Workplace skill finder](skills/workplace-skill-finder/SKILL.md) with a short redacted description.

> $workplace-skill-finder I covered three shifts and now I’m on the rota every Friday. What kind of issue is this and which skill fits?

For a full review of a mixed case, start with [Workplace situation review](skills/workplace-situation-review/SKILL.md) with redacted excerpts. Before sharing, try [Disclosure and redaction](skills/redaction-privacy-check/SKILL.md).

| Question | Skill |
|---|---|
| Did the account change? | [Narrative review](skills/narrative-manipulation-detection/SKILL.md) |
| Who designed, recovered or missed a commitment? | [Credit and blame](skills/credit-and-blame-audit/SKILL.md) |
| Map team decisions, execution, coordination and risk warnings | [Team contribution matrix](skills/actual-contribution-audit/SKILL.md) |
| Check weekly updates against changes in blockers and outcomes | [Visibility and delivery](skills/visibility-vs-delivery-check/SKILL.md) |
| Draft a clarification, scope negotiation or written follow-up | [Workplace reply drafting](skills/workplace-response/SKILL.md) |
| Test your own commitments and the risks of a proposed reply | [Review my own commitments](skills/self-position-review/SKILL.md) |
| Trace approval scope, risk acceptance and execution rights | [Decision authority review](skills/decision-accountability/SKILL.md) |
| Document prevention, maintenance and unrecorded support | [Preventive work review](skills/invisible-work-review/SKILL.md) |
| Check generated work against acceptance and downstream labor | [AI handoff quality review](skills/workslop-review/SKILL.md) |
| Trace recurring favors, changed requirements and handoffs | [Scope and handoff review](skills/responsibility-dumping-review/SKILL.md) |
| Audit opportunity allocation and team evidence gaps | [Management blind spots](skills/management-blind-spot-review/SKILL.md) |
| Assess shrinking access, project scope and decision rights | [Role and opportunity changes](skills/workplace-marginalization-review/SKILL.md) |

## More engineering comics

### [03 · Which call unlocked the migration?](examples/engineering.md#03-progress)

![A coordinator announces a breakthrough. Qing asks when access opened.](comics/en/03-progress.png)

### [04 · What did you do all year?](examples/engineering.md#04-prevention)

![A manager sees a flat chart. Qing unfolds the earlier queue spikes.](comics/en/04-prevention.png)

### [05 · Five minutes to draft, three days to check](examples/engineering.md#05-rework)

![The author celebrates a fast patch. Qing finds duplicate ledger entries.](comics/en/05-rework.png)

## What can this playbook help with?

**The Workplace Playbook is a collection of 15 AI skills in English and Simplified Chinese for employees and managers.** Each skill gives an AI assistant instructions for working through a specific workplace question. The goal is to turn a confusing exchange into a timeline, a list of open questions and a practical next step. The examples feature fictional engineering teams. You can start with a few lines from a meeting, a handoff or a status update.

- **For employees** · Check what you agreed to, document work that went unnoticed and draft a reply you can use in the next meeting.
- **For managers** · Trace who made a decision, who cleared a blocker and who delivered the result before writing a review or correcting the record.

**Try it with a fictional example**

> I said “I’ll take a look” on Monday. Friday’s minutes list me as the owner. What did I agree to, and how can I clarify it?

The minutes name you as owner. Your earlier message only confirms an offer to review. It’s unclear whether anyone agreed to a handoff in between.

**Suggested reply** · “I agreed to review this on Monday. Can we confirm who owns delivery and when it’s due?”

[Find the right skill](skills/workplace-skill-finder/SKILL.md) · [Review a situation](skills/workplace-situation-review/SKILL.md) · [Check what’s safe to share](skills/redaction-privacy-check/SKILL.md)

<a id="start"></a>

## Quick start

Choose one of the three options below. These commands give you a local copy.

```sh
git clone https://github.com/chzhangtud/workplace-playbook.git
cd workplace-playbook
```

English is the default. Ask in Chinese for a Simplified Chinese response, or request either language explicitly.

1. **Try a case here.** Open this repository in an assistant that reads [AGENTS.md](AGENTS.md). Paste the first chat block from the [failover case](examples/narrative.md).
2. **Install a skill separately.** Copy any complete folder under [skills](skills/) into your host’s skill directory, such as `~/.codex/skills/` for Codex. Keep the folder name and start a new session. Both languages share one skill ID.
3. **Use a chat client.** Paste the skill instructions and then the redacted material. Keep message order, timestamps and version IDs. Attachment support depends on the client.

```text
$workplace-situation-review What can I verify in this thread and how should I respond?
$narrative-manipulation-detection I flagged a bug and my colleague presented my fix as theirs. Check the thread and draft a reply.
$credit-and-blame-audit I’m the lead. The prototype closed and the code was rewritten. What credit can I substantiate for each engineer?
```

## Privacy and limits

Share only material you’re authorized to use with your assistant. Replace names with roles, remove credentials and internal links, and keep only the sequence and details needed to answer the question. The skills contain no networking or storage scripts. Your AI client determines where data is processed and how long it is kept.

Check quotations, dates and proposed replies against the original record. The assistant cannot establish intent or make employment decisions. Its output is not legal advice. The cases are fictional and the comics were illustrated with AI assistance.

## Feedback and contributions

[Open an issue](https://github.com/chzhangtud/workplace-playbook/issues) with a fictional example, the skill you tried and what you expected. Keep real workplace records out of issues and pull requests.

For a pull request, follow the [project guide](AGENTS.md#principles), update both languages and add a [behavioral check](evals/checks.md). Run `python evals/check_bilingual.py` from the repository root to check language pairs and links.

## License

[MIT License](LICENSE) · Copyright © 2026 chzhangtud
