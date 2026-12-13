---
id: fin-008-cost-per-successful-outcome
title: "FIN-008 · Cost per Successful Outcome"
sidebar_label: "129 · Cost per Successful Outcome"
sidebar_position: 129
description: "Compare policies using total attributable cost divided by verified successes."
---

# Chapter 129 · FIN-008 · Cost per Successful Outcome

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-008 |
| Name | Cost per Successful Outcome |
| Alternative names | Cost per verified resolution, outcome unit economics |
| Primary type | D · Editorial synthesis |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Outcome measurement and economic policy selection |
| Technical lineage | Unit economics applied to verified business outcomes |
| Maturity | Proposed |
| Implementation complexity | Medium for case-level costing, high across delayed business systems |
| Architecture layer | Evaluation service, outcome ledger and financial reporting |
| Supported autonomy | A0 decision support, independent of execution autonomy |
| Typical latency impact | Comparable request latency with asynchronous reconciliation |
| Typical cost impact | Higher measurement cost, conditional savings from better selection |

**Ask the customer to finish this sentence.** We count one successful resolution when the following event has happened and remains valid for this long. If the team cannot agree, a cost ranking will give false precision.

## 2. Intent (The "Why")

Compare policies by the full attributable cost of serving a defined population divided by the number of distinct business outcomes independently verified in that population. Carry the cost of failures and unresolved work into the calculation.

A cheap model call may create expensive manual repair. A fluent response cannot confirm that the customer received the intended result. The metric links consumption to an external outcome while leaving the business owner responsible for defining success.

## 3. Motivation & Use Cases (The "When")

The head of a service desk wants to replace an assisted workflow with a cheaper model. A usage dashboard shows lower inference costs. The operations lead sees more reopened tickets and longer review queues.

### Real-World Scenario

A customer requests correction of a delivery address. The model drafts an instruction, an operator confirms the change and the dispatch system either accepts or rejects it. A ticket can close before the dispatch system responds. Some corrections are later reversed after a customer calls back.

For this example, a success requires a confirmed correction and no reopening during a defined observation period. Each eligible case counts once. A draft, retry, approval or conversation turn cannot add another success. Compare policies using the same eligible population and the same maturity rule. The companion uses paired synthetic cases to demonstrate the arithmetic.

### When to Use

Use this pattern when two viable approaches differ in model expense, manual work, recovery effort or completion rate. It is useful when finance can reconcile costs and operations can independently verify outcomes. Use it during a pilot and again after workflow changes.

### When Not to Use

Avoid using a single ratio to compare unrelated outcomes with different value. Never optimize it by rejecting difficult customers. Avoid declaring a winner from immature cohorts or using the ratio as a substitute for safety, fairness and service commitments.

### Preconditions and Dependencies

Define the eligibility window, observation period, cost boundary, authoritative outcome event, business key and treatment of reversals. Agree on currency, rate version and allocation of shared expenses. Obtain permission for a minimal join between usage and business records.

### Simpler Alternatives

For one deterministic operation that succeeds exactly once per transaction with negligible rework, cost per completed transaction may already answer the question. If no reliable outcome event exists, publish cost per attempt and verified coverage separately until the measurement gap closes.

## 4. Structure & Participants (The "Who/What")

Build two ledgers and join them by business intent. The spend ledger records all attributable consumption. The outcome ledger records the best available externally confirmed state at a named cutoff.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Eligibility register | Freeze comparison cohort | Intake and scope | Case keys | Cohort revision | Selection bias |
| Usage collector | Sum billable work | Model, tool and retry receipts | Case charges | Usage IDs | Missing or duplicate cost |
| Operations ledger | Price review effort | Time and approved rates | Labor charge | Rate version | Mispriced rework |
| Outcome resolver | Confirm and revise status | Business events | Case snapshot | Observation cutoff | Premature success |
| Reconciler | Join and deduplicate | Both ledgers | Matched records | Exceptions | Unreliable comparison |
| Policy owner | Review trade-offs | Cost, quality and coverage | Rollout decision | Decision history | Misleading optimization |

