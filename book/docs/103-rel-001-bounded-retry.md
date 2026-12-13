---
id: rel-001-bounded-retry
title: "REL-001 · Bounded Retry"
sidebar_label: "103 · Bounded Retry"
sidebar_position: 103
description: "Retry transient faults with capped attempts, backoff and jitter."
---

# Chapter 103 · REL-001 · Bounded Retry

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-001 |
| Name | Bounded Retry |
| Alternative names | Limited reattempt, capped exponential backoff with jitter |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Transient fault recovery, load control |
| Technical lineage | Exponential backoff and randomized retry scheduling |
| Maturity | Established |
| Implementation complexity | Low for one read adapter, high across nested clients |
| Architecture layer | Tool adapter and runtime request policy |
| Supported autonomy | A1 through A3 within the original operation's authority |
| Typical latency impact | Additional wait and service time on recovered requests |
| Typical cost impact | Repeated calls, connection occupancy and metered tool use |

**Five-minute assessment.** Disconnect a lookup briefly during a support demonstration. Ask how many physical requests one customer question can produce. Include the agent loop, workflow worker, SDK and gateway. If three layers each allow three total attempts, the deepest service can receive 27 calls for one logical operation.

## 2. Intent (The "Why")

Retry a transient failure only when repeating the operation is safe and another attempt fits the remaining time and load budget. Space attempts to reduce synchronized pressure on the recovering dependency.

An agent that sees a failed tool response cannot reliably infer whether a timeout occurred before or after a write. A prompt asking it to try again can also create a second retry loop above the client library. Put the repetition policy where the operation contract and actual elapsed time are available.

## 3. Motivation & Use Cases (The "When")

A supplier asks whether a returned amendment has reached the independent review desk. The assistant reads a case-status service. During a morning import that service briefly throttles lookups. A single attempt sends many straightforward requests to staff. An immediate retry from every assistant makes the burst worse.

### Real-World Scenario

The service desk in [Outcome-Based Evaluation](102-eva-009-outcome-based-evaluation.md) wants one customer interaction to remain one business case even when a lookup requires multiple attempts. The integration team allows a maximum of three total read attempts. It reserves 100 milliseconds per attempt and gives this lookup 400 milliseconds of the user-facing budget.

The first call returns a throttle indication after 20 milliseconds. The service requests a 50-millisecond wait. A seeded example adds 20 milliseconds of randomized delay. The next call starts at 90 milliseconds, completes 30 milliseconds later and returns the current desk. The customer waits 120 milliseconds for the lookup.

Submitting a new amendment uses another operation. When its response disappears after dispatch, the service checks the original intent record. It cannot assume the submission failed. Measure unique resolutions, physical calls per logical request, deadline misses and duplicate effects.

### When to Use

Use bounded retry when failures are plausibly temporary, the adapter can classify them and the next attempt has a realistic chance of completing within budget. Good candidates include a throttled read, temporary service unavailability and a connection timeout on a repeatable operation.

### When Not to Use

Avoid automatic repetition for invalid parameters, access denial, permanent business refusals and writes whose outcome is unknown. Stop retrying a broad outage when additional calls impede recovery. A model that produces an invalid query needs correction of the input rather than another identical request.

### Preconditions and Dependencies

Inventory retry behavior at every layer. Document operation safety, per-attempt timeout, attempt cap, status mapping, service delay hints and an end-to-end deadline. Establish a shared retry allowance for a busy dependency. Assign a named owner for ambiguous writes and a way to look up prior effects.

### Simpler Alternatives

Start with one attempt and a useful unavailable response. If the existing SDK already provides the necessary behavior within the caller's deadline, configure it and expose its attempt telemetry. Add an outer policy only when one layer can own the overall limit and account for every physical attempt.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Evidence |
|---|---|---|
| Agent harness | One logical request and intent | Correlation key and deadline |
| Adapter | Classify operation and failure | Normalized outcome |
| Retry controller | Decide if another call fits | Attempt index and remaining time |
| Clock and random source | Measure elapsed time and spread waits | Start times and delay |
| Dependency | Serve the request or report overload | Response and optional delay hint |
| Reconciler | Resolve unknown writes | Prior transaction receipt |

