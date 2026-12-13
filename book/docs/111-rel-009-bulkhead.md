---
id: rel-009-bulkhead
title: "REL-009 · Bulkhead"
sidebar_label: "111 · Bulkhead"
sidebar_position: 111
description: "Partition capacity so a failing workload cannot exhaust all workers."
---

# Chapter 111 · REL-009 · Bulkhead

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-009 |
| Name | Bulkhead |
| Alternative names | Resource pool isolation, partitioned capacity |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Concurrency isolation, workload protection |
| Technical lineage | Partitioned resource pools in distributed systems |
| Maturity | Established |
| Implementation complexity | Medium for fixed pools, high across shared downstream quotas |
| Architecture layer | Runtime scheduler, client pools and service infrastructure |
| Supported autonomy | A0 through A3 with unchanged application permissions |
| Typical latency impact | Protects one workload's wait time at the expense of another's flexibility |
| Typical cost impact | Reserved capacity, possible idle slots and additional monitoring |

**Five-minute assessment.** Start a backlog recovery and ask a supplier to open a case while every recovery worker is waiting on a slow dependency. Which worker can still serve that supplier? Follow the request to its connection pool and provider quota. Splitting workers helps only if the protected path can still reach the resources it needs.

## 2. Intent (The "Why")

Partition a scarce resource so that one class of work cannot consume every unit needed by another. Make the reserved capacity and the behavior at saturation explicit.

A well-behaved agent can obey its own deadlines and still contribute to a fleet-wide outage. Hundreds of independent jobs can collectively occupy all workers. The scheduler must enforce a boundary across requests that no individual prompt can maintain.

## 3. Motivation & Use Cases (The "When")

The procurement team begins recovering held messages from [Dead-Letter Queue](110-rel-008-dead-letter-queue.md). Repair tasks wait on a slow document service. The same workers serve interactive status reads. A small redrive batch fills every slot and the portal stops answering customers.

### Real-World Scenario

For a tabletop exercise the team has three workers. At second zero three repair tasks arrive, each occupying a worker for 60 seconds. Two live requests arrive at second one and require two seconds each. Under a shared pool the repair tasks occupy all three workers. Both live requests are deferred.

With two slots assigned to live reads and one to repair, only the first repair starts. Both live requests start at second one and finish at second three. The two remaining repairs stay with the recovery producer. The same total capacity now serves a different business priority.

The customer measures live completion within its service objective and time to clear the repair backlog. Both matter. A design that protects every interactive call by permanently starving recovery creates another incident.

### When to Use

Use separate pools when workloads have different urgency, substantially different holding times or distinct failure domains. Examples include interactive model inference versus offline evaluation, document ingestion versus search and live tool calls versus replay traffic.

### When Not to Use

Avoid rigid partitioning when all work has the same service target and a shared queue already meets it. If the actual bottleneck is one exhausted database, splitting application worker threads without reserving database access will leave both classes waiting. A bulkhead does not establish tenant data isolation.

### Preconditions and Dependencies

Measure arrivals, service times, burst duration, downstream limits and acceptable deferral for each class. Identify a trusted source of classification and a durable owner for work that cannot start. Determine who can revise allocations and how to roll back a poor split without cancelling active work.

### Simpler Alternatives

Reduce recovery concurrency at its producer when only one producer causes interference. A priority queue can help when tasks are short and slots free frequently. It cannot displace long-running work already holding all workers. Reserve capacity when a waiting priority request cannot tolerate that delay.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Evidence |
|---|---|---|
| Work classifier | Trusted origin and service class | Live or repair assignment |
| Admission controller | Per-class concurrency | Granted permit or deferral |
| Worker pool | Execution and release | Start, finish and holding time |
| Client pool | Downstream connection budget | Active and queued requests |
| Producer | Custody of deferred work | Pending item or user response |
| Service owner | Allocation and recovery targets | Separate service measures |

```mermaid
flowchart TD
  C["Trusted classifier"] --> L["Live admission"]
  C --> R["Repair admission"]
  L -->|Slot| A["Two live workers"]
  R -->|Slot| B["One repair worker"]
  L -->|Full| X["Limited response"]
  R -->|Full| Y["Remain in recovery queue"]
  A --> P["Live client capacity"]
  B --> Q["Repair client capacity"]
  P --> D["Shared dependency"]
  Q --> D
```

The two branches meet again at a shared dependency. If it has a global limit, assign compatible downstream budgets or enforce a shared limit with preserved live capacity. Separate queues alone do not guarantee progress through that last stage.

## 5. Collaboration & Execution Flow (The "How")

1. Classify each arrival from a trusted service identity and operation.
2. Determine which permits have actually been released by the arrival time.
3. Check the assigned pool without borrowing from another class.
4. Admit the request and record its ownership, or defer it without starting work.
5. Release capacity only when the worker and associated resources are available again.
6. Report accepted and deferred requests separately for each class and compare with a shared-pool replay.

