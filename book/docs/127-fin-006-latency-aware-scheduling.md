---
id: fin-006-latency-aware-scheduling
title: "FIN-006 · Latency-Aware Scheduling"
sidebar_label: "127 · Latency-Aware Scheduling"
sidebar_position: 127
description: "Schedule or omit optional work according to remaining time and critical path."
---

# Chapter 127 · FIN-006 · Latency-Aware Scheduling

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-006 |
| Name | Latency-Aware Scheduling |
| Alternative names | Deadline-aware scheduling, optional work admission |
| Primary type | D · Editorial synthesis |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Critical-path scheduling and graceful degradation |
| Technical lineage | Deadline propagation, bounded concurrency and optional computation |
| Maturity | Proposed |
| Implementation complexity | Medium for independent reads, high across heterogeneous queues |
| Architecture layer | Orchestrator and model gateway |
| Supported autonomy | A0 status response here, A1–A3 with all required gates preserved |
| Typical latency impact | Lower delay under pressure when optional work can be omitted |
| Typical cost impact | Conditional on parallel calls, cancellations and avoided work |

**Ask what the user can safely receive without the slowest dependency.** If a valid core response exists, write its acceptance criteria before calling any branch optional.

## 2. Intent (The "Why")

Use the time still available and the longest required sequence of work to choose what to start. Preserve time for mandatory checks and delivery even when enrichment would make the response more useful.

Asking a model to answer quickly cannot reclaim queue time or prevent a slow dependency from delaying the final response. A scheduler can withhold discretionary work. It cannot guarantee that an estimate will match the next call's actual duration.

## 3. Motivation & Use Cases (The "When")

A contact-center agent needs the current delivery status while a customer waits. A summary of previous interactions would help, but the agent can continue with a verified shipment status alone.

### Real-World Scenario

The original service waits for a shipment lookup and a history summary, then verifies the response against the customer account. A slow history service delays the entire screen. Staff refresh, creating duplicate requests and making the queue longer.

The team agrees that status, ownership validation and a visible freshness indicator form the minimum answer. History is optional. An unavailable status must produce an explicit deferred outcome. Measure timely valid status responses, useful history coverage, abandoned requests and work that continues after the caller leaves.

### When to Use

Use scheduling when work has a meaningful deadline, independent branches have different value and the application can deliver an honest partial result. It is particularly useful for mixed interactive and background traffic sharing a scarce worker pool.

### When Not to Use

Avoid treating required evidence, permission checks, clinical or business reviews, and delivery confirmation as discretionary. If every branch is compulsory and the deadline is consistently infeasible, offer an asynchronous workflow or renegotiate the interaction contract.

### Preconditions and Dependencies

Obtain a dependency graph, measured queue and service times, a parent deadline, a way to reserve workers and a documented core response. Define who owns cancellation and what to do with a late result. Confirm the optional branch can run independently under the same access scope.

### Simpler Alternatives

Start with the verified status endpoint alone. Let staff request history on demand. If history is rarely used, this two-step interface can outperform speculative parallel execution in both cost and responsiveness.

## 4. Structure & Participants (The "Who/What")

The critical path is the longest dependency chain that must complete before delivery. Two independent reads can overlap only when both capacity and downstream permissions permit them.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Console | Establish request deadline | User action | Remaining allowance | Request ID | Abandoned work |
| Scheduler | Choose feasible mode | Time, slots, estimates | Dispatch plan | Decision record | Overcommitment |
| Capacity manager | Reserve real workers | Slot request | Lease | Available concurrency | Recalculate plan |
| Shipment adapter | Read core status | Authorized reference | Current status | Source revision | Defer answer |
| History worker | Prepare optional context | Scoped notes | Summary | Temporary result | Omit enrichment |
| Validator and responder | Check and return | Available evidence | Core or enriched reply | Final status | Withhold invalid output |

