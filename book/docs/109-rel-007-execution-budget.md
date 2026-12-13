---
id: rel-007-execution-budget
title: "REL-007 · Execution Budget"
sidebar_label: "109 · Execution Budget"
sidebar_position: 109
description: "Reserve and debit finite step, token, time and spend allowances before dispatch."
---

# Chapter 109 · REL-007 · Execution Budget

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-007 |
| Name | Execution Budget |
| Alternative names | Run allowance, multi-resource execution cap |
| Primary type | D · Editorial synthesis |
| Category | Reliability and Resilience |
| Secondary classifications | Admission control, consumption accounting |
| Technical lineage | Resource quotas and reservation-based accounting |
| Maturity | Proposed |
| Implementation complexity | Medium for one worker, high with shared concurrent budgets |
| Architecture layer | Agent harness, runtime and usage ledger |
| Supported autonomy | A1 through A3 within separately granted action permissions |
| Typical latency impact | A reservation and settlement operation around each dispatch |
| Typical cost impact | Accounting overhead in exchange for bounded resource exposure |

**Five-minute assessment.** Give two workers a shared balance of 200 credits and ask each to spend up to 120. If both workers can independently read 200 and proceed, the dashboard records a limit that the system does not enforce. Find the operation that prevents the second commitment.

## 2. Intent (The "Why")

Reserve enough capacity for the next action before dispatch, debit actual usage afterward and retain unresolved commitments until reconciled. Stop when any required resource cannot be funded.

A model can keep proposing genuinely different actions after the customer has received most of the available value. [Loop Detection](108-rel-006-loop-detection.md) may never fire. A budget constrains total work regardless of how creatively the planner varies its proposals.

## 3. Motivation & Use Cases (The "When")

A supplier dispute assistant reads an order, retrieves policy and prepares a response. During a difficult case it visits many distinct documents. Every lookup looks reasonable in isolation. The team discovers that some sessions cost more than manual resolution and still leave too little time to answer.

### Real-World Scenario

The field team builds a small simulator with three dispatches, 1,000 tokens, 500 milliseconds of serial service time and 200 internal microcredits. These are teaching units. The application has already reserved separate capacity to explain an early stop. The first action requests 600 tokens, 250 milliseconds and 100 microcredits.

Actual consumption is 400 tokens, 150 milliseconds and 80 microcredits. The ledger returns the unused portion, leaving two steps, 600 tokens, 350 milliseconds and 120 microcredits. The second proposal fits exactly. It consumes 500 tokens, 300 milliseconds and 110 microcredits. The remaining step is of little practical use if every eligible next action needs more than ten microcredits.

Compare durable resolutions, cost per resolved dispute and unresolved cases caused by resource limits. An apparently cheaper assistant may simply shift expensive work to a manual queue.

### When to Use

Use execution budgets when iteration count is unknown, tool charges vary, several workers share a customer allowance or callers need predictable exposure. Apply a separate dimension for each constraint that cannot be traded away. A low token count cannot excuse a tool fee above the approved amount.

### When Not to Use

A fixed workflow with a known maximum may need only a deployment limit and ordinary timeouts. Avoid elaborate charge allocation when the provider exposes no usable usage record and the business requires exact billing. Establish a conservative cap or choose a more measurable service first.

### Preconditions and Dependencies

Obtain enforceable per-call limits, a versioned rate card, request identifiers, a usage source, an accounting owner and a route for ambiguous outcomes. Define which operations consume a step, whether failed calls are chargeable and what happens on cancellation. Keep enough capacity outside the discretionary loop to return a clear status.

### Simpler Alternatives

Start with a step cap and one deadline. Add token controls for variable context, then monetary controls for heterogeneous models and metered tools. If every call has an identical charge and duration, a fixed call count may already imply the required upper bound.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Evidence |
|---|---|---|
| Planner | Propose the next useful action | Typed operation |
| Estimator | Compute enforceable upper bounds | Quantity limits and price revision |
| Budget owner | Reserve all dimensions together | Reservation ID and balances |
| Runtime | Dispatch only funded work | Attempt receipt |
| Usage adapter | Collect actual consumption | Meter record or pending status |
| Reconciler | Resolve incomplete and excess charges | Settlement or incident |

```mermaid
flowchart TD
  P["Proposed action"] --> E["Estimate maximum usage"]
  E --> B["Reserve all resources"]
  B -->|Insufficient| S["Stop or use prepared response"]
  B -->|Funded| D["Dispatch with enforced caps"]
  D --> U["Usage receipt"]
  U -->|Known| L["Settle actual consumption"]
  U -->|Unknown| H["Retain hold and reconcile"]
  L -->|Within hold| N["Consider next action"]
  L -->|Overrun| I["Stop and investigate"]
```

The irreversible boundary is dispatch. A reservation precedes it. A missing receipt cannot be treated as proof of zero consumption. The reconciler must distinguish a request that never left the process from one that completed remotely after a timeout.

## 5. Collaboration & Execution Flow (The "How")

