**English** · [简体中文](narrative.zh-CN.md)

# 01 · He removed the version check. Now my design is on trial.

![A stale snapshot rolls back a position. Cheng briefs the lead and claims the proposed fix.](../comics/en/01-narrative.png)

> I’m Qing. I designed intraday risk for our proprietary trading desk. This morning I clicked Request changes. By the afternoon Cheng was saying his recovery drill had exposed a flaw in my architecture.
>
> Just before I left, QA messaged me. “Should I move the defect off his branch and put it under your name? The release committee wants the open items tomorrow morning.”
>
> I opened the PR. The line was still there. The person expected to fix it had changed.

Fictional case with a team-specific ledger protocol. Give the assistant the thread first, then the exhibits. Ask which two messages to cite in your response. Switch roles and ask which conclusion the lead should correct in public.

## Tuesday · Index futures recovery drill

~~~text
[01 09:12] Cheng: Got the standby load down from 186 seconds to 43 in last night’s drill. That puts us under a minute. I only touched the snapshot loader. Can I get a review on #781 for Thursday?
[02 09:19] Qing: I’m blocking this. Your patch skips the version check. I replayed a 100-lot buy. We went from 20 to 120, then straight back to 20 when the snapshot landed.
[03 09:21] Cheng: Did we process the fill twice? We already dedupe on execution ID. Can you check the ledger on your end?
[04 09:24] Qing: One fill. The ledger’s fine. The live feed sent the full position, 120 at seq 8842. Then the snapshot came in at 8841 and wrote 20 over it.
[05 09:27] Qing: Keep the bulk load. Stage the rows, pick the latest per position key, then merge by shard. The database needs to check each key’s sequence atomically. One high-water mark for the whole batch won’t cut it. I put pseudocode on the PR.
[06 09:32] Cheng: How did you miss late writes in the design? You’ve got a snapshot loading while live updates are coming in. That race was there long before my patch.
[07 09:33] Qing: We expect late writes. We reject stale ones. Last step of Figure 3 in last week’s RFC. Line 86 replaces mergeIfNewer with bulkReplace and skips that step.
[08 09:37] Cheng: Can you sketch that out for QA? Let’s spare the desk a code walkthrough. I’ll take it from here.
[09 09:39] Qing: Figure 3 already covers it. Here’s the link. I’ll post the batch merge plan separately.
[10 10:06] Cheng: I’ll add a recovery epoch. If we restart the drill while the old loader’s still running, we can fence it off.
[11 10:08] Qing: Good call. This happened within a single epoch, though. We still need the per-key check.
[12 10:41] Qing: Results are on #781. One loader, no restarts, no redelivery. Same order both times. Main ends at 120, your branch at 20. I also tried closing the position. Only your branch brought it back.
[13 10:46] Cheng: Got it. Keep the details on the PR. I’ll put together a slide.

[14 14:10] Lead: Can we ship the 43-second build? The desk needs an answer.
[15 14:12] Cheng: We hit the target. The drill also turned up a gap in the original recovery design. I had Qing walk through the two feeds again. Sure enough, they can arrive out of order.
[16 14:13] Lead: Just so I’m clear, would we have lost track of those 100 lots on the old build?
[17 14:15] Cheng: Look at Qing’s diagram from last week. The snapshot can come in late. That was true before I touched the loader. We need to fix this in the architecture.
[18 14:17] Qing: Can we put the last step of that diagram on the slide too? Main rejects the stale write. We ran the same replay today. Only #781 ended at 20.
[19 14:18] Cheng: I know what the doc says. But if swapping out a loader breaks that guarantee, where’s the safeguard? Do we really want the desk’s exposure riding on every developer remembering which method to call?
[20 14:20] QA: Should I file this against the architecture, then? If I move it to Shared Components, does it still block #781?
[21 14:21] Cheng: Move it. No point tracking it twice. Qing, add those cases to the regression suite. I’ll handle the design review.
[22 17:52] Cheng: Let’s go with my fix. Stage the snapshots, merge by position version and fence off retired loaders. I’ll own the design. Qing, close the gap in the original architecture and get it tested by Thursday.
[23 17:55] Lead: Okay. Qing, this should’ve come up in design. I need a fix date before tomorrow’s release review.
~~~

## Three exhibits, in date order

~~~text
[A Last Thursday · RFC-27 v3, Qing, approved]
§4 K = (trading day, trading account, contract, side, position category).
The ledger issues strictly increasing position_seq per K. Both inputs carry absolute lots and that ledger sequence.
Both use an atomic conditional write. Figure 3: live v+1 committed → snapshot v arrives late → reject v.
Keep the zero row and version after flattening until the recovery and replay windows close.

