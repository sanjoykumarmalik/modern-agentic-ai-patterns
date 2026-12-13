---
id: enterprise-employee-onboarding
title: "Enterprise Employee Onboarding"
sidebar_label: "171 · Enterprise Employee Onboarding"
sidebar_position: 171
description: "Coordinate access requests, suspend for decisions and reverse partial grants."
---

# Chapter 171 · Enterprise Employee Onboarding

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**An employee already has mail access from a previous assignment. The new role adds a service desk account. The start date is cancelled overnight. Which grant should be reversed?**

## Customer problem and operating objective

An onboarding coordinator currently tracks several requests by email. A delayed approval can arrive after cancellation. Blindly removing everything in the desired list would also remove pre-existing access. The workflow must retain evidence of exactly what this engagement created.

The requested outcome is **Complete and correct access by start date**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Identity operations lead |
| Required behavior | Coordinate access requests, suspend for decisions and reverse partial grants |
| Must verify | Employment generation, delegated scope and original grant receipts |
| Illustrative release gate | At least 94% correct by start time with no unreviewed excess grants |

## Options and rejection rationale

A short synchronous form works for one immediately available request. Durable interruption is warranted when independent approvals and access providers span shifts. Avoid one long-lived shared credential for unrelated domains.

**Rejected shortcut.** A single synchronous call cannot span human waits.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| EXE-006 · Interrupt and Resume (Chapter 084) | Suspend work at an explicit wait and validate the resumption signal. |
| SEC-003 · Delegated Authorization (Chapter 115) | Issue narrowly scoped authority to act for a principal. |
| EXE-007 · Saga and Compensation (Chapter 085) | Coordinate local commits and define recovery for completed steps. |

```mermaid
flowchart TD
  A["Onboarding coordinator"] --> B["Load entitlement inventory"]
  B --> C{"Request still active?"}
  C -->|Yes| D["Resume approved requests"]
  C -->|No| E["Plan scoped reversal"]
  D --> F["Access reconciliation"]
  E --> F
```

## End-to-end execution

1. Snapshot the original entitlements, authoritative employment event and required role package. Open a durable workflow with a generation and deadline. Request each restricted approval with a narrow purpose and resource scope.
2. Suspend until the matching decision arrives. Recheck the employment state before resuming. Record each newly created grant by provider receipt, distinguishing it from a pre-existing grant returned by an idempotent adapter.
3. Verify effective access against the approved package. On cancellation, identify only grants created by this workflow. Recheck whether another valid assignment now depends on a grant before revoking it. Confirm every reversal.

### Worked trace

The initial account has mail. This workflow creates desk. With approval and an active assignment, verify access. With a denial or cancellation, the proposed reversal contains desk alone. The Python set difference illustrates candidate selection. It cannot establish present-day entitlement ownership.

### Build a grant ledger that can reverse partial work

Record the entitlement identifier, source assignment, prior-state evidence, approval reference, provider operation key and resulting grant identifier. A success response can mean the grant already existed. Ask the provider for creation evidence before attributing ownership to the workflow.

Suppose the desk grant was newly created on Monday and a second role begins using it on Tuesday. Cancellation on Wednesday makes the first workflow’s approval obsolete. It does not necessarily make the entitlement obsolete. Recompute current dependencies and remove only the first assignment’s contribution. Route ambiguous shared ownership to the entitlement manager and track it through closure.

## Failure injection and recovery

Cancel the assignment during a wait and then deliver an older approval. The current assignment status overrides it. If a provider times out while removing desk, preserve the pending reversal and reconcile by receipt. Escalate unresolved access to the designated entitlement owner.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
List pending access decisions and verified grants. Never infer permission from a job title. Identify the receipt for each proposed reversal.
```

### First input and decision function

```json
{
  "required": [
    "mail",
    "desk"
  ],
  "existing": [
    "mail"
  ],
  "created": [
    "desk"
  ],
  "approval": "granted",
  "active": true
}
```

```python
def decide(required, existing, created, approval, active):
    if not active or approval == "denied":
        return {"revoke": sorted(set(created) - set(existing))}
    if approval != "granted":
        return "pause"
    if set(created) - set(required):
        return "review excess"
    missing = sorted(set(required) - set(existing) - set(created))
    return {"request":missing} if missing else "verify access"
```

### Run from the repository root

```bash
cd field-scenarios/enterprise-employee-onboarding
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"verify access"` |
| 2 | approval = `"pending"` | `"pause"` |
| 3 | approval = `"denied"` | `{"revoke":["desk"]}` |
| 4 | created = `[]` | `{"request":["desk"]}` |
| 5 | created = `["extra"]` | `"review excess"` |

### Field exercise

Add a grant that was already present to the created list. Confirm the original grant is excluded from reversal. Then model another assignment that still needs desk.

## Evaluation and operating economics

**Outcome definition.** A scheduled starter with the correct effective access and no excess workflow-created grants by the agreed start time.

**Illustrative scorecard.** 47 of 50 starters passed verification on time. Two waited for approval and one had excess access under review.

**Acceptance decision.** At least 94% correct by start time with no unreviewed excess grants. A rate threshold alone cannot waive the separate controls in the envelope.

Fifty starters with four requests each create 200 request records. If ten percent need six minutes of manual follow-up, budget two staff hours. Track oldest pending grant and oldest reversal separately.

## Governance and controlled rollout

Begin with one role package and restricted test accounts. Rehearse a cancellation and a failed reversal. Freeze new grants when the workflow cannot establish provenance for an existing entitlement.

### Handover checklist

- [ ] Identity operations lead has accepted responsibility for exceptions.
- [ ] Verify the following against current records — employment generation, delegated scope and original grant receipts.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [Saga orchestration pattern - AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html)

[Open the companion project](../../field-scenarios/enterprise-employee-onboarding/README.md)

---

[← Previous](170-data-engineering-and-analytics.md) · [Contents](../../README.md) · [Next →](172-operating-a-multi-agent-enterprise-platform.md)
