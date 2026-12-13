---
id: ops-005-cost-attribution
title: "OPS-005 · Cost Attribution"
sidebar_label: "134 · Cost Attribution"
sidebar_position: 134
description: "Allocate model and shared execution charges to workload owners."
---

# Chapter 134 · OPS-005 · Cost Attribution

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | OPS-005 |
| Name | Cost Attribution |
| Alternative names | Largest-remainder allocation |
| Primary type | A · Adaptation |
| Category | Observability and Production Operations |
| Secondary classifications | Reserved-capacity allocation |
| Technical lineage | Cost allocation |
| Maturity | Practiced |
| Implementation complexity | Medium |
| Architecture layer | Operations |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Primarily outside the request path |
| Typical cost impact | Additional closed charge lines processing and verification |

**The invoice balances, yet both tenants say they paid for the same batch. The missing decision is who owns the shared eleven cents.**

## 2. Intent (The "Why")

Allocate model and shared execution charges to workload owners. A single generated answer cannot establish the state of the closed charge lines or prove that the meter owner applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — report tenant spend.

### Real-World Scenario

A support workload spends 30 cents directly and an analytics workload spends 20. The shared worker bills 11 more. Charging both owners the full worker cost creates a 72-cent report for a 61-cent invoice. Dropping it makes each workload appear cheaper than it is.

### When to Use

Choose this pattern for shared charges with a defensible driver. The strongest signal is a decision that changes when a change to the usage units occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for single-owner services. Missing evidence about the closed charge lines is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish one currency, closed window and disjoint charge groups. Agree on who may change the usage units and how changes reach the allocator.

### Simpler Alternatives

Use direct tags alone when every resource belongs to one owner. Add allocation when pooled workers, cache warming or shared inference create material charges.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Billing adapter | closed charge lines | Separate direct and pooled spend | Unreliable input |
| Meter owner | usage units | Validate owner coverage | Wrong branch |
| Allocator | balanced ledger | Distribute residual cents | Unverified disposition |
| Finance owner | Exception record | Quarantine unmatched pool | Unresolved case |

```mermaid
flowchart TD
  A["Billing adapter"] --> B["Separate direct and pooled spend"]
  B --> C{"Validate owner coverage?"}
  C -->|Yes| D["Distribute residual cents"]
  C -->|No| E["Quarantine unmatched pool"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about usage units. The upper path belongs to the allocator. The exception path belongs to the finance owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from closed charge lines to balanced ledger. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Billing adapter — separate direct and pooled spend.
2. Meter owner — validate owner coverage.
3. Allocator — distribute residual cents.

A uses two units and B uses one. The exact pooled shares are seven and one third and three and two thirds. Floor both amounts. B receives the remaining cent because its remainder is larger. Owner totals become 37 and 24.

### Failure and Recovery Path

No usage arrives for a billed window. Preserve the direct charges and place the pool in an explicit unallocated account. When meters recover, issue a versioned adjustment against the original period. Never quietly redistribute last month’s charge using this month’s traffic.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the finance owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Close the ledger twice.** First reconcile the provider invoice to disjoint groups of direct, shared and unresolved items. Then reconcile each group to owner allocations. If a worker charge enters both the direct group and the pool, the second reconciliation can pass perfectly while the first fails. Identify a charge by provider account, billing period, line identity and adjustment revision. Keep a reversed line traceable to its replacement.

The exercise uses integers so the residual rule is visible. In a system metered in fractions of a cent, decide where rounding occurs before aggregating. Suppose three requests each consume 0.4 cents. Rounding each one first produces zero. Adding them first gives 1.2 cents. A report that rounds only for display preserves the underlying 1.2 for later reconciliation. The rounding boundary belongs in the allocation policy alongside the driver.

**The design decision.** Choose a driver before seeing the bill. Token volume might explain inference, while reserved worker time explains an idle pool. A deterministic tie break favors the same owner across repeated tiny periods. Aggregate longer windows or rotate ties under an approved rule. Conservation alone cannot establish fairness.

A practical review starts with the closed charge lines. Ask the billing adapter to identify the exact version available when the decision was made. Then ask the allocator to recover the corresponding balanced ledger. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the meter owner interface. Run it against the examples before connecting a live billing adapter.

### State Model

The caller supplies `direct`, `units`, `pool`. The function retains no state between calls. In a deployed version the allocator keeps the balanced ledger under an operation-specific key.

### Input and Output Contracts

```json
{
  "direct": {
    "A": 30,
    "B": 20
  },
  "units": {
    "A": 2,
    "B": 1
  },
  "pool": 11
}
```

The positional fixture follows the parameter order in the function. Its first result is `{"owners": {"A": 37, "B": 24}, "unallocated": 0}`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Do not infer ownership from conversation text. Refer unassigned spend to the billing owner with the closed period identifier.
```