```mermaid
flowchart TD
  A["Eligible address corrections"] --> B["Usage and labor receipts"]
  A --> C["Dispatch confirmations and reversals"]
  B --> D["Aggregate charges by case"]
  C --> E["Resolve outcome at cutoff"]
  D --> F{"Matched complete snapshot?"}
  E --> F
  F -->|No| H["Reconcile discrepancies"]
  H -->|Revised snapshot| F
  F -->|Yes| G{"Verified successes?"}
  G -->|Zero| I["Report undefined ratio and spend"]
  G -->|Positive| J["Compute cost per verified success"]
  J --> K["Owner reviews coverage and risks"]
```

The ratio is calculated after reconciliation. A zero denominator has its own result. Pending cases are valid snapshot rows when their status is known, while a missing case indicates an incomplete join. A production review must also check cohort maturity.

## 5. Collaboration & Execution Flow (The "How")

The illustration compares four case IDs under two simulated policies. Charges are integer cents. They are invented cost inputs, not provider prices or measured labor rates.

### Successful Execution

1. Freeze cases `a` through `d` for each policy in an offline paired comparison.
2. Confirm both snapshots contain the same identifiers.
3. Load twenty cents of shared expense for each policy.
4. Sum initial machine charges. Lean spends 40 cents and assisted spends 100.
5. Add 70 cents of review and 20 cents of retry expense for lean.
6. Add 20 cents of review and no retry expense for assisted.
7. Resolve lean to one success, one reopened case, one failure and one pending case.
8. Resolve assisted to three successes and one pending case.
9. Verify total attributable spend of 150 and 140 cents respectively.
10. Reject conflicting duplicated snapshots before issuing a ranking.
11. Divide each total by its distinct verified successes.
12. Report 150 cents for lean and about 46.67 cents for assisted, both provisional because the final case is pending.

### Failure and Recovery Path

Suppose a second export lists case `a` as failed after an earlier file marked it successful. A last-write-wins merge would make the outcome depend on file order. Reject the conflicting snapshot and obtain the authoritative sequence. Determine whether a reversal belongs inside the observation period and issue a new dated report.

If all cases fail, report total spend, zero successes and an undefined ratio. A displayed zero cost per success would make the worst policy look free. If usage arrives late, retain the earlier report and publish an explicitly revised calculation.

### Termination Conditions

Close a reporting window at its declared cutoff. Stop publication on missing required cases, inconsistent currency, unresolved duplicate charges or unapproved allocation rules. Limit reconciliation attempts and assign exceptions to a named owner. A pending outcome can appear in a provisional view. Final promotion requires the agreed maturity and quality gates.

## 6. Implementation & Prompt Mechanics

Start with one business key and one observable success rule. Prototype the join on a small manually reconciled sample before adding billing feeds and dashboards.

### Implementation Strategy

For each eligible intent, collect initial inference and tool expense, incremental retry expense, human effort and any remediation within scope. Keep categories disjoint. Allocate shared costs once using a documented basis such as measured workload share. Sum charges for the entire eligible population, including cases with no verified result.

Count distinct outcomes satisfying the acceptance rule at the cutoff. Divide the aggregate numerator by that count. Never average per-team ratios without appropriate weighting. Reconstruct the portfolio total from underlying costs and successes. A team with no successes still contributes its full spend.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Snapshot:
    policy: str
    case_key: str
    machine_cents: int
    review_cents: int
    retry_cents: int
    state: str
