---
id: mem-007-memory-expiration
title: "MEM-007 · Memory Expiration"
sidebar_label: "058 · Memory Expiration"
sidebar_position: 58
description: "Retire records and derived copies according to explicit lifecycle rules."
---

# Chapter 058 · MEM-007 · Memory Expiration

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | MEM-007 |
| Name | Memory Expiration |
| Alternative names | Time-limited memory, record retirement |
| Primary type | A · Adaptation of conventional lifecycle management |
| Category | Memory and State Management |
| Secondary classifications | Privacy, cache consistency |
| Technical lineage | Time-to-live policies and invalidation |
| Maturity | Practiced |
| Implementation complexity | Medium for one store, high for derived content |
| Architecture layer | Memory gateway, policy service and cleanup workers |
| Supported autonomy | A0 inspection, A1 recommendation, bounded service writes under separate authority |
| Typical latency | Current policy check on reads, asynchronous cleanup |
| Typical cost | Lookup traffic, copy tracking, retries and reconciliation |

**Five-minute assessment.** Warm a cache with a permitted preference. Withdraw access without changing the cache key. Repeat the identical request. If the assistant still suggests the preference, record the source of the stale hit. Then ask the team to demonstrate when the last searchable copy disappeared. These are two different service measurements.

## 2. Intent (The "Why")

Stop using a record at its authorized boundary and account for the copies that outlive it. Model instructions cannot evict an embedding, invalidate a session summary or retract text already displayed. The application must control admission to context and track cleanup independently.

## 3. Motivation & Use Cases (The "When")

In Chapter 057 a service desk consolidated a preferred report channel. The team now discovers that a case assistant remembers the channel after the preference has expired. The profile screen is blank, yet the answer appears in the chat sidebar.

### Real-World Scenario

The desk stores an active preference in a database, a lookup result in a cache, a search entry in an index and a sentence in a case summary. A nightly deletion job covers the database. The summary writer never recorded its input version.

During discovery, open the same case as two advisers. Remove one adviser's permission. That adviser must lose access immediately at the next checked read while the other retains legitimate access. Now retire the preference itself. Both advisers must lose the suggestion even if the index is unavailable for cleanup. The field team measures unauthorized disclosures, time to exclusion and time to verified cleanup separately.

### When to Use

Adopt this pattern for time-limited preferences, temporary project knowledge or extracted case details that survive the original conversation. It is especially useful when caches, summaries or retrieval indexes update independently.

### When Not to Use

Do not purge a shared record because a single principal lost access. Do not promise physical erasure from systems outside the inventory. If a retention obligation prevents deletion, isolate the retained record from ordinary use and route it through the approved retention process.

### Preconditions and Dependencies

Establish an authoritative clock, stable record generations, a policy owner and an inventory of every writer and sink. Each destination must support conditional removal, generation-specific keys or a verified rebuild. Identify who reconciles unavailable destinations and who decides exceptions.

### Simpler Alternatives

For temporary data, avoid persistence. For one database with no derived copies, apply a deadline and current authorization predicate on every query, then run a scheduled purge. Add the tracking workflow only when copies or audit requirements warrant it.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Desk request] --> B[Gateway fetches policy and head]
  C[(Cached candidate)] --> B
  B -->|live and permitted| D[Admit to scoped context]
  B -->|unknown or denied| E[Omit value]
  F[Deadline or withdrawal] --> G[Commit retirement and cleanup work]
  G --> H[(Generation ledger)]
  H --> B
  G --> I[Worker checks each sink]
  I -->|target absent| J[Record receipt]
  I -->|timeout| K{Attempts left?}
  K -->|yes| I
  K -->|no| L[Operations review]
  J --> M{All sinks accounted for?}
  M -->|yes| N[Close cleanup]
  M -->|no| H
