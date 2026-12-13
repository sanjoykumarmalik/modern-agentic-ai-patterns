---
id: mem-008-state-checkpointing
title: "MEM-008 · State Checkpointing"
sidebar_label: "059 · State Checkpointing"
sidebar_position: 59
description: "Persist a consistent execution snapshot at a recovery boundary."
---

# Chapter 059 · MEM-008 · State Checkpointing

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | MEM-008 |
| Name | State Checkpointing |
| Alternative names | Execution snapshots, restart checkpoints |
| Primary type | A · Conventional engineering adaptation |
| Category | Memory and State Management |
| Secondary classifications | Recovery, transaction management |
| Technical lineage | Checkpoint recovery and atomic commit |
| Maturity | Established |
| Implementation complexity | Medium locally, high across services |
| Architecture layer | Agent runtime and durable state store |
| Supported autonomy | A0 inspection, A1 recommendation, bounded service writes under separate authority |
| Typical latency | A commit per boundary and validation on resume |
| Typical cost | Snapshot storage, receipt reads and replay |

**Five-minute assessment.** Ask an operator to stop a review immediately after the inspection result arrives. Restart on another worker. Can the operator demonstrate which work survived, which input revision it covered and why the next step is safe? If restarting a short read-only lookup costs less than maintaining that evidence, restart it.

## 2. Intent (The "Why")

Persist enough consistent state to resume from a known boundary after interruption. A chat transcript can describe an inspection as complete even when its result never committed. A checkpoint couples a progress position to the evidence that justifies it. It cannot establish the outcome of an unrelated external write.

## 3. Motivation & Use Cases (The "When")

An adviser begins a service-report review before a shift change. Identity and inspection checks take several minutes. A deployment interrupts the worker, and the replacement starts again. The customer is asked to repeat information already verified.

### Real-World Scenario

The team adds a field named “last completed step.” Occasionally a reviewer now sees a completed inspection with no receipt. The application updated the field and wrote the receipt in separate transactions. Reversing the order creates a different ambiguity if a worker disappears between writes.

For a synthetic case R7, freeze report revision D4. Check identity, inspection and totals in order. Commit the receipt and the position of the next check together. Keep the channel preference from Chapter 058 outside the saved state. Its lifetime and authorization can change while the case waits.

Measure repeated checks per resumed case, missing evidence at review and elapsed time from restart to the first safe action. Track denied resumes separately so an access failure cannot be counted as a fast recovery.

### When to Use

Choose checkpoints when earlier work is expensive, evidence can be validated later and useful boundaries exist between steps. Long document reviews, multi-page imports and interrupted data-quality checks are good candidates.

### When Not to Use

Avoid resuming from a snapshot of live permissions or an unverified model narrative. Skip checkpointing for cheap stateless operations. If the main risk is an uncertain payment or dispatch, first establish an external receipt and reconciliation protocol.

### Preconditions and Dependencies

Require a scoped run identifier, immutable input revision, versioned step definitions, transactional storage and stable evidence references. Determine which checks age independently of the source document. Assign a workflow owner to handle old schema versions and an operator to reconcile uncertain effects.

### Simpler Alternatives

Restart a small pure computation. Query a system that already records completed milestones. If an existing workflow engine supplies consistent history, use its recovery interface before introducing a second progress store.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Run or restart request] --> B{Current access?}
  B -->|no| X[Deny]
  B -->|yes| C[Read head and receipts together]
  D[(Checkpoint store)] --> C
  C --> E{Valid prefix and input?}
  E -->|no| F[Review or revalidate]
  E -->|yes| G{Checks remaining?}
  G -->|yes| H[Run one scoped check]
  H --> I[Commit receipt and cursor together]
  I -->|committed| D
  I -->|uncertain| J[Bounded restart]
  J --> B
  G -->|no| K[Resolve live preference]
  K --> L[Ask for channel or show draft for review]
