---
id: hum-002-human-on-the-loop
title: "HUM-002 · Human-on-the-Loop"
sidebar_label: "089 · Human-on-the-Loop"
sidebar_position: 89
description: "Expose live activity with a practical intervention window."
---

# Chapter 089 · HUM-002 · Human-on-the-Loop

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | HUM-002 |
| Name | Human-on-the-Loop |
| Alternative names | Supervised automation, human oversight during execution |
| Primary type | A · Adaptation |
| Category | Human-Agent Collaboration |
| Secondary classifications | Intervention latency, bounded exposure |
| Technical lineage | Supervisory control and operator intervention |
| Maturity | Practiced |
| Implementation complexity | Medium for reversible batches, high across distributed writers |
| Architecture layer | Operations interface and execution controls |
| Supported autonomy | A1 recommendations or explicitly authorized reversible updates |
| Typical latency impact | Deliberate pacing between bounded batches |
| Typical cost impact | Monitoring, staffing, pacing and recovery work |

**Five-minute assessment.** Ask the operator to pause a running batch. Count the records that change between the first visible error and the last committed write. If the entire batch finishes before the pause takes effect, the dashboard provides retrospective visibility only.

## 2. Intent (The "Why")

Allow approved work to proceed under observation while a person retains a practical means to intervene. A model can describe its intended activity without exposing the current impact or providing a reliable stop mechanism.

Effective oversight depends on how quickly a problem becomes visible, how quickly the person decides and how quickly the runtime prevents additional work. It cannot guarantee intervention when the operator is absent or an action takes effect immediately.

## 3. Motivation & Use Cases (The "When")

The desk from Chapter 088 uses a batch assistant to propose internal evidence labels. The team permits reversible updates to a staging view. A reviewer watches for obvious mismatches. A faulty rule starts labeling incomplete records as complete.

### Real-World Scenario

The FDE observes an operator clicking pause after seeing the third incorrect label. Six more labels appear. The dashboard refreshes slowly and the worker has already claimed a second batch. The control room records a successful pause but the desk experiences a larger cleanup.

The team agrees on a pilot tolerance of four changed draft labels before effective interruption. This limit applies only to private staging data with retained prior values. Customer messages and consequential records require separate authorization. The field measure is the number of changes before enforcement, including work already in flight.

### When to Use

Use this pattern for bounded, observable and reversible activity when staff can recognize the failure in time. A review console can supervise draft categorization, candidate enrichment or a staged document conversion where published outputs remain protected.

### When Not to Use

Avoid relying on an operator for an instantaneous irreversible effect. Require an approval gate before such an action. If the team cannot staff the watch or surface a meaningful signal, reduce the autonomous scope or pause automatically. A dashboard alone is insufficient.

### Preconditions and Dependencies

Define the largest acceptable exposure, maximum work per batch and who can stop execution. Instrument detection, acknowledgement and enforcement separately. Retain the previous values needed for recovery. Establish the response when the operator or monitoring service becomes unavailable.

### Simpler Alternatives

Run a small sample and require approval before processing the remainder. A deterministic circuit breaker may respond faster to a known error condition. Use live human oversight for ambiguous patterns a trained operator can recognize while there is still time to intervene.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Authorize bounded staging run] --> B[Check stop state and remaining cap]
  B -->|Permitted| C[Commit small batch]
  C --> D[Update progress and examples]
  D --> E[Operator observes changes]
  E -->|Pause| F[Record stop decision]
  F --> G[Enforce at worker boundary]
  G --> H[Reconcile committed writes]
  D --> I[Wait for next dispatch interval]
  I --> B
  B -->|Stopped or exhausted| H
  H --> J[Review and restore affected drafts]
