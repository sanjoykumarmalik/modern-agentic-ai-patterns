---
id: conflicts-and-anti-patterns
title: "Conflicts and Anti-Patterns"
sidebar_label: "152 · Conflicts and Anti-Patterns"
sidebar_position: 152
description: "Reproduce retry multiplication, approval bypass on resume and circular delegation."
---

# Chapter 152 · Conflicts and Anti-Patterns

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**One business action produced 27 client attempts. The team can account for only three in its workflow configuration.**

## The customer decision

The workflow, adapter and SDK each allow three total attempts. During a persistent failure every layer exhausts its local allowance. The recovery path also resumes after an edit and delegates back to the original desk. Each component can pass a unit test while the composition violates three independent limits.

**Workshop output — Control ownership.** Draw the call stack and annotate total attempts including the first dispatch. Multiply nested maxima along the path. At a join, add sibling work. Inspect the active proposal binding at resume and the visited owners at each handoff.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Three nested limits of three | Retry multiplication | Make one layer the retry owner |
| Approval covers an older payload | Resume bypass | Revalidate after restoring state |
| Desk returns to itself | Circular delegation | Bound path and total child calls |

## Design the decision path

```mermaid
flowchart TD
  A["Runtime reviewer"] --> B["Collect effective limits"]
  B --> C{"Contracts consistent?"}
  C -->|Yes| D["Admit bounded execution"]
  C -->|No| E["List every violation"]
  D --> F["Remediation record"]
  E --> F
```

With attempt bounds one, one and three, the deepest call can start at most three times on a single serial path. Payload p2 matches the approval and the path contains two distinct owners. The check accepts that combination under this workflow’s no-return rule.

### Inspect the effective configuration

Look for retries below the application. A transport wrapper may retry connection failures, a queue may redeliver unacknowledged work and a workflow may restart a failed task. For each mechanism record trigger, maximum starts, deadline and whether it reuses the original effect key. The product in the exercise is an upper bound only for the declared nested layers. An unbounded redelivery path invalidates that bound.

The cycle test assumes each element is a new delegation. A legitimate response to a parent should be recorded as a result edge. A depth check limits a single chain. A shared counter limits the total work of independent siblings. Enforce both before allocating child work, otherwise concurrent branches can each observe the same unused allowance.

### Fault injection

Use bounds three, three and three, approve p1, resume p2 and send the case back to desk. The exercise returns all three defects. Removing nested retries leaves the authorization defect and cycle in place. Keep separate tests so one early rejection cannot conceal another defect.

## Work the numbers

At 100 simultaneous requests, 27 deepest attempts per request imply up to 2,700 starts under persistent failure. A three-attempt path caps the same simplified exposure at 300. Deadlines and early success can reduce both totals.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Report the failed operation and its original owner. Stop when control returns to an owner already asked to perform the same work.
```

```json
{
  "attempts": [
    1,
    1,
    3
  ],
  "maximum": 3,
  "current": "p2",
  "approved": "p2",
  "path": [
    "desk",
    "stock"
  ]
}
```

```python
from math import prod

def decide(attempts, maximum, current, approved, path):
    faults = []
    if prod(attempts) > maximum:
        faults.append("retry multiplication")
    if not approved or current != approved:
        faults.append("approval mismatch")
    if len(path) != len(set(path)):
        faults.append("cycle")
    return faults or ["within bounds"]
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["within bounds"]` |
| 2 | attempts = `[3,3,3]`, approved = `"p1"`, path = `["desk","stock","desk"]` | `["retry multiplication","approval mismatch","cycle"]` |
| 3 | attempts = `[1,2]`, approved = `""`, path = `["desk"]` | `["approval mismatch"]` |

### Run the exercise

```bash
cd compositions/conflicts-and-anti-patterns
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Interpret three retries as four attempts and recompute the product. Then introduce a legitimate return to the origin with a final result. Explain why a result message is distinct from another delegated request.

## Control ownership

| Record | Agreed position |
| --- | --- |
| Decision | Runtime owns the root budget, the action adapter owns approval validation and the transfer service owns cycle checks. Lower layers surface failure after their assigned attempt. |
| Accountability | Platform reliability lead |
| Reopen when | A new SDK, queue or worker introduces an additional retry or redelivery layer. |

### Review before adoption

- [ ] Draw the call stack and annotate total attempts including the first dispatch.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the platform reliability lead confirm the decision and the conditions for reopening it.

## Pattern references

- **REL-001 · Bounded Retry (Chapter 103)** — Retry transient faults with capped attempts, backoff and jitter.
- **EXE-005 · Durable Execution (Chapter 083)** — Record progress so interrupted work can resume without blindly repeating effects.
- **MAC-005 · Agent Delegation (Chapter 075)** — Lend a specialist a scoped task while retaining responsibility.

### Further reading

- [Timeouts, retries, and backoff with jitter – AWS Builder Center](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [Persistence - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/durable-execution)

[Open the companion project](../../compositions/conflicts-and-anti-patterns/README.md)

---

[← Previous](151-pattern-dependencies-and-compatibility.md) · [Contents](../../README.md) · [Next →](153-designing-for-partial-failure.md)