```

The loop returns through the store. A replacement worker has no dependency on its predecessor's process memory. In production, check current authorization again before each protected operation. The draft still requires an adviser decision.

| Component | Responsibility | Inputs | Outputs | Owns | Failure implication |
|---|---|---|---|---|---|
| Entry service | Bind run to caller | Session, run | Scoped access | Authorization context | Wrong case |
| Runtime | Choose next position | Head, receipts | Check request | Execution lease | Duplicate work |
| Check adapter | Verify one item | Revision, step | Receipt | Source evidence | Incomplete prefix |
| Store | Commit one transition | Expected cursor, receipt | New head | Durable progress | Unsafe restart |
| Reviewer | Resolve exceptions | Evidence and reasons | Revalidation decision | Exception record | Stalled case |

## 5. Collaboration & Execution Flow (The "How")

Define cursor zero as “no checks committed.” Cursor two means positions zero and one both have valid receipts. It never means “the worker started step two.”

### Successful Execution

1. The entry service authenticates the reviewer, binds R7 to D4 and opens a run with schema 1 and cursor 0.
2. The runtime reads an empty prefix. It calls the identity adapter and receives `R7/D4/identity`.
3. The store checks the expected position, advances the head and inserts the receipt in one transaction. Cursor 1 becomes visible.
4. Inspection succeeds. The second transaction commits receipt `R7/D4/inspection` and cursor 2. The process exits before acknowledging completion.
5. A replacement verifies current access and D4, loads both receipts in order and selects `totals`. It does not repeat inspection.
6. After totals commit, the runtime checks the live preference. If it expired, the next instruction is `ask_channel`. Otherwise it offers the draft for human review. Neither branch sends the report.

### Failure and Recovery Path

Interrupt step 4 before inserting the receipt. The pending head change rolls back. The replacement sees cursor 1 and runs inspection again. This is safe here because inspection is read-only. If the source has advanced to D5, stop and revalidate the affected checks instead.

If the cursor says two but only one receipt exists, quarantine the run. Do not silently decrement the cursor. An absent receipt might reflect corruption or a previously completed external operation. Compare the primary evidence and restore a consistent snapshot under operator control.

### Termination Conditions

The sample performs at most three advances and one recovery decision. The deployment owner can limit automatic restart to two attempts per unchanged cursor and a ten-minute run deadline. Cancel on revoked access, invalid schema or exhausted time. Escalate a repeated failure without progress. Recovery uses no tokens. If a check invokes a model, persist consumed spend separately and charge retries to the original run budget.

## 6. Implementation & Prompt Mechanics

Implement one boundary first. Force a failure on each side of commit before adding more fields or an orchestration framework.

### Implementation Strategy

Keep the definition of a completed prefix deterministic. A single database transaction updates the run head conditionally and appends exactly one receipt. Read both tables in a single snapshot on recovery. Advance only when the check itself is complete. Persist a reference to evidence instead of raw prompts or model reasoning.

### State Model

```python
from typing import TypedDict

class Head(TypedDict):
    run: str
    schema_id: int
    source: str
    cursor: int

class Receipt(TypedDict):
    run: str
    pos: int
    receipt: str
