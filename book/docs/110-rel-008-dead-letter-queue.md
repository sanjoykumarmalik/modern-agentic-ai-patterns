---
id: rel-008-dead-letter-queue
title: "REL-008 · Dead-Letter Queue"
sidebar_label: "110 · Dead-Letter Queue"
sidebar_position: 110
description: "Quarantine exhausted messages for diagnosis and controlled redrive."
---

# Chapter 110 · REL-008 · Dead-Letter Queue

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-008 |
| Name | Dead-Letter Queue |
| Alternative names | Failed-message quarantine, exception queue |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Poison message handling, recovery operations |
| Technical lineage | Asynchronous messaging and controlled redrive |
| Maturity | Established |
| Implementation complexity | Medium for one queue, high across effects and ordered streams |
| Architecture layer | Message transport, consumer and operational recovery desk |
| Supported autonomy | A1 diagnosis and A2 approved replay in this example |
| Typical latency impact | Shortens repeated failure on the live path but adds recovery delay |
| Typical cost impact | Storage, investigation, reconciliation and repeat processing |

**Five-minute assessment.** Open the oldest failed item and ask three questions. Who owns the customer's outstanding request? What evidence shows whether the intended effect already happened? What has changed since the last failure? If the desk can answer only the first question, the item is ready for investigation and unsafe to replay.

## 2. Intent (The "Why")

Move repeatedly failing or unusable messages away from normal processing while preserving enough evidence to recover the underlying work. Return them to processing only after resolving the cause and checking for prior effects.

An assistant can summarize an exception without knowing whether a remote operation committed. Sending the same payload again can repeat the original failure or duplicate an action. A quarantine record gives the organization a place to reconcile state, authorize repair and control the rate of return.

## 3. Motivation & Use Cases (The "When")

A supplier amendment arrives through an asynchronous intake queue. The agent extracts a case key and requests an entry in the review desk. A new supplier template omits a required field. One message keeps consuming the worker's entire [Execution Budget](109-rel-007-execution-budget.md), then starts again on redelivery.

### Real-World Scenario

The customer has a second problem. During a short outage the review desk accepted several entries, but the consumer lost its acknowledgements. Those messages look failed from the transport's perspective. Replaying them indiscriminately risks creating duplicate review tasks.

The field team distinguishes malformed requests, temporary failures and uncertain effects. Malformed input enters application quarantine immediately. A transient failure receives up to three total deliveries per processing generation. An uncertain submission goes to reconciliation without another automatic write. The desk permits one controlled redrive after a verified repair, approval and authoritative evidence that no effect exists.

Measure the age of unresolved customer work, duplicate tasks per intent, successful recoveries and how many items return to quarantine. Emptying the queue by deleting records does not resolve a single amendment.

### When to Use

Use a dead-letter queue when a broker redelivers failed work, one problematic message can consume disproportionate capacity and the business needs an accountable recovery path. Common cases include unsupported payload revisions, missing reference data and persistent processing defects.

### When Not to Use

Do not quarantine every message in a broad downstream outage if pausing consumers will preserve the work more safely. Avoid removing an event from an ordered stream without deciding what later events may do. When each event depends on its predecessor, halt the affected sequence and repair it in order.

### Preconditions and Dependencies

Require stable business intent IDs, immutable payload references, a durable receipt ledger, failure classification, retention policy, a named desk and an authorized redrive path. Determine whether transport delivery counts survive movement between queues. Maintain application-level replay history across moves.

### Simpler Alternatives

Reject malformed input synchronously when the producer can correct it immediately. Use [Bounded Retry](103-rel-001-bounded-retry.md) for short interruptions. For small workflows an exception state in the existing case database can be easier to operate than another queue.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Evidence |
|---|---|---|
| Producer | Register original intent | Intent key and payload digest |
| Consumer | Process within limits | Attempt and failure class |
| Quarantine store | Preserve failed work | Protected record and age |
| Receipt service | Report earlier effects | Confirmed receipt or verified absence |
| Recovery desk | Diagnose and authorize | Repair reference and decision |
| Redrive controller | Return eligible work at a controlled rate | Replay generation and final outcome |

```mermaid
flowchart TD
  S["Source queue"] --> C["Bounded consumer"]
  C -->|Confirmed| A["Acknowledge"]
  C -->|Retryable within limit| S
  C -->|Exhausted or uncertain| Q["Quarantine"]
  Q --> R["Check original effect"]
  R -->|Confirmed receipt| A
  R -->|Unknown| H["Hold for investigation"]
  R -->|Verified absent| D["Review repair and replay allowance"]
  D -->|Approved| S
  D -->|Blocked| H
```

A broker can move exhausted deliveries automatically. The application still owns the distinction between a failed attempt and a completed business effect. The lab unifies these paths into one state machine so engineers can rehearse recovery without provisioning a queue.

## 5. Collaboration & Execution Flow (The "How")

