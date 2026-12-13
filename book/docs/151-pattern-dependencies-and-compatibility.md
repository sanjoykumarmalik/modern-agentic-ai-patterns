---
id: pattern-dependencies-and-compatibility
title: "Pattern Dependencies and Compatibility"
sidebar_label: "151 · Pattern Dependencies and Compatibility"
sidebar_position: 151
description: "Draw a dependency graph with required, optional and incompatible edges."
---

# Chapter 151 · Pattern Dependencies and Compatibility

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**A design diagram shows a pause button between proposal and execution. Where does the proposal live during a weekend restart?**

## The customer decision

A team connects a human approval UI to an automatic resume hook. The runtime stores the cursor but the UI stores the proposed action. Neither owns a durable binding between the two. A corrected proposal can therefore inherit the decision made on an earlier version.

**Workshop output — Dependency register.** Draw edges from consumer to prerequisite. Label each required, optional or incompatible. Then assign one accountable writer to each state object. Multiple readers and replicated storage are compatible with a single logical writer.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Resume requires checkpoint and gate | Required | Refuse recovery if either is absent |
| Notice consumes receipt | Optional feature | If enabled it still needs a receipt |
| Resume plus unconditional commit | Incompatible | Remove the bypass before exercising the graph |

## Design the decision path

```mermaid
flowchart TD
  A["Composition reviewer"] --> B["Walk required edges"]
  B --> C{"All prerequisites present?"}
  C -->|Yes| D["Check conflicts and owners"]
  C -->|No| E["Reject incomplete graph"]
  D --> F["Composition record"]
  E --> F
```

Start with resume, checkpoint, gate and receipt. The runtime owns the resume cursor, the store owns the checkpoint and the approval service owns both decision and receipt. A notification is optional. Enabling it creates a dependency on receipt even though the core workflow does not require notifications.

### Annotate the dependency graph

Read the following as an adjacency list. Every required edge must terminate at an enabled component. Optional features can be absent. Incompatible edges must never be active together.

| Consumer | Edge | Target | Evidence |
|---|---|---|---|
| Resume | Required | Checkpoint | Stored generation |
| Resume | Required | Gate | Current approval check |
| Gate | Required | Receipt | Decision bound to action |
| Workflow | Optional | Notice | Delivery policy |
| Notice when enabled | Required | Receipt | Reference only |
| Resume | Incompatible | Unconditional commit | Negative bypass test |

The dependency graph states what must exist. The decision flow above states how to inspect it. Preserve both in the design review. A successful static check says nothing about the order of runtime operations. Crash just before consumption, restart and verify that the action cannot commit twice.

### Fault injection

Remove the checkpoint. Adding a second approval service cannot repair missing resumable state. Restore the checkpoint and enable unconditional commit. The incompatibility now becomes visible. Finally give the gate two writers. The graph is connected but cannot establish which decision wins.

## Work the numbers

For 2,000 paused cases at 12 KB each, payload storage starts at 24 MB before history and replication. Measure recovery reads and time to resume separately from human delay.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Identify the checkpoint and approval revision. Request human review if either is unavailable.
```

```json
{
  "enabled": [
    "resume",
    "gate",
    "checkpoint",
    "receipt"
  ],
  "owners": {
    "gate": [
      "desk"
    ],
    "resume": [
      "runtime"
    ],
    "checkpoint": [
      "store"
    ],
    "receipt": [
      "desk"
    ]
  }
}
```

```python
def decide(enabled, owners):
    needs = {"resume":["checkpoint","gate"], "gate":["receipt"],
             "notice":["receipt"]}
    for name in sorted(enabled):
        for dep in needs.get(name, []):
            if dep not in enabled:
                return "missing " + dep
    if "resume" in enabled and "auto_commit" in enabled:
        return "conflict"
    for name in sorted(enabled):
        if len(owners.get(name, [])) != 1:
            return "owner " + name
    return "ready"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"ready"` |
| 2 | enabled = `["resume","gate","receipt"]`, owners = `{}` | `"missing checkpoint"` |
| 3 | enabled = `["resume","gate","receipt","checkpoint","auto_commit"]`, owners = `{}` | `"conflict"` |
| 4 | enabled = `["gate","receipt"]`, owners = `{"gate":["a","b"]}` | `"owner gate"` |

### Run the exercise

```bash
cd compositions/pattern-dependencies-and-compatibility
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Draw a new reminder edge as optional. Enable reminders without a receipt and observe the failure. Extend the checker to reject dependency cycles if the graph becomes user-configurable.

## Dependency register

| Record | Agreed position |
| --- | --- |
| Decision | Allow resume only from a versioned checkpoint through the gate. Reject unconditional execution and assign the approval ledger one writer. |
| Accountability | Runtime architect |
| Reopen when | Any component gains a second path to commit or a new state writer. |

### Review before adoption

- [ ] Draw edges from consumer to prerequisite.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the runtime architect confirm the decision and the conditions for reopening it.

## Pattern references

- **EXE-006 · Interrupt and Resume (Chapter 084)** — Suspend work at an explicit wait and validate the resumption signal.
- **MEM-008 · State Checkpointing (Chapter 059)** — Persist a consistent execution snapshot at a recovery boundary.
- **HUM-003 · Approval Gate (Chapter 090)** — Bind expiring consent to the exact proposed operation before commit.

### Further reading

- [Persistence - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/durable-execution)
- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Open the companion project](../../compositions/pattern-dependencies-and-compatibility/README.md)

---

[← Previous](150-autonomy-by-risk-class.md) · [Contents](../../README.md) · [Next →](152-conflicts-and-anti-patterns.md)