```

The primary key on evidence is the pair of run and position. The ordered step list is part of the schema. Changing its order requires a version change. In production include tenant, policy dependencies, evidence expiry and workflow build identifier. A lease generation prevents a former owner from advancing after reassignment.

### Input and Output Contracts

The replay accepts attempted check count, interruption point on the final attempt, current source, permission and live preference availability.

```json
[2,"lost_ack","D4",true,true]
```

```json
{"next":"totals"}
```

The allowed interruptions are `none`, `gap` and `lost_ack`. Counts range from zero to three. Recovery returns a step name, `deny`, `review`, `revalidate`, `ask_channel` or `review_draft`. Consumers must reject unknown outputs. The lab models one prebound run and a separately supplied authorization decision.

### Prompt Design

No model selects the cursor. If a language assistant explains a restart, pass only the authorized display projection.

```text
System: Explain the service review status to an adviser.
Task: Use only completed_labels and next_label. Write one sentence
listing the completed checks and one sentence naming the next action.
If no checks are listed, say that no checks are confirmed.
Never infer a missing result, claim dispatch, or request credentials.
Do not call tools or change the supplied action.
Input: {{approved_display_projection}}
```

Suppress explanation entirely on denial. The label restriction limits accidental disclosure of internal identifiers. A fixed status template is preferable where localization is straightforward.

### Control Logic

```text
authorize and open one consistent snapshot
validate schema and source revision
require receipts to match the exact completed prefix
if finished then resolve live dependencies and return to adviser
otherwise run next check against pinned input
commit receipt and expected cursor transition atomically
after uncertainty read again before deciding whether to repeat
```

### Reference Implementation

The following function runs in the companion using Python's SQLite connection with its default implicit transaction handling for data changes. Do not switch it to autocommit without adding explicit transaction boundaries.

```python
def advance(db, run, source, pos, receipt, fault="none"):
    if type(pos) is not int or not 0 <= pos < len(STEPS):
        raise ValueError("position")
    if receipt != f"{run}/{source}/{STEPS[pos]}":
        raise ValueError("receipt")
    with db:
        changed = db.execute(
            "UPDATE head SET cursor=cursor+1 WHERE run=? AND source=? "
            "AND schema_id=? AND cursor=?",
            (run, source, CFG["schema"], pos))
        if changed.rowcount != 1:
            raise ValueError("stale")
        if fault == "gap":
            raise RuntimeError("interrupted")
        db.execute("INSERT INTO evidence VALUES(?,?,?)",
                   (run, pos, receipt))
    if fault == "lost_ack":
        raise RuntimeError("interrupted")