```mermaid
flowchart TD
  H["Logical operation"] --> B["Check time and attempt cap"]
  B -->|Fits| T["Tool request"]
  B -->|No room| S["Stop or defer"]
  T --> C["Classify result"]
  C -->|Success| R["Return result"]
  C -->|Unknown write| W["Reconcile intent"]
  C -->|Permanent| S
  C -->|Repeatable transient| J["Wait floor plus jitter"]
  J --> B
```

The controller checks capacity before waiting and again before starting a call. A wait can end later than requested. The operation retains its original identity and permissions throughout. A retry never expands the set of tools the agent can access.

## 5. Collaboration & Execution Flow (The "How")

1. Register the logical operation and remaining budget. Check for cancellation.
2. Reserve one full attempt slot and debit the attempt counter before dispatch.
3. Classify the result using the adapter's operation-specific contract.
4. Return success, stop on a permanent result or reconcile an ambiguous mutation.
5. For a repeatable transient result, compute a capped exponential jitter window and add the service's minimum wait.
6. If the delay and next slot fit, wait with cancellation enabled and recheck the deadline.

### Successful Execution

In the first fixture the initial jitter window spans zero through 40 milliseconds. The recorded draw is 20. The service floor is 50. After the first 20 milliseconds of work, starting at 90 satisfies both the service request and the local deadline. The second attempt succeeds, so the unused third attempt is never scheduled.

### Failure and Recovery Path

A busy service responds at 40 milliseconds in a request with a 160-millisecond budget. The service floor alone consumes 80 milliseconds. Adding another 100-millisecond slot would require at least 220 milliseconds from the start. Stop immediately at 40. Sleeping before discovering that the call cannot fit would waste the customer's time.

A submit call can also complete remotely after the local slot expires. Preserve its intent key and route to reconciliation. If a receipt exists, return the recorded disposition. If the state remains uncertain, expose pending status and assign an owner. Do not manufacture a replacement intent.

### Termination Conditions

Three attempts include the original request. Stop on success, deadline, cancellation, permanent failure, uncertain mutation or the last transient result. A caller receiving exhausted must not start a fresh retry sequence under another tool name. Persist the spent allowance across workflow restarts.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Trace one logical request through the SDK and gateway for ten minutes. Spend ten minutes varying the retry floor and deadline. Use the final ten minutes to lose a write response deliberately in a test double. Ask whether the trace proves how many remote effects occurred.

### Implementation Strategy

Keep retry decisions deterministic given a clock and a sequence of random draws. The lab uses an integer virtual clock and a per-request seeded generator for reproducibility. Production uses an elapsed-time clock and independent randomness across clients. Reusing the same fixed seed across a fleet can synchronize retries.

### State Model

The simulation consumes operation, initial budget in milliseconds, random seed and an ordered script of responses. Each response contains a normalized code, elapsed service time and minimum wait. Configuration supplies total attempts, slot duration, base jitter and jitter cap. The returned start list records physical dispatch times.

Validate positive attempt and slot limits, nonnegative timing parameters and a reasonable upper bound on attempts before activating a policy. Keep the logical ID, deadline and spent attempts in durable state when a request crosses a workflow suspension.

### Input and Output Contracts

```json
["lookup",400,7,[["throttled",20,50],["ok",30,0]]]
```

```json
{"status":"success","starts":[0,90],"elapsed":120}
```

The possible results are success, stop, reconcile, exhausted and deadline. The fixture treats durations exceeding the slot as timeouts, even if the scripted remote result eventually says ok. Unknown response codes stop. An incomplete response script invalidates the simulation when a missing step is needed.

### Prompt Design