```

The production snapshot also needs an eligibility revision, outcome cutoff, policy version, currency and provenance references. Keep receipt IDs in the upstream ledger. A repeated snapshot is distinct from two legitimate billable attempts. Aggregate the latter before presenting one case row.

### Input and Output Contracts

Each fixture contains a policy, synthetic business key, three disjoint cost categories and resolved state. The configuration provides total shared cents per policy.

```json
["lean","b",10,30,10,"reopened"]
```

The assisted summary within the full result is:

```json
{"cents":140,"cases":4,"verified":3,"pending":1,"ratio":"140/3"}
```

Allow only nonnegative integer cents and the four documented states. A fractional string preserves exact cents per verified success. Round only for display. A null ratio represents no verified success. The lab compares matched case keys. A real randomized trial usually assigns different cases to each arm and requires comparable cohorts instead of an identical key set.

### Prompt Design

The calculation requires no model. A reporting assistant may explain an already verified table to a delivery manager.

```text
System: Explain the supplied policy comparison in plain language.
Report eligible count, verified count, pending count and total spend.
Use only the supplied rounded cost per verified outcome.
If the ratio is missing, say that no success was verified.
Flag immature cohorts. Never recommend rollout from cost alone.
Task: Write a short review note using the approved summary.
Summary: {{checked_policy_summary}}
```

Provide formatted numbers from application code. Verify every reported value and keep case identifiers out of the summary. The assistant cannot resolve missing outcomes or change eligibility rules.

### Control Logic

```pseudocode
freeze eligible population and observation cutoff
consolidate distinct usage receipts and independent business events
validate one authoritative state per case and policy
reject missing or conflicting paired records
sum all attributable spend plus allocated overhead
count distinct verified successes
report undefined when count is zero
otherwise report the exact ratio with coverage and maturity
```

When comparing a historical period with a new rollout, stratify by task difficulty and traffic source. A different customer mix can change the aggregate ratio without any policy improvement.

### Reference Implementation

The companion uses `from fractions import Fraction` for exact division. It requires an upstream case snapshot and assumes that an identical repeated row is a replay of that snapshot.

```python
def report(rows,overheads):
    groups={k:{} for k in overheads}
    if any(type(x) is not int or x<0 for x in overheads.values()):
        raise ValueError("overhead")
    for policy,key,machine,review,retry,state in rows:
        if (policy not in groups or type(key) is not str or not key
            or any(type(x) is not int or x<0 for x in [machine,review,retry])
            or state not in ("success","failed","reopened","pending")):
            raise ValueError("invalid case")
        entry=(machine,review,retry,state)
        if groups[policy].setdefault(key,entry)!=entry:
            raise ValueError("conflicting case")
    if len({frozenset(g) for g in groups.values()})!=1:
        raise ValueError("unmatched cohorts")
    result={}
    for policy,g in groups.items():
        total=overheads[policy]+sum(sum(x[:3]) for x in g.values())
        wins=sum(x[3]=="success" for x in g.values())
        pending=sum(x[3]=="pending" for x in g.values())
        result[policy]=dict(cents=total,cases=len(g),verified=wins,
            pending=pending,ratio=str(Fraction(total,wins)) if wins else None)
    return result
```

A paired set comparison detects missing cases in one policy. It cannot detect a case absent from both. Reconcile each set against the independent eligibility register before using the result. The laboratory starts after that register has been prepared.

### Tool and Integration Contracts

Ingest `usage(receipt_id, case_key, amount, category)` and `outcome(event_id, case_key, state, effective_time)` through separate read permissions. Require stable source identifiers and typed amounts. Deduplicate by receipt ID before aggregating. A correction should refer to the superseded event and carry its own effective time.

Read both feeds to an agreed watermark indicating how far each source is complete. Set a bound on late-arrival waiting. If the feed is incomplete, retain a provisional report and alert its owner. Use a repeatable snapshot ID for idempotent report publication.

### Production Controls

Reconcile totals to billing and staffing records. Document whether labor represents incremental cash expense or allocated capacity. Keep credits and refunds in a separately reviewed adjustment process because the lab rejects negative amounts. Track unmatched receipts, outstanding cases and reversals by policy.

Set minimum coverage, quality and latency conditions alongside the economic target. Look for a sudden decline in difficult cases entering a cheaper route. Restore the prior assignment rule when eligibility changes without approval. Preserve cohort definitions so the comparison can be reproduced.

### Testing and Evaluation

The companion checks all 256 combinations of four states across four lean cases. It confirms that outcome labels change the denominator without changing recorded spend. It also tests duplicate snapshots, conflicting states, missing paired cases and a negative charge.

Compare the ranking by machine cost with the ranking by complete cost per verified outcome. In a real pilot, use a predeclared comparison period, report uncertainty and review outcomes across customer groups. Require reconciled totals, no missing eligible keys, no regression beyond approved quality limits and a mature observation window before promotion.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-008-cost-per-successful-outcome
python3 main.py
sh verify.sh
```

Expect exact ratios `150` and `140/3`. Change the pending lean case to success in a disposable copy and rerun the report. Its ratio becomes 75 cents if no additional expense is recorded. Restore the original snapshot before verification.

## 7. Trade-offs & Consequences

