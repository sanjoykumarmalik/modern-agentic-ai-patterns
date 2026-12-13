---
id: rel-005-dependency-fallback
title: "REL-005 · Dependency Fallback"
sidebar_label: "107 · Dependency Fallback"
sidebar_position: 107
description: "Switch to a compatible authorized backup after failure."
---

# Chapter 107 · REL-005 · Dependency Fallback

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-005 |
| Name | Dependency Fallback |
| Alternative names | Secondary provider selection, controlled failover |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Dependency substitution, contract compatibility |
| Technical lineage | Redundant service design and failover |
| Maturity | Practiced |
| Implementation complexity | High across trust boundaries and replicated data |
| Architecture layer | Integration adapter and routing policy |
| Supported autonomy | A0 or A1 reads here, mutations require a separate effect contract |
| Typical latency impact | Primary failure detection plus one secondary request |
| Typical cost impact | Standby capacity, parity testing and duplicate reads |

**Five-minute assessment.** Ask the team to show a request the backup must refuse. A useful answer identifies the last revision the customer has seen, where the data may be processed and how much time remains. If “the second endpoint is healthy” settles the question, the design has tested availability only.

## 2. Intent (The "Why")

Switch to a preapproved substitute after a qualifying dependency failure while preserving the original operation's meaning, permissions and time constraints. Reject a substitute that cannot meet those conditions.

A model selecting another tool by description may overlook differences in tenancy, freshness or error semantics. A fallback adapter makes those differences explicit. A successful call to a secondary service is useful only if the returned evidence satisfies the original contract.

## 3. Motivation & Use Cases (The "When")

During a regional maintenance incident the supplier portal can show a process guide through [Graceful Degradation](106-rel-004-graceful-degradation.md). Staff would prefer to answer live status questions from a read replica. The replica serves the same JSON shape. Its data can lag behind the primary.

### Real-World Scenario

A buyer has just received confirmation that amendment V17 reached revision 41. The primary status service times out. The secondary returns pending at revision 40. It refreshed one second ago. A freshness rule based only on the timestamp would allow the buyer to see an older state than the one they just confirmed.

The customer agrees to a bounded-staleness contract for status reads. The secondary must report the same tenant and case, a revision of at least 41 and an observation age below 30 seconds. Its status must belong to the approved vocabulary. A response at revision 41 and age 29 qualifies. If the product requires the most recent committed value globally, this contract is insufficient.

The team measures recovered valid reads per primary incident, incorrect regressions in displayed status and extra load on the secondary. Count a stale response that was correctly suppressed separately from a recovered answer.

### When to Use

Use fallback when a second service is authorized for the same workload, is sufficiently independent of the failure and can sustain the redirected load. Favor read operations with clear freshness and consistency semantics. Require evidence that the substitute is exercised routinely.

### When Not to Use

Avoid fallback when both endpoints depend on the same exhausted backend, data must stay in a location the backup cannot serve or the primary returned an explicit refusal. Never resubmit an uncertain mutation to another provider merely because the first request timed out.

### Preconditions and Dependencies

Maintain a registry of operations, approved secondary targets, schema versions, authorization scope, quotas and freshness guarantees. Capture the minimum acceptable revision from trusted session or transaction evidence. Establish how the secondary verifies case identity and how an operator can disable the route independently of the primary.

### Simpler Alternatives

Run one resilient service with routinely exercised redundancy if it can satisfy the need. An approved guide may deliver enough value without a second data path. Compare that reduced service with the expense of keeping a rarely used replica up to date and tested.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Decision evidence |
|---|---|---|
| Primary adapter | Classify original failure | Outage, timeout, open or terminal result |
| Policy registry | Authorize a named substitute | Tenant and operation eligibility |
| Admission controller | Reserve time and capacity | Remaining milliseconds and permit |
| Secondary reader | Return a scoped record | Revision and observation time |
| Result validator | Check identity and semantics | Accepted value or rejection code |
| Product renderer | Deliver supported service | Full answer or limited disposition |

```mermaid
flowchart TD
  P["Primary outcome"] -->|Success| A["Use original record"]
  P -->|Terminal refusal| X["Stop"]
  P -->|Eligible outage| G["Policy and contract checks"]
  G -->|Allowed| C["Time and capacity"]
  C -->|Available| S["One secondary read"]
  S --> V["Check identity and freshness"]
  V -->|Valid| R["Use substitute record"]
  G -->|Blocked| L["Limited or restricted path"]
  C -->|Unavailable| L
  V -->|Reject| L
```

The policy decision occurs before any data goes to the substitute. Validation occurs again after the response. The limited path must distinguish a service outage from a suspected tenant mismatch, which requires isolation and incident handling.

## 5. Collaboration & Execution Flow (The "How")

1. Authenticate the original request and retain the trusted case reference and minimum revision.
2. Classify the primary result. Return a verified primary success directly and stop on permanent refusals.
3. Resolve the preapproved secondary for this tenant and operation. Check its contract revision.
4. Reserve capacity and enough time for the read and final response.
5. Make one bounded call. Validate the returned identity, revision, age and status.
6. Release the capacity permit and return an accepted value or an explicit limited disposition.

