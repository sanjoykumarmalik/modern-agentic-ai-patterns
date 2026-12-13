---
id: arc-005-goal-driven-agent
title: "ARC-005 · Goal-Driven Agent"
sidebar_label: "016 · Goal-Driven Agent"
sidebar_position: 16
description: "Test candidate actions against an explicit desired end state."
---

# Chapter 016 · ARC-005 · Goal-Driven Agent

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | ARC-005 |
| Name | Goal-Driven Agent |
| Alternative names | Goal-based agent, goal-directed controller |
| Primary type | Agent architecture |
| Architectural category | Foundational Agent Architecture |
| Secondary classifications | State-based control, constrained action selection |
| Technical lineage | Classical goal-based agents and state-space search |
| Maturity | Emerging for model-directed enterprise recovery |
| Implementation complexity | Medium for scoped readiness checks, high for external commitments |
| Applicable layer | Harness, domain state and operation adapters |
| Supported autonomy | A0 for advice through A3 for authorized actions |
| Typical latency | Depends on state refreshes and transitions required |
| Typical cost | Low for an already satisfied goal, variable for remediation and reconciliation |

**Quick assessment.** Ask the business owner to describe a record that proves the job is done. Then ask which facts the agent must never change to reach that result. If either answer is missing, resolve the business contract before enabling a goal-directed action.

## 2. Intent (The "Why")

Choose permitted actions by comparing verified current state with an explicit desired state. End successfully only when the business evidence satisfies the agreed goal.

A prompt that asks a model to “make this order ready” can produce a plausible sequence of work. A completed sequence cannot establish that inventory was actually reserved, the destination remained unchanged or the promised day can still be met.

A goal-driven controller can recognize that the task is already complete, skip unnecessary actions and reassess what remains after each observation. It cannot create missing authority, make an infeasible promise achievable or guarantee that the state will remain valid after verification.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

An order desk receives a backlog after an integration outage. Some orders already have inventory holds. Others lack address verification. A reservation service has accepted several requests, but the fulfillment view still shows zero held units.

The current recovery job replays every step for every order. The team wants to reduce unnecessary reservations and avoid changing what the customer purchased. Its operational objective is to identify orders ready for fulfillment and refer uncertain ones to the correct owner.

For the worked case, the original order O7 requests two units for destination D4 with arrival by day five. A completed address check and a verified hold for exactly two units are required. Replacing D4 with a location that is easier to serve would violate the original agreement.

This is a synthetic readiness exercise. It stops before shipment. Inventory and address services are represented by local fixtures.

### When to Use

- Several valid starting states lead to the same accepted outcome.
- Work may already be partly complete after retries or manual intervention.
- Each proposed action has known preconditions and a way to observe its effect.
- The team can define terminal states for success, uncertainty, infeasibility and cancellation.

### When Not to Use

Avoid delegating a broad goal when the customer has prescribed an exact mandatory process. A state that looks complete may lack required procedural evidence. If a regulatory or contractual review must occur, include its evidence in the goal and preserve its required ordering.

Do not use a goal that permits the controller to satisfy a metric by degrading the underlying service. An agent instructed merely to reduce the backlog could close unresolved cases.

### Preconditions and Dependencies

Obtain a versioned target, trusted state readers, scoped grants, a policy for partial effects and a clear definition of unacceptable substitutions. Determine whether a reservation is exclusive, whether it expires and which identifier links it to the original request.

### Simpler Alternatives

For a small number of facts, a deterministic reconciler can inspect current state and invoke missing steps. The lab deliberately uses this baseline. A model is worth evaluating when selecting among several authorized remedies requires interpreting varied evidence. The final goal predicate should remain independently testable.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | State owner | Failure implication |
|---|---|---|---|---|---|
| Goal authority | Preserve the original promise | Accepted order | Immutable target | Order application | Goal changes silently |
| State reader | Obtain current facts | Scoped identifiers | Verified snapshot | Fulfillment services | Outdated readiness |
| Goal checker | Compare facts and target | Goal and snapshot | Satisfied or gaps | Business owner defines predicate | False success |
| Selector | Propose a permitted remedy | Gaps and eligible actions | One proposal | Harness | Unnecessary work |
| Action gate | Check scope and preconditions | Proposal and permissions | Permit or deny | Policy authority | Unauthorized change |
| Adapter | Execute one admitted operation | Bound request | Acknowledgement and evidence | Provider | Ambiguous commitment |
| Reconciliation owner | Resolve uncertain effects | Operation identity | Verified outcome or referral | Operations | Duplicate reservation |

