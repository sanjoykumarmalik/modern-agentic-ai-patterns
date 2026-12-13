---
id: rel-010-backpressure
title: "REL-010 · Backpressure"
sidebar_label: "112 · Backpressure"
sidebar_position: 112
description: "Signal producers to slow or defer work as downstream capacity falls."
---

# Chapter 112 · REL-010 · Backpressure

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-010 |
| Name | Backpressure |
| Alternative names | Demand signaling, credit-based flow control |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Bounded buffering, producer coordination |
| Technical lineage | Flow control across asynchronous processing boundaries |
| Maturity | Practiced |
| Implementation complexity | Medium for one producer, high across independent publishers |
| Architecture layer | Admission, queue consumer and stream transport |
| Supported autonomy | A0 through A3 without changing the permitted action |
| Typical latency impact | Longer waits upstream in exchange for bounded local occupancy |
| Typical cost impact | Reduced wasted work and additional upstream storage |

**Five-minute assessment.** Stop the consumer and watch the producer for one minute. Count how many additional jobs it takes into memory, how many remain safely upstream and how many disappear. A dashboard warning that the queue is full becomes useful only when a producer changes its behavior.

## 2. Intent (The "Why")

Communicate downstream capacity to the source of work so it slows, pauses or defers new deliveries before exhausting the receiver. Keep responsibility for every deferred item explicit.

A planner can produce work faster than a tool can complete it. Adding more buffering delays the moment the difference becomes visible. Backpressure closes the feedback path so the next admission depends on what the downstream system can actually accept.

## 3. Motivation & Use Cases (The "When")

After [Bulkhead](111-rel-009-bulkhead.md) separates live and repair workers, the portal remains responsive during recovery. The redrive process still fetches thousands of held amendments into a small consumer. Some are waiting in memory when the process restarts. Operations cannot tell which records were safely handed over.

### Real-World Scenario

The team changes the recovery consumer to pull only against available capacity. A small simulation uses a high watermark of four waiting jobs and a low watermark of one. When four slots are occupied the consumer pauses intake. It does not resume after freeing just one slot. It waits until occupancy falls to one or zero.

Seven jobs arrive. The consumer pulls four and leaves three in durable custody. One job completes on the next tick. Three remain locally, so intake stays paused. Two more complete on the third tick. Occupancy reaches one and the producer may send the remaining three. The buffer returns to four. A final tick processes all four.

The business measures time to clear confirmed recovery work, outstanding item age and missing or duplicate tasks. A near-empty local queue is meaningless if work is accumulating unnoticed at the source.

### When to Use

Use backpressure when the producer can observe and honor demand, the receiving stage has bounded capacity and delayed processing is acceptable. It fits message redrive, document ingestion, model evaluation batches and streaming consumers with variable service rates.

### When Not to Use

Do not rely on downstream signals that the producer ignores. An external sender that cannot pause needs an ingress limit and an explicit refusal or a durable intake agreement. Do not promise that delaying work will solve sustained demand above capacity. The excess must eventually be processed, shed under policy or redirected.

### Preconditions and Dependencies

Identify custody at each handoff, how a producer learns about available capacity and what happens when signaling fails. Measure the cost of a queued item in memory and downstream commitments. Define thresholds, maximum age, expiry policy and fairness across producers. Reserve capacity for control signals even when the work queue is full.

### Simpler Alternatives

A synchronous request naturally slows a caller that waits for completion before submitting another. A fixed rate limit may suffice under stable capacity. A bounded local queue that blocks its producer can provide basic flow control without a custom protocol. Use explicit credits when work crosses process boundaries or several producers compete.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Observable state |
|---|---|---|
| Upstream source | Unaccepted items | Durable backlog and age |
| Flow controller | Demand signal | Available credits and pause state |
| Receiver | Bounded local storage | Current occupancy |
| Worker | Completed processing | Completion receipt |
| Reconciler | Ownership across interruption | Delivery IDs and pending handoffs |
| Operations lead | Overload response | Sustained growth and recovery time |

```mermaid
flowchart TD
  S["Durable upstream source"] -->|Granted quantity| B["Bounded receiver"]
  B --> W["Worker"]
  W -->|Completion| C["Capacity controller"]
  B -->|Occupancy| C
  C -->|Pause or grant credit| S
  S --> A["Backlog age monitor"]
  A --> O["Overload response"]
```

The feedback arrow is as important as the work path. The source must honor the granted quantity. The receiver should not acknowledge an item merely because a credit was offered. Customer work remains recoverable until the agreed acceptance boundary is crossed.

## 5. Collaboration & Execution Flow (The "How")

1. Add new eligible items to the upstream backlog.
2. Apply available service capacity to items already in the receiver.
3. If paused, resume only when the remaining buffer reaches the low watermark.
4. Grant zero while paused. Otherwise grant at most the difference between the high watermark and occupancy.
5. Pull no more than the granted amount and the number of available items.
6. Pause again if the buffer reaches the high watermark. Record upstream, buffered and completed counts.