```mermaid
flowchart TD
  A["Request and deadline"] --> B["Subtract elapsed time and protected tail"]
  B --> C{"Core fits with capacity?"}
  C -->|No| D["Defer or return unavailable"]
  C -->|Yes| E{"Optional path fits?"}
  E -->|No| F["Status only"]
  E -->|Yes| G["Status and history with reserved slots"]
  G -->|History late| F
  G -->|Both ready| H["Assemble enriched response"]
  F --> I{"Validate status and ownership"}
  H --> I
  I -->|Valid and in time| J["Deliver once"]
  I -->|Invalid or late| D
  J --> K["Measure actual durations"]
  K -->|Reviewed estimates| B
```

The late-history edge retains the status already requested. It does not launch another lookup. Validation remains on every successful path. Timing observations inform later requests without changing the current deadline.

## 5. Collaboration & Execution Flow (The "How")

The laboratory uses planning durations of 400 ms for shipment status, 550 ms for history, 120 ms for validation and 80 ms for delivery. A separate 50 ms margin protects against ordinary variation.

### Successful Execution

1. The console creates a 1,000 ms allowance.
2. The gateway authenticates the request and measures elapsed time.
3. Assume 200 ms have passed before dispatch. Two slots are available.
4. The scheduler protects 250 ms for validation, delivery and margin.
5. The remaining work window is 550 ms.
6. Status and history are independent, so their parallel duration is the larger estimate, 550 ms.
7. Reserve both slots and dispatch each read once.
8. Store the status result when it arrives. Accept history only before the work cutoff.
9. Validate ownership, status freshness and any included notes.
10. If history misses its cutoff, omit it and label the omission.
11. Close the reply after one successful delivery or a terminal timeout.
12. The simulation reports `parallel`, 800 planned milliseconds including the margin and zero additional slack.

### Failure and Recovery Path

Now increase elapsed time to 201 ms. Only 549 ms remain before the protected tail. History no longer fits. The core path still needs 400 ms, leaving 149 ms of additional slack. Dispatch only the status lookup.

If the core lookup itself arrives late, do not substitute a past shipment state from the notes. Return an unavailable result where time permits. Offer a job handle only if a durable job has actually been accepted. Cancel obsolete work and count downstream calls that continue after cancellation.

### Termination Conditions

The parent deadline is fixed at ingress. A worker cannot extend it by retrying. The scheduler permits one core read and at most one enrichment. Cancel optional work at the work cutoff, terminate on user cancellation or revoked authority and withhold a response that fails final validation. The response writer prevents late workers from publishing a second answer.

## 6. Implementation & Prompt Mechanics

Work backwards from the deadline. Derive a latest finish time for reads and a latest start time for each planned branch. Apply resource constraints before assuming that independent work overlaps.

### Implementation Strategy

Use a monotonic time source for elapsed duration within a process. Across process boundaries propagate a remaining timeout through the supported protocol and deduct time already consumed. A remote service should reserve its own required tail within that allowance.

Compute the core duration separately. With two slots, the enriched duration is the maximum of the two read estimates. With one slot it is their sum. Schedule core work first in serial mode. Recheck remaining time before starting history because the first read may have taken longer than assumed. Skip optional work if a second slot reservation fails and the serial plan no longer fits.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Window:
    total_ms: int
    elapsed_ms: int
    available_slots: int
    history_permitted: bool