### Successful Execution

The first repair occupies its single slot from zero through the instant before second 60. The other two repair requests are deferred at admission. The two live workers remain available and start a and b together at second one. The simulation records admission. Completion times follow from the supplied durations.

### Failure and Recovery Path

In the second fixture three live calls arrive with no repair traffic. The shared pool admits all three. The partitioned policy defers the third while the repair slot sits idle. This is the measurable price of a fixed reservation.

A more serious failure occurs if the live workers start but wait behind repair traffic in a shared connection pool. Instrument time spent obtaining a connection separately from execution time. Cap repair connections, preserve live access and replay the original burst before declaring the incident resolved.

### Termination Conditions

One admission attempt produces an immediate accepted or deferred decision. The lab does not silently queue or retry deferred work. A real repair producer retains custody until it can acquire a permit. Interactive requests use an approved limited response or a bounded wait that fits the remaining deadline. A timed-out caller does not free a worker that is still executing.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes mapping worker and connection limits, ten replaying the same arrivals under both policies and ten saturating the shared downstream dependency. Ask which observed metric would reveal a permit leak after cancellation.

### Implementation Strategy

Use a small event-driven simulator before changing real infrastructure. Each active task contributes a completion timestamp to a minimum heap. When another request arrives, remove all completed tasks from its pool. The two policies receive identical ordered input and the same total number of slots.

### State Model

Each arrival carries a nonnegative start time, unique work ID, registered class and positive duration in seconds. Configuration maps class names to positive integer capacities. The simulator maintains one completion heap per class or a single heap in the baseline.

In production persist permit ownership, job identity and lease generation for distributed workers. Distinguish a worker's actual termination from expiry of the client's response deadline. A replacement worker should not begin using a scarce external resource until ownership is safe to transfer.

### Input and Output Contracts

```json
[[0,"r1","repair",60],[0,"r2","repair",60],[0,"r3","repair",60],[1,"a","live",2],[1,"b","live",2]]
```

```json
{"shared":{"accepted":["r1","r2","r3"],"deferred":["a","b"]},"split":{"accepted":["r1","a","b"],"deferred":["r2","r3"]}}
```

Equal-time arrivals use input order. A task ending at time ten releases its slot before another task arriving at ten. Reject duplicate work IDs, unknown classes, backward time and nonpositive durations. A production ingress may deduplicate transport redelivery before reaching this interface.

### Prompt Design

```text
System: Explain the scheduler's disposition for the submitted request.
Task: Use only the supplied outcome. If work is deferred, distinguish
a confirmed queued item from a request that could not start.
Include a receipt only when supplied. Never request a higher priority,
change the workload class or promise a start time.
Outcome: {{admission_and_receipt}}
```

The assistant can explain what happened after admission. It cannot award itself a live slot. The server classifies replay traffic from the recovery service even when the original message came from a customer.

### Control Logic

```text
For each arrival in time order choose its authorized pool
Release completed permits in that pool
If capacity remains admit and register the simulated finish time
Otherwise defer without consuming another pool's slots
Compare decisions against a shared pool of equal size
```

This is strict partitioning. A borrowing variant needs an explicit rule about how and when borrowed capacity becomes available again.

### Reference Implementation

```python
def run(events, cfg, shared):
    caps = cfg["slots"]
    pools = {"all":[]} if shared else {k:[] for k in caps}
    accepted, deferred = [], []
    seen = set()
    last = 0
    for at, key, lane, duration in events:
        if lane not in caps or type(key) is not str or not key or key in seen:
            raise ValueError("invalid work")
        if type(at) is not int or at < last or type(duration) is not int or duration <= 0:
            raise ValueError("bad clock")
        last = at
        seen.add(key)
        pool = pools["all" if shared else lane]
        capacity = sum(caps.values()) if shared else caps[lane]
        while pool and pool[0] <= at:
            heapq.heappop(pool)
        if len(pool) >= capacity:
            deferred.append(key)
        else:
            heapq.heappush(pool, at+duration)
            accepted.append(key)
    return dict(accepted=accepted,deferred=deferred)
```

The function removes expired entries lazily when the relevant pool is visited. It returns decisions rather than a draining schedule. To estimate backlog clearance, feed deferred items back through a separate producer with an explicit pacing policy.

### Tool and Integration Contracts

Expose `acquire(class_id, job_id, deadline)` and `release(permit_id, generation)` to authenticated workers. Use atomic acquisition and idempotent release. A failed acquisition must not remove a message from durable custody. On a lost release response, resolve the permit record before attempting to free capacity again.

On AWS, separate Lambda functions with reserved concurrency can help partition execution capacity. Review workload limits and the effect on other functions before allocating reservations. Lambda concurrency alone does not reserve downstream database connections or model inference quotas. The simulator creates no AWS resources.

