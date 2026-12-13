---
id: rel-002-deadline-propagation
title: "REL-002 · Deadline Propagation"
sidebar_label: "104 · Deadline Propagation"
sidebar_position: 104
description: "Pass remaining time to downstream calls and cancel stale work."
---

# Chapter 104 · REL-002 · Deadline Propagation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-002 |
| Name | Deadline Propagation |
| Alternative names | End-to-end time budgeting, cascading deadlines |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Timeout allocation, cooperative cancellation |
| Technical lineage | Distributed request deadlines and remaining-time propagation |
| Maturity | Practiced |
| Implementation complexity | Medium for serial calls, high for fan-out and queued work |
| Architecture layer | Gateway, agent runtime and tool clients |
| Supported autonomy | A0 through A3 subject to the original operation boundary |
| Typical latency impact | Limits waiting and protects response preparation time |
| Typical cost impact | Avoids some abandoned work while increasing early exits |

**Five-minute assessment.** Ask the engineer to start a stopwatch when a supplier submits a question. After retrieval and a queue wait, pause at the instant the next tool starts. How much time does that tool believe it has? Compare its answer with the time left on the customer's stopwatch.

## 2. Intent (The "Why")

Carry a shrinking time allowance across the request path. Stop starting work that cannot fit and signal active workers when their result is no longer useful.

Each service can meet its own local timeout while the customer waits too long for the combined result. A model cannot see hidden queue delays or know when a client disconnects. A request-scoped deadline gives the runtime a common basis for admission, timeout and cancellation.

## 3. Motivation & Use Cases (The "When")

A portal answers questions about pending vendor changes. It searches the policy index, looks up a live case and composes a short reply. Each service sets a timeout based on its own historical latency. During a busy shift the browser gives up while the composition service is still generating text.

### Real-World Scenario

The service owner gives an interactive request 800 milliseconds at the gateway. The team reserves 80 milliseconds to serialize and return an answer. The remaining 720 cover queues and tool work. Search has a local cap of 350, lookup 300 and composition 400 milliseconds. The sum of the caps exceeds the available time. They are upper limits that individual services may receive when the common budget permits.

Search waits 20 and runs for 220. Lookup waits 30 and runs for 180. Composition waits another 20. At elapsed time 470, only 250 milliseconds remain for model work. Granting the configured 400 would encroach on the response reserve and exceed the end-to-end boundary.

Measure responses delivered before expiry, abandoned worker time, incomplete replies and eventual customer resolution. A quick unavailable response can meet the timing objective while failing the customer's task.

### When to Use

Use propagation when multiple calls share an interactive deadline, queue waits vary or upstream cancellation should suppress expensive downstream work. It is particularly useful where [Bounded Retry](103-rel-001-bounded-retry.md) competes with remaining response generation time.

### When Not to Use

Avoid applying the lifetime of a browser connection to a business process already accepted for durable execution. A submitted amendment may need to complete even after its owner closes the tab. Give the background operation its own explicit service objective and expose a receipt. For a single local lookup one ordinary timeout may suffice.

### Preconditions and Dependencies

Establish where the clock starts, who supplies the maximum, which stages can be skipped and how the caller observes expiry. Obtain a monotonic time source for local measurement, client adapters that honor timeouts, a cancellation path and a fallback response that fits the reserved time.

### Simpler Alternatives

Start with one gateway deadline and a single bounded downstream operation. Remove serial dependencies by precomputing stable data when possible. Introduce a propagated context when independent workers otherwise reset the clock at process boundaries.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Evidence |
|---|---|---|
| Gateway | Trusted request limit and final reserve | Admission timestamp and cutoff |
| Harness | Stage sequence and cancellation state | Remaining time before dispatch |
| Queue | Enqueue and dequeue timestamps | Wait duration and expiry |
| Client adapter | Smaller of local cap and remaining time | Actual child allowance |
| Worker | Cooperative termination and cleanup | Completion or cancellation receipt |
| Response writer | Final delivery | Time sent and response class |

```mermaid
flowchart TD
  G["Gateway deadline"] --> H["Harness"]
  H --> Q["Stage queue"]
  Q --> B["Recompute remaining time"]
  B -->|Enough| W["Bounded worker"]
  W -->|Another stage| Q
  B -->|Too little| F["Limited response"]
  W -->|Complete| R["Response writer"]
  F --> R
  C["Client cancellation"] --> H
  C --> W
```

The queue sits before the admission check because waiting consumes time. Cancellation must reach both the scheduler and active workers. The response writer owns the final reserve. No child can borrow it merely because its local timeout is longer.

## 5. Collaboration & Execution Flow (The "How")

1. Clamp the requested allowance to a trusted service maximum on admission.
2. Convert it into a local monotonic deadline and deduct the response reserve once.
3. On dequeue, measure time again. Check cancellation before launching a worker.
4. Send the smaller of the stage cap and remaining work allowance. Skip if the result falls below the minimum useful slot.
5. Observe completion, timeout or cancellation. Release resources and ignore stale results.
6. Repeat only for required remaining stages. Pass a complete or explicitly limited result to the writer when a client is still waiting.

