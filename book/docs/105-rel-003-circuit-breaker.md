---
id: rel-003-circuit-breaker
title: "REL-003 · Circuit Breaker"
sidebar_label: "105 · Circuit Breaker"
sidebar_position: 105
description: "Stop repeated calls to a failing dependency until a probe succeeds."
---

# Chapter 105 · REL-003 · Circuit Breaker

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-003 |
| Name | Circuit Breaker |
| Alternative names | Dependency circuit, fail-fast protection |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Shared failure state, controlled recovery |
| Technical lineage | Circuit breaker for remote service calls |
| Maturity | Established |
| Implementation complexity | Medium locally, high with distributed coordination |
| Architecture layer | Tool client or service gateway |
| Supported autonomy | A0 through A3 with the original authorization unchanged |
| Typical latency impact | Fast rejection while open and bounded probe delay |
| Typical cost impact | Health tracking, probe coordination and reduced failed work |

**Five-minute assessment.** Imagine the case lookup service is down for one minute. How many requests will your fleet send during the last ten seconds of that minute? A timeout limits the cost to one caller. The answer to this question reveals whether callers learn from each other's failures.

## 2. Intent (The "Why")

Stop sending ordinary requests to an unhealthy dependency after a defined failure signal. After a cooling period, admit a limited probe and require evidence of recovery before restoring traffic.

An agent handling one customer does not know how many other agents have just encountered the same outage. A shared circuit turns prior outcomes into an admission decision before another tool call consumes a connection or waits for its deadline. It cannot repair the dependency or guarantee that a successful probe represents all traffic.

## 3. Motivation & Use Cases (The "When")

The supplier portal now propagates request deadlines. Each user gets a response within the allotted time, yet the live status service remains saturated. Requests time out, support staff refresh their screens and each new agent begins a fresh lookup. Individual callers are bounded while the combined load leaves little room for recovery.

### Real-World Scenario

A fictional operations team creates a breaker for the case-status read in one regional deployment. It counts two consecutive qualifying failures, pauses calls for ten seconds and allows one trial lasting less than three seconds. These small numbers make the exercise easy to inspect. A real team should derive them from traffic and recovery data.

A status read that times out counts as a dependency fault. A customer whose case ID is invalid does not provide meaningful evidence of regional health. A permission refusal is handled by the authorization path. Neither should trigger a regional outage report.

The service owner monitors failed calls reaching the dependency, time to restore useful responses and how often healthy requests were rejected. Track customers who still obtained a useful answer through an approved limited service.

### When to Use

Use a breaker when many independent requests share a dependency, failures persist long enough to predict near-term failures and a rejected request has a defined disposition. It is especially valuable when blocked calls consume scarce connection pools or inference workers.

### When Not to Use

Avoid a broad breaker for unrelated customers with separate quotas. A single tenant's throttling can otherwise interrupt healthy tenants. For infrequent calls there may be too little evidence to infer health. For invalid inputs, fix the request. For a strict execution deadline, keep a separate timer even when the circuit is healthy.

### Preconditions and Dependencies

Identify the dependency key, qualifying failures, time source, probe action, maximum probe duration and owner of recovery. Decide whether state is process-local, regional or tenant-specific. Establish a response for rejected requests and a procedure for disabling automated probes during maintenance.

### Simpler Alternatives

Use [Bounded Retry](103-rel-001-bounded-retry.md) for isolated temporary faults and [Deadline Propagation](104-rel-002-deadline-propagation.md) to prevent a slow operation monopolizing the request. If the platform already supplies a suitable breaker, validate its health scope and transition rules before adding another one.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Evidence |
|---|---|---|
| Request adapter | Map operation to a trusted circuit key | Admission request |
| State owner | Serialize decisions and transitions | State, generation and timer |
| Failure classifier | Separate health faults from business results | Normalized outcome |
| Probe owner | Exercise a representative read | Expiring permit |
| Response handler | Explain limitations to caller | User-visible disposition |
| Operations team | Tune policy and investigate | Transition and impact history |

```mermaid
stateDiagram-v2
  [*] --> Closed
  Closed --> Open: Failure threshold
  Open --> Open: Reject during cooldown
  Open --> HalfOpen: Admit one probe
  HalfOpen --> Closed: Timely success
  HalfOpen --> Open: Fault or expired permit
```

Closed permits ordinary traffic. Open rejects it immediately. Half-open reserves the recovery decision for one admitted probe. The timer creates an opportunity to test health. Expiry of the cooldown alone never proves the service has recovered.

## 5. Collaboration & Execution Flow (The "How")

1. Derive the circuit key from the operation, deployment and failure domain.
2. Atomically read the state, check timers and issue an admission permit tied to the current generation.
3. Run the admitted operation outside the state lock with an independent timeout.
4. Classify the response and validate its permit against the current generation.
5. Update the failure count or resolve the active probe. Ignore obsolete completions.
6. Return results or a typed unavailable disposition without asking the agent to bypass the breaker.

### Successful Execution