```

Persist the chosen mode, estimate revision, number of leased slots, observed timings and omission reason. The simulation uses a single decision snapshot. A real service must distinguish available capacity from an acquired lease and recover abandoned leases.

### Input and Output Contracts

The row contains original allowance, elapsed duration, free slots and permission to include history.

```json
[1000,200,2,true]
```

```json
{"mode":"parallel","planned_ms":800,"slack_ms":0}
```

Inputs use nonnegative integer milliseconds and slot counts plus an explicit Boolean. A depleted deadline or zero capacity produces `defer`. Planned duration includes the protected margin. Zero slack therefore means the configured margin remains, with no further time to spare.

### Prompt Design

Only the optional history worker requires a generative instruction. Use deterministic rendering for status and availability flags.

```text
System: Summarize earlier customer contacts in one sentence.
Use only the supplied notes. Do not infer current shipment status.
If no useful note is present, return NO_HISTORY.
Task: Identify the most recent unresolved customer question.
Authorized notes: {{approved_contact_notes}}
```

The prompt limits what the summary may claim. The scheduler decides whether to invoke it. Enforce the output allowance and deadline outside the model. Keep the current status visually separate from the historical summary.

### Control Logic

```pseudocode
remaining = parent allowance minus elapsed time
window = remaining minus validation, delivery and margin
if core cannot fit or no capacity then defer
compute full duration under actual concurrency
choose full work only if permitted and feasible
acquire leases and recheck the remaining window
dispatch core and optional work according to plan
at cutoff discard late enrichment and protect validation
deliver once if core is valid and time remains
```

For a larger dependency graph, calculate earliest finishes in dependency order, then include waiting introduced by shared resources. The longest path without capacity constraints is only a lower bound on the actual schedule.

### Reference Implementation

The executable selector models the initial admission decision. No worker actually sleeps, no request is sent and no measured latency is implied.

```python
def schedule(row,cfg):
    budget,elapsed,slots,optional=row
    if (any(type(x) is not int or x<0 for x in row[:3])
        or type(optional) is not bool):
        return {"mode":"invalid"}
    remaining=budget-elapsed
    tail=cfg["validate"]+cfg["return"]+cfg["margin"]
    window=remaining-tail
    base,extra=cfg["lookup"],cfg["context"]
    if not slots or base>window:
        return {"mode":"defer"}
    mode,path="core",base
    if optional:
        full=max(base,extra) if slots>=2 else base+extra
        if full<=window:
            mode,path=("parallel" if slots>=2 else "serial"),full
    return {"mode":mode,"planned_ms":path+tail,
            "slack_ms":remaining-path-tail}
```

The comparison includes exact fits. A product with strict timing requirements should choose a margin from measured tail behavior. Adding a margin does not turn a forecast into a guarantee. The caller still needs a timer and cancellation path.

### Tool and Integration Contracts

Define `lookup_status(reference, timeout_ms)` and `history(reference, timeout_ms, token_cap)` with independent access checks and a shared parent correlation ID. Only the gateway resolves customer references. Pass remaining time to downstream calls and cancel streams on disconnect. Avoid relying solely on a socket read timeout to bound an entire interaction.

Acquire leases with a bounded wait and release them in cleanup handlers. Deduplicate final publication by request ID. Late results may update aggregate timing metrics but must not replace a delivered screen or enter another caller's session.

### Production Controls

Keep optional workers in a constrained pool so history cannot starve status. Track queue wait, branch duration, validation time, cancellation delay and late completions separately. Alert when core-only service increases sharply or when a cohort rarely receives enrichment.

Use sampled end-to-end traces to tune estimates by load. Do not add independently measured percentile values and present the sum as a measured end-to-end percentile. Roll back to status only if enrichment repeatedly threatens required work. Preserve access and freshness checks during rollback.

### Testing and Evaluation

Compare always-parallel, always-core and conditional scheduling on the same arrival sequence. Measure valid replies before deadline divided by all admitted requests. Also measure coverage of useful history and compute consumed after abandonment. An immediate unavailable response must not count as a timely success.

The companion checks 7,806 combinations of remaining time, capacity and permission. It moves validation by one millisecond to verify that protected work changes the admission decision. Integration tests should delay history beyond the cutoff, cancel the parent and deny a slot after planning. Require no unvalidated replies and no duplicate delivery.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-006-latency-aware-scheduling
python3 main.py
sh verify.sh
```

The eight modes are parallel, core, core, defer, serial, core, defer and parallel. Compare the second and final rows. A single millisecond changes the choice at the optional boundary. Increase the margin in a disposable copy to see which other requests lose enrichment.

## 7. Trade-offs & Consequences