```

The operator path runs alongside normal dispatch. A progress update does not suspend the run. Only an enforceable stop or a hard limit prevents more writes. The diagram assumes the worker checks again before every new batch.

| Participant | Responsibility | Input | Output | Owns | Failure implication |
|---|---|---|---|---|---|
| Desk lead | Set exposure tolerance | Reversibility assessment | Approved scope | Risk decision | Excess authority |
| Dispatcher | Pace small batches | Cap and interval | Work units | Throughput | Overshoot |
| Monitor | Show current impact | Commit events | Operator view | Signal delay | Late detection |
| Operator | Recognize anomaly | Examples and counts | Pause request | Judgment | Missed error |
| Control service | Enforce stop | Authenticated request | Fenced generation | Stop latency | Continued writes |
| Reconciler | Identify effects | Before and after records | Repair list | Recovery | Hidden changes |

## 5. Collaboration & Execution Flow (The "How")

Use a common time origin for the run. The lab assumes instantaneous commits at each dispatch tick and gives a stop priority over a commit at exactly the same tick.

### Successful Execution

1. Authorize ten reversible labels in batches of two. Schedule commits at seconds zero, five, ten, fifteen and twenty.
2. The first batch changes two drafts immediately. The operator sees the anomaly after one second.
3. The operator takes two seconds to request a pause. The control service takes one more second to enforce it.
4. Effective stop time is four seconds. At second five the worker sees the stop and starts no further batch.
5. Two records changed. The run is inside the four-record tolerance. The desk inspects those two records and restores any incorrect values.
6. Preserve the event timestamps and observed count. A fast button acknowledgement alone would not establish this result.

### Failure and Recovery Path

Change detection to three seconds, judgment to six and propagation to two. The stop becomes effective at second eleven. Commits have already occurred at zero, five and ten. Six changed records exceed the tolerance by two.

A missing signal is more serious. Without intervention the simulator changes all ten records. The four-record value is a measurement threshold, not a hard cap. If four is an inviolable limit, enforce it as the actual run cap and require fresh authorization for another group. A person cannot guarantee a reaction time in every situation.

### Termination Conditions

The local loop ends at effective stop or the configured ten-record cap. It has no remote calls or model token use. A deployed controller should also stop on missing monitoring heartbeat, expired authority, unavailable operator coverage, cancellation, exceeded spend or failed recovery checks. Prevent automatic restart after a pause. A new generation requires an explicit decision.

## 6. Implementation & Prompt Mechanics

Model the complete stop path. An interface that accepts a pause request immediately can still leave workers writing for several seconds.

### Implementation Strategy

Start with three measured intervals. Detection includes telemetry transport and screen refresh. Judgment includes the operator understanding the problem and acting. Propagation includes control persistence and worker enforcement. Add them under a sequential timing assumption. For overlapping activity use actual timestamps instead.

The simulator counts commits strictly earlier than the effective stop. It omits real queue prefetch, network jitter and in-flight writes. In a deployment add the maximum work that may still commit after a stop check. Reduce outstanding leases if that amount exceeds the tolerance.

### State Model

```python
from typing import TypedDict

class Exposure(TypedDict):
    stop: int | None
    changed: int
    within_limit: bool
```

Persist the run ID, authorization generation, permitted scope, stop request time, effective enforcement time and actual committed record IDs. Store previous values with their versions. Recovery must not overwrite legitimate edits made after the batch.

### Input and Output Contracts

The input contains detection delay, human response time and propagation delay in whole seconds.

```json
[3,6,2]
```

```json
{"stop":11,"changed":6,"within_limit":false}
```

Null detection represents a missed signal. Timing values must be nonnegative integers. Batch size, total cap and dispatch interval must be positive. The configuration field window represents the acceptable number of changes. It is separate from the time interval. The fixture trusts this threshold and uses no wall-clock sleeps.

### Prompt Design

An optional summarizer can help interpret the current run. Keep the pause control available even when the model is unavailable.

```text
System: Summarize live staging activity for the assigned operator.
Report the last observed commit time, changed count and available
examples of mismatches. Distinguish a requested pause from an enforced
pause. If telemetry is stale, say that current activity is unknown.
Do not claim work has stopped without an enforcement receipt.
Do not initiate or resume any operation.
Snapshot: {{approved_monitoring_fields}}
```

Display the authoritative timestamp and count directly. The prompt reduces confusion about pending stops. The application must enforce pause independently and mark stale displays without relying on generated text.

### Control Logic

```pseudocode
compute effective stop from observed delays if detection occurs
for each bounded batch in dispatch order
    stop before committing when enforcement is already effective
    count the actual records in this batch