Request a starts at second zero and fails at one. Request b starts at two and fails at three. The second failure opens the circuit until second 13. A request at 12 is rejected. At 13 the first eligible caller acquires the only probe permit. A simultaneous second caller is rejected. The probe succeeds at 14. The circuit closes and resets its failure count.

### Failure and Recovery Path

An older request z began before the two failures. Its success arrives at second four, after the breaker has opened. Without a generation check it could erase the outage. Here the older token is ignored. The successful result may still be useful to its own caller if fresh and authorized. It has no authority to close the circuit.

In another trace the probe begins at 13 and completes exactly at 16. The lease is exclusive at its upper endpoint. The controller expires it first and ignores the late success. The next trial must wait through another cooldown. If no event arrives, this lab detects expiry lazily on the next event.

### Termination Conditions

Every admission ends in allow, probe or reject. Each permit can update health once. A probe ends on timely success, a non-success result or expiration. Stop admission when the caller lacks useful time for a trial. Ordinary failures do not extend an existing open period because rejected calls never reach the service.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes listing qualifying errors, ten replaying late completions and ten restarting the probe owner in a test environment. Ask how many probes a regional fleet can launch if every process keeps its own state.

### Implementation Strategy

Serialize state transitions for a single circuit key. Keep the actual network request outside that critical section. The lab uses an ordered event stream to explore interleavings. A deployed implementation needs an atomic compare-and-set, transaction or single writer for each shared key.

### State Model

The state comprises closed, open or half, a count of qualifying failures, a timer and an epoch. The epoch is a generation number. It changes when prior completions must lose authority. Active requests retain the generation in which they were admitted.

Neutral outcomes neither increment nor clear the closed-state count. An inconclusive probe returns the circuit to open because recovery is unproven. Limit the lifetime of active permit records in production. The lab retains seen identifiers for the duration of one small replay.

### Input and Output Contracts

```json
[[0,"start","a"],[1,"fault","a"],[2,"start","b"],[3,"fault","b"],[13,"start","c"],[14,"ok","c"]]
```

```json
{"log":["allow","record","allow","trip","probe","recover"],"state":"closed"}
```

Times are nondecreasing integer seconds. Start keys are unique within the trace. Completion actions are ok, fault or neutral. An unmatched or obsolete completion yields ignore. Reject backward time and unknown actions. A deployed classifier should emit only validated outcomes.

### Prompt Design

```text
System: Explain the case service disposition using the supplied fields.
Task: When live status is unavailable, say that it cannot currently be
verified. Offer only an approved alternative supplied by the application.
Do not say the case was denied. Do not invoke an alternate endpoint,
repeatedly refresh, or claim a recovery time.
Disposition: {{authorized_response}}
```

A rejected call contains no evidence about the customer's case. The prompt protects that distinction in the wording. The adapter enforces admission regardless of what the model requests.

### Control Logic

```text
Expire stale probe authority before processing an event
While closed admit requests under the active generation
Open after the qualifying failure threshold and invalidate old permits
At cooldown expiry atomically admit one probe
Accept only a timely completion for that generation
Recover on success or reopen after an inconclusive trial
```

When distributing the controller, persist generation changes with state changes. An old worker must not regain authority merely because a new worker has restarted its counter.

### Reference Implementation

```python
def replay(events, cfg):
    state, failures, epoch = "closed", 0, 0
    until = 0
    active, seen, log = {}, set(), []
    last = 0
    for now, action, key in events:
        if type(now) is not int or now < last or type(key) is not str or not key:
            raise ValueError("invalid event")
        last = now
        if state == "half" and now >= until:
            state, until, epoch = "open", now+cfg["cooldown"], epoch+1
        if action == "start":
            if key in seen:
                raise ValueError("duplicate request")
            seen.add(key)
            if state == "closed":
                result = "allow"
            elif state == "open" and now >= until:
                state, until, result = "half", now+cfg["lease"], "probe"
            else:
                log.append("reject")
                continue
            active[key] = epoch
        elif action in ("ok","fault","neutral"):
            if active.pop(key,None) != epoch:
                result = "ignore"
            elif state == "half":
                epoch += 1
                if action == "ok":
                    state, failures, result = "closed", 0, "recover"
                else:
                    state, until, result = "open", now+cfg["cooldown"], "reopen"
            else:
                if action == "fault":
                    failures += 1
                elif action == "ok":
                    failures = 0
                result = "record"
                if failures >= cfg["threshold"]:
                    state, until, epoch = "open", now+cfg["cooldown"], epoch+1
                    result = "trip"
        else:
            raise ValueError("unknown action")
        log.append(result)
    return dict(log=log, state=state)
```

A completion consumes the active token before updating health. A duplicate completion therefore has no second effect. The replay assumes unique request keys and a single state owner. It does not simulate a distributed lock.

### Tool and Integration Contracts

Define `admit(scope, request_id, deadline)` returning reject or a signed permit with generation and expiry. Define `complete(permit, outcome)` as an idempotent state transition. Authenticate the reporting worker. Reject any permit belonging to another dependency or tenant.

