---
id: tol-007-idempotent-tool-execution
title: "TOL-007 · Idempotent Tool Execution"
sidebar_label: "050 · Idempotent Tool Execution"
sidebar_position: 50
description: "Bind a business intent key to its payload and prior result."
---

# Chapter 050 · TOL-007 · Idempotent Tool Execution

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | TOL-007 |
| Name | Idempotent Tool Execution |
| Alternative names | Intent-keyed execution, idempotent receiver |
| Primary type | A · Adaptation of conventional distributed systems practice |
| Category | Tool Use and Enterprise Integration |
| Secondary classifications | Duplicate suppression, transactional receipts |
| Technical lineage | Idempotent APIs and retry-safe request processing |
| Maturity | Established |
| Implementation complexity | Medium in one database, high across independent effect owners |
| Architecture layer | Domain tool service and recovery boundary |
| Supported autonomy | A2 approved appointment booking in this example |
| Typical latency | Transaction and lookup on the first call, receipt lookup on a replay |
| Typical cost | Persistent intent records and indexed checks per attempt |

**Five-minute assessment.** Ask the scheduling team to disconnect the caller immediately after a reservation commits. Which identifier lets the next worker recover the original booking? If the answer is “look for a similar appointment,” the system cannot reliably distinguish a retry from a second legitimate request.

Chapter 049 validated the observation returned by a read. A write that loses its response raises a different question. Did this particular business intent already take effect?

## 2. Intent (The "Why")

Bind a stable business intent to its payload and committed outcome so that repeating the same request can return the original result without repeating the effect. Reject reuse of a committed key for different work.

A model may interpret a timeout as failure and propose booking again. Neither a prompt nor an attempt counter can tell whether a remote commit happened. The service that owns the effect must preserve enough evidence to settle the question.

## 3. Motivation & Use Cases (The "When")

An appointment desk offers two available slots. A customer approves S1. The booking service commits the appointment, but the network drops the response before the assistant can acknowledge it.

### Real-World Scenario

The existing workflow sends another booking request with a newly generated request ID. This time the slot is occupied. The desk tells the customer the slot is no longer available even though their own appointment occupies it.

The FDE separates the business intent from the transport attempt. The desk assigns K1 to the approved request and keeps it through retries. The booking service stores the key, authorized scope, slot and receipt together. A repeat of K1 for S1 returns receipt 1. A repeat of K1 for S2 is a conflict requiring the operator to examine the change.

Measure duplicate effects per approved intent, uncertain outcomes resolved without intervention and time to a confirmed receipt. Count the same receipt returned several times as one booking.

### When to Use

Use this pattern for writes that can be repeated by callers, queues or recovering workers. It is valuable when the effect is costly to reverse or a caller cannot determine whether a timeout occurred before or after commit.

### When Not to Use

Avoid a duplicate-suppression service for a pure local function without effects. Do not infer intent solely from identical payloads. Two people may legitimately request the same service at different times. Do not promise safe retries when a downstream provider offers neither an idempotency key nor an authoritative reconciliation path.

### Preconditions and Dependencies

Require an authenticated scope, an application-owned key generated once per approved intent, a canonical payload and a durable receipt. Establish the longest expected retry horizon and how delayed messages are handled after key retirement. Confirm which system owns the actual effect.

### Simpler Alternatives

A unique domain constraint can prevent two bookings for one slot. That preserves capacity but cannot tell the caller whether the existing booking belongs to its own earlier request. For an infrequent high-impact process, a manual receipt lookup before retry may be sufficient.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Desk workflow | Preserve approved intent | Customer choice | Key and payload | Intent record | New key on retry |
| Gateway | Recheck scope | Session and intent | Authorized request | Dispatch receipt | Unauthorized replay |
| Receiver | Compare prior payload | Scoped key, slot | Replay or new attempt | Transaction | Duplicate effect |
| Booking store | Enforce uniqueness | Appointment row | Booking ID | Slot occupancy | Double allocation |
| Reconciler | Resolve missing replies | Original intent | Confirmed outcome | Recovery state | False failure |
| Operator | Resolve changed intent | Conflict and history | New decision | Customer authorization | Wrong replacement |

```mermaid
flowchart TD
  A["Approved slot with stable key"] --> B["Authorize and begin transaction"]
  B --> C{"Committed intent exists?"}
  C -->|Yes| D{"Same slot?"}
  D -->|Yes| E["Return original receipt"]
  D -->|No| X["Conflict"]
  C -->|No| F{"Slot available?"}
  F -->|No| H["Occupied"]
  F -->|Yes| G["Insert booking with intent and commit"]
  G -->|Reply arrives| I["Return new receipt"]
  G -->|Reply lost| U["Unknown to caller"]
  U -->|Authorized retry with same key| B
```