compare total exposure with the agreed tolerance
```

### Reference Implementation

The following function is an offline timing model. Each iteration represents a possible commit. It neither modifies customer data nor measures real operator performance.

```python
def simulate(detect, human, propagate, cfg):
    interval, size = cfg["interval"], cfg["batch"]
    if any(type(x) is not int or x<1 for x in [interval,size,cfg["limit"]]):
        raise ValueError("bounds")
    times = [human,propagate] + ([] if detect is None else [detect])
    if any(type(x) is not int or x<0 for x in times):
        raise ValueError("time")
    stop = None if detect is None else sum(times)
    changed = 0
    for i in range(0,cfg["limit"],size):
        tick = (i//size)*interval
        if stop is not None and stop<=tick:
            break
        changed += min(size,cfg["limit"]-i)
    return {"stop":stop,"changed":changed,
            "within_limit":changed<=cfg["window"]}
```

The final partial batch uses the remaining record count. Equality at the dispatch boundary favors the stop. If a real worker can win that race, test a conservative variant that counts an additional batch. Changing this assumption can turn a passing scenario into a failed one.

### Tool and Integration Contracts

Use `pause(run_id, generation, request_id)` under a dedicated operator grant. Return a receipt for the request and a separate enforcement acknowledgement after workers are fenced. Require workers to compare their lease generation at commit. Deduplicate repeated pause requests. Use a separate authorized operation to resume.

For a pilot with two records per five seconds, four records have changed just before second ten. Under the simulator's ordering the stop must take effect by second ten to stay inside tolerance. Leave a safety margin for real delivery delay. Verify the bound with measured commit times under load.

### Production Controls

Set a hard batch cap and a maximum outstanding lease count. Monitor event freshness, time from request to enforcement and writes after acknowledgement. Test loss of connectivity to the control service. For consequential staging changes fail closed when the current generation cannot be checked. Keep restoration capability separate from the button that stops further work.

### Testing and Evaluation

The suite evaluates 512 timing triples against an independent list of dispatch ticks. It also checks an exact boundary, absent detection, immediate stop, partial final batch, malformed timing values and invalid intervals.

For a thirty-minute drill inject a visible labeling defect into a sandbox. Ask an operator to pause using the normal console. Compare the last commit with the first visible anomaly. Repeat with delayed telemetry and an unavailable observer. Require the measured exposure to fit the approved envelope or reduce the batch size. A simulation cannot establish real staff response times.

### Quick Start

Start at the repository root.

```sh
cd patterns/hum-002-human-on-the-loop
python3 main.py
sh verify.sh
```

The second case stops at four seconds after two changes. The fourth exceeds tolerance with six. The fifth misses detection entirely. Reduce the batch size to one and compare the fourth case. Restore two before checking the expected file.

## 7. Trade-offs & Consequences

A wider intervention window can improve control while slowing ordinary work. The design must make that trade visible to the customer.

### Advantages

Operators can focus on emerging anomalies instead of confirming every routine item. Small batches keep recovery records manageable. Measured enforcement delay gives the team a practical target for improving the control path.

### Disadvantages

Continuous monitoring consumes attention. Alert fatigue and stale displays reduce effectiveness. Deliberate pacing can leave worker capacity unused. Reversible changes may still affect other users before restoration.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Late signal | Slow telemetry | Old count displayed | Excess changes | Check freshness | Automatic hold | Reconcile actual commits |
| False stop | Request mistaken for enforcement | Writes after pause | Operator confusion | Compare receipts | Separate status fields | Fence workers |
| Excess prefetch | Large leases | Many late commits | Wider cleanup | Count outstanding work | Limit claims | Isolate affected rows |
| Unsafe restore | New edits after batch | Valid data overwritten | Lost work | Version comparison | Conditional restore | Manual merge |

### Cost and Performance Implications

At two records every five seconds the nominal rate is 24 records per minute. One record every five seconds reduces it to twelve. For 600 records that changes nominal processing time from 25 to 50 minutes, excluding startup and final reconciliation.

If correcting one draft takes three minutes, six affected records require eighteen minutes of cleanup compared with six minutes for two records. Use observed incident frequency and staff cost before selecting a pace. A lower average cleanup bill cannot justify violating a hard exposure constraint.

### Security and Governance Implications

Give operators scoped pause authority without granting unrestricted editing rights. Protect monitoring examples because they may contain sensitive customer facts. Audit pause, enforcement, restoration and restart separately. A person able to interrupt work need not be authorized to expand its scope.

### Production Readiness Checklist

- [ ] Measure detection, judgment and enforcement independently.
- [ ] Count changes after a pause request under load.
- [ ] Test a missed signal and an absent operator.
- [ ] Restore affected records without overwriting later edits.
- [ ] Require explicit authority for restart.

### Architectural Verdict

Use monitored autonomy only where a realistic intervention can limit harm and the work is recoverable. Apply a hard cap where exposure must never exceed a defined amount. Require approval before irreversible commitments.

## 8. Related Patterns

The decisive question is whether the operator must respond before the next action can occur.

### Complementary Patterns

EXE-001 represents pause and restart states. EXE-005 retains recovery records. SEC-009 can stop a broader operational scope when a single-run intervention is insufficient.

### Alternative Patterns

HUM-001 requires a human finding. HUM-003 requires approval of a specific operation. Deterministic limits handle conditions that can be measured without human interpretation.

### Conflicting Patterns

A background retry that ignores the stop generation can restart work after intervention. An automated resume on timeout can defeat the operator's decision.

### Pattern Variants

A paced batch provides checkpoints between groups. A shadow monitor records potential interventions without controlling live work. A supervised release can allow reversible preparation while protecting publication behind approval.

### Pattern Composition Example

The desk may update draft labels under supervision but require explicit consent before publishing an agreement revision. Chapter 090 binds that permission to the exact proposed change.

### Further Reading

- OWASP, [Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), describes risks associated with excessive functionality, permission and autonomy. The timing model is a field exercise.
- LangChain, [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), provides a comparison with workflows that deliberately wait for input.

[Open the companion project](../../patterns/hum-002-human-on-the-loop/README.md)

---

[← Previous](088-hum-001-human-in-the-loop.md) · [Contents](../../README.md) · [Next →](090-hum-003-approval-gate.md)