The scheduler changes which work starts. It does not make dependencies faster. Measure service quality alongside timing.

### Advantages

Preserving mandatory work protects the usefulness of partial answers. A clear admission decision avoids spending on optional work known to be infeasible. Explicit slack gives operators a way to understand changes in service quality.

### Disadvantages

Conservative estimates suppress useful context. Optimistic estimates waste work and may increase queue pressure. Parallel execution can consume two slots for one customer while another customer waits. Cancellation support varies among downstream systems.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Late validation | Tail omitted | Checks start after cutoff | Missing response | Stage timing | Reserve tail | Switch to core |
| False parallelism | Shared worker | Reads serialize | Deadline misses | Lease traces | Reserve real capacity | Recompute mode |
| Stale update | Late callback publishes | Screen changes twice | Confusing guidance | Delivery counter | Single final writer | Ignore obsolete results |
| Starved cohort | History always shed | One region lacks context | Uneven support | Cohort coverage | Protect fair capacity | Adjust resources |

### Cost and Performance Implications

The minimum feasible core plan is 650 ms. Parallel enrichment requires 800 ms and serial enrichment 1,200 ms. These thresholds include the 250 ms tail. At two slots and 900 ms remaining, parallel work fits with 100 ms slack. At one slot the same request gets core only.

Assume 1,000 requests, each with a one-unit core cost and a four-unit history cost. If all receive core and 600 receive history, spend is 3,400 units versus 5,000 for universal enrichment. Add costs from late uncancelled calls. Compare the 1,600-unit difference with any increase in repeat contacts or operator time.

### Security and Governance Implications

Permission to access the shipment does not automatically include previous interaction notes. Evaluate each source separately. A time deficit can remove optional features but cannot remove an authorization check. Keep timing telemetry free of customer content and protect cancellation signals from unrelated callers.

### Production Readiness Checklist

- [ ] Agree on a useful, explicitly labeled core response.
- [ ] Test exact fits, exhausted time and lost capacity.
- [ ] Verify mandatory checks survive degraded operation.
- [ ] Cancel a parent while both branches are running.
- [ ] Compare useful coverage and late work across customer groups.

### Architectural Verdict

Use latency-aware scheduling when useful optional work competes with a firm response objective. Keep a simple core-only path available and preserve the ability to decline when even that path cannot finish safely.

## 8. Related Patterns

The scheduler decides what to admit. Timeouts and execution controls enforce that decision.

### Complementary Patterns

REL-002 in Chapter 104 carries remaining time. EXE-008 in Chapter 086 coordinates independent branches. REL-004 in Chapter 106 defines an acceptable reduced response.

### Alternative Patterns

EXE-004 in Chapter 082 provides a durable asynchronous alternative when the task cannot fit a normal interaction. A fixed single lookup remains sufficient for a status-only console.

### Conflicting Patterns

Unbounded escalation through FIN-002 in Chapter 123 can consume time reserved for validation. Request batching under FIN-007 in Chapter 128 must count queue delay against the same parent budget.

### Pattern Variants

A static scheduler uses fixed stage estimates. A load-sensitive scheduler adjusts estimates by current queue conditions. A progressive interface can publish separate status and history updates only when its contract explicitly allows multiple revisions.

### Pattern Composition Example

For a delivery inquiry, reserve verification time, dispatch the shipment lookup, add history only when allowed and return a clearly labeled partial response on delay. Join timing and outcome records under FIN-008 in Chapter 129 to see whether faster replies actually resolve more cases.

### Further Reading

- [gRPC, Deadlines](https://grpc.io/docs/guides/deadlines/) explains deadline propagation and cancellation responsibilities.
- [Amazon Builders’ Library, Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) discusses timeout selection and retry costs. The optional-work thresholds are local teaching assumptions.

[Open the companion project](../../patterns/fin-006-latency-aware-scheduling/README.md)

---

[← Previous](126-fin-005-cost-aware-planning.md) · [Contents](../../README.md) · [Next →](128-fin-007-request-batching.md)