```

Raising inside the connection context rolls back the update. Raising after the context exits simulates a lost acknowledgement. The synthetic receipt string checks binding only. Real evidence must be retrieved from a trusted issuer and checked for authenticity, outcome and continuing validity.

### Tool and Integration Contracts

Use `check(run, source, position)` with a bounded timeout and stable operation ID. A read-only check can repeat against the pinned input. For a write, issue an idempotency key and query the destination on uncertainty. A checkpoint cannot atomically include an arbitrary remote side effect.

Expose `advance` only to an authorized runtime identity. Require the current lease and expected source, schema and cursor. Return the resulting revision. On a store timeout, use a fresh consistent read. If authority or freshness cannot be established, pause the case.

### Production Controls

Store tenant-bound evidence encrypted, forbid raw credential snapshots and restrict repair privileges. Use a transaction deadline shorter than the lease. Record restart reason, schema, cursor, prior attempt count and elapsed recovery time without customer text. Keep a migration fixture for every supported schema. Restore backups into isolation and replay withdrawals before making resumed cases visible.

### Testing and Evaluation

The harness exercises 72 combinations of attempted position, failure point, source, permission and preference. It also exits a child process during an uncommitted SQLite update, reopens the database and verifies that identity is still due. Separate tests inject inconsistent receipts, stale writes and an unknown schema. These checks do not simulate storage hardware failure.

For a thirty-minute field assessment, time a clean restart and a restart after each boundary. Count repeated calls and inspect the evidence shown to the reviewer. Require no skipped checks, no access after withdrawal and no dispatch on resume. Include a source change during downtime.

### Quick Start

From the repository root, enter `patterns/mem-008-state-checkpointing` before running these commands.

```sh
python3 main.py
sh verify.sh
```

Compare the third and fourth results. The same two attempts lead to `inspection` after a rollback and `totals` after lost acknowledgement. Change D4 to D5 in the fourth case to force `revalidate`. Restore it before running the golden comparison.

## 7. Trade-offs & Consequences

Choosing a boundary determines both how much work can be lost and how much evidence must remain available.

### Advantages

A replacement worker can independently verify progress. Operators can distinguish an interrupted transaction from a missing acknowledgement. Explicit step versions make incompatible changes detectable.

### Disadvantages

A checkpoint freezes assumptions about procedure order. Migrations, retention and receipt lookups create continuing work. Frequent commits add latency. A valid snapshot can still reference evidence whose business validity has expired.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Skipped check | Separate commits | Missing receipt | Unsupported review | Prefix validation | Atomic transition | Quarantine and rebuild |
| Duplicate work | Lost acknowledgement | Same check repeated | Delay or second effect | Operation receipt | Read before retry | Reconcile destination |
| Wrong resume point | Reordered steps | Unexpected label | Incomplete review | Schema gate | Version definitions | Migrate or restart |
| Stale authority | Saved grant | Former user resumes | Disclosure | Revocation replay | Live access check | Deny and investigate |

### Cost and Performance Implications

Assume 12 equal read-only checks at 20 seconds each and 50 ms per checkpoint. Saving each check adds 600 ms. Saving every three adds 200 ms but allows nearly 60 seconds of work to be lost, versus nearly 20. Under a uniformly timed single interruption, expected lost work is about half the interval. At a 5% interruption rate, finer checkpoints save about one second per run in expected recomputation at 400 ms extra commit time. Recalculate using observed failure timing and include evidence read costs. Compare total spend per correctly resumed case.

### Security and Governance Implications

A resume link identifies work and must confer no authority by itself. Validate the current caller and purpose before exposing progress. Treat old receipts as sensitive even after the source document expires. A withdrawn dependency can require revalidation or removal of the snapshot.

### Production Readiness Checklist

- [ ] Demonstrate both sides of a commit interruption.
- [ ] Reject a stale worker and unknown schema.
- [ ] Validate the entire prefix against current evidence.
- [ ] Retest with revoked access and expired preferences.
- [ ] Document the recovery owner and remote-effect reconciliation path.

### Architectural Verdict

Checkpoint a boundary when the team can state exactly what has become durable and what must be checked again. If that sentence includes “the model probably finished,” move the boundary to a verifiable receipt.

## 8. Related Patterns

A checkpoint answers where a worker may resume. The surrounding execution model determines which activities can safely run again.

### Complementary Patterns

MEM-005 coordinates competing writers. MEM-007 limits continued use of stored references. EXE-005 supplies broader replay and recovery semantics.

### Alternative Patterns

Recompute pure work when inexpensive. Reconstruct from a complete event history when replay is cheap and definitions are versioned.

### Conflicting Patterns

A free-running ARC-002 loop that resumes from unverified text can repeat actions. A dynamic plan under PLN-003 must invalidate affected receipts before reusing a positional cursor.

### Pattern Variants

Full snapshots favor quick reads. Incremental receipts reduce rewrite volume but require reconstruction. For parallel reviews, replace the linear prefix with a completed dependency set and validate every prerequisite before releasing downstream work.

### Pattern Composition Example

After a restart the desk verifies the inspection receipts and asks for a new report preference. The adviser then asks which report categories qualify for expedited delivery. Chapter 060 retrieves current policy passages for that separate knowledge question.

### Further Reading

- SQLite, [Atomic Commit in SQLite](https://www.sqlite.org/atomiccommit.html), explains transaction visibility and failure assumptions in rollback journal mode.
- Python, [Using the connection as a context manager](https://docs.python.org/3/library/sqlite3.html#how-to-use-the-connection-context-manager), documents commit and rollback behavior and the distinction between managing a transaction and closing a connection.

[Open the companion project](../../patterns/mem-008-state-checkpointing/README.md)

---

[← Previous](058-mem-007-memory-expiration.md) · [Contents](../../README.md) · [Next →](060-kno-001-retrieval-augmented-generation.md)
