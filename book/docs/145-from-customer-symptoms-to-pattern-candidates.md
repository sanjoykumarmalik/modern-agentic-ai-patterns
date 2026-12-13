---
id: from-customer-symptoms-to-pattern-candidates
title: "From Customer Symptoms to Pattern Candidates"
sidebar_label: "145 · From Customer Symptoms to Pattern Candidates"
sidebar_position: 145
description: "Translate symptoms into hypotheses and discriminating tests."
---

# Chapter 145 · From Customer Symptoms to Pattern Candidates

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**“The agent keeps thinking” is a symptom report. At the customer’s desk, ask for two identifiers before drawing a diagram. Which business request stayed open, and which logical call did the client repeat?**

## The customer decision

A support assistant made three inventory reads while a customer waited. The team proposes loop detection. Look at the first two dispatches. They carry the same logical call identifier. The third carries another identifier but reads the same stock revision. Two different mechanisms could be adding latency. A loop detector can address only one.

**Workshop output — Ranked shortlist.** Capture the run, logical call, attempt ordinal, action, input revision and result category. Remove customer text. Verify completeness against the dispatch ledger from Chapter 132. A missing event can erase the only transition that explains why a repeated read was rational.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Repeat within one call | Retry policy | Disable the client retry in a fixture and count starts |
| New call on unchanged evidence | Controller loop | Return the same snapshot twice and inspect termination |
| New call after an update | Legitimate progress | Advance the revision and check that work continues |

## Design the decision path

```mermaid
flowchart TD
  A["Trace assembler"] --> B["Group attempts"]
  B --> C{"Evidence complete?"}
  C -->|Yes| D["Rank hypotheses"]
  C -->|No| E["Repair evidence"]
  D --> F["Incident worksheet"]
  E --> F
```

One run with three events yields two candidates in order of first observed evidence. Inspect transport retries first because the repeated identifier is directly visible. Next test repeated logical work. A stable state is a signal for investigation. A legitimate poll can read unchanged stock several times under a bounded wait policy.

### A diagnostic interview that separates the layers

Ask the user what they saw while the assistant waited. A repeated progress message may be a UI timer. Ask the runtime owner whether the controller generated another action. Ask the adapter owner how many physical starts belonged to that action. Finally ask the resource owner how many requests arrived. Put the four answers on the same timeline without assuming equal counts.

An illustrative trace has two controller choices and three client attempts. The dependency sees only two requests because one attempt times out while connecting. Removing a retry could reduce starts without changing server load. Stopping the second controller decision could reduce server load while leaving the original transport failure unresolved. Use one intervention per replay and record the remaining symptom. That evidence determines whether to combine the two remedies.

### Fault injection

Run the same trace without the middle receipt. Mark it incomplete. If the team still ranks a controller change, it has converted missing evidence into a diagnosis. Repair instrumentation and repeat. Add another test where two actions share a verb but query different orders. The production state fingerprint must distinguish them.

## Work the numbers

Count unnecessary dispatches per resolved case. At 600 cases and one avoidable 200 ms serial read per case, the aggregate waits total 120 seconds. Confirm the read lies on the critical path before promising a customer-visible saving.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
List observable events and the hypothesis each supports. Mark missing evidence. Do not invent a cause.
```

```json
{
  "events": [
    [
      "a",
      "read",
      1
    ],
    [
      "a",
      "read",
      1
    ],
    [
      "b",
      "read",
      1
    ]
  ],
  "complete": true
}
```

```python
def decide(events, complete):
    if not complete:
        return ["repair evidence"]
    calls, states = set(), set()
    ranked = []
    for call, action, revision in events:
        if call in calls:
            if "inspect retries" not in ranked:
                ranked.append("inspect retries")
            continue
        calls.add(call)
        state = (action, revision)
        if state in states and "test loop" not in ranked:
            ranked.append("test loop")
        states.add(state)
    return ranked or ["check dependency latency"]
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["inspect retries","test loop"]` |
| 2 | events = `[["a","read",1],["b","read",2]]` | `["check dependency latency"]` |
| 3 | events = `[["a","read",1],["b","read",1]]`, complete = `false` | `["repair evidence"]` |
| 4 | events = `[["a","read",1],["b","read",1]]` | `["test loop"]` |

### Run the exercise

```bash
cd compositions/from-customer-symptoms-to-pattern-candidates
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Reverse the order of the repeated call and repeated state. Explain how the ranking changes. Add a poll deadline and document which repeat is now justified.

## Ranked shortlist

| Record | Agreed position |
| --- | --- |
| Decision | Inspect retries first, test loop detection second, keep dependency latency as an alternative. Defer planner replacement until a controlled replay shows it changes the failure. |
| Accountability | Operations lead |
| Reopen when | A repeated state includes a documented poll with time remaining. |

### Review before adoption

- [ ] Capture the run, logical call, attempt ordinal, action, input revision and result category.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the operations lead confirm the decision and the conditions for reopening it.

## Pattern references

- **REL-006 · Loop Detection (Chapter 108)** — Detect repeated action and state combinations without meaningful progress.
- **OPS-002 · Trajectory Monitoring (Chapter 131)** — Compare observed action sequences with expected paths and bounds.

### Further reading

- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Timeouts, retries, and backoff with jitter – AWS Builder Center](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

[Open the companion project](../../compositions/from-customer-symptoms-to-pattern-candidates/README.md)

---

[← Previous](144-plt-007-federated-agent-architecture.md) · [Contents](../../README.md) · [Next →](146-when-to-avoid-an-agent.md)