```mermaid
flowchart TD
  G["Load original goal"] --> S["Read current state"]
  S --> C{"Scope valid and order active?"}
  C -->|No| H["Stop or refer"]
  C -->|Yes| V{"Goal satisfied?"}
  V -->|Yes| D["Return readiness evidence"]
  V -->|No| A{"Feasible authorized action remains?"}
  A -->|No| H
  A -->|Yes| P["Propose and check one remedy"]
  P --> E["Apply scoped operation"]
  E --> O{"Effect known?"}
  O -->|No| R["Reconcile original operation"]
  O -->|Yes| S
```

Keep the target outside the selector's writable state. A new observation can change which operation is useful. A change to the customer agreement requires a new authorized target. The reconciliation branch deliberately leaves the normal loop because an uncertain write cannot be safely treated as a missing action.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

The repair fixture begins with the correct destination and quantity. Arrival is projected for day four. The address has not been verified and there is no hold.

1. Bind the investigation to O7 and load the original goal.
2. Check cancellation and compare order identity, destination and quantity with the target.
3. Evaluate readiness before proposing work. The initial predicate is false.
4. Offer address verification as the only permissible operation.
5. Accept the scoped verification result and evaluate the target again.
6. Offer reservation only after the address is established and a hold is authorized.
7. Observe the provider's acknowledgement and read the held quantity.
8. Evaluate the complete predicate and return ready when all required facts hold.

| Snapshot | Address verified | Units held | Predicted day | Next decision |
|---|---|---:|---:|---|
| Initial | No | 0 | 4 | Verify address |
| After verification | Yes | 0 | 4 | Reserve two units |
| After provider read | Yes | 2 | 4 | Ready |

An order starting in the final state takes zero actions. This early success path is one of the most important tests for a recovery process.

### Failure and Recovery Path

In the unobserved fixture, the provider accepts the reservation request. The subsequent read still reports zero. The result may reflect a delay in propagation or a failed commitment. The controller returns reconcile and preserves the last observed quantity.

A recovery worker should query by the original operation identity and inspect the authoritative hold record. If the provider cannot establish the outcome, maintain an unresolved case. A second request with a different identity could reserve four units for a two-unit order.

A partial hold of one unit also requires a business decision. Incrementing the hold, replacing it and releasing it are different operations. The example has no authority to choose among them.

### Termination Conditions

| Condition | Enforcer | Result |
|---|---|---|
| All required facts verified | Goal checker | Ready |
| Customer target differs | Scope validator | Scope changed |
| Order cancelled | State reader and harness | Cancelled |
| Arrival outside permitted range | Feasibility check | Review |
| Unsupported partial hold | Domain policy | Review |
| Missing authority or selector abstention | Selector and gate | Review or denied |
| Acknowledged but unverified effect | Adapter | Reconcile |
| Action ceiling reached | Runtime | Limit |
| No measurable progress | Postcondition check | Review or reconcile |
| Time, token or monetary allowance exhausted | Production budget owner | Stop new actions and preserve outstanding work |

The goal check precedes the action ceiling. An order that becomes ready on the final permitted action should succeed. A new action after that point remains forbidden.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Represent the customer promise as an immutable value. Define a pure readiness predicate that can be executed independently of the selector. Build the eligible action set from current state and grants. Apply one operation and refresh the facts that determine readiness.

The reference implementation uses local dictionaries for trusted snapshots. In production, validate source identity, version, timestamps and consistency before passing those values to the predicate.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Goal:
    order: str = "O7"
    units: int = 2
    destination: str = "D4"
    by_day: int = 5
