---
id: fin-005-cost-aware-planning
title: "FIN-005 · Cost-Aware Planning"
sidebar_label: "126 · Cost-Aware Planning"
sidebar_position: 126
description: "Compare feasible plans by expected total spend before committing."
---

# Chapter 126 · FIN-005 · Cost-Aware Planning

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-005 |
| Name | Cost-Aware Planning |
| Alternative names | Budget-aware plan selection, cost-based workflow selection |
| Primary type | D · Editorial synthesis |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Constrained optimization and resource reservation |
| Technical lineage | Cost-based query planning and conditional inference expenditure |
| Maturity | Proposed |
| Implementation complexity | Medium for finite alternatives and shared reservations |
| Architecture layer | Model gateway and planning harness |
| Supported autonomy | A1 recommendation, A2 or A3 execution under separate permission |
| Typical latency impact | Conditional on chosen workflow and estimation overhead |
| Typical cost impact | Lower expected spend only when estimates discriminate between feasible plans |

**Ask for two numbers.** What should an average case cost? What must be available if this particular case takes the expensive branch? An inexpensive average can hide an unaffordable commitment.

## 2. Intent (The "Why")

Compare complete feasible workflows by expected expenditure before committing to one. Protect the ability to finish required steps by reserving enough for the most expensive permitted path.

A prompt can propose a cheap first step without accounting for its downstream obligations. The harness must decide which obligations are compulsory and whether it can fund them. A good forecast reduces expected waste. It cannot ensure the selected plan will be cheapest on any single case.

## 3. Motivation & Use Cases (The "When")

A supplier onboarding team needs to match each submitted organization to an approved vendor record. Some records have a clean reference. Others require a longer evidence review.

### Real-World Scenario

The team can query a curated directory and pay for independent verification if the result is ambiguous. Alternatively, it can run a fixed-price comparison on the approved case packet. The first path starts cheaply. Once an ambiguous lookup has begun, the customer requires the verification step before the case can be marked resolved.

The FDE observes that imported cases are much more likely to need that extra step than repeat suppliers. Compare policies by cohort, including unresolved cases and analyst time. Treat the proposed match as a draft. An update to the vendor master has separate approval requirements.

### When to Use

Use cost-aware planning when alternate routes satisfy the same acceptance contract, branch rates can be estimated and the cost difference matters at customer volume. It is particularly useful before a workflow incurs a nonrefundable charge or creates a completion obligation.

### When Not to Use

Avoid a planning layer when only one route meets mandatory controls. Never treat a cheaper route as equivalent if it omits a required evidence check. Avoid precise expected values when branch frequencies are unknown and cost exposure is material. Begin with a conservative fixed plan.

### Preconditions and Dependencies

Obtain comparable scope, outcome criteria, permitted integrations, price revisions, conditional branch frequencies, duration limits and a reservation ledger. Distinguish between a target average and a hard per-case ceiling. Identify who can authorize additional funds or accept a hold.

### Simpler Alternatives

For a predictable workload choose a single qualified comparison service at nine synthetic units. A static rule can handle customers who prohibit directory access. Introduce dynamic choice only when it improves outcomes after the added evaluation and accounting work.

## 4. Structure & Participants (The "Who/What")

The estimator predicts consumption. The reservation service enforces the commitment. Keep those responsibilities separate so a favorable estimate cannot directly debit a shared account.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Workflow owner | Define acceptable plans | Required outcome | Approved alternatives | Plan versions | Unequal comparisons |
| Estimator | Forecast exceptional work | Cohort and history | Branch probability | Estimate revision | Wrong ranking |
| Feasibility checker | Exclude forbidden paths | Budget, time, quality | Admissible set | Constraint snapshot | Unfunded obligation |
| Selector | Compare expected totals | Feasible plans | Ranked choice | Decision receipt | Excess spend |
| Ledger | Reserve and settle | Plan ceiling | Reservation ID | Available funds | Hold dispatch |
| Executor | Run authorized steps | Reservation and case | Evidence and charges | Attempt records | Reconciliation |

