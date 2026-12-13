---
id: the-minimum-viable-agent
title: "The Minimum Viable Agent"
sidebar_label: "147 · The Minimum Viable Agent"
sidebar_position: 147
description: "Design one controller with restricted reads, a terminal result and a hard budget."
---

# Chapter 147 · The Minimum Viable Agent

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**For an order-status question, the first useful decision is whether to read the carrier record. Everything else can remain ordinary software.**

## The customer decision

A fixed workflow calls both order and carrier services. Most orders have yet to ship. When the order record is conclusive, the second call is wasted. When a human note and a stale status disagree, a bounded controller can decide which additional evidence is worth obtaining. If a shipped flag alone resolves that choice, keep the rule.

**Workshop output — Minimum design.** Define one controller, one current order, two permitted read capabilities, one evidence set and one terminal response. Verify tenant scope at each adapter. Count attempted reads before dispatch. A repeated read on an unchanged revision consumes the remaining decision opportunity in this design.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Order status sufficient | Answer from order | Verify evidence belongs to the request |
| Shipment ambiguous | Read carrier once | Keep the tracking reference inside the adapter |
| No support at limit | Abstain | Record a reason and return to staff |

## Design the decision path

```mermaid
flowchart TD
  A["Order controller"] --> B["Check proposed read"]
  B --> C{"Allowed and within limit?"}
  C -->|Yes| D["Collect scoped evidence"]
  C -->|No| E["Stop or abstain"]
  D --> F["Terminal result"]
  E --> F
```

The fixture treats each accepted read as a successful observation and finish as a request to answer. Order followed by carrier followed by finish fits the two-read envelope. The example tests the controller boundary. A real response validator must still ensure the answer follows from the observations.

### Where the adaptive decision belongs

Place a breakpoint after the order observation. Give the controller a pending order, a shipped order with a fresh carrier scan and a shipped order with conflicting notes. Ask a domain reviewer to show what each response requires. If the reviewer writes a short complete table, remove the planner and implement that table. Retain model assistance only for the portion that depends on interpreting genuinely variable evidence.

The smallest useful trace contains the observation revision, selected read, consumed budget, validation result and terminal reason. For a failed lookup record the attempted read even when no observation is added. Separate this counter from the set of successful reads. The distinction disappears in the happy fixture and becomes essential as soon as timeouts are introduced.

### Fault injection

Ask for change after one permitted read. The controller rejects it even with budget remaining. Ask for order twice. The second read stops because no evidence generation changed. A live worker must separately cap elapsed time, model turns and failed tool attempts. The finite list of actions makes those limits implicit in this replay.

## Work the numbers

If 70 of 100 orders finish after one read and 30 need both, the controller starts 130 reads against 200 for always reading both. Value the 70 saved reads against the extra model turns and the cost of abstentions.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Choose order, carrier or finish. Use only the current case. If evidence is inadequate, request referral.
```

```json
{
  "actions": [
    "order",
    "carrier",
    "finish"
  ],
  "limit": 2
}
```

```python
def decide(actions, limit):
    evidence = set()
    for action in actions:
        if action == "finish":
            return "answer" if evidence else "abstain"
        if action not in ("order", "carrier"):
            return "deny"
        if len(evidence) >= limit or action in evidence:
            return "stop"
        evidence.add(action)
    return "abstain"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"answer"` |
| 2 | actions = `["order","order","finish"]` | `"stop"` |
| 3 | actions = `["order","change"]` | `"deny"` |
| 4 | limit = `1` | `"stop"` |
| 5 | actions = `["finish"]` | `"abstain"` |

### Run the exercise

```bash
cd compositions/the-minimum-viable-agent
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Simulate a carrier error after the adapter spends the second reservation. Check that the controller cannot obtain a third read by discarding the failed observation. Add a terminal unavailable state.

## Minimum design

| Record | Agreed position |
| --- | --- |
| Decision | Keep one controller and two reads. Add a single clarification turn only if reviewed abstentions show that customers can supply the missing order reference. |
| Accountability | Support engineering lead |
| Reopen when | A material share of unresolved cases cannot be solved by either read. |

### Review before adoption

- [ ] Define one controller, one current order, two permitted read capabilities, one evidence set and one terminal response.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the support engineering lead confirm the decision and the conditions for reopening it.

## Pattern references

- **ARC-001 · Single Agent (Chapter 012)** — Give one controller ownership of tool choice and completion.
- **REL-007 · Execution Budget (Chapter 109)** — Reserve and debit finite step, token, time and spend allowances before dispatch.

### Further reading

- [Building effective AI agents  Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- [Tools - Model Context Protocol](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)

[Open the companion project](../../compositions/the-minimum-viable-agent/README.md)

---

[← Previous](146-when-to-avoid-an-agent.md) · [Contents](../../README.md) · [Next →](148-retrieval-memory-or-both.md)