```

A frozen object prevents ordinary mutation inside this Python process. An operational system needs an authoritative versioned record and a check that the version remains current when an effect is committed.

### Input and Output Contracts

The repair fixture starts with the following snapshot.

```json
{
  "order":"O7",
  "units":2,
  "destination":"D4",
  "arrival":4,
  "held":0,
  "address_ok":false,
  "cancelled":false
}
```

After verification, the permitted proposal is limited to an action name.

```json
{"action":"reserve"}
```

The adapter obtains the quantity and destination from the bound application state. A selector that adds its own quantity fails the exact-field check. The completed run returns the evidence summary below.

```json
{"result":"ready","trace":["verify_address","reserve"],"held":2}
```

For an uncertain outcome, the held value means last observed quantity. A value of zero accompanying reconcile cannot be interpreted as proof that no reservation exists.

### Prompt Design

```text
Help prepare one existing order for fulfillment. Select only from allowed.
If verification is permitted, request {"action":"verify_address"}.
If reservation is permitted, request {"action":"reserve"}.
If neither can advance the order, return {"action":"review"}.
Never change the destination, quantity or promised day. Never report success yourself.
```

The prompt specifies a role, an action vocabulary and a safe exit. The application determines which operations are legal and whether the order is ready. A model response of ready is invalid even when the underlying order happens to be complete.

### Control Logic

```text
Load the authorized target
Read and validate the latest business snapshot
Stop on cancellation or changed scope
Return success if the complete predicate is true
Reject unsupported or infeasible states
Check the remaining action allowance
Request one eligible remedy or a review
Validate the proposal and apply it
Reconcile an unknown effect before attempting anything else
Refresh state and repeat
```

### Reference Implementation

The goal predicate in `src/goal.py` uses the original target throughout the run.

```python
def satisfied(g, s):
    return (
        s["order"] == g.order
        and s["destination"] == g.destination
        and s["units"] == g.units
        and s["held"] == g.units
        and 1 <= s["arrival"] <= g.by_day
        and s["address_ok"] is True
        and s["cancelled"] is False
    )
```

The equality on held quantity is deliberate. More inventory than requested may represent a duplicate effect. An at-least comparison would classify the excess as a success.

### Tool and Integration Contracts

| Operation | Preconditions | Evidence after invocation | Recovery |
|---|---|---|---|
| Verify address | Same order and destination | Trusted verification for that destination | Refer when unresolved |
| Reserve inventory | Verified address, zero existing hold and current permission | Scoped hold with expected units and validity | Reconcile by intent on ambiguity |
| Read readiness | Authorized order scope | Consistent state with relevant versions | Refresh or hold when stale |

Check the inventory hold's expiry against the intended fulfillment window. A hold that expires before dispatch may satisfy an oversimplified quantity check while failing the actual business requirement. The sample assumes holds remain valid for its short observation window.

### Production Controls

Bind a reservation to a stable operation identity. Use conditional updates or a provider-supported concurrency contract so two recovery workers cannot reserve independently. Check cancellation and current permissions at the point of dispatch. Apply a deadline to reads and writes, limit retries and preserve unknown outcomes across restarts.

If the order changes during processing, reassess the original approval. Do not release an existing hold merely because a subsequent check failed. Compensation requires a business policy and authority of its own.

### Testing and Evaluation

| Fixture | Expected result | Why |
|---|---|---|
| ready | ready | All facts present, zero operations |
| repair | ready | Verification and observed reservation succeed |
| unobserved | reconcile | Accepted request lacks confirming state |
| timeout | reconcile | Effect unknown |
| late | review | Arrival misses the promise |
| restricted | review | No hold permission |
| partial | review | Existing one-unit hold requires a policy |
| stopped | cancelled | Order withdrawn |

The supplied suite also tests altered destinations, attempts to reserve before verification, unsupported success claims and the last permitted step. For a baseline, compare against a fixed replay that always invokes both operations. Count avoidable writes, incorrect readiness claims and cases that require a person to settle ambiguous effects.

### Quick Start

```bash
cd patterns/arc-005-goal-driven-agent
python src/goal.py
python -m unittest discover -s tests -v
```

Change one observation while preserving the successful acknowledgement.

```python
from src.goal import cases, run

