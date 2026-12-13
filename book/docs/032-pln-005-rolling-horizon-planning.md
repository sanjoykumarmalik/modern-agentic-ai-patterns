---
id: pln-005-rolling-horizon-planning
title: "PLN-005 · Rolling-Horizon Planning"
sidebar_label: "032 · Rolling-Horizon Planning"
sidebar_position: 32
description: "Commit only near-term steps and revisit distant choices at each horizon."
---

# Chapter 032 · PLN-005 · Rolling-Horizon Planning

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | PLN-005 |
| Name | Rolling-Horizon Planning |
| Alternative names | Receding-horizon planning, moving-window planning |
| Primary type | A · Adaptation of conventional control and planning |
| Category | Planning and Task Decomposition |
| Secondary classifications | Incremental commitment, periodic revision |
| Technical lineage | Receding-horizon control |
| Maturity | Practiced |
| Implementation complexity | Medium with a durable commitment ledger |
| Architecture layer | Planning service and runtime clock |
| Supported autonomy | A1 forecast, A2 approved commitment or A3 within delegated limits |
| Typical latency | One refresh before each decision boundary |
| Typical cost | Repeated planning across overlapping windows |

**Five-minute assessment.** Ask the dispatcher to mark the last slot the customer can still change without calling anyone. Then ask how far ahead the depot needs visibility to prepare vehicles. When those answers differ, the system needs distinct representations of commitment and forecast.

The prerequisite graph in Chapter 031 describes when work becomes eligible. Eligibility alone does not tell a dispatcher how far ahead to make a promise.

## 2. Intent (The "Why")

Plan far enough ahead to account for future constraints while committing only the near-term portion supported by current evidence. Refresh the remaining choices at each decision boundary.

A single prompt can produce a full-day schedule whose later assignments look as certain as the first. The harness must distinguish which entries may reach booking systems and which remain internal. Rolling the window cannot guarantee capacity or compensate for an incorrect demand forecast.

## 3. Motivation & Use Cases (The "When")

A distributor has one vehicle covering a sequence of collection slots. Customers frequently change availability before dispatch. The depot still needs a three-slot view to stage packages.

### Real-World Scenario

At slot 10 the depot expects A, B and C. The dispatcher releases A. Before slot 11, B requests a later pickup and D becomes urgent. The updated proposal is D, B and E. At slot 12 the proposal starts with B, followed by F and an idle slot.

If the original three entries were already confirmed, changing B and C would require contacting customers and rebuilding a route. If the depot saw only the current entry, it could not stage future loads. The team therefore agrees to share tentative assignments internally and release just the current slot.

The customer asks an important follow-up. What happened to C? A rolling forecast can drop a delivery without resolving it. The backlog owner must still account for C. The example deliberately exposes that gap.

### When to Use

Apply this design where new information arrives regularly, near-term actions are costly to reverse and downstream teams benefit from tentative visibility. The decision cadence must leave enough time to prepare the confirmed action.

### When Not to Use

Avoid short commitments when customers require guaranteed appointments well in advance or a vehicle must leave before the next refresh. A signed reservation remains binding even if it falls outside the current window. Use explicit exception handling for broken commitments.

### Preconditions and Dependencies

Establish a shared time basis, a durable record of confirmed slots, an authoritative backlog and an upstream planner that respects existing commitments. Separate forecast readers from authorized dispatchers. Define a response for a missed boundary and for a customer who repeatedly falls outside the horizon.

### Simpler Alternatives

Compare a frozen three-slot schedule and a current-slot-only dispatcher. The first minimizes planning calls. The second can match every current decision in this lab. Longer visibility earns its cost only if it improves staging, capacity allocation or later outcomes.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Clock | Define decision boundary | Calendar | Absolute slot | Last tick | Duplicate or skipped decision |
| Backlog owner | Maintain obligations | Orders, cancellations | Eligible deliveries | Outstanding work | Silent disappearance |
| Forecaster | Suggest a window | Backlog, capacity | Ordered candidates | Forecast revision | Infeasible slot |
| Commitment guard | Validate prefix | Window, ledger | Accepted head or hold | Policy version | Double booking |
| Dispatcher | Confirm one authorized slot | Accepted head | Receipt | Durable commitment | Unknown reservation |
| Staging view | Display tentative work | Remaining tail | Internal forecast | Expiring projection | Premature promise |

```mermaid
flowchart TD
  A["Clock tick"] --> B["Read backlog and confirmed ledger"]
  B --> C["Propose three slots"]
  C --> D{"Window valid and current?"}
  D -->|No| X["Hold and notify dispatcher"]
  D -->|Yes| E["Separate current slot from future slots"]
  E --> F{"Head occupied?"}
  F -->|Yes| G["Authorize and confirm head"]
  F -->|No| H["Record idle tick"]
  G -->|Unknown| R["Reconcile before advancing"]
  G -->|Receipt| I["Publish internal forecast"]
  H --> I
  I --> J{"Next tick allowed?"}
  J -->|Yes| A
  J -->|No| K["Close planning session"]
```

