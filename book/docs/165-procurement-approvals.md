---
id: procurement-approvals
title: "Procurement Approvals"
sidebar_label: "165 · Procurement Approvals"
sidebar_position: 165
description: "Collect bids, apply a comparison rubric and separate proposal from approval."
---

# Chapter 165 · Procurement Approvals

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**The lowest bidder changed a delivery term after the recommendation was approved. The price stayed the same. Does the approval still apply?**

## Customer problem and operating objective

Purchasing staff compare spreadsheets and send the winning supplier’s name to a manager. An amended bid can retain its name while changing the commitment. The field design binds each comparison to a frozen bid set, rubric and reviewer decision.

The requested outcome is **Compliant purchase orders per request**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Procurement controller |
| Required behavior | Collect bids, apply a comparison rubric and separate proposal from approval |
| Must verify | Frozen bid set, rubric version and distinct authenticated roles |
| Illustrative release gate | At least 90% compliant completions and zero approvals by the maker |

## Options and rejection rationale

A spreadsheet with controlled approvals may already suffice. Parallel collection helps when independent sources arrive at different times. Keep price calculation in code and supplier exceptions under the procurement owner.

**Rejected shortcut.** A single proposer cannot satisfy dual control.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| EXE-008 · Fan-Out and Fan-In (Chapter 086) | Dispatch independent work and join under a completeness rule. |
| HUM-006 · Maker-Checker (Chapter 093) | Require an independent reviewer distinct from the proposer. |
| SEC-008 · Immutable Audit Trail (Chapter 120) | Retain protected action evidence under a defined retention policy. |

```mermaid
flowchart TD
  A["Procurement desk"] --> B["Freeze comparable bids"]
  B --> C{"Competition and roles valid?"}
  C -->|Yes| D["Check winning revision"]
  C -->|No| E["Return to procurement"]
  D --> F["Purchase request record"]
  E --> F
```

## End-to-end execution

1. Collect bids independently under one cutoff and currency. Validate required terms and timely submission. Record missing offers explicitly and prevent one supplier from satisfying the competition minimum through duplicates.
2. Apply the approved rubric to eligible bids. In this exercise, lowest comparable cost wins after mandatory checks. At least two distinct suppliers are required. Ties return to staff under the agreed procedure.
3. A checker independent of the maker examines the comparison and approves the exact bid revision. The procurement system submits the authorized request and records its purchase order reference separately.

### Worked trace

A quotes 90 units and B quotes 84. Both meet the conditions. An independent checker approves B, permitting submission. The lab uses supplier names as short handles for immutable bids within one frozen comparison. An amended bid must receive a different handle.

### Reconstruct the approved decision

The audit record should allow a reviewer to recover the exact eligible supplier set, exclusion reasons, cutoff, normalized comparison basis and approved recommendation. Store the rubric version and an immutable reference to each bid. The model’s prose can explain a choice, but the same normalized values should reproduce the ranking without a second model call.

Ask a tester to replace a bid after the comparison but before submission. The adapter should detect the new digest and require another review. Repeat with the same person acting under two accounts. Distinct user strings alone are insufficient for independence. Resolve the accountable identities from the trusted role system.

## Failure injection and recovery

Change B’s delivery term after approval. Invalidate the comparison digest, withdraw the old submission request and repeat eligibility checks. A tie or an insufficient number of distinct timely bids goes to procurement. Neither a deadline nor a low price relaxes dual control.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Compare only eligible bids under the supplied rubric. Show excluded terms and request an independent decision. Never approve your own proposal.
```

### First input and decision function

```json
{
  "bids": [
    [
      "A",
      90,
      true,
      true
    ],
    [
      "B",
      84,
      true,
      true
    ]
  ],
  "minimum": 2,
  "maker": "m",
  "checker": "c",
  "approved": "B"
}
```

```python
def decide(bids, minimum, maker, checker, approved):
    eligible = [(cost, name) for name, cost, timely, valid in bids if timely and valid]
    if len({name for _,name in eligible}) < minimum:
        return "review competition"
    if not maker or not checker or maker == checker:
        return "separate reviewer"
    ranked = sorted(eligible)
    if len(ranked)>1 and ranked[0][0] == ranked[1][0]:
        return "review tie"
    winner = ranked[0][1]
    return "submit " + winner if approved == winner else "refresh approval"
```

### Run from the repository root

```bash
cd field-scenarios/procurement-approvals
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"submit B"` |
| 2 | checker = `"m"` | `"separate reviewer"` |
| 3 | bids = `[["A",90,true,true],["B",84,false,true]]` | `"review competition"` |
| 4 | bids = `[["A",90,true,true],["B",90,true,true]]` | `"review tie"` |
| 5 | approved = `"A"` | `"refresh approval"` |

### Field exercise

Change the checker to the maker, then restore independence and create a tie. Verify both routes stop before submission.

## Evaluation and operating economics

**Outcome definition.** A request producing one purchase order with complete competition and independent approval evidence.

**Illustrative scorecard.** 36 of 40 requests produced compliant orders. Three awaited a second bid and one remained under review.

**Acceptance decision.** At least 90% compliant completions and zero approvals by the maker. A rate threshold alone cannot waive the separate controls in the envelope.

Three suppliers responding in two, four and six hours can be considered together after six hours under parallel collection. If review takes ten minutes per request, forty requests require 400 reviewer minutes.

## Governance and controlled rollout

Run one category alongside current procurement. Reconcile every candidate against the frozen bid set. Stop on an unbound approval or a role collision and inspect outstanding submissions.

### Handover checklist

- [ ] Procurement controller has accepted responsibility for exceptions.
- [ ] Verify the following against current records — frozen bid set, rubric version and distinct authenticated roles.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Parallel workflow state - AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html)
- [Locking objects with Object Lock - Amazon Simple Storage Service](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)

[Open the companion project](../../field-scenarios/procurement-approvals/README.md)

---

[← Previous](164-supply-chain-exceptions.md) · [Contents](../../README.md) · [Next →](166-regulatory-compliance-assistance.md)