### Successful Execution

The primary is unavailable. The secondary supports case-read-v2 and has an admission slot. Exactly 160 milliseconds remain. The application reserves 40 for rendering and grants 120 to the read. The response identifies north, V17, revision 41, age 29 seconds and closed. The adapter releases closed to the renderer with the secondary provenance attached in the audit record.

### Failure and Recovery Path

A different response identifies tenant south. Drop the record before rendering or logging its value. Quarantine the mapping, disable the affected secondary route and notify the incident owner. Do not retry using a different tenant ID.

If the original operation was denied, the secondary receives zero calls. If the secondary times out, stop after the one allowed fallback. The application may offer approved general guidance only if the original access decision permits it.

### Termination Conditions

At most one secondary dispatch is allowed per logical request. Both primary and secondary share the parent deadline. No route may direct a failed secondary back to the primary. A subsequent customer request starts with the current health and authorization state. Restore the primary through controlled probes, not through recursive failover.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes comparing two provider contracts, ten injecting stale and cross-tenant responses and ten exhausting secondary capacity. Ask which evidence proves that a rejected request sent no customer data to the substitute.

### Implementation Strategy

Separate admission from result acceptance. The offline function uses trusted flags to simulate authorization, a reserved capacity slot and a known contract. The final input is a scripted secondary response. A production adapter must make that network call only after admission, even though the fixture supplies the potential response in advance.

### State Model

Each row carries primary disposition, secondary permission, registered schema, capacity availability, milliseconds remaining and an optional record. The secondary record holds tenant, case, revision, age in seconds and status. A null reply simulates unavailability.

The trusted configuration represents the request context in this lab. In production resolve tenant, case and revision separately for each authenticated operation. Never share a mutable global minimum revision across customers.

### Input and Output Contracts

```json
["outage",true,"case-read-v2",true,160,["north","V17",41,29,"closed"]]
```

```json
{"route":"secondary","secondary_calls":1,"value":"closed"}
```

Only a validated secondary result carries a value in this decision object. The primary route refers to the caller's original verified record. Other routes are stop, policy, incompatible, capacity, deadline, unavailable, isolate, stale and invalid. A malformed tuple raises a parsing error in the lab. The adapter should translate such failures into a blocked result.

### Prompt Design

```text
System: Explain a validated case status to an authorized supplier.
Task: Use only the supplied accepted status and observation time.
Preserve the wording of the status. Do not claim that it is the latest
global value. If no accepted value is supplied, return NO_STATUS.
Do not choose a provider or request another lookup.
Accepted record: {{validated_record}}
```

The prompt describes the consistency limit. The application supplies only accepted fields and renders the observation timestamp directly. Unavailable and restricted modes can bypass generation altogether.

### Control Logic

```text
Stop unless the original result permits substitution
Check secondary authorization and semantic compatibility
Acquire capacity and reserve remaining response time
Read the fixed secondary once
Reject mismatched identity, revision, freshness or vocabulary
Return only the accepted value and route
```

A schema string is a convenient fixture. Real compatibility requires testing meaning, units, identity mapping, error codes and consistency under replication lag.

### Reference Implementation

```python
def resolve(row, cfg):
    primary, permission, schema, capacity, remaining, reply = row
    def result(route, calls=0, value=None):
        return dict(route=route, secondary_calls=calls, value=value)
    if primary == "ok":
        return result("primary")
    if primary not in ("outage","timeout","open"):
        return result("stop")
    if permission is not True:
        return result("policy")
    if schema != cfg["schema"]:
        return result("incompatible")
    if capacity is not True:
        return result("capacity")
    if type(remaining) is not int or remaining < cfg["slot"]+cfg["reserve"]:
        return result("deadline")
    if reply is None:
        return result("unavailable",1)
    tenant, case, revision, age, value = reply
    if tenant != cfg["tenant"] or case != cfg["case"]:
        return result("isolate",1)
    if type(revision) is not int or revision < cfg["minimum_revision"]:
        return result("stale",1)
    if type(age) is not int or not 0 <= age < cfg["ttl"]:
        return result("stale",1)
    if value not in cfg["states"]:
        return result("invalid",1)
    return result("secondary",1,value)
```

The admission branch uses explicit true values for permissions. An unknown failure stops. The result branch checks identity before evaluating any status. A denied route never returns the simulated backup value.

### Tool and Integration Contracts

Define `read_secondary(tenant_context, case_ref, minimum_revision, timeout_ms)` on a fixed authenticated client. Return a versioned record with a source observation timestamp. Calculate age using a trusted clock and an agreed skew allowance. Reject future timestamps outside tolerance and records past their validity interval.

The caller owns a single logical request ID and records the provider selected. Release capacity on every terminal path. Do not trigger an independent retry loop in the secondary SDK. If the backup requires more time than the remaining allowance, skip dispatch.