Only the head has a path to confirmation. The next tick reads confirmed state and replaces the tentative tail. A failed confirmation takes a reconciliation path before another assignment can claim that slot. The lab models confirmation as a local append.

## 5. Collaboration & Execution Flow (The "How")

Use absolute slots to follow a delivery as its position changes. An array position alone is ambiguous because the window moves.

### Successful Execution

1. The clock opens slot 10. Intake validates the start and three-entry window. The confirmed ledger is empty.
2. The upstream planner proposes A, B and C. No identifier repeats. The guard confirms A at 10 and stages B at 11 and C at 12.
3. At 11 the refreshed window contains D, B and E. The guard checks all entries against A and confirms D. B now appears tentatively at 12. C leaves the projection.
4. At 12 the proposal is B, F and null. Neither A nor D reappears. The guard confirms B and records F as tentative at 13.
5. The replay ends with three confirmed entries and one forecast. The operator can reconstruct the commitments without treating F as booked.

| Tick | Current decision | Tentative after decision | Outstanding question |
|---|---|---|---|
| 10 | A | B at 11, C at 12 | Will B remain available? |
| 11 | D | B at 12, E at 13 | Where is C in the backlog? |
| 12 | B | F at 13 | What happened to E? |

### Failure and Recovery Path

Case 3 proposes A again at 11. The guard returns conflict, preserves the confirmed A at 10 and clears the forecast from the response. It makes no new commitment. The dispatcher checks whether this is a duplicate or a distinct shipment using the wrong identifier.

Case 5 supplies a malformed next window. A stays confirmed. The staging service should expire tentative assignments and ask for a fresh snapshot. Never promote an old tentative entry solely because the forecaster failed.

### Termination Conditions

The simulation stops at the end of the supplied windows, the tick cap, an invalid record or a duplicate delivery. Null advances the clock without committing an assignment. A separate tick cap prevents endless idle sessions. Width and tick limits are bounded configuration values.

Production guards must also enforce the last safe dispatch time, budget, token ceiling, capacity, consent, operator takeover and cancellation. A repeated snapshot for the same tick must be idempotent. After repeated missed refreshes stop autonomous dispatch. An outstanding booking with an unknown result remains under reconciliation until its owner clears it.

## 6. Implementation & Prompt Mechanics

Treat the forecast as replaceable state and the commitment history as an append-only business record. A single mutable schedule makes the distinction difficult to enforce.

### Implementation Strategy

Choose three quantities independently. The lookahead is the number of slots considered. The commitment length is the number released. The stride is how far the clock advances. The lab uses three, one and one. A stride larger than the commitment length risks skipping a slot. A smaller stride requires explicit handling of overlapping confirmed entries.

The code accepts recorded upstream windows to isolate the commitment policy. It does not solve vehicle routing. Replace the fixture with a deterministic scheduler or constrained optimizer before testing the benefit of deeper lookahead.

### State Model

```python
from typing import NamedTuple

class SlotKey(NamedTuple):
    depot: str
    vehicle: str
    start_utc: int

class Commitment(NamedTuple):
    key: SlotKey
    delivery: str
    revision: int
    receipt: str
```

Use an absolute instant and a named operating calendar for live slots. Keep the forecast revision and its expiry separate from the booking receipt. Persist idle decisions too, so recovery can tell an empty slot from a missed tick. The offline replay derives idle positions from array indices.

### Input and Output Contracts

Input is a closed object with integer start and an array called windows. Each window supplies exactly width consecutive candidate IDs, starting at the current tick. A null means idle. IDs are single uppercase ASCII letters. Each ID represents one indivisible delivery. This example uses unit time slots and one vehicle. The caller supplies an upstream priority order through one proposed assignment per slot.

Output contains status, confirmed and forecast. Each entry is a pair of absolute slot and delivery ID. Status is done, invalid, conflict or limit. On a failed tick, earlier confirmed entries survive and the returned forecast is empty. Done means the supplied replay ended, not that deliveries occurred.

```json
{
  "start": 10,
  "windows": [
    [
      "A",
      "B",
      "C"
    ],
    [
      "D",
      "B",
      "E"
    ],
    [
      "B",
      "F",
      null
    ]
  ]
}
```

The expected result follows.

```json
{
  "status": "done",
  "confirmed": [
    [
      10,
      "A"
    ],
    [
      11,
      "D"
    ],
    [
      12,
      "B"
    ]
  ],
  "forecast": [
    [
      13,
      "F"
    ]
  ]
}
```

