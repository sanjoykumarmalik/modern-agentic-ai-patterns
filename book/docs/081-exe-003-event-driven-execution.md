---
id: exe-003-event-driven-execution
title: "EXE-003 · Event-Driven Execution"
sidebar_label: "081 · Event-Driven Execution"
sidebar_position: 81
description: "Start or advance work from a correlated event."
---

# Chapter 081 · EXE-003 · Event-Driven Execution

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EXE-003 |
| Name | Event-Driven Execution |
| Alternative names | Event-triggered workflow, correlated callback |
| Primary type | A · Adaptation |
| Category | Workflow and Execution Control |
| Secondary classifications | Message consumption, correlation and deduplication |
| Technical lineage | Event consumers and asynchronous workflow integration |
| Maturity | Practiced |
| Implementation complexity | Medium for one producer, high across independently operated systems |
| Architecture layer | Integration gateway and workflow runtime |
| Supported autonomy | A0 event processing around A1 evidence work |
| Typical latency impact | Delivery delay plus state commit and dispatch |
| Typical cost impact | Message transport, receipt storage and reconciliation |

**Five-minute assessment.** Ask the contract desk to resend yesterday's completion message while today's retry is waiting. Can the consumer identify the intended attempt before reading the result? If a case number is the only common identifier, the old result may awaken new work.

## 2. Intent (The "Why")

Start or advance work when a trusted event matches an active expectation. A model prompt cannot keep a durable watch over another service or distinguish a replay from a new completion without persistent identity and state.

An event consumer can resume exactly the intended workflow step and suppress repeated transitions within a defined scope. This does not guarantee that messages will arrive, that their contents are true or that a downstream service will apply an external effect only once.

## 3. Motivation & Use Cases (The "When")

The terms lookup in [Chapter 080](080-exe-002-dag-execution.md) takes longer than the original request. The first attempt times out. A replacement attempt starts. Both produce completion events for I42. The first response refers to an older agreement snapshot.

### Real-World Scenario

The desk previously polled every open request. An adviser sometimes saw a completed indicator based on the first returning record, regardless of which attempt produced it. Duplicate callbacks also started multiple verification jobs.

The FDE introduces a waiting record for I42 attempt two. Only a matching authenticated completion may enqueue verification. A failure routes the case to review. A repeated event produces no second intent. The desk tracks time from source completion to accepted verification work, stale events rejected and duplicate jobs created.

### When to Use

Use event-driven execution when a producer can announce a meaningful state change and the consumer may need to resume after the original process exits. Examples include receipt of a contract record, completion of a long evaluation and availability of a reviewed evidence packet.

### When Not to Use

A short local function should usually return its result directly. A periodic reconciliation scan may be simpler for a source with no reliable change signal. Avoid using a text message about completion as an executable event without an authenticated producer and a verifiable reference.

### Preconditions and Dependencies

Define the producer, event type, unique delivery identity, workflow correlation key and attempt generation. Establish who creates the waiting record and who may close it. Agree on retention, redelivery, expiry and remediation of conflicting payloads. Require a way to inspect pending work independently of the message channel.

### Simpler Alternatives

Start with bounded polling of one job handle. Measure wasted reads and delay. Adopt callbacks when polling cost, latency or the number of concurrent waits justifies a durable consumer. A callback plus a slow reconciliation scan can cover missing signals without frequent polling.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Create waiting record] --> B[Request terms evidence]
  B --> C[Source emits completion]
  C --> D[Authenticate and validate]
  D --> E{Run and attempt match?}
  E -->|No| F[Record stale delivery]
  E -->|Yes| G[Check receipt and current state]
  G -->|Duplicate or late| H[Suppress new work]
  G -->|Conflicting identity| I[Quarantine and investigate]
  G -->|New valid completion| J[Commit receipt and disposition]
  J -->|Ready| K[Queue verification intent]
  J -->|Failed| L[Desk review]