### Successful Execution

The first scenario admits four, zero, three and zero jobs across four ticks. Seven eventually complete. At the third tick a resume and another pause occur within the same interval. The end-of-tick signal says pause. The nonzero pull reveals that the controller briefly resumed. Monitoring only the final signal would hide this useful progress.

### Failure and Recovery Path

A downstream outage leaves four local jobs stalled. Five more arrive upstream, then two more. Intake remains paused and upstream backlog grows to seven. The process has bounded local memory while the customer still faces a worsening delay. Alert the recovery owner, reduce new intake where permitted and estimate time to drain after restoration.

If a grant is retransmitted and treated as new, two producers can consume the same capacity. Use a grant identity and consume its balance atomically. Expire unused credits carefully. Confirm whether work was already in transit before allocating the same slots again.

### Termination Conditions

One tick ends after a bounded pull. The exercise stops at the end of the supplied trace and reports any remaining work. A recovery run is complete only when the source, buffer and in-flight set are empty and completion receipts reconcile. During a prolonged outage stop pulling and leave work in durable custody.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes tracing one message through the handoff, ten freezing the worker and ten letting it resume slowly. Ask who can reconstruct the counts after a process crash and how the oldest pending item is identified.

### Implementation Strategy

Model the control loop with discrete ticks before choosing a transport. The sample serves existing jobs before admitting new ones. New arrivals cannot complete in the same tick. This convention makes the difference between demand and service explicit. The local buffer and upstream counts are simulated integers, without a durable broker.

A high watermark protects the receiver. A lower resume point introduces hysteresis, which reduces rapid switching near a single threshold. Wider spacing may leave capacity unused longer. Tune both thresholds against measured holding times.

### State Model

State includes upstream item count, local occupancy, completed count and a pause flag. Each input pair provides new arrivals and potential completions for that interval. Through any tick, cumulative arrivals must equal upstream plus buffered plus completed jobs in this simplified model.

A production implementation adds in-flight reservations, rejected work and durable completion IDs. Include those states when reconciling counts. Use byte or token credits when job sizes vary enough that item count is a poor predictor of memory.

### Input and Output Contracts

```json
[[7,0],[0,1],[0,2],[0,4]]
```

```json
{"trace":[[4,4,3,"pause"],[0,3,3,"pause"],[3,4,0,"pause"],[0,0,0,"ready"]],"completed":7}
```

Each trace row contains pulled count, final local occupancy, upstream backlog and next signal. Input quantities must be nonnegative integers. Configuration uses integer watermarks with zero or greater for the low value and a strictly larger high value.

### Prompt Design

```text
System: Report recovery progress from verified queue measurements.
Task: State how many jobs are complete, waiting upstream and buffered.
If paused, say that intake is temporarily paused. Do not imply that
waiting jobs have completed or promise a completion time. Do not ask
for additional batches or alter the consumer's limits.
Snapshot: {{verified_counts}}
```

The prompt is optional. It translates a verified snapshot into an operator update. The controller, outside the model, grants capacity and determines when work can resume.

### Control Logic

```text
Add arrivals to upstream custody
Serve up to the available capacity from the existing buffer
Resume paused intake only at or below the low watermark
Offer free slots as credits unless still paused
Transfer the smaller of credits and outstanding demand
Pause at the high watermark and record the resulting state
```

Never add credit based solely on requested work. Only measured capacity release should permit further intake.

### Reference Implementation

```python
def replay(ticks, cfg):
    low, high = cfg["low"], cfg["high"]
    if not 0 <= low < high:
        raise ValueError("invalid thresholds")
    upstream = buffer = done = 0
    paused = False
    trace = []
    for arrivals, capacity in ticks:
        if any(type(x) is not int or x < 0 for x in (arrivals,capacity)):
            raise ValueError("invalid counts")
        upstream += arrivals
        served = min(buffer,capacity)
        buffer -= served
        done += served
        if paused and buffer <= low:
            paused = False
        credit = 0 if paused else high-buffer
        pulled = min(upstream,credit)
        upstream -= pulled
        buffer += pulled
        if buffer == high:
            paused = True
        trace.append([pulled,buffer,upstream,"pause" if paused else "ready"])
    return dict(trace=trace,completed=done)
```

The companion assumes one producer and immediate transfers. A delayed transport must account for outstanding credit as well as buffered items. Otherwise the next grant can overbook slots while earlier items are still moving.

### Tool and Integration Contracts

Define `grant(receiver, epoch, grant_id, quantity, expiry)` and `accept(grant_id, item_id)` for a distributed controller. Authenticate the receiver and producer. Reject stale epochs, negative quantities and attempts to consume a grant twice. Acknowledge custody only after durable acceptance.

For a pull consumer, request no more than the available allowance. On a receive timeout reconcile any pending delivery before replacing its grant. Use a bounded wait for capacity updates and a health check when the feedback stream goes quiet. Silence does not grant permission to resume at full speed.

### Production Controls

