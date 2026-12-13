---
id: supply-chain-exceptions
title: "Supply Chain Exceptions"
sidebar_label: "164 · Supply Chain Exceptions"
sidebar_position: 164
description: "Detect a shortage, refresh the supply plan and release obsolete reservations."
---

# Chapter 164 · Supply Chain Exceptions

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**A warehouse signals a shortage just as another location confirms a replacement hold. Releasing the first hold too early could leave an order with no stock.**

## Customer problem and operating objective

Planners refresh spreadsheets after every shortage notification. Events sometimes arrive out of order. The new workflow must select an up-to-date plan, protect committed supply and identify only genuinely obsolete reservations.

The requested outcome is **Orders fulfilled by commitment date**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Supply operations lead |
| Required behavior | Detect a shortage, refresh the supply plan and release obsolete reservations |
| Must verify | Order line, plan generation and replacement receipt |
| Illustrative release gate | At least 92% on-time complete orders with zero releases before replacement confirmation |

## Options and rejection rationale

Keep a deterministic reservation workflow when supply is stable. Replanning earns its cost only when fresh evidence changes feasible sourcing. The local exercise assumes every listed hold concerns the same line and older holds are fully superseded.

**Rejected shortcut.** A frozen plan ignores changed availability.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| EXE-003 · Event-Driven Execution (Chapter 081) | Start or advance work from a correlated event. |
| PLN-003 · Dynamic Replanning (Chapter 030) | Invalidate affected steps and replace them when assumptions change. |
| EXE-007 · Saga and Compensation (Chapter 085) | Coordinate local commits and define recovery for completed steps. |

```mermaid
flowchart TD
  A["Supply planner"] --> B["Read latest generation"]
  B --> C{"Replacement confirmed?"}
  C -->|Yes| D["List obsolete holds"]
  C -->|No| E["Refresh or replan"]
  D --> F["Reservation ledger"]
  E --> F
```

## End-to-end execution

1. Associate the event with one order line and load its latest planning generation. Treat older messages as refresh signals. Read available supply under the source contract and avoid counting the same reserved units twice.
2. If demand exceeds supply, propose a revised allocation subject to delivery date and warehouse constraints. Obtain a durable replacement receipt covering the required quantity before releasing any prior protection.
3. Compare the replacement identity and generation with the current plan. Recheck the release candidate belongs solely to that order line. Use a separate operation key for each release and verify the resulting inventory state.

### Worked trace

Generation three requires eight units and nine are available. A confirmed replacement belongs to generation three. The older hold belongs to generation two. Return the older reference for release. An empty list on replay means there is no remaining obsolete hold in the fixture.

### Work a reservation timeline

At 09:00 the original warehouse holds eight units. At 09:02 the planner learns that the location cannot ship before cutoff. At 09:04 the replacement location reports nine units available. This is an observation. At 09:05 a reservation receipt for eight units arrives. Only then is there evidence of replacement protection. At 09:06 a release worker checks that generation three is still current and requests release of the earlier hold.

If the replacement covers only six units, the teaching assumption of full supersession fails. Split the line explicitly, retain the necessary old quantity and have the inventory owner validate the revised plan. A generation number alone cannot prove quantities are covered.

## Failure injection and recovery

A generation-four event arrives between comparison and release. The resource owner must reject the stale conditional release. Refresh the plan and reconcile previously dispatched release keys. If the replacement expires during the wait, pause and ask the planner to re-establish coverage.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Propose a replacement only from the current supply snapshot. Identify the original hold and wait for confirmed replacement evidence.
```

### First input and decision function

```json
{
  "generation": 3,
  "latest": 3,
  "demand": 8,
  "available": 9,
  "holds": {
    "old": 2,
    "new": 3
  },
  "replacement": "new"
}
```

```python
def decide(generation, latest, demand, available, holds, replacement):
    if generation != latest:
        return "refresh"
    if available < demand:
        return "replan"
    if replacement not in holds or holds[replacement] != generation:
        return "confirm replacement"
    return sorted(k for k, v in holds.items() if v < generation)
```

### Run from the repository root

```bash
cd field-scenarios/supply-chain-exceptions
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["old"]` |
| 2 | generation = `2`, holds = `{"old":2}` | `"refresh"` |
| 3 | available = `6`, holds = `{"old":2}` | `"replan"` |
| 4 | holds = `{"old":2}` | `"confirm replacement"` |
| 5 | holds = `{"new":3}` | `[]` |

### Field exercise

Remove the replacement receipt while retaining apparent availability. Then increase the latest generation. Explain why neither case permits a release.

## Evaluation and operating economics

**Outcome definition.** An eligible order delivered in full by its original commitment date.

**Illustrative scorecard.** 46 of 50 orders were delivered on time. Two shipped late and two were incomplete.

**Acceptance decision.** At least 92% on-time complete orders with zero releases before replacement confirmation. A rate threshold alone cannot waive the separate controls in the envelope.

For 100 shortage events with 20 stale generations, early filtering avoids 20 planning runs. At five cents per plan the saving is one dollar. Compare that saving with reservation overlap cost and time remaining before cutoff.

## Governance and controlled rollout

Start with one warehouse pair and require a planner to approve releases. Disable release automation on the first generation conflict that reaches the resource without a conditional check.

### Handover checklist

- [ ] Supply operations lead has accepted responsibility for exceptions.
- [ ] Verify the following against current records — order line, plan generation and replacement receipt.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Saga orchestration pattern - AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html)
- [Making retries safe with idempotent APIs – AWS Builder Center](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/)

[Open the companion project](../../field-scenarios/supply-chain-exceptions/README.md)

---

[← Previous](163-healthcare-administration.md) · [Contents](../../README.md) · [Next →](165-procurement-approvals.md)