### Successful Execution

Composition begins at 470 with 250 milliseconds available. The worker finishes in 200. Elapsed time is 670 and 130 milliseconds remain including the protected reserve. If the writer takes 55 milliseconds, the actual response finishes at 725. The lab stops at the handoff to the writer and reports 670.

### Failure and Recovery Path

A slower composition would require 280 milliseconds. The runtime stops waiting at 720 and gives the writer the remaining 80. A prepared response can state that the live answer could not be completed. It must not present an unverified case status.

If the client cancels at 255, the lookup is still queued. The harness removes it before dispatch. Cancellation at 310 occurs after lookup began at 270. The adapter signals cancellation and prevents composition. A remote worker may continue until its next cancellation check. Measure that lag separately.

### Termination Conditions

End the interactive chain on completion, cancellation, exhausted useful time or child timeout. A local cap can terminate the chain even while substantial parent time remains. The example stops on the first required stage failure. A different design can begin a cheaper fallback only after reapplying the same remaining-time test.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes reconstructing one slow trace, ten injecting delay before each child call and ten cancelling once during queueing and once during inference. Check whether the recorded end time describes the gateway stopping or the remote worker actually releasing resources.

### Implementation Strategy

Use absolute deadlines only within the clock domain that created them. Across services use transport-supported deadline propagation or a remaining-duration protocol that accounts for transit and queueing. Never compare raw monotonic timestamps from unrelated hosts. A duration copied unchanged through a queue becomes stale.

The companion uses one virtual clock for three serial workers. It models immediate cooperative cancellation and exact service timing. An integration test must measure cancellation acknowledgement, network overhead and scheduler delay independently.

### State Model

The input contains requested milliseconds, an optional cancellation instant relative to request start and three queue-duration and work-duration pairs. The configuration supplies maximum allowance, reserve, useful minimum, stage order and local caps. All timing inputs are nonnegative integer milliseconds.

The production context also includes a request ID, parent span, cancellation token and operation class. The harness computes a work cutoff once. Each stage uses that cutoff without repeatedly deducting the same response reserve.

### Input and Output Contracts

```json
[800,null,[[20,220],[30,180],[20,200]]]
```

```json
{"status":"complete","calls":[["search",20,350],["lookup",270,300],["compose",470,250]],"elapsed":670,"left":130}
```

Each call tuple records stage, dispatch time and granted allowance. Status is complete, timeout, cancelled or skip. A caller with less time than the reserve cannot be guaranteed the full reserve. The harness simply starts no work. Validate the trusted plan and positive caps at deployment.

### Prompt Design

```text
System: Compose a short supplier update from verified facts only.
Task: Use the available status and evidence timestamp. If status is
unavailable, state that the lookup did not complete. Do not infer a
decision, initiate another lookup or promise a completion time.
Evidence: {{authorized_status}}
```

This prompt applies only if composition is admitted. When the stage cannot run, use a preapproved static message. Asking a model to answer quickly cannot enforce a deadline or interrupt a blocked network call.

### Control Logic

```text
Compute the effective end and reserve response time once
For each required stage include elapsed queue time
Check cancellation and recompute remaining work time
Grant the smaller of the remaining time and stage cap
Skip unusable grants and cancel work when time runs out
Reject stale completion and return the remaining writer allowance
```

A real implementation should read the clock again after every blocking operation, including connection acquisition and retry sleeps.

### Reference Implementation

```python
def execute(row, cfg):
    budget, cancel, steps = row
    def millis(x):
        return type(x) is int and x >= 0
    if not millis(budget) or (cancel is not None and not millis(cancel)):
        raise ValueError("bad request clock")
    if type(steps) is not list or len(steps)!=len(cfg["stages"]):
        raise ValueError("bad plan")
    end = min(budget, cfg["maximum"])
    cutoff = max(0,end-cfg["reserve"])
    now = 0
    calls = []
    status = "complete"
    for name, pair in zip(cfg["stages"],steps):
        queue, work = pair
        if not millis(queue) or not millis(work):
            raise ValueError("bad duration")
        now = min(cutoff,now+queue)
        if cancel is not None and cancel <= now:
            status, now = "cancelled", cancel
            break
        allowance = min(cfg["caps"][name],cutoff-now)
        if allowance < cfg["minimum"]:
            status = "skip"
            break
        calls.append([name,now,allowance])
        now += min(work,allowance)
        if cancel is not None and cancel <= now:
            status, now = "cancelled", cancel
            break
        if work > allowance:
            status = "timeout"
            break
    return dict(status=status, calls=calls, elapsed=now, left=end-now)
```

The virtual scheduler gives cancellation precedence when cancellation and completion occur at the same instant. It accepts work finishing exactly at its allowance when no cancellation intervenes. Define these tie rules in the customer contract before testing races.

### Tool and Integration Contracts

Define `call(stage, request_id, remaining_ms, cancellation)` on each client adapter. The receiver enforces its own smaller maximum and passes a reduced allowance to descendants. Use an authenticated context and reject any attempt to increase the original deadline. Where the transport cannot carry cancellation, use bounded worker polling and suppress late results.