### Control Logic

```pseudocode
read closed charge lines from Billing adapter
Separate direct and pooled spend
Validate owner coverage
if requirements hold: Distribute residual cents
otherwise: Quarantine unmatched pool
record balanced ledger
```

### Reference Implementation

```python
def decide(direct, units, pool):
    keys = sorted(direct)
    if set(keys) != set(units) or any(type(x) != int or x < 0
        for x in [pool, *direct.values(), *units.values()]):
        return "quarantine"
    total = sum(units.values())
    if not total:
        return {"owners": direct, "unallocated": pool}
    parts = {k: divmod(pool * units[k], total) for k in keys}
    cost = {k: direct[k] + parts[k][0] for k in keys}
    left = pool - sum(p[0] for p in parts.values())
    for k in sorted(keys, key=lambda k: (-parts[k][1], k))[:left]:
        cost[k] += 1
    return {"owners": cost, "unallocated": 0}
```

### Tool and Integration Contracts

The billing adapter supplies a versioned closed charge lines. The meter owner must reject an unknown revision before invoking the decision. Pass the resulting balanced ledger by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Owner-level spend can reveal customer activity. Keep charge evidence behind finance roles. Separate taxes, discounts and credits under explicit accounting rules before using this nonnegative example.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `{"owners":{"A":37,"B":24},"unallocated":0}` |
| 2 | direct = `{"A":4}`, units = `{"A":0}`, pool = `8` | `{"owners":{"A":4},"unallocated":8}` |
| 3 | direct = `{"A":4}`, units = `{"B":2}`, pool = `1` | `"quarantine"` |
| 4 | direct = `{"B":0,"A":0}`, units = `{"B":1,"A":1}`, pool = `1` | `{"owners":{"A":1,"B":0},"unallocated":0}` |

Swap A and B in the input without changing their usage. Then allocate one cent across equal weights. Explain to both owners why stable ordering matters.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for closed charge lines with a recorded, authorized test double. Repeat the negative case at the actual meter owner boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/ops-005-cost-attribution
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the meter owner and finance owner.

### Advantages

The team can explain how the usage units changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The closed charge lines and balanced ledger have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing closed charge lines | Billing adapter | Defer the decision |
| Contradictory usage units | Meter owner | Freeze the affected revision |
| Missing balanced ledger | Allocator | Reconcile before repeating |
| Unresolved exception | Finance owner | Quarantine unmatched pool |

### Cost and Performance Implications

Reconcile the sum of assigned and unallocated cents to the closed invoice. Report unallocated share separately. Sorting 1,000 owners once per pool is off the interactive path. Measure close duration and late adjustments.

### Security and Governance Implications

Limit access to the balanced ledger by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s usage units cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm one currency, closed window and disjoint charge groups with the service owner.
- [ ] Billing adapter can identify the authoritative closed charge lines.
- [ ] Meter owner can reproduce the rejection case.
- [ ] Allocator can reconcile the balanced ledger after an interrupted run.
- [ ] Finance owner has rehearsed the response — quarantine unmatched pool.

### Architectural Verdict

Adopt Cost Attribution for shared charges with a defensible driver once the team can demonstrate one currency, closed window and disjoint charge groups. Revisit the choice if the finance owner cannot resolve the exception path.

## 8. Related Patterns

FIN-008 measures efficiency. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

FIN-008 · Cost per Successful Outcome (Chapter 129) and OPS-001 · Distributed Agent Tracing (Chapter 130) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Use direct tags alone when every resource belongs to one owner.

### Conflicting Patterns

Combining this design with FIN-001 · Model Routing (Chapter 122) requires an explicit owner for the usage units. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Largest-remainder allocation is the form illustrated here. Consider reserved-capacity allocation when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the closed charge lines before applying OPS-005. Link the resulting balanced ledger to the run evidence. Route an unresolved discrepancy to the finance owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/ops-005-cost-attribution/README.md)

---

[← Previous](133-ops-004-context-provenance-tracking.md) · [Contents](../../README.md) · [Next →](135-ops-006-production-feedback-loop.md)