Measure both queue depths, age of oldest outstanding item, granted versus consumed credits, throughput and time paused. Protect control-plane capacity from worker exhaustion. Set a maximum upstream age and a named response for sustained overload. Partition demand by business class where one producer could otherwise consume every credit.

### Testing and Evaluation

Six traces exercise a burst, an outage, light traffic, delayed resumption, idle capacity and a full drain. The exhaustive test uses nine arrival and capacity combinations per tick over four ticks, giving 6,561 histories. It checks conservation, local capacity and suppression of pulls while a paused queue stays above its low watermark.

Compare immediate unlimited fetching with the bounded policy on identical bursts. Measure peak memory, duplicate delivery, completion delay and backlog age. Before production inject a delayed grant, a consumer crash and two producers racing for the same slots. Require no unowned items and no capacity overshoot in the integrated system.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-010-backpressure
sh verify.sh
python3 main.py
```

The first trace completes seven jobs. The second completes none and leaves four in the receiver and seven upstream. Change the low watermark to three in a disposable configuration. The first trace now pulls another item as soon as one slot becomes free. Compare the grant frequency before restoring the fixture.

## 7. Trade-offs & Consequences

Backpressure moves waiting to a place designed to hold work. It cannot remove the underlying difference between incoming demand and sustainable throughput.

### Advantages

- Receiver occupancy stays within a declared limit.
- Slower downstream processing automatically reduces fetching.
- Explicit custody allows the team to distinguish deferred work from lost work.

### Disadvantages

Users may wait longer upstream. Wide thresholds can underutilize workers. Multiple producers and delayed acknowledgements complicate available-credit calculation. A source can also reach its own storage or retention limit.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| Producer ignores pause | Deliveries exceed grants | Reject excess and isolate sender |
| Lost resume message | Empty buffer with upstream demand | Refresh demand under a new verified epoch |
| Duplicate credit | Outstanding plus buffered exceeds cap | Reconcile grant ledger |
| Permanent overload | Oldest item age rises continuously | Add capacity or reduce intake |
| Job sizes vary widely | Memory high despite few items | Add byte-based admission |

### Cost and Performance Implications

At 120 arrivals and 90 completions per second, backlog grows by 30 per second. A ten-minute surge creates 18,000 waiting items. If arrivals then fall to 60 while completion capacity remains 90, spare throughput drains those items in another ten minutes. The local buffer can remain stable throughout. Size upstream retention and communicate delay using the full workload.

### Security and Governance Implications

Bind credits to authenticated workload identities and avoid exposing one tenant's backlog to another. Prevent clients from declaring their own capacity or priority. Protect stored payloads during extended waits. Revalidate time-sensitive permissions before delayed execution because authorization may have changed since intake.

### Production Readiness Checklist

- [ ] Reconcile upstream, buffered, in-flight and completed work.
- [ ] Demonstrate that a stopped consumer stops new pulls.
- [ ] Exercise duplicate grants and stale acknowledgements.
- [ ] Monitor upstream age alongside receiver occupancy.
- [ ] Define a response when demand permanently exceeds capacity.

### Architectural Verdict

Use backpressure when the producer can honor a meaningful demand signal and deferred work has a durable home. Combine it with explicit overload handling. A stable receiver alongside an indefinitely growing source backlog is an incomplete operational result.

## 8. Related Patterns

The reliability family ends at a boundary where delayed work must be reconsidered before dispatch. A capacity grant answers whether work fits. Authorization still determines whether it may proceed.

### Complementary Patterns

[Bulkhead](111-rel-009-bulkhead.md) assigns independent pools. [Execution Budget](109-rel-007-execution-budget.md) controls resources per run. [Dead-Letter Queue](110-rel-008-dead-letter-queue.md) retains failed work requiring investigation.

### Alternative Patterns

A rate limit is simpler for a stable published throughput ceiling. A direct refusal is appropriate when no durable acceptance exists. A circuit breaker handles a dependency with persistent faults.

### Conflicting Patterns

An automatic retry loop that ignores the receiver's pause signal multiplies excess demand. An unbounded local prefetch queue defeats the intended limit.

### Pattern Variants

A pull-based receiver requests work on demand. A credit protocol supports asynchronous delivery with explicit allowances. A high and low watermark controller reduces frequent pause and resume transitions.

### Pattern Composition Example

The repair consumer requests only free capacity, confirms custody and verifies each amendment's current permissions before committing a change. Chapter 113 moves that final policy decision to the point of execution.

### Further Reading

- [Reactive Streams](https://www.reactive-streams.org/) describes asynchronous stream processing with nonblocking backpressure and bounded buffering.
- [Python asyncio queues](https://docs.python.org/3/library/asyncio-queue.html) documents bounded queue behavior. The two-watermark controller in this chapter is a separate simulation.

[Open the companion project](../../patterns/rel-010-backpressure/README.md)

---

[← Previous](111-rel-009-bulkhead.md) · [Contents](../../README.md) · [Next →](113-sec-001-policy-enforced-execution.md)