```text
System: Explain the status provided by the case adapter.
Task: For success report the supplied current desk. For deadline or
exhausted say the lookup could not finish. For reconcile say the
submission is awaiting confirmation. For stop use the approved error
message. Do not issue another tool call or claim a failed submission.
Adapter result: {{status_and_authorized_details}}
```

The agent can explain an outcome. The adapter controls all physical calls and the harness prevents another submission while reconciliation is open. A status message should never encourage duplicate customer action.

### Control Logic

```text
For each remaining attempt reserve a full service slot
Call once and classify the observed result
Stop unless replay is safe, transient and still allowed
Set jitter ceiling to the lesser of cap and base times two to retry index
Draw from zero through that ceiling and add any required service floor
Wait only if both delay and another complete attempt fit
```

The retry index starts at zero after the initial failure. The cap limits the randomized component. A longer service floor is respected or the operation is deferred.

### Reference Implementation

```python
def simulate(row, cfg):
    operation, budget, seed, script = row
    if operation not in ("lookup","submit") or type(budget) is not int or budget < 0:
        raise ValueError("bad request")
    rng = Random(seed)
    elapsed = 0
    starts = []
    status = "deadline"
    for i in range(cfg["attempts"]):
        if elapsed + cfg["slot"] > budget:
            break
        if i >= len(script):
            raise ValueError("fixture exhausted")
        code, duration, minimum = script[i]
        if any(type(v) is not int or v < 0 for v in (duration, minimum)):
            raise ValueError("bad timing")
        starts.append(elapsed)
        elapsed += min(duration, cfg["slot"])
        if duration > cfg["slot"]:
            code, minimum = "timeout", 0
        if code == "ok":
            status = "success"
            break
        if code not in ("throttled","busy","timeout"):
            status = "stop"
            break
        if operation != "lookup":
            status = "reconcile"
            break
        if i+1 == cfg["attempts"]:
            status = "exhausted"
            break
        ceiling = min(cfg["cap"],cfg["base"] * 2**i)
        delay = minimum + rng.randint(0,ceiling)
        if elapsed + delay + cfg["slot"] > budget:
            break
        elapsed += delay
    return dict(status=status, starts=starts, elapsed=elapsed)
```

A slot that ends exactly at the budget is allowed by this toy policy. Production should reserve time for formatting the final response upstream. The simulation accounts for elapsed duration without sleeping or contacting a service.

### Tool and Integration Contracts

Define `lookup(case_ref, timeout_ms, request_id)` with an authenticated tenant scope and an operation-specific response classifier. Convert applicable Retry-After values into nonnegative delays at the adapter boundary. HTTP delay seconds and HTTP dates require different parsing. A malformed hint must follow an explicit fallback policy.

For `submit(intent_key, payload_digest)`, require a durable receipt lookup before considering any replay. [Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) describes how to bind the key to a payload. The exercise conservatively sends all transient submit outcomes to reconciliation.

### Production Controls

Instrument attempts by logical request and dependency. Track retry amplification, recovery by attempt index, time spent waiting and downstream throttle rate. Reserve shared capacity for initial calls. Do not hold a scarce connection while waiting. Abort sleeps on cancellation and disable extra attempts during an overload incident. Restore them gradually after checking dependency health.

### Testing and Evaluation

The seven scripts cover recovery, access denial, an ambiguous write, an unaffordable wait, exhaustion, insufficient initial budget and a timed-out read followed by success. The matrix varies two operations, 61 deadlines and ten seeds for 1,220 scenarios. Assert that every dispatched attempt had a full slot and no submit repeats.