```mermaid
flowchart TD
  A["Vendor match request"] --> B["Load allowed workflows"]
  P["Cohort estimates and rates"] --> C["Estimate total and reserve"]
  B --> C
  C --> D{"Any feasible plan?"}
  D -->|No| H["Hold for owner"]
  D -->|Yes| E["Rank expected spend"]
  E --> F{"Atomic reservation succeeds?"}
  F -->|No| H
  F -->|Yes| G["Execute selected workflow"]
  G --> I["Settle actual use and release surplus"]
  I --> J["Review outcomes and branch rates"]
  J -->|Approved estimate revision| P
```

A selected plan is a recommendation until the ledger confirms the reservation. The diagram assumes the caller already has authority for the permitted operations. Escalating a spending limit requires a separate owner decision.

## 5. Collaboration & Execution Flow (The "How")

The sample uses integer cost units and whole percentage points. Durations and quality scores are invented profile values, shared across the chapter and companion.

### Successful Execution

1. Intake opens a repeat-supplier match and validates permission for the directory.
2. The caller supplies a ceiling of 15 units, a 1,200 ms allowance and a minimum score of 95.
3. The estimate for ambiguous matches in this cohort is 25 percent.
4. Directory lookup costs three units. Verification adds twelve on an exception.
5. Expected lookup spend is six. The required reservation is fifteen.
6. Direct comparison costs nine. Its reservation is nine.
7. Manual review exceeds the time allowance.
8. The selector chooses lookup and requests a fifteen-unit reservation.
9. The ledger grants it. The directory returns an unambiguous match.
10. The executor verifies the evidence and records three units of actual use.
11. The ledger releases the unused twelve.
12. The analyst receives a draft match with its source reference. The simulator stops at step eight before external reservation.

### Failure and Recovery Path

Lower the ceiling to fourteen while keeping the expected lookup cost at six. The lookup plan becomes infeasible because an exception could require fifteen. Direct comparison still fits. At eight units neither automated plan qualifies. Return a hold instead of beginning a workflow that cannot finish.

If a concurrent request consumes the remaining account balance between selection and reservation, refuse dispatch. Refresh the account once under the original deadline or ask the owner for a new allocation. Never assume a failed ledger response means no charge was made.

### Termination Conditions

Bound the number of candidate plans and evaluation time. Stop on missing permissions, invalid probabilities, stale pricing, exhausted funds, unavailable required steps, cancellation or deadline. Once a nonrefundable action has begun, reconcile its receipt before any replan. The ledger enforces the ceiling even if the model proposes more work.

## 6. Implementation & Prompt Mechanics

Start with a finite set of reviewed workflows. Estimate branch probabilities from completed and interrupted runs using consistent definitions. Record unknown outcomes separately so that lost records do not appear to be cheap successes.

### Implementation Strategy

For each plan compute base cost plus the expected incremental expense of each reachable branch. A verification step reached in one quarter of cases contributes one quarter of its cost. When later branches depend on earlier outcomes, use the probability of reaching each step. For mutually exclusive paths, reserve the largest permitted total. For parallel work that can all incur charges, include every concurrent liability.

Exclude alternatives that violate authority, deadline, quality or maximum spend. Among survivors minimize expected cost, breaking ties with the smaller reservation. On a narrow difference, compare sensitivity to forecast error before adding a new route.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Quote:
    plan_revision: str
    price_revision: str
    expected_hundredths: int
    maximum_units: int
    valid_until: int
    cohort_revision: str