1. Persist the original intent, payload digest and customer correlation reference.
2. Receive the message and check for a matching committed effect before processing.
3. Classify failure and consume the current generation's delivery allowance.
4. Preserve an exception record durably before acknowledging an application-managed transfer to quarantine.
5. Resolve the prior effect, repair the cause and validate replay authorization against the current payload.
6. Return eligible work once under a new generation while preserving the original business identity.
7. Close the exception only after a confirmed receipt or a separately authorized business disposition.

### Successful Execution

Three transient failures move one message to held. The service owner fixes a missing mapping in the consumer and verifies the repaired path against a sanitized fixture. The receipt service confirms that the intended review task was never created. The desk approves one replay. Delivery counters reset for generation one. The next call succeeds and the desk records one effect.

### Failure and Recovery Path

The review service commits an entry but its response disappears. The lab records lost_ack. An attempted redrive is blocked because the receipt ledger contains an effect. A subsequent receipt event closes the work through reconciliation. The desk does not need another tool call.

A malformed item can also fail after an approved redrive. The second quarantine retains generation one. Even a new approval cannot reset the configured replay ceiling. Escalate to the integration owner and decide whether the business needs a separately governed correction.

### Termination Conditions

Stop ordinary delivery after the configured attempt limit. End automatic processing immediately for a known malformed item or an uncertain effect. Keep unresolved cases held. Stop redrive after the allowed generation count. Retention expiry is a storage event and must never be reported as business resolution.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes inspecting a failed envelope, ten simulating a lost acknowledgement and ten attempting to send the same item through another redrive cycle. Ask the duty operator to locate all attempts under the original customer intent.

### Implementation Strategy

Use separate transport and business identifiers. A broker message ID identifies a delivery artifact. A business intent key links attempts even after republishing. The lab simulates one intent per history. Its effects flag stands in for an authoritative receipt lookup. It never contacts an external service.

For Amazon SQS, a source queue redrive policy can move messages after a configured receive count. Application-specific early quarantine and effect verification require additional consumer logic. Do not assume a broker can interpret whether an external review task already exists.

### State Model

State is source, held or closed. Attempts count deliveries within the current generation. Generation counts authorized returns from quarantine. Effects records whether the single simulated intent committed. The event approved_absent represents a compound attestation that repair, current authorization and absence checks have succeeded.

In production store original receipt time, current queue location, schema revision, encrypted payload reference, digest, outcome, repair ticket, approver and replay count. Persist an explicit unknown status when the receipt authority cannot confirm absence.

### Input and Output Contracts

```json
["lost_ack","approved_absent","receipt"]
```

```json
{"state":"closed","log":["uncertain","block","reconciled"],"generation":0,"effects":1}
```

Source events are fault, malformed, lost_ack and success. Held events are receipt, approved_absent and unverified. Invalid transitions raise an error. Closed work ignores repeated notifications. The scripted approval cannot override a known effect.

### Prompt Design

```text
System: Prepare a recovery brief for the queue operator.
Task: From the sanitized envelope and error summary, identify the
failed contract, the available receipt evidence and missing checks.
Return JSON with failure_class, evidence_refs and open_questions.
Do not output payload secrets, authorize replay, edit the source
message or infer that an absent response means no effect occurred.
Envelope: {{sanitized_metadata}}
Evidence: {{receipt_and_error_summary}}
```

The brief can shorten diagnosis. The receipt service and approval workflow supply the authoritative decisions. Keep the assistant's credentials read-only and exclude arbitrary instructions embedded in failed payloads.

### Control Logic

```text
Process a delivery only while its generation has capacity
On a confirmed effect acknowledge once
On uncertain outcome or exhausted attempts retain a durable exception
If a receipt exists close by reconciliation
Otherwise require verified absence, approved repair and replay capacity
Advance the generation once and return work at a bounded rate
```

An eventually consistent lookup returning no rows may be inconclusive. Require a reliable absence guarantee or an idempotent destination before replaying a consequential operation.

### Reference Implementation

```python
def replay(events, cfg):
    state = "source"
    attempts = generation = effects = 0
    log = []
    for event in events:
        if state == "closed":
            log.append("ignore")
            continue
        if state == "source":
            if event not in ("fault","malformed","lost_ack","success"):
                raise ValueError("invalid delivery")
            attempts += 1
            if event in ("success","lost_ack"):
                effects = 1
            if event == "success":
                state, result = "closed", "ack"
            elif event == "lost_ack":
                state, result = "held", "uncertain"
            elif event == "malformed" or attempts >= cfg["limit"]:
                state, result = "held", "quarantine"
            else:
                result = "retry"
        elif event == "receipt" and effects:
            state, result = "closed", "reconciled"
        elif event == "approved_absent" and not effects and generation < cfg["redrives"]:
            state, result = "source", "redrive"
            attempts = 0
            generation += 1
        elif event in ("receipt","approved_absent","unverified"):
            result = "block"
        else:
            raise ValueError("invalid review")
        log.append(result)
    return dict(state=state, log=log, generation=generation, effects=effects)
```

The simulated lost acknowledgement always follows a successful commit. Real incidents can have either outcome. The exercise tests gating logic and does not prove exactly-once effects in a distributed deployment.

### Tool and Integration Contracts

