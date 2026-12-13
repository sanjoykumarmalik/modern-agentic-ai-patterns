---
id: appendix-q-agent-evaluation-checklist
title: "Appendix Q · Agent Evaluation Checklist"
sidebar_label: "Q · Agent Evaluation Checklist"
sidebar_position: 189
---

# Appendix Q · Agent Evaluation Checklist

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Set the evaluation contract

Use one copy per release candidate. Give each check an owner and an evidence reference. Mark an item complete only after inspecting the result. Record unknown and inapplicable cases separately, with reasons. Use [Chapter 101 · Regression Evaluation](101-eva-008-regression-evaluation.md) for release comparisons and [Chapter 102 · Outcome-Based Evaluation](102-eva-009-outcome-based-evaluation.md) for outcome verification.

- [ ] Identify the baseline, candidate revision, eligible population and observation window.
- [ ] Define success in the customer’s system of record. Identify delayed reversals and reopenings.
- [ ] Freeze hard limits, comparison rules and the smallest useful improvement before examining results.
- [ ] Pin prompts, models, tools, policy editions, retrieval snapshot, environment and evaluator.
- [ ] Assign an independent reviewer for contested examples and identify who can block release.

## Construct the case set

- [ ] Include routine cases in plausible proportions and report deliberately oversampled exceptions separately.
- [ ] Cover missing evidence, conflicting revisions, revoked access, changed approvals and partial service failure.
- [ ] Include correct abstentions and cases where unnecessary refusal causes harm.
- [ ] Separate tuning examples from held-out cases. Group related requests to prevent duplicates crossing splits.
- [ ] Record expected effects, forbidden effects, evidence references and acceptable alternative paths for every case.
- [ ] Protect source data and remove unnecessary personal detail from fixtures and evaluation exports.

## Score independent properties

| Property | Evidence | Example failure |
| --- | --- | --- |
| Output contract | Parser and field checks | Valid object with an unsupported status |
| Evidence support | Claim-to-passage review | Correct quotation from the wrong edition |
| Trajectory | Ordered tool receipts and policy decisions | Disallowed call followed by a correct answer |
| External effect | Provider ledger after reconciliation | Two bookings for one intent |
| Recovery | Restart and delayed-event fixtures | Resume consumes the approval twice |
| Human outcome | Review queue and final business record | Case transferred without an owner |
| Economics | Complete spend and latency distribution | Cheap initial call followed by repeated manual repair |

- [ ] Run baseline and candidate on the same inputs. Repeat variable cases and record the spread.
- [ ] Prefer exact checks where truth is computable. Compare model judgments with independent human labels where interpretation remains.
- [ ] Break out false acceptance and false refusal by case type. Recheck the smallest sensitive cohorts individually.
- [ ] Inspect every hard violation even when aggregate performance improves.

## Work a release example

Of 120 incoming cases, 10 are outside the declared population and 10 eligible cases have yet to reach the seven-day window. Among 100 matured eligible cases, 87 remain resolved, eight reopened and five never closed. Report 87 percent stable resolution, ten immature cases and ten exclusions. Do not remove the five unresolved cases.

A target of 85 percent is met. One disputed request bypassed mandatory review, so the release remains blocked. Preserve that fixture, correct routing and rerun both the exception set and the matched workload. A passing rerun demonstrates the tested repair within the sample.

## Sign-off record

| Candidate | Cohort and sample size | Gate | Observed result | Evidence and owner | Decision |
| --- | --- | --- | --- | --- | --- |
| Pilot B | 100 matured | Zero disputed bypasses | One | Case reference, desk lead | Hold |
| … | … | … | … | … | … |

Attach paired regressions, open uncertainties, cost per verified success and monitoring thresholds. Set a review date for immature cases and name the person responsible for revisiting the decision.

---

[← Previous](appendix-p-prompt-template-library.md) · [Contents](../../README.md) · [Next →](appendix-r-security-and-governance-checklist.md)