The receiver checks for an existing intent before checking capacity. Otherwise a successful retry would find its own slot occupied and report the wrong result. The booking row carries both the effect and the evidence needed for replay.

## 5. Collaboration & Execution Flow (The "How")

The first scenario uses two attempts, one authorized actor and a fresh local database. The initial attempt simulates a lost reply after commit.

### Successful Execution

1. Intake confirms the customer choice and assigns K1 to S1. The trusted actor is desk7 in north.
2. The receiver begins a write transaction. It looks up north, desk7 and K1. No prior booking exists.
3. It checks S1 in north. The slot is free. The insert assigns booking ID 1 and stores the scoped key with the slot.
4. The transaction commits. The simulator then suppresses the successful reply. The caller sees unknown while the database contains one row.
5. The workflow retries K1 with the unchanged slot. The receiver finds the row and compares S1 with the original payload.
6. The response is replay with receipt 1. No new row is inserted. The operator can now confirm the original appointment.

### Failure and Recovery Path

Case 6 loses the first request before it reaches the database. The same retry now creates the appointment. The caller initially saw unknown in both cases. The receiver's stored evidence determines which recovery action is correct.

Case 9 loses a committed response and then tries K1 with S2. The mismatch is rejected. Repeating K1 with S1 still returns the original receipt. A true rescheduling request needs a separately approved workflow that addresses the existing booking. A fresh key alone would leave the earlier appointment in place.

### Termination Conditions

The replay runs at most eight attempts per scenario. Invalid arguments, payload conflict and occupied slot are terminal for that attempt. A created or replayed receipt settles the original intent. An unknown outcome permits bounded recovery with the same key.

Production must cap elapsed time, attempt count and retry spending. Stop on revoked authority, operator takeover, an expired retention window or repeated uncertainty without new evidence. A cancellation after commit requires a separate compensating action. Never ask a model to generate another business key to escape a conflict.

## 6. Implementation & Prompt Mechanics

Put the idempotency check at the service that can commit the business effect. A gateway cache alone cannot bridge a crash between a remote write and receipt storage.

### Implementation Strategy

For one database use a transaction containing the key lookup, effect and replayable result. This example stores the data in one row. The first uniqueness constraint protects the scoped intent. The second protects capacity independently of intent. Both are required because different keys may target the same slot.

The sample binds a key only on successful creation. An occupied response creates no row, so the local receiver can later accept that unused key for another slot. The desk should still allocate a fresh key for a genuinely changed approved intent. If the service promises stable failure replay, persist terminal failures in a separate intent table under a documented retention policy.

### State Model

```python
from typing import NamedTuple

class Intent(NamedTuple):
    tenant: str
    actor: str
    operation: str
    key: str
    payload_digest: str
    receipt_id: str | None
```

The operation is implicit in the booking table and the complete variable payload is the slot. A real booking must also bind customer, service, time zone, appointment duration and any price or location terms that change the effect. Canonicalize those fields before comparison. Exclude transport attempt numbers and transient trace IDs.

### Input and Output Contracts

Each replay is a sequence of one to eight attempts against a fresh database. Each attempt contains a trusted key, an approved slot and a simulation fault. Key is K1 or K2. Slot is S1 or S2. Fault is null, before or after. Each tenant has one shared capacity unit per slot. Actor and tenant are trusted session bindings.

The result contains outcomes and bookings. Every outcome has status and receipt. Created and replay carry the same booking identifier for a given committed intent. Unknown, conflict, occupied and invalid return no receipt. Bookings counts committed effects only. The laboratory keys and slot set are intentionally small.

```json
[
  {
    "key": "K1",
    "slot": "S1",
    "fault": "after"
  },
  {
    "key": "K1",
    "slot": "S1",
    "fault": null
  }
]
```

The expected result follows.

```json
{
  "bookings": 1,
  "outcomes": [
    {
      "status": "unknown",
      "receipt": null
    },
    {
      "status": "replay",
      "receipt": 1
    }
  ]
}
```

The fault value is a test control only. A production caller submits the approved payload under the workflow's stored key. The service derives tenant and actor from verified context. The small fixture key space is for readable examples. Use collision-resistant keys with a well-defined business lifetime in production.

### Prompt Design

The optional language stage proposes a slot before confirmation.

```text
System
Propose one appointment slot from the supplied availability. Return
only a JSON object with slot equal to S1 or S2. If the request is unclear,
return null. Never generate an intent key or claim a booking exists.
Task
Request: {{request_json}}
Available slots: {{slots_json}}
```

The application verifies availability, obtains consent and creates the intent outside the model. A recovery attempt loads the stored slot and key. It does not regenerate a proposal from the latest conversation, which may now describe a different desired appointment.

