[简体中文](engineering.zh-CN.md) · [Home](../README.md)

# Three engineering records worth a second look

Fictional cases with AI-assisted illustrations. Try writing a status update from each record before reading the analysis.

<a id="03-progress"></a>

## 03 · Which call unlocked the migration?

![A coordinator announces a breakthrough. Qing asks when access opened.](../comics/en/03-progress.png)

E01 · 09:35 Cheng asks for status. 10:20 he files a database access request. E02 · 12:00 the DBA grants access against that request. E03 · 14:00 migration meeting. 16:40 Qing reproduces an isolation-level mismatch and passes regression with the corrected setting. E04 · 19:30 Cheng reports a breakthrough. His compatibility checklist is three weeks overdue.

**What the record supports**　The linked grant supports coordination credit with high confidence. The meeting came later. Regression passed, but migration acceptance is missing. The checklist may have been rescheduled. Ask for the revised due date.

**Employee**　“Can we list access and regression separately?” If the update has one line, put both ticket references there and check the next export.

**Manager**　Verify with the DBA and test owner, then update the same group. “Cheng secured access. Qing resolved the isolation mismatch. Migration acceptance and the checklist date remain open.”

[Visibility and delivery](../skills/visibility-vs-delivery-check/SKILL.md)

<a id="04-prevention"></a>

## 04 · What did you do all year?

![A manager sees a flat chart. Qing unfolds the earlier queue spikes.](../comics/en/04-prevention.png)

E01 · Before peak season Qing logged queue growth. The drain budget was 5 s. E02 · Same sanitized burst, rules and node type, 2 min warm-up, three runs per cell. Worst drain times in seconds follow. E03 · No rejects or drops in any run. Production stayed quiet.

| Build | 2 nodes | 4 nodes |
|---|---|---|
| Old | 14 | 9 |
| New | 5 | 3 |

**What the record supports**　At fixed capacity the patch reduced worst drain time by 9 s or 6 s. Extra nodes alone missed budget. Strong evidence for this replay only. Peak equivalence, tail latency and maximum queue remain unknown. No specific outage can be counted as prevented.

**Employee**　“Could we add the four runs to the review?” If told hardware did it, attach the two four-node results to the risk ticket and check the calibration copy.

**Manager**　Have another engineer verify builds and replay logs, then tell the panel. “At four nodes the old build took 9 s to drain and the new one took 3 s. Credit Qing for identifying the risk.” Check authorship before crediting the patch.

[Preventive work review](../skills/invisible-work-review/SKILL.md)

<a id="05-rework"></a>

## 05 · Five minutes to draft, three days to check

![The author celebrates a fast patch. Qing finds duplicate ledger entries.](../comics/en/05-rework.png)

E01 · Monday the author logs 5 min generating v1. E02 · Wednesday Qing runs two concurrent requests with the same synthetic refund key on v1. The test ledger shows two committed entries, expected one. The original suite mocked storage. E03 · Qing logged 90 min reviewing and 30 min reproducing, non-overlapping. Repair time is missing.

**What the record supports**　The ledger contradicts the contract for this run. The mock could explain a coverage gap. It cannot establish the root cause. Known effort totals 125 person-minutes across three calendar days. Waiting and savings against comparable work are unknown.

**Employee**　“Please attach a passing same-key test on the revised commit.” If pressed to approve, record the failing case on the PR and ask the release owner to resolve the gate. Check the exact revision before closing.

**Manager**　Independently inspect committed rows and rerun with isolated real storage. Correct the original thread. “The draft took five minutes. Review and reproduction took two hours. Acceptance awaits one committed entry per refund key.”

[AI handoff quality review](../skills/workslop-review/SKILL.md)
