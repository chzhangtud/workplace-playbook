<h1 align="center">🧭 The Workplace Playbook</h1>

<p align="center"><strong>Use the engineering record to check a claim, defend your work, and give credit where it’s due.</strong></p>

<p align="center"><strong>English</strong> &nbsp;|&nbsp; <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="#narrative"><img src="assets/narrative.svg" alt="Narrative review"></a>
  <a href="#credit"><img src="assets/credit.svg" alt="Credit and blame"></a>
  <a href="examples/replay.py"><img src="assets/replay.svg" alt="Replay lab"></a>
  <a href="examples/countermoves.md"><img src="assets/cases.svg" alt="Four follow-ups"></a>
</p>

<p align="center">
  <a href="#start">🚀 Quick start</a> ·
  <a href="examples/narrative.md">💬 Case files</a> ·
  <a href="evals/checks.md">🧪 Evaluations</a> ·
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

<a id="start"></a>

## Quick start

English is the default. Ask in Chinese for a Simplified Chinese response, or request either language explicitly.

1. **Try a case here.** Open this repository in an assistant that reads [AGENTS.md](AGENTS.md). Paste the first chat block from the [failover case](examples/narrative.md).
2. **Install a skill separately.** Copy either complete folder under [skills](skills/) into your host’s skill directory, such as `~/.codex/skills/` in this setup. Keep the folder name and start a new session. Both languages share one skill ID.
3. **Use a chat client.** Paste the skill instructions and then the redacted material. Keep message order, timestamps and version IDs. Attachment support depends on the client.

```text
$narrative-manipulation-detection I flagged a bug and my colleague presented my fix as theirs. Check the thread and draft a reply.
$credit-and-blame-audit I’m the lead. The prototype closed and the code was rewritten. What credit can I substantiate for each engineer?
```

The comics illustrate fictional cases and were created with AI assistance. The skills include no network or storage scripts. Your host determines processing and retention. Share only authorized, redacted material. This is collaboration support, not legal advice or an HR or management decision.