1. Derive the task allowance from tenant policy and reserve the response path.
2. Compute a conservative upper bound using actual input size, maximum generated output, tool fees and remaining time.
3. Check all dimensions atomically and reserve one step with the requested quantities.
4. Dispatch using the reservation identity and enforce the proposed limits at the adapter.
5. Join the usage receipt to that commitment. Refund unused quantities while retaining the spent step.
6. Stop on denial, missing usage or an overrun. Otherwise reconsider whether another action adds value.

### Successful Execution

The first two actions in the example use 900 tokens, 450 milliseconds and 190 microcredits. One step, 100 tokens, 50 milliseconds and ten microcredits remain. The assistant can return the existing evidence through its protected response path. There is no obligation to spend the remaining step.

### Failure and Recovery Path

The first worker loses its response after dispatch. The simulator retains 600 tokens, 250 milliseconds and 100 microcredits as committed. It stops before starting the next action. In production, query the provider receipt by the original request identifier. Once verified, settle exactly once and resume only if the user deadline still permits it.

A different worker reserves 190 microcredits and reports 210. Record the real debit, leaving minus ten. A system that clips the charge at 190 hides the overrun. Block further dispatch and investigate pricing, rounding and provider-side limits. A reservation cannot guarantee a ceiling when the provider can exceed its promised bound.

### Termination Conditions

Stop before an unfunded action. Stop immediately on inconsistent usage and retain evidence for reconciliation. The lab consumes one step for every admitted call even when token usage is zero. A production run also needs a wall-clock deadline. A remaining service-time balance cannot recreate time already spent waiting.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes calculating a worst-case action charge, ten losing the response after dispatch and ten racing two workers against the same balance. Ask the finance owner to reconcile provider usage with the final ledger rather than relying on the application's estimated cost.

### Implementation Strategy

Represent steps, tokens, serial service milliseconds and microcredits as nonnegative integers at admission. Compare component by component. The lab simulates a single writer. A production store needs an atomic conditional update across every dimension and any shared parent allowance.

Elapsed wall time differs from cumulative worker time. Two parallel 100-millisecond calls may consume about 100 milliseconds of elapsed time and 200 worker-milliseconds. Keep a separate deadline under [Deadline Propagation](104-rel-002-deadline-propagation.md) and specify which quantity the ledger meters.

### State Model

Each step contains a proposed maximum vector and an actual usage vector or null. Both vectors omit the step count because the controller adds it. The persistent design additionally needs tenant, run, operation, reservation ID, price version, status and receipt digest.

Track available, held and settled amounts separately. Before an overrun, opening balance equals available plus held plus settled for each dimension. The lab shows spendable balance and a transition log. A pending result means the last reservation remains outstanding.

### Input and Output Contracts

```json
[[[600,250,100],[400,150,80]],[[600,350,120],[500,300,110]]]
```

```json
{"log":["settled","settled"],"left":[1,100,50,10]}
```

Possible log entries are settled, denied, pending and breach. Reject negative, fractional or boolean quantities. A negative final balance is allowed only as evidence of an actual overrun. The configuration contains four trusted initial limits in the declared order.

### Prompt Design

```text
System: Propose the next useful evidence request or end the investigation.
Task: Select one operation from the supplied eligible list. Prefer an
answer from existing evidence when sufficient. If no useful funded action
remains, return STOP with the unresolved fact. Do not set prices, alter
limits or request a new run to bypass a refusal.
Eligible operations: {{eligible}}
Evidence references: {{facts}}
```

The model can prioritize value within an eligible set. The estimator recomputes the actual reservation from trusted inputs because another worker may have spent capacity after the prompt was constructed.

### Control Logic

```text
For each proposal compute an upper bound and add one step
If any dimension is short, deny without a partial debit
Subtract the full hold before dispatch
Keep the full hold when usage is unknown
Otherwise credit the hold and debit the actual quantities
Stop if any actual quantity exceeds its individual reservation
```

Comparing actual usage with the hold catches estimation defects even when the run still has a positive balance.

### Reference Implementation

```python
def settle(steps, cfg):
    left = cfg["limits"].copy()
    log = []
    def vector(v):
        if type(v) is not list or len(v)!=3 or any(type(n) is not int or n<0 for n in v):
            raise ValueError("invalid units")
        return [1]+v
    for proposed, actual in steps:
        hold = vector(proposed)
        if any(h>b for h,b in zip(hold,left)):
            log.append("denied")
            break
        left = [b-h for b,h in zip(left,hold)]
        if actual is None:
            log.append("pending")
            break
        used = vector(actual)
        left = [b+h-u for b,h,u in zip(left,hold,used)]
        if any(u>h for u,h in zip(used,hold)):
            log.append("breach")
            break
        log.append("settled")
    return dict(log=log,left=left)
```

The companion receives synthetic future usage in the replay input but does not inspect it when deciding admission. A proposal costing 201 units is denied even if its fixture says it would ultimately have cost only ten.

### Tool and Integration Contracts

Define `reserve(run_id, action_id, upper_bound, rate_version)` and `settle(reservation_id, usage_id, actual)`. Return the original receipt for identical replays and reject conflicting usage for the same identity. Require the runtime to present a valid reservation before dispatch.

