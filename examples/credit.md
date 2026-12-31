**English** · [简体中文](credit.zh-CN.md)

# 02 · They closed my PR and shipped my design.

![Cheng asks Qing to close the prototype. The review credits her only with load test support.](../comics/en/02-credit.png)

> I wrote “designed and validated order event deduplication.” My lead changed it to “helped with load testing.”
>
> “The panel will open the PR. Your code didn’t land. How do I defend that?”
>
> Cheng really did work three late nights. The last thing I want is someone pulling up both diffs. They barely match.

## Try this fictional case

~~~text
I'm Qing. What can I substantiate? Give me a self-review sentence I can defend.
[Feb 06 · Cheng v1] Dedupe on order_id. Commit the marker separately before posting to the ledger.
[Feb 07 · Qing] Two partial refunds on one order are legitimate. The second would disappear.
Use a retry-stable event_id and commit the marker with the ledger entry.
[Feb 07 · Cheng] Has upstream confirmed that? Legacy messages lack the field.
[Feb 09 · Qing #1842] Prototype with upstream confirmation and two reproductions.
A: two refunds, redeliver the first. Expect two entries.
B: crash after marking but before posting. Expect one entry after retry.
The v1 control misses a refund in A and loses the posting in B. Prototype passes both. No legacy support.
[Feb 10 · Minutes] Adopt #1842's event granularity and shared transaction.
Cheng to integrate with the new framework, handle legacy formats, backfill and rollout.
[Feb 10 · Cheng on PR] Save yourself the rebase. Close this one.
Send me the script and run it against the full dataset. Qing closed #1842.
[Feb 18 · Cheng #1917 merged] Rewritten consumer, unique event key where available,
marker and posting in one transaction, legacy path, backfill, rollout flag and rollback guide.
CI covers both failure modes.
[Feb 19 · Qing] Replayed sanitized traffic and submitted three legacy message variants.
[Mar 21 · Draft] Cheng: design, core implementation and rollout. Qing: load test support.
[Mar 22 · Lead] Only merged PRs in the packet. #1842 is closed.
~~~

## Keep “designed” and name the decisions

If the panel gives you 30 seconds, open the **Feb 10 adoption record** next to #1917. Line similarity cannot tell you who showed why the second refund would disappear.

| Contribution | Evidence |
|---|---|
| Qing found a business counterexample | Feb 6–7 and Feb 10 connect the partial refund to the stable key for new messages in #1917. |
| Qing demonstrated a crash window | #1842 B, the minutes and #1917 connect the lost posting to the shared transaction. |
| Cheng delivered the production path | The prototype lacked compatibility. #1917 includes a rewrite, backfill, rollout and rollback support. |
| Qing checked compatibility | Feb 19 documents three formats. The number of bugs fixed remains unknown. |

Confidence in the first two contributions is high because the counterexamples, adoption and implementation agree. Similar CI coverage cannot establish script authorship. Replay alone does not establish a throughput test. There is no basis to claim sole ownership of the project or copied code.

The lead’s verification concern is reasonable [Mar 22]. The merged-only rule hides the prototype the team deliberately closed. Intent remains unknown.

**Reply to the lead**

> Let’s link #1917. Cheng owns the production rewrite, compatibility and rollout. My line could read “Proposed and validated event-level deduplication and atomic ledger posting, then replayed historical traffic.” Could we add the Feb 10 design decision to the project notes if we only get one link?

**If that’s called routine review**

> I agree that flagging a problem is routine. I also delivered failing tests and a working alternative. What additional evidence does this level require? If owning deployment is essential, I’ll claim validation here and agree on a rollout responsibility before the next project.

**For the panel**, ask both engineers what ruled out v1 and who demonstrated it. Then ask what would still have been missing if the prototype had shipped unchanged.

## Remove the strongest record

Without Feb 10, the early proposal and validation remain documented. Adoption is less certain. An earlier independent design should shift the claim to independent reproduction and validation. Closing the PR does not erase that work.

*Fictional example for collaboration review. Not legal advice.*