```

The waiting record precedes dispatch so that a fast reply has somewhere to land. The production commit includes the verification intent whenever the result is ready. The diagram separates the visible outcomes to make the two branches clear.

| Participant | Responsibility | Input | Output | Owns | Failure implication |
|---|---|---|---|---|---|
| Coordinator | Register expectation | Case and generation | Waiting record | Active attempt | Orphan callback |
| Producer | Publish outcome | Completed lookup | Event | Source identity | Ambiguous result |
| Gateway | Verify delivery | Message | Trusted envelope | Authentication | Forged progress |
| Consumer | Match and classify | Envelope and state | Disposition | Correlation | Wrong run advances |
| Receipt store | Serialize decision | Expected version | Receipt and intent | Deduplication | Duplicate dispatch |
| Reconciler | Inspect overdue waits | Pending records | Recovery task | Missing messages | Silent delay |

## 5. Collaboration & Execution Flow (The "How")

Separate event identity from business identity. Two events can have different IDs while referring to the same operation. One event can also be delivered twice with the same ID.

### Successful Execution

1. Persist a waiting record for run I42 and attempt two. The simplified fixture assumes one producer and one expected event type.
2. Receive event e1 for attempt one. Classify it as foreign to the active expectation. Do not reserve its identity against attempt two.
3. Receive e2 for the active attempt with status ready. Validate the result before accepting the transition.
4. Record e2 and move from waiting to queued. Create one verification intent.
5. Receive a second copy of e2. Return duplicate without creating another intent.
6. A fresh event identifier for the same completed attempt is late. The closed expectation prevents a second transition even though the identity differs.

### Failure and Recovery Path

Suppose the accepted event reports failed. A later ready event with a new ID cannot silently overturn review. The desk must resolve the failure and issue a new attempt if appropriate. If the same accepted event ID reappears with a different status, record a conflict. In production quarantine the conflicting payload and inspect any verification already queued.

A missing event produces no callback at all. A timer must periodically inspect overdue waiting records. Query the producer using the business operation ID. If an authoritative result exists, submit it through the same guarded transition path. Never start a replacement merely because an acknowledgement is delayed.

### Termination Conditions

The simulation examines at most eight messages. The first eligible terminal outcome closes the expectation. Subsequent messages can add diagnostics but cannot advance it again. Empty input leaves waiting intact. The live coordinator must expire inactive waits, fence old generations on cancellation and bound redelivery attempts, recovery reads and total spend. A manual takeover closes the machine-owned expectation.

## 6. Implementation & Prompt Mechanics

Make the event consumer a small deterministic decision function. Keep authentication, transaction boundaries and delivery outside any language model.

### Implementation Strategy

Use two independent checks. Compare the run and attempt against the expected operation. Then examine the event receipt and current state. An event ID alone cannot distinguish an old operation from a fresh one. A run key alone cannot distinguish a transport retry from a new notification.

The fixture fixes the source and event type. A deployed key should include tenant, producer, event type, operation and generation. Add a payload digest to the receipt. Use stable business identifiers for the verification intent so a producer that generates a new event ID for every retry still cannot schedule a second verification.

### State Model

```python
from typing import TypedDict, Literal

class Outcome(TypedDict):
    state: Literal["waiting","queued","review"]
    log: list[str]
    intents: int
```

A persistent record also carries the expected source revision, result locator, expiry and current row version. Retain accepted event identities across restarts. Keep a separate operational log for malformed and stale messages. The simulation stores accepted identities only within one replay.

### Input and Output Contracts

An event consists of ID, run, integer attempt and terminal status. This example supplies a stale event followed by a valid one.

```json
[["e1","I42",1,"ready"],["e2","I42",2,"ready"]]
```

```json
{"state":"queued","log":["foreign","accepted"],"intents":1}
```

An ID must be a nonempty string. Accepted status values are ready and failed. Boolean attempts are invalid. The log follows delivery order. The fixture assumes the gateway has already bound the source identity and validated the actual result. A production ready notification must resolve to a current authorized artifact.

### Prompt Design

No prompt should acknowledge a message. An optional assistant can summarize the verified operational record for a desk lead.

```text
System: Summarize one workflow disposition for an operator.
Use the supplied state and event classifications only. Distinguish
queued verification from a completed customer response. Identify
conflicts or waiting records that require review. Do not retry work,
infer missing results, change status or invent a completion time.
Disposition: {{validated_report}}
```

The narrow instruction protects the distinction between receipt and completion. Render the actual state directly alongside the summary. The assistant has no access to acknowledgement or dispatch operations.

### Control Logic

```pseudocode
authenticate producer and validate schema
match the active run, event type and attempt
check accepted event identity and payload digest
suppress duplicates and quarantine conflicting reuse
reject new transitions against closed expectations
commit receipt, state and optional intent before acknowledgement
```

### Reference Implementation

The companion implements the in-memory transition logic for one expected result. It compares the status as the entire variable payload in this minimal example.

```python
def consume(events, cfg):
    seen, log, state = {}, [], "waiting"
    for row in events[:cfg["limit"]]:
        if not isinstance(row,list) or len(row)!=4:
            log.append("invalid")
            continue
        key, run, attempt, status = row
        if type(key) is not str or not key or type(attempt) is not int or status not in ("ready","failed"):
            log.append("invalid")
        elif (run,attempt) != (cfg["run"],cfg["attempt"]):
            log.append("foreign")
        elif key in seen:
            log.append("duplicate" if seen[key]==status else "conflict")
        elif state != "waiting":
            log.append("late")
        else:
            seen[key] = status
            state = "queued" if status=="ready" else "review"
            log.append("accepted")
    return {"state":state,"log":log,"intents":int(state=="queued")}