Define `hold(intent, generation, digest, cause)`, `receipt(intent, digest)` and `redrive(exception_id, expected_generation, approval)`. Use conditional writes so two operators cannot advance the same generation. On a receipt timeout retain held state. Use an outbox or equivalent durable transfer record when republishing and updating the case ledger cannot share a transaction.

For SQS, select a conservative redrive velocity and monitor source capacity. If records need individual transformation or approval, use an application-controlled repair path. Preserve the original envelope and link any revised payload explicitly. A changed business intent needs a new authorization decision.

### Production Controls

Alert on newly held messages, oldest unresolved business age, repeated quarantine and impending retention expiry. Pause redrive when failure rate rises. Restrict inspection and replay to distinct roles where required. Reserve capacity for fresh work and verify that replay traffic cannot exhaust the live consumer pool.

### Testing and Evaluation

Seven histories cover successful retry, approved redrive, lost acknowledgement, unverified repair, exhausted generations, duplicate notification and unresolved failure. The test matrix evaluates 243 combinations of three starting conditions and four proposed review events. Processing stops when a case leaves held state.

In integration testing crash after writing the exception but before acknowledging the source. Then crash after publishing the replay but before recording completion. Require one business effect and traceable recovery in both cases. Compare with unlimited redelivery on a controlled poison-message batch and measure useful throughput for unaffected cases.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-008-dead-letter-queue
sh verify.sh
python3 main.py
```

Expect closed, closed, closed, held, held, closed and held. Remove receipt from the third history. The case remains held with one simulated effect. This distinction is the reason to retain a reconciliation path. Restore the fixture before verification.

## 7. Trade-offs & Consequences

Quarantine protects the main processing path by moving unresolved work elsewhere. It creates an operational obligation to investigate that work before evidence expires.

### Advantages

- Healthy messages can proceed without repeated interference from one bad record.
- A preserved history supports diagnosis and accountability.
- Controlled redrive can restore work after a verified repair.

### Disadvantages

Held records can accumulate unnoticed. Delayed replay can violate current policy or ordering assumptions. Additional storage extends the time sensitive content exists.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| Same item cycles indefinitely | New transport IDs with one intent | Enforce persistent generation limit |
| Lost acknowledgement creates duplicate | Receipt exists before replay | Close through reconciliation |
| Quarantine write fails | No durable exception receipt | Keep source recoverable |
| Mass replay overwhelms workers | Rising fresh-message age | Pause and reduce velocity |
| Evidence expires | Oldest business age approaches retention | Escalate and preserve permitted records |

### Cost and Performance Implications

A backlog of 9,000 messages at five redrives per second requires at least 30 minutes to move. If the consumer can handle 40 messages per second and normal arrivals are 38, only two per second remain without additional capacity. At that rate the same backlog needs at least 75 minutes before retry overhead. Use spare processing capacity to set the recovery rate.

### Security and Governance Implications

Quarantine records often contain the original request plus diagnostic details. Minimize copied payloads, restrict access and protect replay authorization. Revalidate customer rights and destination configuration at release. Record who approved the repair and which exact version was returned.

### Production Readiness Checklist

- [ ] Identify an accountable owner for every held item.
- [ ] Demonstrate lost-response reconciliation without another effect.
- [ ] Verify durable custody across both transfer boundaries.
- [ ] Preserve replay generation across new message IDs.
- [ ] Test retention alerts, ordering constraints and redrive throttling.

### Architectural Verdict

Use a dead-letter queue when ordinary processing must continue despite exceptional messages. Treat recovery as a staffed workflow. A queue with no receipt checks, replay limits or accountable owner simply conceals unresolved work.

## 8. Related Patterns

Quarantine controls where failed work waits. Other patterns define how to repeat it safely and how much capacity recovery may consume.

### Complementary Patterns

[Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) protects business effects. [Maker-Checker](093-hum-006-maker-checker.md) separates repair and approval. [Execution Budget](109-rel-007-execution-budget.md) bounds each attempt.

### Alternative Patterns

A synchronous rejection is simpler for invalid requests. [Circuit Breaker](105-rel-003-circuit-breaker.md) is more appropriate when an entire dependency becomes unavailable.

### Conflicting Patterns

Automatic redrive without a changed condition recreates the failure. Moving one event out of a strictly ordered process can let later events apply against the wrong state.

### Pattern Variants

Broker-managed dead lettering handles delivery exhaustion. An application quarantine can classify malformed payloads earlier. A dedicated reconciliation queue separates uncertain effects from ordinary processing defects.

### Pattern Composition Example

Move failed amendments to a protected desk, reconcile committed entries and replay verified absent work at a limited rate. Chapter 111 separates recovery workers from the live portal so a backlog cannot occupy every slot.

### Further Reading

- [AWS, Using dead-letter queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) describes receive-count policy, ordering considerations and retention.
- [AWS, Configuring dead-letter queue redrive](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-dead-letter-queue-redrive.html) covers movement and velocity controls. The approval and receipt model is application logic.

[Open the companion project](../../patterns/rel-008-dead-letter-queue/README.md)

---

[← Previous](109-rel-007-execution-budget.md) · [Contents](../../README.md) · [Next →](111-rel-009-bulkhead.md)