```

Store the quote separately from actual charges. An idempotent reservation links a quote to an intent, account and expiry. A settlement records measured consumption and a reconciliation status. Avoid treating expired reservations as proof that a remote effect never occurred.

### Input and Output Contracts

The replay supplies estimated exception percentage, maximum units, available milliseconds, minimum evaluation score and directory permission.

```json
[25,15,1200,95,true]
```

```json
{"plan":"lookup","expected_hundredths":600,"reserve":15}
```

The expected value is expressed in hundredths of one unit. The reservation is in whole units. Require nonnegative integers, bounded scores and probabilities, and a Boolean permission. An invalid contract and an empty feasible set have distinct results. The demo treats direct and manual review as preauthorized alternatives.

### Prompt Design

A deterministic estimator is sufficient. An optional model may identify evidence gaps before planning using information already permitted for processing.

```text
System: Identify missing vendor-match evidence from the supplied field list.
Return only missing field names from the approved checklist.
Do not invent values, estimate prices, grant access or select a provider.
If a field is ambiguous, list it separately under uncertain.
Task: Return an object with missing and uncertain arrays.
Checklist: {{approved_fields}}
Available field names: {{validated_field_names}}
```

The restricted output can inform a reviewed cohort rule. Recheck names against the actual record. Include any preplanning inference expense in the comparison. A field-presence check in code is preferable for structured inputs.

### Control Logic

```pseudocode
freeze approved prices and candidate definitions
for each plan compute expected spend and maximum obligation
discard plans outside the current envelope
rank by expected spend then reserved capacity
if none qualify then hold
reserve against current shared balance before dispatch
settle measured charges and reconcile uncertain attempts
```

Do not let a low predicted probability erase a contractual obligation. A measured zero rate may simply mean the cohort is small.

### Reference Implementation

The runnable selector uses integer percentages and a single optional exception per plan. It assumes the configured three-plan catalog has already been validated. It does not implement a distributed ledger.

```python
def choose(row,plans):
    if type(row) is not list or len(row)!=5:
        return {"plan":"invalid"}
    probability,cap,deadline,floor,can_lookup=row
    if (any(type(x) is not int or x<0 for x in row[:4])
        or type(can_lookup) is not bool or probability>100 or floor>100):
        return {"plan":"invalid"}
    choices=[]
    for name,p in plans.items():
        if name=="lookup" and not can_lookup:
            continue
        reserve=p["base"]+p["exception"]
        if reserve>cap or p["max_ms"]>deadline or p["score"]<floor:
            continue
        expected=100*p["base"]+probability*p["exception"]
        choices.append((expected,reserve,name))
    if not choices:
        return {"plan":"hold"}
    expected,reserve,name=min(choices)
    return {"plan":name,"expected_hundredths":expected,"reserve":reserve}
```

A fifty-percent exception forecast makes both automated plans cost nine in expectation. Direct comparison wins the tie because it locks fewer units. The secondary sort can materially affect throughput when many cases compete for one account.

### Tool and Integration Contracts

Expose `quote(case_ref, envelope_revision)`, `reserve(intent, quote_ref)` and `settle(reservation_ref, usage_refs)` as distinct operations. Validate account ownership, plan revision and validity time inside the reservation transaction. Require the executor to present the reservation for every charged step. Deduplicate settlement by usage receipt.

Apply a timeout to reservation calls and look up the original intent after an uncertain result. Prevent unapproved tool selection by resolving the registered plan server-side. For cloud inference, include input, output, retrieval and tool charges under the applicable price revision.

### Production Controls

Compare forecast spend with actual spend by supplier cohort. Track outstanding reservations, unused capacity, holds and failed settlements. Alert when exception frequency crosses a plan's break-even point. Pause selection on stale cost data and retain a preapproved fixed route where feasible.

Test price updates during execution. Honor an enforceable quote through its validity period or revalidate before incurring a new expense. Protect account and commercial terms in telemetry. A planner needs normalized estimates rather than access to every underlying contract.

### Testing and Evaluation

The companion explores 808 combinations of probability, capacity and directory access. It includes a hard cap one unit below the maximum and a zero-frequency cohort where verification remains possible. Test concurrency separately by submitting two fifteen-unit reservations against a twenty-unit balance. At most one should succeed.

Compare the selected policy with direct comparison on the same cases. Report expected and realized spend, correct matches, elapsed time and deferred work. Require zero unfunded dispatches, no reduction below the accepted match-quality floor and lower total attributable cost at comparable coverage.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-005-cost-aware-planning
python3 main.py
sh verify.sh
```

The first case selects lookup. The next three select direct comparison. The fifth holds, the sixth uses manual review and the last two use direct comparison. Change the first probability from 25 to 51 and verify the planned switch before restoring the fixture.