```

The receipt check precedes the closed-state check. This lets an exact redelivery be distinguished from a separate late event. The returned intent count represents a decision, not delivery. Replaying a new batch from scratch loses the receipt set. A deployed adapter must restore or transactionally query it.

### Tool and Integration Contracts

Define `consume(source, event_id, run_id, attempt, result_ref, digest)`. Validate source permissions and resolve the artifact through the customer boundary. Write the accepted receipt, updated wait record and outbound intent under a conditional version check. Acknowledge only after commit. On an uncertain response read the receipt before retrying.

In an AWS design a supported Step Functions callback integration can wait for a task token. Keep that token inside a trusted adapter. Do not place it in model context or ordinary logs. The adapter still needs a policy for stale external events and duplicate delivery. The offline code does not invoke AWS.

### Production Controls

Set separate deadlines for message processing and business completion. A consumer may have two seconds to commit a receipt while the contract desk has fifteen minutes to respond. Monitor overdue waits, stale generation counts, receipt conflicts and intent age. Keep deduplication records at least through the chosen redelivery horizon and preserve terminal business state beyond transient transport history.

### Testing and Evaluation

The suite enumerates 256 four-event traces from valid success, valid failure, stale generation and foreign run. It verifies that only the first eligible result advances the case. Additional tests exercise duplicate identity, conflicting payloads, late success, malformed events and the batch cap.

For a thirty-minute comparison measure the polling baseline against callback delivery on the same completion schedule. Inject a missing message, a producer retry and a crash after commit but before acknowledgement. Require no successful stale transitions and no duplicate verification intents. Crash recovery requires a durable staging adapter and is outside this simulation.

### Quick Start

Start at the repository root.

```sh
cd patterns/exe-003-event-driven-execution
python3 main.py
sh verify.sh
```

The second case records a duplicate and one intent. The third rejects the stale attempt. The fifth remains in review despite the later ready result. Change the configured attempt to one and inspect how the third trace changes. Restore two before verification.

## 7. Trade-offs & Consequences

Event delivery removes repeated checks during normal waits but introduces obligations around correlation, durable receipts and missing messages.

### Advantages

The initiating process can return promptly. Independent producers can notify the same workflow through a validated interface. A recorded receipt supports replay diagnosis and helps separate transport failures from business failures.

### Disadvantages

Operational history spans multiple systems. An idle queue can mean either successful completion or a lost notification. Retaining identities costs storage. Unexpected ordering makes customer support harder without a clear attempt history.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Stale activation | Run key lacks generation | Old result accepted | Wrong evidence | Compare attempt | Bind expectation | Revalidate affected work |
| Duplicate dispatch | Acknowledgement lost | Repeated verification | Extra cost | Intent uniqueness | Atomic receipt | Replay receipt |
| Identity conflict | ID reused | Two payloads for e1 | Ambiguous outcome | Digest comparison | Quarantine | Inspect producer |
| Silent wait | Lost notification | No state change | Delayed response | Age monitor | Reconciliation scan | Recover source result |

### Cost and Performance Implications

Suppose 1,000 jobs each wait exactly five minutes. Polling every ten seconds after submission requires 30 reads per job, or 30,000 reads. A single completion event per job creates 1,000 deliveries before retries. At 2% single redelivery the consumer sees 1,020 deliveries. Include storage, recovery scans and queue charges when comparing total cost.

For completion uniformly distributed within a ten-second polling interval, expected detection delay is five seconds. Measure actual callback delivery and commit latency against that baseline. A congested consumer can be slower than polling.

### Security and Governance Implications

Authenticate the event producer independently of message contents. Restrict result references by tenant and purpose. Treat callback tokens as capabilities. Avoid returning case existence details for unknown events. Limit access to replay tools because a replay can cause new work when receipt retention is inadequate.

### Production Readiness Checklist

- [ ] Register the wait before triggering the producer.
- [ ] Replay a previous generation and a different tenant.
- [ ] Test identical delivery and conflicting identity reuse.
- [ ] Interrupt acknowledgement after receipt commit.
- [ ] Reconcile a deliberately missing event.

### Architectural Verdict

Use correlated events when waiting dominates the workflow and a trustworthy producer can signal completion. Budget for missing messages and persistent receipts from the outset.

## 8. Related Patterns

Events describe changes. A job record describes the work that remains outstanding between those changes.

### Complementary Patterns

EXE-001 governs legal transitions. EXE-002 determines which successors become eligible. EXE-004 provides a durable job handle for the producer's longer operation.

### Alternative Patterns

Bounded polling is appropriate for low volume and weak notification support. A synchronous request is simpler for fast, predictable work.

### Conflicting Patterns

Independent polling and callback handlers that both dispatch successors can duplicate work. Route both through the same guarded transition and business intent key.

### Pattern Variants

A notification can carry a locator for later retrieval. A state-carrying event can include the permitted result directly. A callback token can bind a response to a specific waiting task. Each variant needs a distinct disclosure and replay policy.

### Pattern Composition Example

The contract desk may need to return immediately with a handle while verification continues. Chapter 082 separates job submission, status inspection and final result delivery.

### Further Reading

- AWS, [Discover service integration patterns in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html), describes callback integration using a task token.
- AWS, [Using Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html), provides context for the workflow surrounding a wait. The local receipt protocol is an application design.

[Open the companion project](../../patterns/exe-003-event-driven-execution/README.md)

---

[← Previous](080-exe-002-dag-execution.md) · [Contents](../../README.md) · [Next →](082-exe-004-asynchronous-job.md)