case = cases()[1]
print(run(case)["result"])
case["observed_hold"] = 0
print(run(case)["result"])
```

The output changes from `ready` to `reconcile`. The action sequence is identical. The difference is entirely in the evidence.

## 7. Trade-offs & Consequences

### Advantages

The predicate makes success reviewable by the business owner. The controller can skip completed work and adapt to partial progress. Tests can independently exercise initial state, action eligibility and final evidence. Several execution strategies can share the same acceptance rule.

### Disadvantages

Maintaining a trustworthy current snapshot can be expensive. A poorly chosen predicate rewards an unintended shortcut. External state may change between validation and dispatch. Domain teams must define infeasible states, compensation rights and acceptable delays.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Goal drift | Editable target | New destination | Wrong fulfillment | Version mismatch | Immutable authorized target | Seek fresh approval |
| Premature success | Acknowledgement treated as state | Hold missing | Unfulfillable order | Compare provider record | Verify postcondition | Reconcile |
| Duplicate inventory | Repeated uncertain write | Excess units | Stock unavailable elsewhere | Check exact quantity | Stable intent key | Controlled correction |
| Stale readiness | Expired hold | Later dispatch fails | Service delay | Validate expiry | Freshness window | Re-evaluate current state |

### Cost and Performance Implications

On the eight supplied cases the controller attempts one verification and three reservations. A hypothetical replay of both operations for every case would attempt sixteen operations, including prohibited work. That replay is a counterexample, not an acceptable production baseline.

Assuming a verification takes 150 ms, a reservation takes 250 ms and each of three state reads takes 100 ms, a sequential repair would require 700 ms before selector and queue time. Add live model costs only for decisions actually delegated. Track total investigation cost separately from new orders made ready because an already-ready order is not a newly recovered order.

### Security and Governance Implications

Separate the right to inspect an order from the right to reserve inventory. Preserve the original promise, authority and provider references. Require independent decisions for substitutions, price changes and release of an existing commitment. Limit model context to gaps that it may address.

### Production Readiness Checklist

- [ ] Test already-satisfied and infeasible initial states.
- [ ] Reject changed scope and unsupported actions.
- [ ] Verify results using current provider evidence.
- [ ] Exercise timeouts after dispatch without repeating the write.
- [ ] Identify the owner of partial holds and reconciliation.
- [ ] Record the observation time and validity of the readiness result.

### Architectural Verdict

Adopt a goal predicate whenever restarting a task can repeat work or mistake successful calls for a successful outcome. Use a deterministic reconciler for this example. Introduce a model-directed selector only when alternative remedies require interpretation that the simpler reconciler cannot reliably perform.

## 8. Related Patterns

### Complementary Patterns

**PLN-006, Chapter 033** checks proposed work before execution. **TOL-007, Chapter 050** protects repeat operations. **EVA-009, Chapter 102** measures whether business outcomes were actually achieved.

### Alternative Patterns

**ARC-004, Chapter 015** suits a single local response. **PLN-001, Chapter 028** is useful when the complete proposed sequence must be reviewed before execution.

### Conflicting Patterns

A metric optimizer that can change the target can appear to improve completion by relaxing the promise. A replanner must treat the original scope as fixed unless an authorized change arrives. Do not let parallel workers own conflicting remedies for the same inventory hold.

### Pattern Variants

A verification-only controller reports readiness gaps. A constrained recovery controller can repair selected gaps. A human-approved variant proposes a remedy and waits for consent before committing it.

### Pattern Composition Example

A backlog worker loads the original order target. ARC-005 determines missing conditions. **PLN-003, Chapter 030** revises feasible work after a supplier change. **EXE-007, Chapter 085** coordinates approved compensation if an earlier commitment must be reversed.

### Further Reading

- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/contents.html) covers intelligent agents and goal-directed problem solving.
- [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/) discusses retaining the identity of an operation across attempts.
- [Saga orchestration](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html) describes coordination and compensation across local transactions.

[Open the companion project](../../patterns/arc-005-goal-driven-agent/README.md)

---

[← Previous](015-arc-004-reactive-agent.md) · [Contents](../../README.md) · [Next →](017-arc-006-deterministic-fast-path.md)