## 7. Trade-offs & Consequences

A plan that minimizes expected spend can reserve more working capacity than the simpler route. Assess both the customer economics and the effect on concurrent work.

### Advantages

Explicit branch costs expose hidden commitments. A finite catalog supports repeatable comparisons and clear explanations. The ledger can preserve budget for mandatory verification even when queue pressure grows.

### Disadvantages

Uncertain forecasts, stale prices and changing task mix can reverse rankings. Conservative reservations reduce concurrency. Additional model-based planning may cost more than it saves on small requests.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Unfunded review | Reserve only average | Exhaustion mid-case | Incomplete match | Exception replay | Reserve full path | Hold and reconcile |
| Wrong ranking | Historical mix changed | Exceptions rise | Excess spend | Cohort calibration | Refresh estimates | Return to fixed plan |
| Double debit | Retry after timeout | Repeated charge | Account shortfall | Receipt join | Idempotent settlement | Reconcile by intent |
| Capacity starvation | Excessive outstanding holds | Few starts despite low usage | Longer queue | Reservation age | Bound pending work | Release confirmed surplus |

### Cost and Performance Implications

Lookup costs `3 + 12p` for exception probability `p`. Direct costs nine. Below 50 percent lookup wins on expected charge when feasible. For 100 cases with exactly 25 exceptions, lookup costs 300 plus 300, saving 300 versus 900 direct. At 75 exceptions it costs 1,200.

A 90-unit pool can support six simultaneous fifteen-unit reservations or ten nine-unit reservations. If the first plan is cheaper but causes an unacceptable wait, introduce a capacity constraint before ranking. Include estimation, human review and reconciliation in the final comparison.

### Security and Governance Implications

Use authoritative permission checks for every plan. Never translate a spending approval into approval to access a new supplier system. Keep price changes reviewable, record exceptional grants and ensure cancellation cannot erase usage evidence.

### Production Readiness Checklist

- [ ] Compare workflows under the same acceptance contract.
- [ ] Verify maximum spend for every reachable branch.
- [ ] Race two reservations against a constrained balance.
- [ ] Reconcile uncertain charges and unused funds.
- [ ] Recalculate break-even points after a cohort shift.

### Architectural Verdict

Select by expected cost only after securing the right and capacity to complete the plan. Prefer the fixed route when branch estimates are weak or reservation pressure outweighs the expected savings.

## 8. Related Patterns

This pattern compares workflows before commitment. Other patterns validate structure, control execution or evaluate actual value.

### Complementary Patterns

PLN-006 in Chapter 033 rejects invalid plans. REL-007 in Chapter 109 enforces resource budgets. FIN-008 in Chapter 129 checks whether the chosen workflow actually reduces cost per verified result.

### Alternative Patterns

FIN-001 in Chapter 122 is narrower when only the endpoint changes. FIN-002 in Chapter 123 uses answer quality to trigger a specific conditional branch.

### Conflicting Patterns

PLN-003 in Chapter 030 can create duplicate commitments when replanning ignores prior charges. Carry settled spend, outstanding obligations and remaining capacity into every new quote.

### Pattern Variants

A fixed quote table supports stable fees. Scenario-based estimates compare low, typical and high exception rates. A rolling plan reserves near-term steps only when the customer explicitly allows a safe pause before any later obligation.

### Pattern Composition Example

During supplier onboarding, validate candidate workflows, reserve the selected route and retrieve evidence. Escalate an ambiguous directory match within the reservation. Confirm the final proposal with a buyer and reconcile spend before revising the next cohort estimate.

### Further Reading

- [Chen, Zaharia and Zou, FrugalGPT](https://arxiv.org/abs/2305.05176) explores cost and performance across language-model strategies. The explicit maximum reservation rule is an editorial design for this workflow.
- [FinOps Foundation, Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/) connects spending to delivered units of value and motivates checking realized outcomes.

[Open the companion project](../../patterns/fin-005-cost-aware-planning/README.md)

---

[← Previous](125-fin-004-prompt-caching.md) · [Contents](../../README.md) · [Next →](127-fin-006-latency-aware-scheduling.md)