### Control Logic

```text
authorize the caller for the original intent
begin one write transaction
look up the scoped key
if found, compare the payload and replay or reject
otherwise enforce the independent slot constraint
insert the effect and receipt together
commit before returning success
recover any missing response using the same key
```

SQLite's immediate transaction mode acquires a write transaction before the lookup. Another writer may encounter contention. Production code needs bounded handling of database availability and lock errors while preserving the same intent.

### Reference Implementation

The Python implementation uses SQLite and explicit transactions. Each scenario starts with a fresh in-memory database. Two companion tests use a temporary file to exercise reopening and independent concurrent connections.

```python
import json
import sqlite3
from pathlib import Path

DDL = """CREATE TABLE IF NOT EXISTS booking(
  id INTEGER PRIMARY KEY, tenant TEXT NOT NULL, actor TEXT NOT NULL,
  intent TEXT NOT NULL, slot TEXT NOT NULL,
  UNIQUE(tenant, actor, intent), UNIQUE(tenant, slot))"""

def attempt(db, cfg, x):
    def reply(status, receipt=None):
        return dict(status=status, receipt=receipt)

    if (type(x) is not dict or set(x)!={"key","slot","fault"}
            or x["key"] not in ("K1","K2") or x["slot"] not in ("S1","S2")
            or x["fault"] not in (None,"before","after")):
        return reply("invalid")
    if x["fault"]=="before":
        return reply("unknown")
    binding = (cfg["tenant"],cfg["actor"],x["key"])
    with db:
        db.execute("BEGIN IMMEDIATE")
        prior = db.execute(
            "SELECT id,slot FROM booking WHERE tenant=? AND actor=? AND intent=?",
            binding).fetchone()
        if prior:
            if prior[1]!=x["slot"]:
                return reply("conflict")
            return reply("replay",prior[0])
        found = db.execute("SELECT 1 FROM booking WHERE tenant=? AND slot=?",
                           (cfg["tenant"],x["slot"])).fetchone()
        if found:
            return reply("occupied")
        cur = db.execute("INSERT INTO booking(tenant,actor,intent,slot) VALUES(?,?,?,?)",
                         binding+(x["slot"],))
        receipt = cur.lastrowid
    if x["fault"]=="after":
        return reply("unknown")
    return reply("created",receipt)

def run(x, cfg):
    if type(x) is not list or not 1 <= len(x) <= 8:
        raise ValueError("bad scenario")
    db = sqlite3.connect(":memory:")
    try:
        db.execute(DDL)
        outcomes = [attempt(db,cfg,a) for a in x]
        return dict(outcomes=outcomes,
                    bookings=db.execute("SELECT count(*) FROM booking").fetchone()[0])
    finally:
        db.close()
```

### Tool and Integration Contracts

Use `book(session, intent_key, approved_slot) -> BookingReceipt` and `lookup_intent(session, intent_key) -> IntentStatus`. Both require current authorization. A replay must not reveal another principal's receipt. Distinguish a caller-visible receipt from internal database identity when the latter is sensitive.

For an external scheduling provider, forward the same provider-supported intent key on every attempt. Persist the mapping before dispatch. If the provider cannot deduplicate, serialize recovery and query its authoritative transaction record. A local database transaction cannot atomically commit a separate provider's booking.

### Production Controls

Generate the key before any message can be redelivered. Persist it with the approved action and propagate it across worker restarts. Use a stable business principal if service workers change. In this lab the actor is part of scope, so changing it would create a different key namespace.

Retain intent evidence beyond the maximum permitted retry interval and account for delayed queues. Never delete the only deduplication record while the same message can still return. After cancellation preserve a tombstone or equivalent outcome history. Monitor key conflicts, replay rates, lock waits, unknown outcomes and time to reconciliation.

### Testing and Evaluation

The evaluator tries every combination of three initial fault controls drawn from normal, before and after, followed by one clean request. All 27 sequences end with one booking and receipt 1. The after control affects a new insert. An existing receipt is immediately replayable in this simulation.

The file-backed concurrency test releases two connections through a barrier. One creates the booking and the other replays it. The reopen test closes the connection after a lost committed reply, opens the same file and recovers the receipt. These checks exercise one local database and do not prove distributed provider behavior.

**Thirty-minute engineering assessment.** Compare cases 1 and 6. Reverse the order of the intent and occupancy checks in a disposable copy and observe why a retry can report occupied. Restore the original implementation. Then try a new key for the same slot and a changed slot under the same key.

Require one committed effect for duplicate requests, no silent acceptance of changed payloads and recovery of the original receipt after restart. Test key retention expiry, authorization changes and provider reconciliation separately.

### Quick Start