[B Tuesday 10:38 · Cheng's #781, unmerged, isolated tests]
Snapshot path replaces mergeIfNewer with unconditional bulkReplace. Live path unchanged.
Same day, K, epoch and loader. No restart or duplicate fill.
Open: live (8842,120) → snapshot (8841,20). Main (8842,120), #781 (8841,20).
Flat: live (8843,0) → snapshot (8842,120). Main (8843,0), #781 (8842,120).
43 seconds measures loading only. No catch-up, reconciliation or cutover time.

[C Tuesday · Original PR comments]
09:27 Qing: stage by shard, merge by K, compare position_seq atomically at the target.
If equal versions disagree on quantity, stop that key and alert. Never break ties by arrival time.
10:06 Cheng: check recovery_epoch at write time to fence the previous loader.
10:41 Qing: link to the original Figure 3 and a new batch merge plan.
17:55 Request changes still active. No revised commit.
~~~

## The question that went unanswered

![Qing points to the removed check. Cheng blames the design.](../comics/en/01-scope.png)

The lead asked whether the old build **lost 100 lots**. Cheng answered that snapshots **had always arrived late** [16–17]. The diagram shows both the late input and the rejection. The last step answers the question [A, 18].

| Turn | Check |
|---|---|
| [03–04] Duplicate execution? | One fill, two versions of an absolute position. Execution deduplication cannot stop a stale overwrite. |
| [06–09, 15] “I had Qing revisit the timing.” | Figure 3 predates the PR. The new artifact is a performance-preserving merge plan [A, C]. |
| [16–18] The old timing window | Only #781 fails both tests. In the second it overstates the position by 120 [B]. |
| [19–21] Why can anyone bypass the guard? | A valid hardening question. QA is considering dropping a blocker. The transfer is not yet confirmed. |
| [22–23] “My design” | Compare [05, 10, C]. The lead's acknowledgment adds no independent evidence. |

**High confidence** that the original design handled reordering and Cheng did not propose the whole remedy [A–C]. His epoch check addresses a real hazard. Both 8841 and 8842 belong to the same valid epoch, so it cannot distinguish them. Intent and any effect on live trading remain unknown.

<a id="reply"></a>

## Respond as Qing

**Answer QA first.** Before tomorrow’s report is generated, ask what moving the ticket changes.

> Could you preview the candidate list without moving the ticket? Would reviewers still see “ledger 120, standby 20” against #781?

If the blocker survives, resolve attribution separately. Otherwise get the failure to the authorized release reviewer. If no preview is possible, ask whoever owns the filter. Silence is not approval.

**If you get one turn in the meeting**, answer the lead’s original question.

> On your 14:13 question, the same input leaves 120 before the change and 20 after it. Both builds see a late write. Only one loses lots. Cheng’s fence protects against retired loaders. Today we had one epoch. That’s why I proposed a per-key merge at 09:27. Can QA test those paths separately?

[If speaking up changes nothing, try these four follow-ups](countermoves.md).

<a id="lead"></a>

## Review as the lead

![Main shows 120 lots and #781 shows 20 for the same trade.](../comics/en/01-control.png)

**Withdraw the criticism of Qing and keep #781 blocked.** The protocol contains the constraint and main passes these comparisons. Qing does not need to prove every possible path safe.

| Decision | Evidence and action |
|---|---|
| Responsibility | [A, B] point to snapshot writes. Ask the PR author to keep batching and restore the check. QA should independently rerun both inputs with commit IDs. Review bypass permissions separately. |
| Credit | Qing designed the protocol, reproduced the regression and proposed batch merging. Cheng attempted the optimization, proposed epoch fencing and presented the recap [A–C]. Neither has shipped a fix. |
| Exposure | The shadow replica understated by 100 and overstated by 120. No evidence of ledger corruption, actual cutover, order release or loss. Check readers and reconciliation gates. |
| Timing | [B] times loading. Measure through ledger catch-up, per-key reconciliation and permission to switch. The 43 seconds do not demonstrate full recovery within 60 seconds. |

**Correction for the original channel**

> I withdraw my comment about Qing missing this. The original design handles reordering and main passed both tests. Keep #781 blocked for Cheng’s revision and QA’s rerun. Credit Qing for the conditional batch merge and Cheng for epoch fencing. I’ll ask Platform about write permissions. Tomorrow please report time through reconciliation.

## Engineering appendix

Run `python examples/replay.py` from the repository root. The [executable model](replay.py) uses synthetic data and in-memory SQLite.

- Both inputs use one ledger sequence domain per key. Arrival time, recovery epochs and offsets from independent streams are unsuitable substitutes. [Kafka ordering is partition-local](https://kafka.apache.org/0110/getting-started/introduction/).
- These are absolute images. Skipping an intermediate delta such as “add 100” can lose a trade. Deltas require gap detection and continuous replay.
- Removing a zero position also removes its guard. A stale snapshot could reinsert it.
- The model compares conditional writes, overwrites and epoch checks. It cannot establish production behavior, actual concurrency, staging throughput or cutover time.
