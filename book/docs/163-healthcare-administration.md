---
id: healthcare-administration
title: "Healthcare Administration"
sidebar_label: "163 · Healthcare Administration"
sidebar_position: 163
description: "Check referral completeness and route missing paperwork to authorized staff."
---

# Chapter 163 · Healthcare Administration

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**A referral arrives with a cover sheet and a request. A similarly numbered case already contains an authorization. Can intake use it?**

## Customer problem and operating objective

Administrators receive packets through different queues and manually check paperwork. The purpose here is restricted to document completeness for an illustrative intake process. Clinical interpretation, urgency, diagnosis and care decisions stay outside this system.

The requested outcome is **Referrals accepted without rework**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Intake manager |
| Required behavior | Check referral completeness and route missing paperwork to authorized staff |
| Must verify | Staff role, case boundary and destination |
| Illustrative release gate | At least 90% first-pass acceptance and zero references from another case |

## Options and rejection rationale

Use a structured form when the submitting system provides trustworthy categories. Add document classification only where labels are missing, with uncertain assignments returned to authorized staff. Avoid persistent conversational records for this narrow check.

**Rejected shortcut.** Shared conversational memory risks context leakage.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| SEC-007 · Sensitive Data Redaction (Chapter 119) | Remove or tokenize restricted values before crossing a boundary. |
| EVA-003 · Deterministic Validation (Chapter 096) | Reject candidates violating explicit domain invariants. |
| HUM-004 · Human Escalation (Chapter 091) | Route unresolved cases with evidence to a responsible queue. |

```mermaid
flowchart TD
  A["Referral intake"] --> B["Resolve case token"]
  B --> C{"Authorized staff route?"}
  C -->|Yes| D["Compare required categories"]
  C -->|No| E["Withhold disclosure"]
  D --> F["Administrative status"]
  E --> F
```

## End-to-end execution

1. Bind each incoming reference to a trusted case token and destination. Verify the staff role before inspection. Keep document contents in their authorized system. The fixture receives only tokens and category labels.
2. Check the local example list of request, authorization and cover sheet against references for this case. Ignore unrelated entries. The presence of a category does not validate clinical content or establish eligibility.
3. Send only the outstanding category names and the case reference through the restricted intake queue. The staff member reviews the source documents and resolves any ambiguous association.

### Worked trace

For r1 all three category references are present and the destination is intake. Return administrative completeness. A cover sheet belonging to r2 contributes nothing to r1. An unapproved destination receives no missing-item list.

### Test what the recipient can see

Give the administrative worker a fixture containing only category metadata and a short-lived case reference. Give the receiving queue a separate role. Verify that the queue can see the missing category labels and can request the authorized case view, but receives no copied narrative or attachment contents.

Use two negative tests. First, keep the correct case but change the destination. Second, retain the approved destination and substitute another case token for one document. Check the outbound queue, application logs and failure records. A clean user interface alone does not establish that the minimized representation was used throughout the workflow.

## Failure injection and recovery

Warm a worker with a complete packet. Submit a second request with one shared local identifier but a different trusted case token. Inspect the resulting queue item and diagnostic export for accidental reuse. Close the affected route if any unrelated reference appears.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Return only the missing administrative categories for the current case. Do not include document text or offer clinical interpretation.
```

### First input and decision function

```json
{
  "case": "r1",
  "permitted": true,
  "supplied": [
    [
      "r1",
      "request"
    ],
    [
      "r1",
      "authorization"
    ],
    [
      "r1",
      "cover"
    ]
  ],
  "destination": "intake"
}
```

```python
def decide(case, permitted, supplied, destination):
    if not permitted or destination != "intake":
        return "withhold"
    found = {name for token, name in supplied if token == case}
    absent = sorted({"request","authorization","cover"} - found)
    return {"route":"intake","missing":absent} if absent else "administratively complete"
```

### Run from the repository root

```bash
cd field-scenarios/healthcare-administration
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"administratively complete"` |
| 2 | supplied = `[["r1","request"],["r2","cover"]]` | `{"route":"intake","missing":["authorization","cover"]}` |
| 3 | permitted = `false`, supplied = `[]` | `"withhold"` |
| 4 | supplied = `[]`, destination = `"external"` | `"withhold"` |

### Field exercise

Remove one local category and add the same category under another token. Confirm it remains missing. Change the destination and verify that even the category list is withheld.

## Evaluation and operating economics

**Outcome definition.** A referral accepted by authorized staff without a second paperwork request during the agreed review window.

**Illustrative scorecard.** 45 of 50 referrals passed first review. Four required rework and one awaited review.

**Acceptance decision.** At least 90% first-pass acceptance and zero references from another case. A rate threshold alone cannot waive the separate controls in the envelope.

Three category lookups at 40 ms each use 120 ms in sequence. Five manual reviews at two minutes each require ten staff minutes. Measure queue wait in addition to computer time.

## Governance and controlled rollout

Start with synthetic cases and a shadow comparison by authorized staff. Keep the existing intake queue as fallback. Withhold any record whose routing authority cannot be verified.

### Handover checklist

- [ ] Intake manager has accepted responsibility for exceptions.
- [ ] Verify the following against current records — staff role, case boundary and destination.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Effective context engineering for AI agents  Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

[Open the companion project](../../field-scenarios/healthcare-administration/README.md)

---

[← Previous](162-insurance-claims-intake.md) · [Contents](../../README.md) · [Next →](164-supply-chain-exceptions.md)