For an AWS integration, map reported Amazon Bedrock token usage into the internal meter using the relevant model contract and price revision. Include additional billable dimensions where applicable. The lab has no AWS dependency and treats microcredits as arbitrary accounting units.

### Production Controls

Enforce maximum generated tokens and tool limits in adapters. Include retries, cancelled work and child agents in the same parent policy. Reconcile stale holds against provider records before releasing capacity. Alert on pending age, denied actions by dimension, charge discrepancies and suspicious restart rates. Bound the accounting call itself within the request deadline.

### Testing and Evaluation

The seven scenarios cover refunds, lost usage, unaffordable spend, exact exhaustion, time overrun, step exhaustion and negative monetary balance. The matrix checks 4,096 combinations of proposed and actual quantities under a smaller test allowance. Verify rejection without debit, conservation after settlement and detection of every individual overrun.

For deployment, race concurrent reservations and replay the same settlement twice. Terminate a worker after the provider accepts its request. Require no double refund, no duplicate charge and a named owner for every unresolved hold. Compare with a step-only baseline using matched cases and include the cost of manual follow-up.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-007-execution-budget
sh verify.sh
python3 main.py
```

The first case ends with one step and ten microcredits. The second stops pending. The seventh records a negative balance of ten microcredits. Raise the second proposed charge in the first case from 120 to 121. It should be denied even though its simulated actual charge is lower. Restore the fixture before verification.

## 7. Trade-offs & Consequences

The design buys predictability by requiring conservative commitments. It can reject actions that would probably fit, and exact accounting depends on reliable metering outside the agent.

### Advantages

- Atomic admission prevents partial funding of an action.
- Explicit holds expose unknown consumption.
- Separate dimensions prevent cheap operations from exhausting time unnoticed.

### Disadvantages

Worst-case reservations can reduce utilization. A shared ledger can become a bottleneck. Rate updates and delayed provider usage make reconciliation an ongoing operational responsibility.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| Concurrent workers overspend | Commitments exceed opening balance | Enforce atomic parent reservation |
| Timeout releases usage too early | Provider charge arrives after refund | Preserve hold until reconciled |
| Duplicate usage event | Repeated receipt ID | Return existing settlement |
| New price exceeds estimate | Breach with unchanged tokens | Freeze affected route and update rates |
| Child starts fresh allowance | Aggregate cost exceeds root | Require inherited budget identity |

### Cost and Performance Implications

Assume a 200-unit allowance and two proposed calls of 120 each. Serial settlement allows the second only when the first uses at most 80 units, assuming other dimensions permit it. Concurrent reservation admits only one. The difference is the cost of guaranteeing capacity before dispatch. Measure queue delay, unused holds and successful outcomes per funded action.

### Security and Governance Implications

Restrict budget issuance and rate changes to trusted principals. Bind each reservation to tenant, operation and payload. A funded action still requires authorization. Keep detailed pricing and account balances outside model prompts unless explicitly required. Retain a protected reconciliation trail.

### Production Readiness Checklist

- [ ] Define units and enforceable maximums for every action.
- [ ] Preserve capacity for a final response.
- [ ] Race child workers against a shared parent balance.
- [ ] Reconcile lost receipts and duplicate usage reports.
- [ ] Demonstrate an overrun without hiding the actual debit.

### Architectural Verdict

Use execution budgets when variable work can exceed a customer's operating limits. Begin with the dimensions that genuinely constrain the service. Treat any unenforceable cost estimate as an exposure estimate and monitor actual charges independently.

## 8. Related Patterns

A run budget is one part of a larger control system for context, time, repetition and recovery.

### Complementary Patterns

[Context Budgeting](042-ctx-009-context-budgeting.md) protects the input window. [Bounded Retry](103-rel-001-bounded-retry.md) limits repeat attempts. [Loop Detection](108-rel-006-loop-detection.md) stops waste before exhaustion.

### Alternative Patterns

Use a fixed workflow with known costs where possible. For shared capacity contention, REL-009 in Chapter 111 partitions workers and REL-010 in Chapter 112 signals producers to slow down.

### Conflicting Patterns

Children that mint independent balances defeat the parent ceiling. Returning unused capacity before usage is known turns a timeout into an accounting error.

### Pattern Variants

A hard allowance blocks further dispatch. A warning threshold changes the proposed action mix before the hard limit. A hierarchical design reserves from tenant, workflow and run balances together.

### Pattern Composition Example

Fund a bounded investigation and stop when its required next step cannot be covered. If the investigation was triggered by a message and repeated processing has already exhausted its delivery policy, Chapter 110 preserves that work for diagnosis instead of restarting it indefinitely.

### Further Reading

- [Amazon Bedrock API Reference, TokenUsage](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_TokenUsage.html) documents usage fields relevant to a provider adapter.
- [Amazon Builders' Library, Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) discusses bounded repeated work. The reservation ledger here is an editorial synthesis.

[Open the companion project](../../patterns/rel-007-execution-budget/README.md)

---

[← Previous](108-rel-006-loop-detection.md) · [Contents](../../README.md) · [Next →](110-rel-008-dead-letter-queue.md)