Use a representative nonmutating probe with a timeout shorter than its lease. If the coordination service is unavailable, follow an explicit local policy such as rejecting optional calls while preserving a separately limited essential path. Never convert a coordination outage into unrestricted traffic by accident.

### Production Controls

Monitor time open, rejected calls, probe outcomes, ignored completions and health by failure domain. Record transitions once and aggregate repeated rejections. Use a retry policy with one declared health accounting unit. For example, count the final outcome of each admitted lookup while separately recording its physical attempts. Disable retries on recovery probes.

### Testing and Evaluation

Six traces exercise opening, recovery, failed probes, late completions, lease expiration and neutral results. The race test serializes all 120 orders of five contenders at seconds 12, 13 and 14 in separate replays. Across 360 cases, no probe is allowed before eligibility and exactly one wins afterward.

The test establishes a property of serialized transitions. Run concurrent admission against the actual store, interrupt a probe holder and partition one worker from coordination before relying on regional exclusion. Compare downstream load and successful customer responses against timeout-only handling. Require no stale recovery and at most one outstanding permit per shared circuit under the intended consistency model.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-003-circuit-breaker
sh verify.sh
python3 main.py
```

Expected final states are open, closed, open, open, open and closed. In the fifth case move the success from 16 to 15. The probe now completes before expiry and should recover the circuit. Restore the original fixture before verification.

## 7. Trade-offs & Consequences

The breaker deliberately refuses some work to protect shared capacity. The customer impact depends on whether those requests would have succeeded and what users receive instead.

### Advantages

- Multiple callers benefit from recent failures seen by other requests.
- Controlled probes limit the first wave of recovery traffic.
- Generation checks prevent old outcomes from cancelling newer failure evidence.

### Disadvantages

A poorly scoped breaker can amplify a local incident. Short cooldowns can produce repeated probes during an outage. Long cooldowns delay the return of healthy service. A single successful probe may be too weak for a large traffic surge.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| Customer errors count as outages | Trips coincide with malformed requests | Correct classifier and replay |
| Old success resets circuit | Recovery without current probe | Validate generation |
| Probe worker disappears | Half-open state outlives lease | Expire authority and retry later |
| All replicas probe together | Probe count scales with replicas | Coordinate or budget per instance |
| Service collapses on recovery | Rapid open and close transitions | Restore traffic in stages |

### Cost and Performance Implications

At 200 requests per second, a ten-second open period can suppress about 2,000 ordinary calls. If each would occupy a connection for 300 milliseconds, that avoids up to 600 connection-seconds during a full outage. A healthy service recovering after two seconds could also lose roughly 1,600 opportunities before the next trial. Measure both effects.

### Security and Governance Implications

Restrict access to reset controls and probe credentials. Never use a privileged probe to infer that ordinary tenant access is valid. Keep circuit labels free of customer text. Record administrative overrides, expiry and the person accountable for returning control to automatic operation.

### Production Readiness Checklist

- [ ] Define the precise dependency failure domain.
- [ ] Distinguish health faults from business and permission outcomes.
- [ ] Reject obsolete completions and expire abandoned probes.
- [ ] Test concurrent admission in the real coordination store.
- [ ] Demonstrate a limited customer response and staged recovery.

### Architectural Verdict

Use a circuit breaker when persistent dependency failure threatens shared capacity. Keep the state as narrow as the failure domain and ensure rejected callers have an honest next step. Begin with conservative recovery and tune from measured outages.

## 8. Related Patterns

The circuit decides whether to attempt a dependency. The product still needs to decide what service remains useful.

### Complementary Patterns

REL-004 in Chapter 106 provides a limited response. REL-009 in Chapter 111 isolates capacity pools. [Deadline Propagation](104-rel-002-deadline-propagation.md) bounds admitted probes.

### Alternative Patterns

A rate limiter handles a known request ceiling without interpreting health. A bounded queue can absorb short bursts when delayed processing is acceptable.

### Conflicting Patterns

An outer agent that immediately retries every rejection creates a hot loop. An alternate endpoint sharing the same failing backend can defeat load reduction.

### Pattern Variants

A consecutive-failure breaker is simple. A rolling failure-rate breaker requires a minimum sample and time window. A slow-call breaker can respond to increasing latency before outright errors dominate.

### Pattern Composition Example

Open the regional status-read circuit after sustained failure. Keep approved policy navigation available, suppress unsupported live claims and use a representative read to test recovery. Chapter 106 specifies the limited-service contract.

### Further Reading

- [Martin Fowler, Circuit Breaker](https://martinfowler.com/bliki/CircuitBreaker.html) describes the pattern and trial calls during recovery.
- [Microsoft Azure Architecture Center, Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) discusses circuit states and controlled recovery. The epoch mechanism and timer values are local design choices.

[Open the companion project](../../patterns/rel-003-circuit-breaker/README.md)

---

[← Previous](104-rel-002-deadline-propagation.md) · [Contents](../../README.md) · [Next →](106-rel-004-graceful-degradation.md)