### Production Controls

Exercise the secondary with synthetic checks and authorized parity traffic. Monitor stale reads, mismatched identities, saturation, errors by failure domain and cost per recovered result. Cap redirected concurrency below available headroom. During recovery, return a small share to the primary first and compare results before restoring all traffic.

### Testing and Evaluation

The nine fixtures include primary success, compatible recovery, explicit denial, policy exclusion, schema mismatch, insufficient time, stale revision, wrong tenant and secondary timeout. The matrix tests 384 combinations. It checks both whether the adapter called the secondary and whether any value escaped validation.

In integration testing inject replication lag immediately after a write. Verify that a fresh timestamp cannot override the trusted minimum revision. Simulate both services losing a common dependency and ensure the route stops. Compare valid answers and customer wait against the guide-only baseline. Require zero unauthorized secondary calls and zero accepted stale records in the challenge suite.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-005-dependency-fallback
sh verify.sh
python3 main.py
```

Expect primary, secondary, stop, policy, incompatible, deadline, stale, isolate and unavailable. Change the second response revision from 41 to 40. The call still occurs but its value must disappear. Restore the fixture before verification.

## 7. Trade-offs & Consequences

An additional path can improve availability while multiplying the number of contracts the team must maintain. The most important test is whether the alternate path remains trustworthy under incident load.

### Advantages

- Valid reads can continue during an isolated primary failure.
- Explicit admission prevents unnecessary transmission of protected records.
- A minimum revision protects the customer's known state from visible regression.

### Disadvantages

A rarely exercised backup may fail only when urgently needed. Shared dependencies undermine redundancy. Replication and capacity costs persist even during healthy operation.

### Failure Modes and Mitigations

| Failure | Signal | Recovery |
|---|---|---|
| Replica is behind | Revision below known minimum | Suppress record and show limitation |
| Backup receives a denied request | Dispatch after terminal refusal | Disable route and inspect policy |
| Failover overloads backup | Capacity rejections rise | Limit redirected traffic |
| Provider semantics diverge | Parity tests fail | Remove incompatible route |
| Secondary returns another tenant | Identity mismatch | Isolate and investigate immediately |

### Cost and Performance Implications

If the primary handles 1,000 requests per second and the secondary has spare capacity for 150, redirecting every request during an outage exceeds spare capacity by 850 per second. With a 120-millisecond service time, even the admitted 150 requests per second require about 18 concurrent slots on average before allowing for variability. Provision headroom and decide what the other callers receive.

### Security and Governance Implications

Require explicit approval for data location, identity propagation, permitted fields and retention at the substitute. Keep provider endpoints out of generated text and model-controlled arguments. Treat policy unavailability as a reason to withhold substitution. Retain only necessary route evidence in operational logs.

### Production Readiness Checklist

- [ ] Compare provider semantics as well as payload shape.
- [ ] Block denied requests before secondary dispatch.
- [ ] Simulate a fresh replica with an old revision.
- [ ] Test the actual redirected load and common failure modes.
- [ ] Exercise controlled failback and secondary isolation.

### Architectural Verdict

Choose dependency fallback only when the substitute can meet a defined customer contract under realistic load. If compatibility cannot be established, a smaller truthful service is preferable.

## 8. Related Patterns

The distinction is between changing the implementation of the requested service and changing what the customer is offered.

### Complementary Patterns

[Tool Result Validation](049-tol-006-tool-result-validation.md) checks the returned record. [Circuit Breaker](105-rel-003-circuit-breaker.md) controls primary admission. [Deadline Propagation](104-rel-002-deadline-propagation.md) prevents a second full timeout.

### Alternative Patterns

Use [Graceful Degradation](106-rel-004-graceful-degradation.md) when only a smaller response is supportable. A same-provider retry can handle a brief fault without introducing a second contract.

### Conflicting Patterns

Chaining providers that route back to one another creates a cycle. Switching providers after an uncertain write can create duplicate business effects.

### Pattern Variants

A warm standby handles selected reads during normal operation. An active pair serves both paths continuously. A static, verified snapshot qualifies only when the original contract explicitly permits its age and content.

### Pattern Composition Example

The portal attempts the primary, admits a verified secondary once and otherwise offers a guide. If the agent keeps asking for alternate sources after both routes have failed, Chapter 108 detects that it is revisiting the same state.

### Further Reading

- [Amazon Builders' Library, Avoiding fallback in distributed systems](https://aws.amazon.com/builders-library/avoiding-fallback-in-distributed-systems/) examines the operational risks of rarely exercised paths.
- [AWS Well-Architected Reliability Pillar, Implement graceful degradation](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_mitigate_interaction_failure_graceful_degradation.html) discusses an alternative when a dependency is unavailable.

[Open the companion project](../../patterns/rel-005-dependency-fallback/README.md)

---

[← Previous](106-rel-004-graceful-degradation.md) · [Contents](../../README.md) · [Next →](108-rel-006-loop-detection.md)
