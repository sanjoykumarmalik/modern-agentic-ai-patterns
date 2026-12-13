---
id: enterprise-research-assistant
title: "Enterprise Research Assistant"
sidebar_label: "167 · Enterprise Research Assistant"
sidebar_position: 167
description: "Divide research, reconcile conflicting sources and stop at the agreed budget."
---

# Chapter 167 · Enterprise Research Assistant

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**One source reports eleven units and another reports twelve. A third page repeats eleven verbatim. How many independent observations support the finding?**

## Customer problem and operating objective

Research staff divide a question among teams and merge their notes. The same underlying report can appear in several indexes. The sponsor needs a traceable synthesis within a fixed research allowance and wants unresolved disagreements preserved.

The requested outcome is **Verified findings per research hour**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Research editor |
| Required behavior | Divide research, reconcile conflicting sources and stop at the agreed budget |
| Must verify | Source lineage, comparable units and reserved task allowance |
| Illustrative release gate | At least two verified findings per hour and no published unresolved contradiction |

## Options and rejection rationale

Use direct retrieval for one authoritative fact. Coordinate workers when independent subquestions can be verified separately. A majority vote among copies of one source gives a misleading impression of evidence.

**Rejected shortcut.** Unbounded debate has no predictable cost.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| MAC-001 · Orchestrator-Worker (Chapter 071) | Create request-specific assignments and synthesize returned results. |
| KNO-007 · Federated Retrieval (Chapter 066) | Query independently governed sources and merge permitted results. |
| REL-007 · Execution Budget (Chapter 109) | Reserve and debit finite step, token, time and spend allowances before dispatch. |

```mermaid
flowchart TD
  A["Research lead"] --> B["Reserve task allowance"]
  B --> C{"Budget and facts consistent?"}
  C -->|Yes| D["Verify independent sources"]
  C -->|No| E["Return partial or disputed work"]
  D --> F["Findings register"]
  E --> F
```

## End-to-end execution

1. Decompose the request into claims with explicit units, reporting periods and populations. Assign one task owner per claim. Reserve costs against a shared allowance before issuing parallel work.
2. Search authorized sources and normalize comparable observations. Track origin, publication date and derivation so a syndicated copy can be linked to its underlying source. Compare values only after harmonizing definitions.
3. Return contradictory observations to the research lead for a bounded check. Publish only supported findings with references. If the remaining allowance cannot fund another task, preserve a partial result and the unresolved question.

### Worked trace

Two tasks cost two and three units. Together they consume the five-unit allowance. Agreement at eleven advances to source verification. A value of twelve in the second record produces a conflict. Neither result by itself proves independent support.

### Reconcile definitions before counts

Source A reports eleven deployed locations. Source B reports twelve contracted locations. A hand-built comparison that calls both figures locations produces a false disagreement. Expand the claim key to include operational status and the reporting period. The two results can now coexist, with separate evidence requirements.

If both sources actually describe deployed locations on the same date, inspect the publication timestamps and underlying source records. A later correction may supersede the first release. When that relationship cannot be verified, preserve both values and mark the claim disputed. Record the cost of this investigation against the original research allowance even if no finding is published.

## Failure injection and recovery

Reduce the available budget to four. The second task cannot start. Mark the synthesis partial even though the first source appears conclusive. If both observations refer to different reporting dates, separate the claims and ask whether another comparison is useful.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Group comparable facts, preserve conflicting values and give source references. Mark incomplete work when the remaining budget is insufficient.
```

### First input and decision function

```json
{
  "tasks": [
    [
      2,
      "a",
      "units",
      11
    ],
    [
      3,
      "b",
      "units",
      11
    ]
  ],
  "budget": 5
}
```

```python
def decide(tasks, budget):
    findings = {}
    for cost, source, claim, value in tasks:
        if cost > budget:
            return "partial"
        budget -= cost
        findings.setdefault(claim, set()).add(value)
    if any(len(values) > 1 for values in findings.values()):
        return "resolve conflict"
    return "verify sources" if findings else "no evidence"
```

### Run from the repository root

```bash
cd field-scenarios/enterprise-research-assistant
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"verify sources"` |
| 2 | tasks = `[[2,"a","units",11],[3,"b","units",12]]` | `"resolve conflict"` |
| 3 | budget = `4` | `"partial"` |
| 4 | tasks = `[]` | `"no evidence"` |

### Field exercise

Add a third source copied from the first. Build an origin map and show why the extra task consumes budget without adding independent evidence.

## Evaluation and operating economics

**Outcome definition.** Distinct reviewer-verified findings divided by total research hours including failed searches.

**Illustrative scorecard.** Six findings survive verification over three research hours, giving two findings per hour.

**Acceptance decision.** At least two verified findings per hour and no published unresolved contradiction. A rate threshold alone cannot waive the separate controls in the envelope.

At five units of search capacity and two cents per unit, the sample budget is ten cents. A task with a three-second timeout must fit the remaining wall-clock deadline separately from its cost.

## Governance and controlled rollout

Begin with a known research question containing a copied report and a conflicting edition. Review every published claim. Pause publication if a duplicated origin is counted as independent support.

### Handover checklist

- [ ] Research editor has accepted responsibility for exceptions.
- [ ] Verify the following against current records — source lineage, comparable units and reserved task allowance.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155)
- [Enabling Large Language Models to Generate Text with Citations](https://arxiv.org/abs/2305.14627)

[Open the companion project](../../field-scenarios/enterprise-research-assistant/README.md)

---

[← Previous](166-regulatory-compliance-assistance.md) · [Contents](../../README.md) · [Next →](168-sales-and-lead-qualification.md)
