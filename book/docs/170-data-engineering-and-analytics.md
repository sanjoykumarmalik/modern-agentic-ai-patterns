---
id: data-engineering-and-analytics
title: "Data Engineering and Analytics"
sidebar_label: "170 · Data Engineering and Analytics"
sidebar_position: 170
description: "Build a dependency graph, validate a query on fixtures and publish reviewed results."
---

# Chapter 170 · Data Engineering and Analytics

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**A sales report passes every query check yet overstates net sales. Orders came from today’s snapshot. Returns came from yesterday’s.**

## Customer problem and operating objective

Analysts currently run a set of independent queries and combine the latest results. A late return feed can produce plausible but inconsistent reports. The reporting owner requires one snapshot boundary, a repeatable calculation and a reviewable publication.

The requested outcome is **Correct reports delivered on time**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Reporting lead |
| Required behavior | Build a dependency graph, validate a query on fixtures and publish reviewed results |
| Must verify | Snapshot, complete parent set and reviewed artifact |
| Illustrative release gate | At least 90% correct on-time reports and zero mixed-generation publications |

## Options and rejection rationale

A scheduled query is adequate if the warehouse already guarantees a single snapshot and tested joins. Add dependency-aware orchestration when independent sources complete at different times. Keep generated queries out of direct publication.

**Rejected shortcut.** Parallel execution without dependencies risks stale data.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| PLN-004 · Dependency-Aware Planning (Chapter 031) | Derive prerequisite edges from required inputs and produced outputs. |
| EXE-002 · DAG Execution (Chapter 080) | Dispatch ready nodes after their prerequisites succeed. |
| EVA-006 · Execution-Based Verification (Chapter 099) | Run a candidate against controlled fixtures and inspect outcomes. |

```mermaid
flowchart TD
  A["Analytics owner"] --> B["Pin reporting snapshot"]
  B --> C{"Both parents current?"}
  C -->|Yes| D["Validate net and review"]
  C -->|No| E["Wait for missing parent"]
  D --> F["Publication manifest"]
  E --> F
```

## End-to-end execution

1. Define the report period, calendar, unit and committed snapshot. Create two independent parent nodes for orders and returns. Give each a completeness watermark and immutable output reference.
2. Join only matching parents. Run the proposed calculation in a restricted fixture environment against expected outputs, including zero activity and multiple returns for one order. Check row counts and uniqueness before aggregation.
3. Bind review to the query revision, input manifest and output digest. Publish through a versioned pointer only when the reviewed artifact is still current. Retain the prior pointer for a correction.

### Worked trace

Snapshot seven provides order amounts 80 and 60 and a return of 15. The expected net is 125. Both parents have generation seven and the example review token matches. Publication becomes eligible. The sample function emulates the arithmetic of a controlled query.

### A fixture that catches a join error

Use two orders and two return rows against the first order. Joining raw return rows to order lines before aggregating can repeat the order amount. Aggregate returns at the order grain first, preserve orders without returns and verify the resulting net against an independently computed total. For a local SQLite fixture the calculation can be expressed as follows.

```sql
WITH orders(id, amount) AS (VALUES (1, 80), (2, 60)),
     refunds(id, amount) AS (VALUES (1, 10), (1, 5)),
     by_order AS (
       SELECT id, SUM(amount) AS returned FROM refunds GROUP BY id
     )
SELECT SUM(o.amount - COALESCE(r.returned, 0)) AS net
FROM orders AS o LEFT JOIN by_order AS r ON o.id = r.id;
```

The result is 125. A separate completeness check must identify any return row without a corresponding order. The left join alone cannot surface those orphan rows.

## Failure injection and recovery

Hold the returns branch at six. The job must wait even if a cached value happens to produce 125. If the reporting deadline arrives first, flag the delay and retain the last labeled report. Avoid relabeling an older result as current. A revised source requires a fresh review.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Describe the required parent data and propose a read-only calculation. State when a source is incomplete. Leave publication to the reviewed workflow.
```

### First input and decision function

```json
{
  "snapshot": 7,
  "parents": {
    "orders": 7,
    "returns": 7
  },
  "amounts": {
    "orders": [
      80,
      60
    ],
    "returns": [
      15
    ]
  },
  "expected": 125,
  "reviewed": 7
}
```

```python
def decide(snapshot, parents, amounts, expected, reviewed):
    if set(parents) != {"orders","returns"} or set(parents.values()) != {snapshot}:
        return "wait for parents"
    net = sum(amounts["orders"]) - sum(amounts["returns"])
    if net != expected:
        return "fail fixture"
    return "publish" if reviewed == snapshot else "await review"
```

### Run from the repository root

```bash
cd field-scenarios/data-engineering-and-analytics
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"publish"` |
| 2 | parents = `{"orders":7,"returns":6}` | `"wait for parents"` |
| 3 | expected = `140` | `"fail fixture"` |
| 4 | reviewed = `6` | `"await review"` |

### Field exercise

Keep the parent values unchanged but alter one snapshot ID. Then restore the IDs and omit the return from the calculation. Identify which check catches each defect.

## Evaluation and operating economics

**Outcome definition.** A scheduled report delivered by its deadline with matching inputs and independently reconciled totals.

**Illustrative scorecard.** 18 of 20 reports met both checks. One arrived late and one required correction.

**Acceptance decision.** At least 90% correct on-time reports and zero mixed-generation publications. A rate threshold alone cannot waive the separate controls in the envelope.

If the parents take 40 and 70 seconds and verification takes 15, the ideal critical path is 85 seconds before review. With a two-minute deadline, only 35 seconds remain for review and publication.

## Governance and controlled rollout

Start with parallel delivery to analysts only. Compare results with a known reporting period. On a mismatch freeze the publication pointer, inspect parent versions and issue a labeled correction after review.

### Handover checklist

- [ ] Reporting lead has accepted responsibility for exceptions.
- [ ] Verify the following against current records — snapshot, complete parent set and reviewed artifact.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Using Amazon States Language to define Step Functions workflows - AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html)
- [Parallel workflow state - AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html)

[Open the companion project](../../field-scenarios/data-engineering-and-analytics/README.md)

---

[← Previous](169-appointment-scheduling.md) · [Contents](../../README.md) · [Next →](171-enterprise-employee-onboarding.md)
