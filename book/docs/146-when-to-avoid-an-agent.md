---
id: when-to-avoid-an-agent
title: "When to Avoid an Agent"
sidebar_label: "146 · When to Avoid an Agent"
sidebar_position: 146
description: "Compare rules, search, a single call and a workflow on identical cases."
---

# Chapter 146 · When to Avoid an Agent

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**A routing team asks for an autonomous agent. The complete task is to send three classes of request to two queues. What decision could an agent make after observing a result?**

## The customer decision

The current operator checks an exact product code and a documented exception. The evaluation set expects A, B and B in that order. One exception is phrased in prose, but the case record already contains a structured exception flag. Starting with the prose would hide the cheaper solution.

**Workshop output — Stop decision.** Freeze the same input IDs, output vocabulary, permitted evidence and latency ceiling across four designs. Test rules first, then retrieval of an approved mapping, then one constrained model call, then a fixed workflow. Record the first design that passes in the agreed simplicity order.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Stable facts and complete mapping | Rules | Change the exception flag and verify the destination |
| Mapping changes by edition | Search | Withdraw the old edition and test ambiguous matches |
| Meaning depends on free text | Single call or workflow | Validate the output and reject unsupported destinations |

## Design the decision path

```mermaid
flowchart TD
  A["Evaluation owner"] --> B["Replay identical cases"]
  B --> C{"Simplest candidate passes?"}
  C -->|Yes| D["Keep candidate"]
  C -->|No| E["Retain manual route"]
  D --> F["Stop decision"]
  E --> F
```

The lab represents the three decisions as one string per candidate. Rules take four milliseconds and match ABB. Search takes twenty, one call ninety and the workflow 150. At the illustrative 100 ms ceiling the workflow fails even when every answer is correct. Once rules pass, record the stop decision and the evidence that would reopen it.

### Make the baseline hard to beat

Give the rule implementation access to every structured field the model receives. Otherwise a model may appear superior simply because the baseline never saw the exception flag. Conversely, give the search implementation the same effective edition and permissions as the intended production caller. A lookup in an administrator’s index can make an unavailable design look attractive.

Write a stop condition before showing the results to the sponsor. For this workshop it is exact agreement on all three cases within the time budget. For adoption, include ambiguous, missing and contradictory records and test the manual queue capacity. A deterministic route may coexist with one narrow classification call for noisy inputs. That combination is still a fixed workflow if the next step is always known.

### Fault injection

Now make the exception flag unavailable. A rule defaults to A on the third case. Search still retrieves the approved B mapping. Select search. If the mapping is missing too and the call exceeds the deadline, retain the manual queue. Adding autonomy would require a new hypothesis and an explicit evaluation.

## Work the numbers

At 50,000 requests, a hypothetical call costing 0.2 cents adds 100 dollars. Include rule maintenance and unresolved manual cases in the comparison. A design that declines every exception can look fast while increasing total service time.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Return A, B or unresolved using the approved routing evidence. Never choose an unlisted destination.
```

```json
{
  "rows": [
    [
      "rules",
      "ABB",
      4
    ],
    [
      "search",
      "ABB",
      20
    ],
    [
      "call",
      "ABB",
      90
    ],
    [
      "workflow",
      "ABB",
      150
    ]
  ],
  "required": "ABB",
  "maximum": 100
}
```

```python
def decide(rows, required, maximum):
    for name, outcomes, time in rows:
        if len(outcomes) == len(required) and outcomes == required and time <= maximum:
            return name
    return "retain manual path"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"rules"` |
| 2 | rows = `[["rules","ABA",4],["search","ABB",20],["call","ABB",90],["workflow","ABB",150]]` | `"search"` |
| 3 | rows = `[["rules","ABA",4],["search","ABA",20],["call","ABB",101],["workflow","ABB",150]]` | `"retain manual path"` |

### Run the exercise

```bash
cd compositions/when-to-avoid-an-agent
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Add a fourth case that requires two observations in sequence. Give all four candidates the same additional case and test the workflow with a revised service budget. State whether its steps are still fixed.

## Stop decision

| Record | Agreed position |
| --- | --- |
| Decision | Ship the reviewed rule table for records with verified flags. Keep an exception queue for unknown codes and publish its age alongside automation coverage. |
| Accountability | Routing owner |
| Reopen when | An independently reviewed error sample shows cases requiring an observation-dependent second step. |

### Review before adoption

- [ ] Freeze the same input IDs, output vocabulary, permitted evidence and latency ceiling across four designs.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the routing owner confirm the decision and the conditions for reopening it.

## Pattern references

- **ARC-006 · Deterministic Fast Path (Chapter 017)** — Resolve known cases in rules and divert ambiguous cases to an agent.
- **ARC-003 · Workflow with Agent Steps (Chapter 014)** — Fix the process transitions and delegate only designated steps.

### Further reading

- [Building effective AI agents  Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

[Open the companion project](../../compositions/when-to-avoid-an-agent/README.md)

---

[← Previous](145-from-customer-symptoms-to-pattern-candidates.md) · [Contents](../../README.md) · [Next →](147-the-minimum-viable-agent.md)