Compare single attempt, immediate retry and randomized retry under the same controlled fault schedule. Measure successful logical requests within deadline, total dependency attempts and peak calls per interval. Require zero duplicate writes and no dispatch beyond the time allowance. Do not claim jitter reduced peak load from a single-client simulation. Test that question with concurrent clients.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-001-bounded-retry
sh verify.sh
python3 main.py
```

The first script returns at 120 milliseconds. The exhausted script starts at zero, 50 and 140 milliseconds. Reduce the first budget to 189 in a disposable copy. The second slot would finish at 190, so the controller stops after the first attempt. Restore the fixture before verification.

## 7. Trade-offs & Consequences

Retries shift some transient failures into additional latency and additional demand on a struggling dependency. A per-request cap bounds individual behavior. A fleet-wide allowance addresses aggregate pressure.

### Advantages

- Brief interruptions can be recovered without another reasoning cycle.
- Explicit start times make retry schedules easy to reproduce.
- Separate reconciliation avoids treating unknown mutations like ordinary reads.

### Disadvantages

Backoff consumes user time. Nested retries multiply work. Conservative full-slot admission can reject an attempt that might have completed quickly. Shared throttling can leave low-volume tenants waiting behind heavy users.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| SDK and harness both retry | Physical calls exceed recorded starts | Assign one retry owner |
| Fixed fleet seed | Aligned retry spikes | Use independent production randomness |
| Delay exceeds budget | Scheduled start leaves no slot | Defer before sleeping |
| Write times out | Intent has no final receipt | Reconcile original key |
| Persistent overload | More retries with fewer successes | Suspend retries and reduce load |

### Cost and Performance Implications

Suppose 1,000 lookups produce 100 second attempts and 20 third attempts. The dependency handles 1,120 calls, a 12% increase. If 90 additional requests succeed within budget, the recovery cost is 120 extra attempts for 90 successes. Compare that ratio with the support workload avoided and the effect on unrelated traffic. Count model calls separately if the surrounding agent re-enters generation.

### Security and Governance Implications

Keep identity, tenant, purpose and payload fixed across attempts. Recheck revocation before delayed dispatch. Mask sensitive tool arguments in logs and use correlation IDs for investigation. An authorization failure must never trigger a fallback to a more privileged identity.

### Production Readiness Checklist

- [ ] Count physical requests through every retry layer.
- [ ] Test a service floor longer than the remaining budget.
- [ ] Demonstrate a single dispatch after an ambiguous write.
- [ ] Exercise cancellation and a shared overload limit under concurrency.
- [ ] Confirm the caller cannot reset the allowance by resubmitting.

### Architectural Verdict

Use bounded retry for repeatable operations with a realistic prospect of recovery. Choose a single attempt for unsafe mutations until their outcome can be reconciled. Measure the extra load before increasing the cap.

## 8. Related Patterns

The retry policy controls the number and spacing of attempts. It depends on separate decisions about time, identity and system-wide health.

### Complementary Patterns

REL-002 in Chapter 104 passes the remaining time across services. REL-003 in Chapter 105 stops traffic to a persistently failing dependency. REL-007 in Chapter 109 accounts for other scarce resources.

### Alternative Patterns

Use deferred processing for work that can wait. Offer [Human Escalation](091-hum-004-human-escalation.md) when staff can resolve an urgent exception. Use a limited response when fresh status is unavailable.

### Conflicting Patterns

An unbounded agent loop can undo a carefully capped adapter. Retrying permanent failures with alternate credentials violates the original access decision.

### Pattern Variants

Fixed delays suit controlled polling contracts. Full jitter spreads retries across a growing interval. A server-directed approach respects an explicit minimum delay and adds a small random component to reduce simultaneous returns.

### Pattern Composition Example

The assistant requests one case lookup. The adapter recovers one throttle and returns the result within its assigned slot. If the parent request has already spent most of its time on retrieval, the same retry may no longer fit. Chapter 104 carries that constraint across the entire call path.

### Further Reading

- [Amazon Builders' Library, Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) discusses retry amplification, operation safety and randomized waits.
- [RFC 9110, Section 10.2.3, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3) defines the HTTP field. The additional jitter and full-slot admission rule are local choices.

[Open the companion project](../../patterns/rel-001-bounded-retry/README.md)

---

[← Previous](102-eva-009-outcome-based-evaluation.md) · [Contents](../../README.md) · [Next →](104-rel-002-deadline-propagation.md)