A business denominator can reverse an attractive technical cost comparison. Its reliability depends on how carefully the team defines the event and captures the work leading to it.

### Advantages

The measure exposes hidden review and recovery costs. Shared business keys connect engineering changes to operational results. Separate state counts make incomplete evidence visible.

### Disadvantages

Delayed events slow decisions. Allocated labor and shared overhead introduce judgment. Small success counts make the ratio volatile. A single number can hide service deterioration for a minority group.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Inflated success | Count model replies | Many successes per case | False savings | Distinct key audit | Independent confirmation | Rebuild denominator |
| Missing expense | Failed attempts omitted | Ledger below invoices | Underestimated cost | Billing reconciliation | Include all receipts | Backfill charges |
| Premature ranking | Pending cases ignored | Later reversals | Wrong rollout | Cohort maturity report | Fixed cutoff | Restate results |
| Selection bias | Difficult work diverted | Cheap route appears superior | Unequal service | Intake mix comparison | Freeze eligibility | Restore assignment |

### Cost and Performance Implications

Machine expense per eligible case is 10 cents for lean and 25 for assisted. Including all costs produces 37.5 and 35 cents per eligible case respectively. Dividing by verified successes changes the picture again to 150 and approximately 46.67 cents. The first metric describes machine use, the second workload expense and the third confirmed value.

If both pending cases succeed with no added expense, the respective costs fall to 75 and 35 cents. That sensitivity calculation is not a forecast. Review additional labor, new outcomes and reopened work at the final cutoff. The executable aggregation uses memory proportional to distinct policy and case pairs. Large reporting jobs can partition by stable case key before summing totals.

### Security and Governance Implications

Join on restricted pseudonymous keys and keep the mapping under separate access control. Limit detailed labor and case information to authorized reviewers. Never use the cheapest ratio to waive mandatory controls. Review exclusions, unresolved cases and outcome definitions with the business owner before publishing comparisons.

### Production Readiness Checklist

- [ ] Identify the authoritative event and reversal window.
- [ ] Reconcile eligible cases, charges and allocated overhead.
- [ ] Test zero successes, late arrivals and duplicate receipts.
- [ ] Compare service coverage and quality by cohort.
- [ ] Require owner review before a policy rollout.

### Architectural Verdict

Use cost per successful outcome when success is externally observable and comparable across alternatives. Report the numerator, denominator and unresolved work alongside it. A precise fraction cannot compensate for an incomplete ledger.

## 8. Related Patterns

This measurement closes the loop between resource allocation and business results. It becomes actionable when the team can identify which decisions changed spend or outcomes.

### Complementary Patterns

EVA-009 in Chapter 102 supplies confirmed business events. OPS-005 in Chapter 134 assigns usage and shared expenses. SEC-008 in Chapter 120 protects the evidence needed to reproduce disputed figures.

### Alternative Patterns

FIN-005 in Chapter 126 forecasts cost before execution. Cost per request remains useful for infrastructure diagnosis. Neither alone determines the realized cost of a confirmed correction.

### Conflicting Patterns

Optimizing FIN-001 in Chapter 122 exclusively for low inference spend can shift cost into analyst review. A reporting window that closes before delayed EXE-004 jobs in Chapter 082 finish can systematically disadvantage asynchronous work.

### Pattern Variants

A mature-cohort view waits for the full observation period. A provisional view includes current spend and explicit pending counts. A marginal view isolates additional cost for an additional successful outcome and requires a defensible comparison of changes.

### Pattern Composition Example

For a contact center, join routing decisions, generation receipts, analyst review and dispatch confirmations. Compare policies after the reopening window. Investigate high-cost cases through the distributed traces introduced in OPS-001, Chapter 130, while keeping customer details out of the summary.

### Further Reading

- [FinOps Foundation, Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/) describes relating technology expenditure to business units of value.
- [Chen, Zaharia and Zou, FrugalGPT](https://arxiv.org/abs/2305.05176) examines model cost and performance trade-offs. The case-level success rule, cost boundary and synthetic charges here are editorial examples.

[Open the companion project](../../patterns/fin-008-cost-per-successful-outcome/README.md)

---

[← Previous](128-fin-007-request-batching.md) · [Contents](../../README.md) · [Next →](130-ops-001-distributed-agent-tracing.md)