For mutating calls retain the original idempotency key. A timeout means the caller stopped waiting. Check the effect ledger before attempting a replay. A cancelled reservation may still need explicit reconciliation.

### Production Controls

Include DNS, connection setup, queues, inference and response serialization in the timing model. Apply bounded retries within the same work cutoff. Track remaining time at each hop, queue expiry, ignored late completions and worker time after cancellation. Test cleanup during overload. A gateway that returns promptly while workers accumulate can still exhaust capacity.

### Testing and Evaluation

The seven traces cover success, timeout, cancellation in flight, cancellation in queue, a tiny request, a local cap and exact completion. The matrix exercises 41 budgets, three queue delays, three work durations and four cancellation settings for 1,476 scenarios. It checks every granted slot against the common cutoff.

Compare independent local timeouts with the propagated policy under identical latency traces. Require no call after known cancellation and no grant extending beyond the work cutoff. Measure end-to-end delivery and worker release separately. Test a slow response writer and real network delays before promising an 800-millisecond objective.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-002-deadline-propagation
sh verify.sh
python3 main.py
```

Expect complete, timeout, cancelled, cancelled, skip, timeout and complete. In the first trace increase composition queue time from 20 to 71. The allowance becomes 199, one millisecond short of the requested 200. Restore the input after observing the timeout.

## 7. Trade-offs & Consequences

Propagation makes the opportunity cost of each stage visible. A long first stage leaves less time for the final answer even when every dependency is healthy.

### Advantages

- Child services receive a realistic upper bound.
- Stale queued work can be rejected before it consumes inference capacity.
- A reserved response path permits clear communication when required evidence is missing.

### Disadvantages

Conservative slots can reject fast work. Cancellation support differs across transports and runtimes. A fixed reserve may overprotect simple answers while leaving too little time for large responses.

### Failure Modes and Mitigations

| Failure | Signal | Recovery |
|---|---|---|
| Each hop resets the original timeout | Downstream deadline grows | Derive from remaining time |
| Queue delay disappears | Old work starts with full allowance | Recheck on dequeue |
| Writer misses deadline | Worker ends on time but delivery is late | Measure and resize reserve |
| Cancellation stops only the caller | Active worker after disconnect | Instrument acknowledgement and cleanup |
| Timed-out write later succeeds | Receipt after expiry | Reconcile the original intent |

### Cost and Performance Implications

If 2,000 abandoned requests per hour each leave 300 milliseconds of avoidable worker activity, the potential saving is 600 worker-seconds per hour. With 80 milliseconds of cancellation lag, the recoverable amount drops to 440 worker-seconds. Billing may follow a different unit. Compare measured capacity and billable usage before claiming financial savings.

### Security and Governance Implications

Clamp untrusted timeouts and preserve tenant limits. Authenticate cancellation signals so one caller cannot stop another tenant's work. Keep correlation metadata free of customer text. Preserve effect receipts even when the customer-facing trace ends early.

### Production Readiness Checklist

- [ ] Identify the authoritative clock and maximum allowance.
- [ ] Charge queueing and retry waits to the same deadline.
- [ ] Demonstrate cancellation before and after dispatch.
- [ ] Verify response delivery and worker cleanup independently.
- [ ] Reconcile late effects without duplicate submission.

### Architectural Verdict

Use deadline propagation whenever several services consume one interactive allowance. Keep durable business commitments on a separate lifecycle. Validate cancellation behavior against actual infrastructure before relying on capacity savings.

## 8. Related Patterns

Deadlines bound one request. Repeated failures across requests require a shared decision about dependency health.

### Complementary Patterns

[Bounded Retry](103-rel-001-bounded-retry.md) consumes the remaining allowance. REL-004 in Chapter 106 defines a limited response. REL-007 in Chapter 109 accounts for spend and tokens alongside time.

### Alternative Patterns

A fixed timeout can be enough for a single isolated call. [Durable Execution](083-exe-005-durable-execution.md) fits accepted work that must outlive the request.

### Conflicting Patterns

An independent retry loop that starts its own clock can consume the response reserve. Restarting the original duration after queueing gives stale work a fresh lease on resources.

### Pattern Variants

A serial path recomputes time after each stage. Parallel children may share a deadline while consuming separate concurrency slots. A hedged request needs its own cost allowance and cancellation of the losing call.

### Pattern Composition Example

Propagate the deadline through search, case lookup and composition. If many case lookups time out across independent requests, stop sending ordinary traffic to that dependency until a controlled probe succeeds. Chapter 105 implements that shared circuit decision.

### Further Reading

- [gRPC, Deadlines](https://grpc.io/docs/guides/deadlines/) discusses propagation and elapsed-time handling across services.
- [gRPC, Cancellation](https://grpc.io/docs/guides/cancellation/) explains cancellation behavior and application responsibilities. The virtual timing model and stage caps are illustrative.

[Open the companion project](../../patterns/rel-002-deadline-propagation/README.md)

---

[← Previous](103-rel-001-bounded-retry.md) · [Contents](../../README.md) · [Next →](105-rel-003-circuit-breaker.md)
