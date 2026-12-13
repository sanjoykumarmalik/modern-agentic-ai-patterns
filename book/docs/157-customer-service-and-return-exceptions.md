---
id: customer-service-and-return-exceptions
title: "Customer Service and Return Exceptions"
sidebar_label: "157 · Customer Service and Return Exceptions"
sidebar_position: 157
description: "Check the order, apply return rules and route disputed cases to staff."
---

# Chapter 157 · Customer Service and Return Exceptions

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**An order arrives at the returns desk on day fourteen. The system says it is eligible. The customer disputes which delivery date starts the clock. Should the assistant issue a label?**

## Customer problem and operating objective

Agents currently open the order, search a manual and paste the answer into a ticket. A later dispute can reopen a case that the queue counted as closed. The service owner wants routine cases handled quickly without losing the customer’s right to question the evidence.

The requested outcome is **Resolved without reopening**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Returns supervisor |
| Required behavior | Check the order, apply return rules and route disputed cases to staff |
| Must verify | Order scope, dispute status and policy revision |
| Illustrative release gate | At least 85 of 100 matured cases and zero automatic decisions on disputed dates |

## Options and rejection rationale

Use rules alone for clean structured orders. Retrieval earns a place when channel-specific terms change by edition. Keep interpretation of an ambiguous exception with a returns specialist, even when the model gives a persuasive explanation.

**Rejected shortcut.** Full autonomy cannot settle disputed eligibility.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| ARC-006 · Deterministic Fast Path (Chapter 017) | Resolve known cases in rules and divert ambiguous cases to an agent. |
| KNO-001 · Retrieval-Augmented Generation (Chapter 060) | Condition generation on passages fetched for the request. |
| HUM-004 · Human Escalation (Chapter 091) | Route unresolved cases with evidence to a responsible queue. |

```mermaid
flowchart TD
  A["Returns desk"] --> B["Retrieve scoped order"]
  B --> C{"Record and policy verified?"}
  C -->|Yes| D["Check dispute and window"]
  C -->|No| E["Request verified record"]
  D --> F["Disposition receipt"]
  E --> F
```

## End-to-end execution

1. Match the customer to the order and recover the delivery event, sales channel and policy effective for that purchase. Calculate age using the agreed business calendar. The example counts whole days and includes the last eligible day.
2. Retrieve the applicable return provision and attach its edition. The assistant explains the rule. A deterministic comparison handles the boundary after both dates have been verified.
3. If the customer disputes the delivery event, create a staff case with the two competing references. Keep the customer-facing status pending until an operator resolves the disagreement.

### Worked trace

A verified day-fourteen request under an inclusive fourteen-day rule receives an offer. The offer contains neither a refund receipt nor a shipping label. When the dispute flag changes, that same date comparison must route to staff. Day fifteen produces an explanation of the exception route.

### A desk script for the disputed date

Show the reviewer two facts side by side. The carrier records a delivery on the first day of the month. The customer reports collection on the third. The policy refers to receipt of goods without saying which event is authoritative in this channel. Ask the service owner to identify the qualifying event and document the interpretation. A model can extract both dates. It cannot settle an undefined business rule.

For the customer, a useful interim response identifies the disputed date, gives the review reference and avoids implying a refund was approved. For the operator, include the original calendar convention and the policy edition. Once the event is settled, recompute eligibility from the authoritative date. Record whether the exception occurred because the rule was unclear or the underlying order data was wrong. Those findings need different repairs.

## Failure injection and recovery

Replay a carrier correction after the assistant has drafted an offer. Invalidate the prior calculation and compare the event revision immediately before any further action. A later process that issues a label needs its own deduplicated request and receipt. If a label already exists, reconcile it before issuing another.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Explain the applicable return window and cite the verified delivery date. If the date is disputed, describe the staff review and make no commitment.
```

### First input and decision function

```json
{
  "order": true,
  "policy": true,
  "age_days": 14,
  "limit": 14,
  "disputed": false
}
```

```python
def decide(order, policy, age_days, limit, disputed):
    if not order or not policy or age_days < 0:
        return "verify record"
    if disputed:
        return "staff review"
    return "offer return" if age_days <= limit else "explain exception route"
```

### Run from the repository root

```bash
cd field-scenarios/customer-service-and-return-exceptions
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"offer return"` |
| 2 | disputed = `true` | `"staff review"` |
| 3 | age_days = `15` | `"explain exception route"` |
| 4 | policy = `false`, age_days = `2` | `"verify record"` |

### Field exercise

Move the delivery event back one day, then mark it disputed. Show which input changes the arithmetic and which one overrides the arithmetic.

## Evaluation and operating economics

**Outcome definition.** An eligible case closed with a documented disposition and no reopening within seven days.

**Illustrative scorecard.** 88 of 100 matured cases stayed closed. Eight reopened and four remained pending.

**Acceptance decision.** At least 85 of 100 matured cases and zero automatic decisions on disputed dates. A rate threshold alone cannot waive the separate controls in the envelope.

Budget 300 ms for the order lookup and 200 ms for policy retrieval after the channel is known. At 12 cents per staff minute, ten three-minute exception reviews cost 360 cents. Count repeat reviews too.

## Governance and controlled rollout

Start with one channel and one calendar. Compare suggested dispositions with desk decisions. Disable automatic offers on the first disputed case that bypasses staff. Keep the existing ticket route available.

### Handover checklist

- [ ] Returns supervisor has accepted responsibility for exceptions.
- [ ] Verify the following against current records — order scope, dispute status and policy revision.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Open the companion project](../../field-scenarios/customer-service-and-return-exceptions/README.md)

---

[← Previous](156-migrating-a-live-agent-architecture.md) · [Contents](../../README.md) · [Next →](158-enterprise-knowledge-assistant.md)