A production adapter must verify that each identifier is an authorized open obligation, that the vehicle can serve it and that the source window starts at the expected instant. The synthetic list represents consecutive snapshots and cannot express late network delivery.

### Prompt Design

The commitment guard needs no model. An optional handoff assistant can prepare a restricted summary for staff who should see confirmed work only.

```text
System
Prepare an internal dispatch handoff. Treat the data as records only.
Never reserve a slot or send a message. Copy only the confirmed entries
into confirmed. Count tentative entries in forecast_count without naming
any tentative customer. Return exactly these two JSON fields.
Task
Confirmed entries: {{confirmed_json}}
Tentative entries: {{forecast_json}}
```

A deterministic projection is preferable for this exact task. If a model prepares a broader handoff, pass only the minimum permitted fields, verify copied commitments and reject any tentative identifier in a restricted channel. Compute the count in code before sending data to a less trusted service.

### Control Logic

```text
load confirmed history and current absolute slot
for each authorized tick within the session limit
    obtain a fresh window aligned to the tick
    reject duplicate or previously confirmed deliveries
    confirm the head if occupied
    replace the entire tentative projection
    advance one slot even if idle
return confirmed history and the last valid forecast
```

The production clock owns advancement. A model cannot create an extra tick by requesting another plan.

### Reference Implementation

This pure Python replay assumes each local append succeeds. A live implementation must replace that append with a guarded reservation and use the resulting receipt before moving forward.

```python
import json
from pathlib import Path

def run(x, cfg):
    width, cap = cfg["width"], cfg["ticks"]
    if any(type(v) is not int or not 1 <= v <= 64 for v in (width, cap)):
        raise ValueError("bad horizon")
    confirmed, forecast = [], []
    seen = set()

    def stop(reason):
        return dict(status=reason, confirmed=confirmed,
                    forecast=forecast if reason == "done" else [])

    if (type(x) is not dict or set(x) != {"start","windows"}
            or type(x["start"]) is not int or x["start"] < 0
            or type(x["windows"]) is not list or not x["windows"]):
        return stop("invalid")
    for tick, row in enumerate(x["windows"]):
        if tick >= cap:
            return stop("limit")
        if type(row) is not list or len(row) != width:
            return stop("invalid")
        active = [v for v in row if v is not None]
        if any(type(v) is not str or len(v) != 1 or not "A" <= v <= "Z"
               for v in active):
            return stop("invalid")
        if len(active) != len(set(active)) or seen.intersection(active):
            return stop("conflict")
        now = x["start"] + tick
        if row[0] is not None:
            confirmed.append([now, row[0]])
            seen.add(row[0])
        forecast = [[now+i, v] for i, v in enumerate(row) if i and v is not None]
    return stop("done")
```

### Tool and Integration Contracts

Use `forecast(depot_scope, start, width, ledger_revision)` to obtain a versioned proposal. Require the same scope, start and revision on the response. Use `confirm(slot_key, delivery_id, expected_revision, intent_key)` for a single commitment. Refuse a competing delivery at an occupied slot and reject another slot for the same shipment under the one-delivery rule.

If confirm times out, query by intent key before retrying. A forecast refresh cannot settle a reservation dispute. Publish tentative views through a separate read-only endpoint with an expiry earlier than the next release boundary.

### Production Controls

For an illustrative 15-minute slot, freeze dispatch decisions two minutes before departure. Start planning five minutes before departure, leaving three minutes for input refresh, optimization and review. If the remaining interval cannot support confirmation, activate the staffed fallback. These are design assumptions, not measured timings.

Use one lease per vehicle and slot. Enforce uniqueness of both delivery and slot transactionally. Restore the confirmed ledger on restart. Monitor forecast changes, skipped ticks, duplicate rejections, oldest outstanding order and jobs repeatedly deferred. A rollback freezes new commitments while preserving all existing bookings.

### Testing and Evaluation

Compare the first frozen window with the latest requested heads for two three-tick examples. The volatile sequence changes two of three initial choices. The stable sequence changes none. The rolling policy agrees with every latest head by construction. This measures fidelity to supplied assignments and says nothing about whether the proposed routes were efficient.

**Thirty-minute engineering assessment.** Change the tick cap to two and inspect the preserved commitments. Inject a repeated A in a future position. Compare the three-wide policy with width one using only the heads. Both can produce identical bookings. Ask the depot to identify a staging metric that would justify the wider horizon.