### Production Controls

Observe occupancy, admission delay, deferrals, cancellations, oldest queued job and actual permit release by class. Alert when live performance degrades while live workers appear idle. That combination suggests an unmeasured shared bottleneck. Apply allocation changes gradually, draining excess workers instead of terminating active mutations.

### Testing and Evaluation

Five scenarios demonstrate saturated repairs, stranded capacity, exact release time, mixed arrivals and a long-running repair. The matrix enumerates 256 ordered sequences of eight simultaneous class assignments. Each pool must admit the smaller of its capacity and its own arrival count. Every request must appear exactly once in the decision lists.

Compare shared and split configurations under sustained representative load. Inject a slow recovery backend and verify that the live completion objective remains satisfied while recovery still makes measurable progress. Include worker termination, connection exhaustion and duplicate release events in integration testing. The serial simulator cannot establish real distributed exclusion.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-009-bulkhead
sh verify.sh
python3 main.py
```

Inspect the first two reports together. The split protects a and b in the first but defers c in the second. In a temporary configuration change live to one and repair to two. Observe which request loses its protected slot. Restore the original before verification.

## 7. Trade-offs & Consequences

A bulkhead exchanges flexibility for predictable access to a limited resource. The right split depends on which failures the customer can tolerate and how long each class can wait.

### Advantages

- Slow recovery tasks cannot occupy every live worker.
- Per-class occupancy makes overload attribution easier.
- Capacity changes can target the affected workload.

### Disadvantages

Idle capacity may coexist with rejected work. Additional pools require lifecycle management. An incorrect class assignment can transfer an incident into the protected path.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| Recovery claims live priority | Unexpected producer identity | Derive class at ingress |
| Shared database pool saturates | Workers wait on connections | Partition client capacity |
| Leaked permit | Occupancy persists after termination | Reconcile ownership |
| Recovery starvation | Oldest held item grows | Restore minimum recovery capacity |
| Too much reserved capacity | Idle slots alongside deferrals | Rebalance under measured load |

### Cost and Performance Implications

At an arrival rate of 30 live requests per second and a mean holding time of 0.2 seconds, steady-state mean occupancy is about six workers. Six slots provide no allowance for variability. Measure bursts and tail durations before sizing the pool. One repair worker holding each job for 60 seconds processes at most 60 jobs an hour without overhead. A 900-item backlog would require at least 15 hours at that rate.

### Security and Governance Implications

Bind class assignment to authenticated producer and operation. Prevent a tenant from escaping its limits by labeling a batch as interactive. Keep worker identity, data access and network permissions independently scoped. A concurrency allocation controls resource use and cannot replace authorization.

### Production Readiness Checklist

- [ ] Trace isolation through workers, connections and provider limits.
- [ ] Compare both workload classes under the same arrival trace.
- [ ] Demonstrate resource release after cancellation.
- [ ] Verify durable ownership of every deferred job.
- [ ] Define minimum recovery progress and an allocation rollback procedure.

### Architectural Verdict

Partition the resource that actually fails under load. Start with a simple fixed split if predictable protection matters more than maximum utilization. Require evidence before enabling borrowing.

## 8. Related Patterns

Capacity isolation decides who can use a slot. The treatment of excess demand remains a separate decision.

### Complementary Patterns

[Dead-Letter Queue](110-rel-008-dead-letter-queue.md) retains failed work. [Circuit Breaker](105-rel-003-circuit-breaker.md) stops unnecessary calls to a failing dependency. Chapter 112 coordinates admission with producers.

### Alternative Patterns

A priority queue can order waiting work. A rate limiter constrains arrivals per interval. Neither automatically guarantees immediate access when long-lived tasks occupy all slots.

### Conflicting Patterns

Unrestricted borrowing defeats the reservation during a surge. An unbounded queue can preserve apparent acceptance while making customer wait time unusable.

### Pattern Variants

Partition by dependency when failures cluster by backend. Partition by tenant when one account can dominate demand. A hybrid reserves minimum capacity and lends the remainder under bounded, revocable leases.

### Pattern Composition Example

Keep live status reads separate from amendment recovery. When the repair slot fills, tell the redrive producer to stop offering new items until capacity returns. Chapter 112 implements that feedback path.

### Further Reading

- [Microsoft Azure Architecture Center, Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) describes isolation of pools and dependencies.
- [AWS Lambda, Configuring reserved concurrency](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html) documents function-level concurrency reservations. The three-slot example is an offline scheduling model.

[Open the companion project](../../patterns/rel-009-bulkhead/README.md)

---

[← Previous](110-rel-008-dead-letter-queue.md) · [Contents](../../README.md) · [Next →](112-rel-010-backpressure.md)
