---
id: appointment-scheduling
title: "Appointment Scheduling"
sidebar_label: "169 · Appointment Scheduling"
sidebar_position: 169
description: "Offer slots, confirm intent and reconcile a timeout against the booking record."
---

# Chapter 169 · Appointment Scheduling

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**A customer confirms the 11 o’clock slot. The booking provider commits the reservation, but the response disappears. The assistant sees a timeout. The customer asks again. What may the assistant promise?**

## Customer problem and operating objective

This is the scheduling problem introduced in the foundations. The desk currently checks a calendar and resubmits after an error. The new workflow separates the customer’s intent, the approved slot, the provider’s effect and the notification. Each can have a different status.

The requested outcome is **Unique confirmed bookings per intent**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Scheduling owner |
| Required behavior | Offer slots, confirm intent and reconcile a timeout against the booking record |
| Must verify | Customer scope, selected slot, original intent and authoritative provider receipt |
| Illustrative release gate | At least 95% uniquely booked and zero duplicate reservations |

## Options and rejection rationale

A simple calendar link is sufficient for direct customer self-service. A fixed workflow with an assistant for conversation is appropriate when slots require explicit consent and provider reconciliation. A stronger planner cannot resolve an unknown external commit.

**Rejected shortcut.** Blind retries can duplicate reservations.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| HUM-003 · Approval Gate (Chapter 090) | Bind expiring consent to the exact proposed operation before commit. |
| TOL-007 · Idempotent Tool Execution (Chapter 050) | Bind a business intent key to its payload and prior result. |
| EXE-005 · Durable Execution (Chapter 083) | Record progress so interrupted work can resume without blindly repeating effects. |

```mermaid
flowchart TD
  A["Booking desk"] --> B["Recover intent key"]
  B --> C{"Matching receipt exists?"}
  C -->|Yes| D["Confirm recorded booking"]
  C -->|No| E["Inspect approval and pending state"]
  D --> F["Booking ledger"]
  E --> F
```

## End-to-end execution

1. Resolve the caller and requested time zone. Present available slots with a validity window. Record the selected resource, date, time, offset and confirmation under one immutable intent. A changed slot needs a new confirmation.
2. Persist the approved request and a single dispatch reservation before calling the provider. Use its supported idempotency key and retain a canonical payload fingerprint. A timeout moves the record to unknown and prevents further automatic writes.
3. Query the provider by intent. One matching active receipt establishes the booking. Conflicting or multiple records go to the desk. Send confirmation separately with its own deduplication key and track communication failures independently.

### Worked trace

The fixture abbreviates a fully qualified resource and time as 11. The provider ledger contains exactly one matching record for k1 even though the local state is unknown. The answer is confirmed. With no visible record the answer stays pending. An empty snapshot cannot establish that a delayed write never committed.

### The write boundary under a crash

| Moment | Local evidence | Provider evidence | Permitted next step |
|---|---|---|---|
| Customer accepts | Approved k1 and slot 11 | No request yet | Reserve a single dispatch |
| Worker submits | Pending dispatch | Request may be in flight | Wait within deadline |
| Reply disappears | Outcome unknown | Booking might exist | Query k1 |
| Read returns one match | Reconciled receipt | One active booking | Notify once |
| Read returns two matches | Conflict record | Multiple bookings | Escalate without selecting one |

The persistent intent record must survive a worker restart. A transactional outbox can protect the transition from durable intent to delivery, but delivery can still repeat. The provider’s operation contract determines how repeated submissions behave. Verify the scope and retention of its deduplication key against the longest recovery interval.

A second customer request for the same time may be a check on progress or a genuinely separate appointment. Resolve that ambiguity with the customer before creating a new intent. Deduplicating solely on the slot would conflate different customers. Deduplicating solely on a chat turn would create a new key every time the customer asks for status.

## Failure injection and recovery

Inject the lost reply immediately after the provider commits. Restart the worker, submit the same confirmation and inspect provider write counts. There must still be one booking. If the provider lacks a reliable lookup or the key has expired, assign review and tell the customer that confirmation is pending. Never turn ambiguity into a second intent.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Offer only current slots. Confirm the exact selection. If the provider outcome is unknown, say the booking is being checked and avoid another submission.
```

### First input and decision function

```json
{
  "intent": "k1",
  "slot": "11",
  "approval": [
    "k1",
    "11"
  ],
  "state": "unknown",
  "ledger": [
    [
      "k1",
      "11"
    ]
  ]
}
```

```python
def decide(intent, slot, approval, state, ledger):
    matches = [s for key,s in ledger if key == intent]
    if matches:
        return "confirmed" if matches == [slot] else "investigate"
    if state in ("sent","unknown"):
        return "pending reconciliation"
    if approval != [intent,slot]:
        return "request confirmation"
    if state == "new":
        return "reserve once"
    return "hold"
```

### Run from the repository root

```bash
cd field-scenarios/appointment-scheduling
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"confirmed"` |
| 2 | ledger = `[]` | `"pending reconciliation"` |
| 3 | slot = `"12"`, state = `"new"`, ledger = `[]` | `"request confirmation"` |
| 4 | state = `"new"`, ledger = `[]` | `"reserve once"` |
| 5 | ledger = `[["k1","11"],["k1","11"]]` | `"investigate"` |

### Field exercise

Change the selected slot to 12 after approval for 11. Then replay k1 with two matching provider records. Explain the difference between a fresh approval and incident investigation.

## Evaluation and operating economics

**Outcome definition.** Distinct valid confirmed intents with exactly one matching active booking divided by matured confirmed intents.

**Illustrative scorecard.** Of 100 confirmed intents, 96 had one booking, three were unresolved and one was cancelled under the agreed counting rule.

**Acceptance decision.** At least 95% uniquely booked and zero duplicate reservations. A rate threshold alone cannot waive the separate controls in the envelope.

Reserve two seconds for the illustrative interactive acknowledgement. A separate recovery worker may take longer. If four timeouts each require two one-cent lookups, recovery adds eight cents to the cohort. Charge failed attempts to the same cohort.

## Governance and controlled rollout

Start with a provider sandbox and force a lost reply, a delayed read and a duplicate callback. Limit release to one location. Close new booking writes immediately if duplicate effects appear and reconcile all open keys.

### Handover checklist

- [ ] Scheduling owner has accepted responsibility for exceptions.
- [ ] Verify the following against current records — customer scope, selected slot, original intent and authoritative provider receipt.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Making retries safe with idempotent APIs – AWS Builder Center](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/)
- [Persistence - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/durable-execution)
- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Open the companion project](../../field-scenarios/appointment-scheduling/README.md)

---

[← Previous](168-sales-and-lead-qualification.md) · [Contents](../../README.md) · [Next →](170-data-engineering-and-analytics.md)
