**English** · [简体中文](countermoves.zh-CN.md)

# Tomorrow’s release review starts with a row in tonight’s report

Four independent fictional continuations of the [failover thread](narrative.md). Sources below inform the methods. None guarantees a change of mind.

**One question first.** Will transferring the ticket make the release report show zero open blockers? That matters before anyone wins the last word in chat.

## 1 · “Move it now. Don’t hold up tomorrow’s meeting.”

**18:02 · QA, privately.** “Our report filters on release links. Transfer this to Architecture and #781 goes green. I’m exporting it now.”

**18:04 · Lead.** “Qing, take it. I don’t want the desk thinking we haven’t agreed who owns this.”

Refusing can leave a gap in coverage. An unqualified yes can conceal a failed candidate.

> **To QA**　Can you preview the list after a transfer without actually moving it? I want reviewers to see “ledger 120, standby 20” against #781. If that link breaks, could the release manager confirm where the failure will appear?

> **To the lead**　We can still hold the review. I’ll present the comparison. Is Cheng preparing the revised build? QA says a transfer would remove the failure from the release list. Let’s keep the link and track write restrictions separately.

**If the lead insists on your name**, check the field’s purpose.

> If Owner means follow-up, put me down for verification and add “candidate failed, revision pending.” If that column feeds the quarterly fault report, please leave attribution open until we verify it.

**No edit rights or no answer?** Preserve your review and post the results on the authorized PR. Ask the report owner to list the issue as unresolved with its test ID. Use the existing release-risk channel if it is reported as passed. Never alter production state, sign for someone else or infer approval from silence.

**Check the result.** Can a reviewer find the failed result, candidate version and retest owner on tomorrow’s actual list?

## 2 · “Shouldn’t an architect prevent bypasses?”

Restricting direct writes is a good question. A blanket denial puts your whole role on trial. Give the proposal credit and ask for a prediction.

> Cheng’s fence can help with retired loaders. Let’s split the acceptance tests. One loader, no restart, one epoch, 8842 followed by 8841. With only the fence, do we end at 20 or 120? Let’s write down the prediction and have QA run that input.

| Response | Next step |
|---|---|
| “120, obviously.” | Ask which condition rejects 8841 inside that epoch. Have QA test any previously unseen guard. Revise the conclusion if supported. |
| “Still 20.” | “Then we agree. Fencing handles retired jobs. We still need the per-key comparison. Let’s verify them separately.” |
| “You’re stuck in the weeds.” | “We can assess a storage-level guard. Until then, who can supply a build that passes the single-epoch case?” |

**If asked whether you bear any responsibility**, identify the specific requirement.

> If the approved design required storage to block every bypass, let’s check that requirement. The RFC we have requires both writers to use conditional writes. Main does that. #781 changes the path. We can assign any new hardening work with a scope and a date.

The [model](replay.py) illustrates predictions. The actual release still needs independent tests on the candidate. Missing duty records prove neither the presence nor the absence of an obligation.

**Check the result.** Even if Qing owns future hardening, the record still identifies the regression, repair owner and separate prevention work.

## 3 · The director’s slide already says “I led the design”

**18:30 · Cheng.** “I’ll present. We’re a team. Could you just cover the last two test slides?”

Check the actual wording. “Presenter: Cheng” is unremarkable. “Cheng proposed staging, Qing verified it” changes the technical history.

> You take the overview. I’ll need 40 seconds to explain why fencing alone misses 100 lots. Could we replace “proposed by Cheng” on slide three with two lines of design history?

| Time and record | Suggested slide text |
|---|---|
| 09:27 · Qing, #781 | Merge staged rows by key and compare ledger versions atomically for reordering within an epoch. |
| 10:06 · Cheng, review reply | Fence retired loaders at write time across recovery attempts. |

**He declines and gives you only the tests.** Use that time to explain why the tests differ.

> Both current tests use one loader. When the revision arrives they’ll test the per-key merge I proposed at 09:27. We also need a run with the old loader still alive for Cheng’s 10:06 fence. We have the original failure. The revision and the cross-epoch run are still pending.

Opening and flattening are both single-epoch cases. The cross-epoch exercise is a proposed addition.

**Excluded from the meeting?** Ask the QA owner for traceability, not allegiance.

> If you’ve checked the comments, could you link each test to the decision it verifies? Please include earlier sources if you find them so I can update my notes.

If they decline, use a dated comment in an authorized review or your self-assessment. Never manufacture retrospective consensus. If the technical record is accurate and only appraisal credit remains disputed, move that discussion to calibration.

**Check the result.** Someone absent from the meeting can distinguish proposal, refinement, implementation and verification.

## 4 · “I know you’re right. I already told my boss otherwise.”

**19:05 · Lead, privately.** “Don’t embarrass me in the channel. Take this one. I’ll remember at review time.”

Find out where the error landed. An oral briefing and a locked quality record call for different responses.

> I don’t need a public apology. Does tomorrow’s row say “Qing missed this in the design” or “#781 failed replay”? Could I see the wording before it goes out?

Offer an update the lead can send to the original audience.

> With identical inputs, main kept 120 lots while #781 dropped to 20. The change owner will revise the batch write path. Architecture will separately evaluate enforcement. We withdraw the earlier finding of a design omission. See #781 for the design contributions.

**If the lead will only change future tasks**, ask for a verifiable minimum.

> Please attach my objection and the comparison to the original entry and flag attribution as disputed. Which record feeds quarterly reporting, and who can review it before lock?

If the evaluator refuses, check the authorized review process and deadlines. Provide only the disputed finding, contradictory evidence and field requiring correction. If retaliation is plausible, prefer a restricted channel. Never export trading data to personal devices.

**Check the result.** The original audience received a correction, or the record shows the dispute and reviewer. A private promise alone leaves the matter open.

## What informed these examples?

- The [SEC account of Knight Capital](https://www.sec.gov/newsroom/press-releases/2013-222) distinguishes latent code, deployment and control failures. A pre-existing defect there is no evidence against Qing.
- [GitLab’s 2017 postmortem](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/) describes missing usable backups after a tool version mismatch. The lesson is to check the artifact. It says nothing about our fictional ticket transfer.
- [AWS’s ADR process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) preserves accepted decisions and records supersession. A PR proposal still needs adoption evidence.
- [Amplifying Voice in Organizations](https://journals.aom.org/doi/10.5465/amj.2018.0621) examines crediting an original speaker in two experiments and a field study. Seek independent verification, never a staged endorsement.
- [Harvard’s Program on Negotiation](https://www.pon.harvard.edu/daily/conflict-resolution/telling-the-third-story/) describes opening with a difference both sides can recognize. Here that difference is visible in two records.