```

The read path evaluates the deadline itself, so a late timer cannot extend the lifetime. The worker checks a specific generation. A newer record at the same logical key must survive. Operations can repair a failed destination, but cannot reactivate retired evidence through the cleanup queue.

| Component | Responsibility | Inputs | Outputs | Owns | Failure implication |
|---|---|---|---|---|---|
| Gateway | Check each use | Principal, candidate, time | Admit or omit | Request context | Disclosure |
| Policy service | Resolve access | Scope, principal | Current decision | Grants | Omit on uncertainty |
| Ledger | Record retirement | Deadline, withdrawal | Marker and work | Generation, pending sinks | Work can be lost |
| Sink adapter | Remove selected version | Task | Absence receipt | Local copy | Residual data |
| Operations | Reconcile failures | Open receipts | Repair evidence | Exception queue | Unbounded cleanup lag |

## 5. Collaboration & Execution Flow (The "How")

Use a synthetic clock in seconds. Version 7 expires at second 100. The permitted interval excludes its right endpoint.

### Successful Execution

1. At second 99, authenticate an adviser and establish tenant, subject and report purpose. The cache returns version 7.
2. The gateway retrieves an active head for version 7, confirms permission and admits the value. The model receives only the permitted field.
3. At second 100 the same cache lookup succeeds. The deadline predicate now fails. The desk receives a blank selector even before any deletion executes.
4. The retirement transaction marks version 7 unavailable and records cache, index and summary work. The scheduler dispatches the pending set.
5. Each adapter removes its targeted copy and verifies absence. The coordinator records three receipts, closes the tracked cleanup and retains minimal audit evidence.

### Failure and Recovery Path

At second 90 a subject-level withdrawal can trigger the same process early. With the index down, cache and summary succeed. The pending set becomes `["index"]`. On recovery, recheck the index before removing anything. An earlier timed-out request might already have succeeded.

If a replacement version 8 is present in the cache, remove only version 7. In the lab a sink holds one version per key, so seeing 8 proves 7 is absent there. A vector index may contain both. Query all chunks tagged with the old generation and verify the count returns to zero.

### Termination Conditions

The gateway permits one decision per use and omits the field on timeout, cancellation, invalid policy or unknown time. The lab allows two passes per sink. Exhausted work escalates and stays retired. A production worker should stop at its lease deadline, persist outstanding work and release the lease. A repeated absence receipt closes the same task. No model, tokens or inference retries participate in retirement.

## 6. Implementation & Prompt Mechanics

Start at the final read before context assembly. An implementation that begins with the nightly deletion job can pass every cleanup test and still disclose an expired value for hours.

### Implementation Strategy

Key each copy by tenant, subject, purpose, field and immutable generation. Register a derivative before making it readable. Make the writer check the retirement marker again when publishing. A delayed summary job must discard output if any input retired during generation. A multi-source summary needs a dependency list so the worker can rebuild it without the excluded material.

### State Model

```python
from typing import TypedDict

class Retirement(TypedDict):
    version: int
    pending: set[str]
    tries: dict[str, int]
```

Production storage also needs the absolute deadline, retirement time, reason code, scope, sink inventory revision and a task receipt per generation and destination. Store just enough identity to prevent resurrection during replay. Put a separate retention policy on those markers.

### Input and Output Contracts

Each lab case specifies current time, principal permission, record withdrawal, cached generation and an array of unavailable destinations for each cleanup pass. The authoritative generation is 7 and the deadline is 100.

```json
[90,true,true,7,[["index"]]]
```

```json
{"hit":false,"state":"pending","pending":["index"],"remaining":{"index":7}}
```

`hit` means usable by this caller. `active` describes record lifecycle even when this caller is denied. `pending`, `escalate` and `cleared` describe cleanup of the target generation only. Empty pass lists simulate delayed dispatch. Fixtures accept nonnegative integer time, positive integer versions, actual booleans and registered sink names.

### Prompt Design

The optional desk assistant receives a filtered field or an empty result. Do not send the excluded value to explain why it was removed.

```text
System: Help an adviser choose a service-report channel.
Task: Use only the supplied current selection for this purpose.
If selection is empty, ask which channel the customer prefers.
Never infer a channel from older messages or explain a missing value.
Return one short question for the adviser. Do not send a report.
Selection: {{authorized_selection}}
```

Asking a neutral question avoids revealing that a previous preference existed. Remove stale conversation fragments before invocation. If clean context cannot be established, use a fixed question without a model.

### Control Logic

```text
on use: check scope, access, deadline, generation and retirement
on retirement: atomically block generation and enqueue known copies
on delivery: remove only that generation and verify absence
on incomplete work: retry within budget then assign an operator
on restoration: apply retirement markers before enabling readers
```

### Reference Implementation

This excerpt from `main.py` models the final predicate and a single cleanup pass. A blocked adapter produces no receipt.

```python
def readable(now, deadline, allowed, retired, version, cached):
    return (type(now) is int and type(deadline) is int
            and 0 <= now < deadline and allowed is True
            and retired is False and type(version) is int
            and type(cached) is int and version == cached > 0)

def sweep(record, copies, blocked, cfg):
    for name in sorted(record["pending"].copy()):
        if record["tries"][name] >= cfg["attempts"]:
            continue
        record["tries"][name] += 1
        if name in blocked:
            continue
        if copies.get(name) == record["version"]:
            del copies[name]
        record["pending"].remove(name)
