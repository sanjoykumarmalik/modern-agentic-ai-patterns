---
id: designing-for-partial-failure
title: "Designing for Partial Failure"
sidebar_label: "153 · Designing for Partial Failure"
sidebar_position: 153
description: "Choose retry, reconciliation or compensation for each effect."
---

# Chapter 153 · Designing for Partial Failure

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**The reservation service accepted a hold. Its reply never reached the workflow. Repeating the write and releasing the hold are both premature.**

## The customer decision

A checkout flow reserves inventory, requests confirmation and sends a notice. The network fails between the first commit and its receipt. The workflow sees an exception. The inventory system may already have reduced available stock. Recovery begins by classifying the effect and resolving what the owner knows.

**Workshop output — Effect register.** For every effect, record the business key, provider lookup, authoritative absence rule, permitted repetition and compensating operation. A read from a lagging replica cannot establish that a write is absent. If ambiguity remains, keep a pending record and an escalation owner.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Unknown reservation | Reconcile | Query the authoritative intent record |
| Committed obsolete hold | Compensate | Release only the recorded reservation |
| Delivered notice | Manual remedy | A correction is a separate communication |

## Design the decision path

```mermaid
flowchart TD
  A["Recovery worker"] --> B["Look up business key"]
  B --> C{"Outcome established?"}
  C -->|Yes| D["Select effect-specific remedy"]
  C -->|No| E["Keep pending"]
  D --> F["Recovery ledger"]
  E --> F
```

Drop the first response after the simulated provider records the hold. The decision returns reconcile. Supply the matching receipt on the second pass and record success. If the customer instead abandoned the flow, release the exact hold and verify the release receipt before closing.

### Build the recovery matrix before the client

Draw three columns on the whiteboard for the state seen by the workflow, the state known by the provider and the next permissible action. Place a lost response in the first column. In the second, write committed, absent or unknown on separate rows. The same transport error permits three different recovery paths.

Ask the provider owner to demonstrate a query by the original key, a duplicate submission and a same-key request with a different payload in a controlled test environment. Record the retention horizon. If an incident can remain unresolved longer than the provider retains keys, define a manual procedure before enabling automatic replay. An internal durable workflow preserves intent but cannot restore an expired external guarantee.

### Fault injection

A delayed lookup returns nothing. Treat the result as unknown until the provider’s consistency contract establishes definitive absence. Even then, a repeat requires the same business key and a safe replay contract. A failed compensation creates another pending effect with its own reconciliation path.

## Work the numbers

With 40 ambiguous writes per day and two lookups per case, plan for 80 extra reads. Measure oldest unresolved age and the count of duplicated effects. Faster retries have little value if they increase reconciliation work.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Describe the operation as pending until the authoritative receipt is available. Never state that a timeout cancelled the operation.
```

```json
{
  "effect": "hold",
  "state": "unknown",
  "safe_repeat": true,
  "abandoned": false
}
```

```python
def decide(effect, state, safe_repeat, abandoned):
    if state == "unknown":
        return "reconcile"
    if state == "committed":
        if not abandoned:
            return "record receipt"
        return "release hold" if effect == "hold" else "manual remedy"
    if state == "absent" and not abandoned and safe_repeat:
        return "retry same key"
    return "stop"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"reconcile"` |
| 2 | state = `"committed"`, abandoned = `true` | `"release hold"` |
| 3 | effect = `"send"`, state = `"committed"`, safe_repeat = `false`, abandoned = `true` | `"manual remedy"` |
| 4 | state = `"absent"` | `"retry same key"` |
| 5 | state = `"absent"`, safe_repeat = `false` | `"stop"` |

### Run the exercise

```bash
cd compositions/designing-for-partial-failure
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Simulate a second lost response during release. Give the release a distinct key linked to the original hold. Verify that reconciliation never releases a replacement reservation.

## Effect register

| Record | Agreed position |
| --- | --- |
| Decision | Do not repeat an unresolved write. Reconcile first, release a known obsolete hold and refer delivered communications to the service owner. |
| Accountability | Integration owner |
| Reopen when | The provider shortens deduplication retention below the recovery horizon. |

### Review before adoption

- [ ] For every effect, record the business key, provider lookup, authoritative absence rule, permitted repetition and compensating operation.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the integration owner confirm the decision and the conditions for reopening it.

## Pattern references

- **TOL-007 · Idempotent Tool Execution (Chapter 050)** — Bind a business intent key to its payload and prior result.
- **EXE-007 · Saga and Compensation (Chapter 085)** — Coordinate local commits and define recovery for completed steps.

### Further reading

- [Making retries safe with idempotent APIs – AWS Builder Center](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/)
- [Saga orchestration pattern - AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html)

[Open the companion project](../../compositions/designing-for-partial-failure/README.md)

---

[← Previous](152-conflicts-and-anti-patterns.md) · [Contents](../../README.md) · [Next →](154-comparing-quality-latency-and-cost.md)