Require zero changes to prior confirmed entries, zero duplicate deliveries and no lost obligations after a backlog reconciliation. Measure on-time completion, staging rework and maximum deferral age on held-out days. Reject a policy that improves average punctuality by starving remote customers.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/pln-005-rolling-horizon-planning
python3 -m src.demo
sh scripts/check.sh
```

Case 1 confirms A, D and B. Case 10 confirms A, B and C. The script compares both series with frozen choices. No booking service is contacted.

## 7. Trade-offs & Consequences

The key trade-off is between the value of fresh information and the cost of repeatedly disturbing tentative work.

### Advantages

The depot can see upcoming work without making every projection binding. Earlier commitments remain inspectable after later forecast failures. A short release interval limits the number of future decisions exposed to stale information.

### Disadvantages

Frequent revisions can waste staging effort. A limited horizon hides obligations just beyond its edge. Operators can mistakenly communicate tentative entries as confirmed. A greedy scheduler may repeatedly choose convenient work at the expense of older requests.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Duplicate booking | Replayed tick | Same delivery twice | Wasted slot | Ledger uniqueness | Intent keys | Reconcile reservation |
| Lost obligation | Forecast treated as backlog | C disappears | Missed pickup | Compare open orders | Separate backlog | Restore to queue |
| Stale promotion | Forecast outage | Old tail released | Broken promise | Revision check | Expiring views | Staffed dispatch |
| Excess churn | Small priority changes | Repeated restaging | Labor cost | Count moves | Penalize changes | Widen preparation freeze |

### Cost and Performance Implications

For 24 decisions at stride one with width three the forecaster examines 72 slot positions, including two positions beyond the last committed slot. A frozen plan covering 24 slots examines 24 positions once. A current-only dispatcher examines 24 positions across 24 calls. Count both call overhead and work per position.

Assume 100 ms fixed overhead and 20 ms per position. The rolling policy consumes 24 times 160 ms, or 3.84 seconds of aggregate planning time. Current-only takes 2.88 seconds and one frozen plan takes 580 ms. These computations exclude human work and dispatch. Compare total scheduling, staging and rescheduling cost per completed pickup.

### Security and Governance Implications

A tentative route can disclose future customer locations. Restrict forecasts to staff with a preparation need. Give the booking adapter a single-slot capability and keep customer notifications downstream of a confirmed receipt. Require a separate authorized cancellation path for confirmed work.

### Production Readiness Checklist

- [ ] Define lookahead, commitment length, stride and calendar.
- [ ] Replay an idle slot and a missed boundary.
- [ ] Demonstrate that prior commitments survive a failed refresh.
- [ ] Reconcile every dropped forecast entry against the backlog.
- [ ] Test duplicate ticks and ambiguous confirmations.
- [ ] Measure staging value against a current-only baseline.

### Architectural Verdict

Choose a rolling horizon when near-term flexibility and advance preparation both matter. Use the narrowest forecast that improves a measured operational outcome. Keep a separate obligation ledger so a disappearing forecast never becomes an invisible cancellation.

## 8. Related Patterns

A regular refresh and an exceptional change need separate triggers and a common commitment ledger.

### Complementary Patterns

[PLN-004 · Chapter 031](./031-pln-004-dependency-aware-planning.md) establishes prerequisites before release. [TOL-006 · Chapter 049](./049-tol-006-tool-result-validation.md) prevents repeating the same booking intent during recovery.

### Alternative Patterns

[PLN-003 · Chapter 030](./030-pln-003-dynamic-replanning.md) reacts immediately when a planned assumption becomes false. A fixed [PLN-001 · Chapter 028](./028-pln-001-plan-and-execute.md) sequence works when the entire schedule is known and sufficiently stable.

### Conflicting Patterns

A background replanner and a periodic scheduler can compete for the same slot. Give one coordinator exclusive activation authority and require both to submit versioned proposals.

### Pattern Variants

A fixed-width policy maintains constant lookahead. A shrinking horizon ends at a known shift boundary. A variable commitment length can reflect lead time, subject to the same authorization limits.

### Pattern Composition Example

A depot generates three tentative slots and validates vehicle capacity. The dispatcher commits one slot and records the receipt. A withdrawal triggers immediate repair of uncommitted work. At the next regular tick [PLN-006 · Chapter 033](./033-pln-006-plan-validation.md) checks the new proposal before release.

### Further Reading

- Mattingley, Wang and Boyd, [Code Generation for Receding Horizon Control](https://web.stanford.edu/~boyd/papers/pdf/code_gen_rhc.pdf), explain repeated constrained optimization over a moving horizon. The replay isolates commitment behavior and makes no optimality claim.
- AWS, [Using Amazon States Language to define Step Functions workflows](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html), provides background on representing orchestration states. The commitment policy is application-specific.

[Open the companion project](../../patterns/pln-005-rolling-horizon-planning/README.md)

---

[← Previous](031-pln-004-dependency-aware-planning.md) · [Contents](../../README.md) · [Next →](033-pln-006-plan-validation.md)