```

`simulate` builds an isolated in-memory record per fixture. The dictionary deletion represents a conditional single-slot adapter. A remote implementation must enforce the generation condition at the destination atomically. A preliminary read followed by an unconditional delete introduces a race.

### Tool and Integration Contracts

Define `authorize(principal, scope, generation, purpose)` with a short deadline, for example 100 ms within the request budget. A missing response means omission. Use `remove(scope, generation, sink, task_id)` under a destination-specific worker identity and a separate two-second timeout. Accept only a matching generation-specific absence receipt. Deduplicate by scope, generation and sink. Persist the task and retirement marker together using a transactional outbox.

On AWS, a DynamoDB TTL attribute can help reclaim eligible source rows. AWS documents asynchronous removal, so evaluate expiry before using any returned item. Keep retirement work independently durable and prevent a source purge from deleting the only copy inventory.

### Production Controls

Bind time to a trusted service. If time confidence is lost near expiry, omit the field. Recheck authorization before releasing a delayed answer and before any business action. Cancel in-flight generation when practical. Previously disclosed text cannot be recalled.

Separate cleanup privileges from application reads. Monitor the oldest pending task, omissions caused by infrastructure, retired-generation hits and derivatives without parents. Restrict backup access and test retirement replay before a restore enters service. The offline exercise covers three active sinks only.

### Testing and Evaluation

Test the second before expiry, the exact deadline, a revoked principal, early withdrawal, a newer cache generation and a persistent sink outage. The companion explores 128 combinations of time, permission, retirement, version and adapter availability.

In a thirty-minute customer exercise, warm all three paths, suspend deletion, withdraw the record and inspect the actual model input. Require zero retired values in that input. Restore one destination and verify progress without reopening visibility. In staging, inject a late summary publication and a backup restore. Retain evidence of both checks.

### Quick Start

From the repository root, enter `patterns/mem-007-memory-expiration` before running these commands.

```sh
python3 main.py
sh verify.sh
```

The second case denies access while all three copies remain. The fourth keeps the record active but denies this principal. The seventh escalates an index failure. In the ninth, cleanup finishes with cache version 8 intact. Change the second case time to 99 to inspect the boundary, then restore the original fixture.

## 7. Trade-offs & Consequences

Immediate read exclusion and eventual cleanup place different demands on availability, evidence and ownership.

### Advantages

The gateway protects readers during destination outages. Per-sink receipts make residual work visible. Immutable generations allow a corrected preference to coexist with cleanup of the old one.

### Disadvantages

Fresh authorization adds request latency. A policy outage reduces personalization. Maintaining dependency links across summaries, embeddings and exports adds write traffic and creates sensitive metadata.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Stale hit | Cache bypasses policy | Revoked user sees value | Disclosure | Warm-cache test | Final read guard | Disable path and investigate |
| Resurrection | Late summary | Retired text returns | Repeated disclosure | Parent audit | Guard publication | Rebuild affected summaries |
| Wrong deletion | Reused key | New preference missing | Lost correction | Generation comparison | Conditional removal | Recover permitted version |
| False closure | Partial index scan | Residual chunks | Search leakage | Independent rescan | Complete pagination | Reopen task and purge |

### Cost and Performance Implications

Suppose 12,000 records retire daily with three destinations each. That creates 36,000 initial tasks. If 5% need one retry, plan for 37,800 adapter attempts plus verification reads. At 10 completed attempts per second the workload consumes 3,780 seconds of worker capacity. A synchronized midnight wave can therefore take over an hour despite a low daily average. Spread cleanup work while keeping deadlines exact.

For a serial 25 ms policy lookup and 5 ms cache read, budget 30 ms before assembly under those illustrative timings. Parallel independent lookups can approach 25 ms if nothing is released until both finish. Track cost per verified retirement and report the open backlog alongside it.

### Security and Governance Implications

Use opaque task identifiers and avoid copying retired content into failure logs. Distinguish ordinary exclusion, deletion from active stores and disposition of retained backups. A completion status for the first three sinks says nothing about unregistered exports. Escalate unknown destinations to the data owner.

### Production Readiness Checklist

- [ ] Deny a warm hit after permission withdrawal without deleting another user's valid record.
- [ ] Deny at the exact deadline with cleanup stopped.
- [ ] Demonstrate that a late writer cannot restore a retired generation.
- [ ] Show the repair owner an exhausted task and prove a newer copy survives.
- [ ] Rehearse restore and reconcile all registered destinations.

### Architectural Verdict

Use a read guard wherever the lifetime of permission can be shorter than the lifetime of a copy. Add verified cleanup when derivative stores retain the data. Avoid creating derivatives the team cannot locate or retire.

## 8. Related Patterns

Expiration governs eligibility across time. Related patterns determine what is stored, what enters a prompt and what survives a restart.

### Complementary Patterns

MEM-006 supplies evidence links. MEM-003 holds the current fact. MEM-008 must validate references again on recovery.

### Alternative Patterns

MEM-001 confines suitable details to one session. A stateless authoritative lookup can avoid durable assistant memory entirely.

### Conflicting Patterns

CTX-009 can evict content for space while leaving the source usable. Treating that eviction as deletion gives false assurance. A cache serving results without checking current permission defeats expiration.

### Pattern Variants

Use absolute expiry for fixed lifetimes. Use inactivity-based expiry only when qualifying activity is explicitly defined and capped by a maximum lifetime. A withdrawal marker handles early retirement independently of time.

### Pattern Composition Example

An adviser pauses a report review. The preference expires overnight. On restart, the checkpoint in Chapter 059 restores completed checks, resolves the field again and asks for a fresh choice. The retired preference stays out of the restored prompt.

### Further Reading

- AWS, [Using time to live in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html), describes the interval between logical expiration and physical deletion.
- IETF, [RFC 9111, Sections 4.2 and 4.3](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.2), defines HTTP freshness and validation. Application permission checks remain a separate responsibility.

[Open the companion project](../../patterns/mem-007-memory-expiration/README.md)

---

[← Previous](057-mem-006-memory-consolidation.md) · [Contents](../../README.md) · [Next →](059-mem-008-state-checkpointing.md)