Start at the repository root. Use Python 3.11 or later with its SQLite module.

```sh
cd patterns/tol-007-idempotent-tool-execution
python3 -m src.demo
sh scripts/check.sh
```

The first sequence reports unknown then replay. The booking count is one. The evaluator prints 27 fault sequences. The file-backed tests use temporary directories and clean them up automatically.

## 7. Trade-offs & Consequences

Idempotent execution protects a specific effect under a specific key and retention contract. It does not make all repeated business actions harmless.

### Advantages

Workers can recover after a lost reply without inventing a new intent. Operators can distinguish their original booking from a competing one. Separate uniqueness rules protect both intent and capacity. Stable receipts simplify investigation.

### Disadvantages

Durable keys consume storage and require lifecycle management. Transactions can contend. An incomplete payload comparison can accept a changed request. A key scoped too narrowly can split one business intent across workers.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Duplicate booking | New key after timeout | Two receipts | Extra appointment | Intent audit | Persist key before send | Reconcile both records |
| False occupied | Check slot before key | Retry reports conflict | Customer confusion | Lost-reply fixture | Read intent first | Recover receipt |
| Changed work | Key reused with edits | Wrong slot accepted | Incorrect appointment | Payload comparison | Reject changes | Obtain new consent |
| Late duplicate | Key retired too soon | Old event creates new effect | Repeated booking | Queue-age review | Retention margin | Manual reconciliation |

### Cost and Performance Implications

Assume 10,000 initial intents and 400 lost replies after commit. Recovering each once produces 10,400 attempts but only 10,000 original effects when all other calls succeed. At an illustrative 1 KiB per retained intent, 30 days at that daily rate require about 293 MiB before indexes, replicas and backups.

Measure transaction time separately from provider latency. A replay can be cheaper than creation but still requires authorization and a consistent lookup. Compare cost per unique confirmed appointment against a manual process that investigates every uncertain response.

### Security and Governance Implications

An intent key is not a credential. Require authorization for both execution and replay. Protect receipt contents, restrict key visibility and prevent cross-tenant lookups. A revoked principal must not regain access by presenting an old key. Preserve enough evidence for dispute resolution without retaining unnecessary personal data.

### Production Readiness Checklist

- [ ] Generate and persist one stable key per approved intent.
- [ ] Bind every effect-changing argument.
- [ ] Test lost requests before and after commit.
- [ ] Race two independent workers and reopen storage.
- [ ] Distinguish occupied slots from replayed bookings.
- [ ] Define key retention, cancellation and provider reconciliation.

### Architectural Verdict

Use intent-keyed execution for repeatable business writes when the receiver can preserve authoritative outcomes. If the external effect cannot be deduplicated or reconciled, stop after an uncertain result and assign recovery to an operator.

## 8. Related Patterns

The pattern supplies a safe identity for repeated work. Other mechanisms decide whether to retry and how to undo a completed effect.

### Complementary Patterns

[TOL-005 · Chapter 048](./048-tol-005-tool-execution-gateway.md) controls dispatch. [REL-001 · Chapter 103](./103-rel-001-bounded-retry.md) bounds repeat attempts. [EXE-005 · Chapter 083](./083-exe-005-durable-execution.md) preserves the workflow state needed to recover the same key.

### Alternative Patterns

A domain uniqueness constraint protects capacity. [HUM-003 · Chapter 090](./090-hum-003-approval-gate.md) confirms user consent. Neither provides replay of a committed result by itself.

### Conflicting Patterns

A [REL-005 · Chapter 107](./107-rel-005-dependency-fallback.md) provider fallback after a timeout can bypass the original provider's intent ledger. Reconcile before switching unless both providers share an authoritative effect boundary.

### Pattern Variants

An effect row can store the key directly. A dedicated receipt table can retain successful and terminal failed outcomes. A provider-native key can extend duplicate suppression across a network boundary under the provider's retention contract.

### Pattern Composition Example

A scheduling assistant proposes a slot and the customer approves. The gateway records the intent and submits it. A lost reply triggers a bounded retry using the stored key. The original receipt supports confirmation. A subsequent cancellation follows [EXE-007 · Chapter 085](./085-exe-007-saga-and-compensation.md) where compensation is appropriate.

### Further Reading

- Amazon Builders' Library, [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/), discusses caller-provided request identifiers, retries and differing intent.
- SQLite, [Transaction](https://www.sqlite.org/lang_transaction.html), documents immediate write transactions and contention behavior. The companion tests that local mechanism only.

[Open the companion project](../../patterns/tol-007-idempotent-tool-execution/README.md)

---

[← Previous](049-tol-006-tool-result-validation.md) · [Contents](../../README.md) · [Next →](051-tol-008-sandboxed-tool-execution.md)
