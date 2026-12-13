---
id: exe-005-durable-execution
title: "EXE-005 · Durable Execution"
sidebar_label: "083 · Durable Execution"
sidebar_position: 83
description: "Record progress so interrupted work can resume without blindly repeating effects."
---

# Chapter 083 · EXE-005 · Durable Execution

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EXE-005 |
| Name | Durable Execution |
| Alternative names | Recoverable workflow, persisted execution history |
| Primary type | A · Adaptation |
| Category | Workflow and Execution Control |
| Secondary classifications | Checkpointed progress, idempotent effect recovery |
| Technical lineage | Workflow history replay and transactional records |
| Maturity | Established |
| Implementation complexity | Medium for one local store, high for external effects |
| Architecture layer | Workflow runtime and effect adapters |
| Supported autonomy | A0 recovery of bounded A1 work |
| Typical latency impact | Commit latency at selected recovery boundaries |
| Typical cost impact | Persistent history, receipt retention and recovery reads |

**Five-minute assessment.** Stop a worker just after the receiving service accepts an evidence packet. Before restarting, ask the team which record proves acceptance and which key a retry will use. If the only answer is a local completed flag, the most important failure window is still open.

## 2. Intent (The "Why")

Persist enough execution history to resume interrupted work without blindly repeating an effect. A process can disappear after another system accepts its request and before the caller records the reply.

A prompt or memory summary cannot settle whether a remote commit occurred. A recoverable workflow combines a stable operation identity, recorded inputs and a way to reconcile the receiving system. Recovery remains constrained by what the receiver can prove.

## 3. Motivation & Use Cases (The "When")

The worker in [Chapter 082](082-exe-004-asynchronous-job.md) has assembled D8 and terms26 into a review packet. It publishes the packet to the internal desk and stops before updating its job history. The queue redelivers the work. A naive worker publishes a second packet.

### Real-World Scenario

The field team identifies two distinct business records. The workflow owns the prepared packet and its acknowledgement. The receiving desk owns the accepted packet. Neither system shares a transaction with the other. A local checkpoint taken before sending proves intent only. One taken afterward may never be written.

The team chooses a stable operation key for each immutable packet revision. The receiver stores the packet under that key and accepts a repeated request only if the contents match. The desk measures duplicate visible packets, unreconciled operations and time to resume after a worker failure.

### When to Use

Use durable execution when work spans process lifetimes, includes costly steps or produces effects that cannot be casually repeated. It helps with queued investigations, long-running evidence assembly and workflows interrupted by deployment or human review.

### When Not to Use

A short pure calculation can simply run again. Do not assume an orchestration engine makes a remote endpoint idempotent. If the receiving system offers neither a stable key nor a reliable status lookup, uncertain completion may require manual reconciliation before any retry.

### Preconditions and Dependencies

Identify the unit of business effect, a durable store, an immutable input revision and the receiver's duplicate-handling contract. Define which observations can be replayed and which require fresh authorization. Establish how long receipts must survive and who can correct a conflicting record.

### Simpler Alternatives

Begin with one local transaction when all state and effects live in the same store. A unique record constraint can be enough. Move to a history plus receiver protocol when work crosses a transaction boundary. Use a managed workflow engine if timers, retries and resumable orchestration become substantial operational work.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Start or restart] --> B[Record or compare prepared packet]
  B -->|Payload conflict| H[Stop for investigation]
  B -->|Same revision| C{Acknowledgement recorded?}
  C -->|Yes| G[Return completed state]
  C -->|No| D[Submit using stable key]
  D --> E{Receiver decision}
  E -->|Different content| H
  E -->|New or identical| F[Persist acknowledgement]
  F --> G
  I[Worker interruption] --> A
```

The receiver and history are separate databases in the simulation. The same key reaches the receiver again after an interrupted acknowledgement. A unique row represents the complete simulated effect. There is no unprotected second action behind that row.

| Participant | Responsibility | Input | Output | Owns | Failure implication |
|---|---|---|---|---|---|
| Coordinator | Select operation identity | Case revision | Stable key | Logical work | Duplicate identities |
| History store | Retain intent and receipt | Prepared data | Recovery point | Workflow progress | Repeated work |
| Worker | Resume pending step | History | Submission | Attempt | Interrupted delivery |
| Receiver | Enforce key and content | Packet | Accepted row | Visible effect | Duplicate packet |
| Reconciler | Investigate mismatch | Two records | Recovery decision | Exception handling | Incorrect replay |
| Operator | Restore and observe | Run history | Verified recovery | Continuity | Silent divergence |

## 5. Collaboration & Execution Flow (The "How")

The demonstration deliberately stops real subprocesses at three boundaries. The resulting histories make the difference between an intended effect and a confirmed effect observable.

### Successful Execution

1. Start a worker for I42-v1. Insert the prepared payload under a key ending in prepare and commit it to history.
2. Look for the acknowledgement key. It does not exist on the first attempt.
3. Insert the packet under I42-v1 in the receiver database. Compare the stored content with the submitted content and commit.
4. Record the acknowledgement in history. The two databases now contain two history rows and one receiver row.
5. Open a fresh connection and resume. The prepared value matches. The acknowledgement exists, so the worker skips receiver submission.
6. Return the row counts for this isolated exercise. A real API should return the specific operation receipt, not global counts.

### Failure and Recovery Path

Terminate the child process immediately after the receiver commits. History contains only the prepared packet. A restart cannot tell from history whether the receiver has accepted it. It submits the same key and content. The receiver's unique constraint prevents a second row. The equality check confirms the earlier record represents the intended packet. The worker can now record the missing acknowledgement.

Change the payload while retaining the key. The history comparison raises an error before the changed packet can replace the old one. If the receiver already holds different content under that key, its own check fails. Investigate the collision. Minting a new key merely to evade the conflict risks publishing two inconsistent packets.

### Termination Conditions

The exercise launches one child and makes one recovery call per scenario. There is no infinite retry. Matching completion stops replay. A content mismatch stops with an exception. In production impose maximum attempts, a total recovery deadline and a spend ceiling. Suspend on access revocation, expired evidence, cancellation or an unresolved receiver outcome. A recorded irreversible effect may still need reconciliation after cancellation.

## 6. Implementation & Prompt Mechanics

Start with the smallest externally visible effect and work backward. A durable log of every model token is unnecessary here. A stable packet revision and an independently enforceable receiver key are essential.

### Implementation Strategy

Create two SQLite files in a fresh temporary directory. The history file stores preparation and acknowledgement records. The receiver file stores the accepted packet. Both use a primary key and a text value. The helper inserts only when the key is new, then compares the resulting content. A different value raises a conflict.

The process boundary is real. A subprocess uses an immediate exit after a selected commit. The parent checks its exit code and opens the files again. This tests restart after committed writes. It does not emulate simultaneous machine failure, storage corruption or a distributed network partition.

### State Model

```python
from typing import TypedDict

class Operation(TypedDict):
    run: str
    payload: str
    versions: list[str]

class Counts(TypedDict):
    history: int
    receipts: int
```

In a service include a tenant namespace, operation type, case revision, immutable artifact digest and workflow definition version. Persist nondeterministic decisions such as model-selected evidence before performing an effect. A new model response during replay may differ even when the prompt is unchanged. Reuse the approved artifact or begin a separately reviewed revision.

### Input and Output Contracts

Each scenario names a failure boundary. This example runs the most difficult interruption.

```json
["published"]
```

```json
[{"exit":23,"history":2,"receipts":1}]
```

Exit 23 is the deliberate child termination code. The two counts are measured after recovery. The normal child exits with zero. The fixture supports none, prepared, published and recorded. The experiment rejects an unexpected child exit. Each scenario uses its own empty directory so the counts are interpretable.

### Prompt Design

Recovery itself is deterministic. If an assistant helps an operator understand a disputed run, restrict its role to summarizing verified facts.

```text
System: Summarize the supplied operation records for a reviewer.
Distinguish preparation, receiver acceptance and local acknowledgement.
State which records are missing. A missing local acknowledgement alone
cannot establish that delivery failed. Do not suggest a new key, retry
the operation, modify a record or infer acceptance without evidence.
History: {{authorized_history}}
Receiver receipt: {{verified_receipt_or_unknown}}
```

The instruction discourages a common narrative mistake. Only the coordinator can authorize replay. Never pass a generated claim of acceptance to the history writer as a receipt.

### Control Logic

```pseudocode
validate the model, prompt and receiver schema versions
persist the version vector and content or compare both with the original
if acknowledgement already exists return completed
submit the identical operation key and payload
require the receiver to commit once or confirm an identical result
record the acknowledgement only after confirmation
on mismatch stop and reconcile both records
```

### Reference Implementation

This function uses the companion's transactional `store` helper and the deliberate `fault` hook. The latter terminates a process immediately. Run fault scenarios through the provided experiment wrapper so only the child process exits.

```python
def resume(folder, cfg, crash):
    key, payload = cfg["run"], cfg["payload"]
    with closing(sqlite3.connect(folder/"history.db")) as history, closing(
            sqlite3.connect(folder/"receiver.db")) as receiver:
        for db in (history,receiver):
            db.execute("create table if not exists ledger(id text primary key,value text)")
        versions = cfg["versions"]
        if versions != ["model-1", "prompt-2", "packet-3"]:
            raise ValueError("unsupported execution versions")
        prepared = json.dumps([versions, payload], separators=(",", ":"))
        store(history,key+"/prepare",prepared)
        fault("prepared",crash)
        done = history.execute("select 1 from ledger where id=?",(key+"/ack",)).fetchone()
        if not done:
            store(receiver,key,payload)
            fault("published",crash)
            store(history,key+"/ack","accepted")
            fault("recorded",crash)
        return {"history":history.execute("select count(*) from ledger").fetchone()[0],
                "receipts":receiver.execute("select count(*) from ledger").fetchone()[0]}
```

The two commits are intentionally independent. The receiver's row is the business effect in this lab. If a receiver inserts a row and then separately sends an email, a new uncertainty window exists between those operations. The row alone cannot prove email delivery. The downstream action needs its own delivery contract.

### Tool and Integration Contracts

Define `publish(operation_key, payload_digest, artifact_handle)` to return a stable receiver receipt for an identical replay and a conflict for a different digest. Require the receiver to enforce the key in the same transaction as its business record. An alternative is a reliable lookup by operation key that can settle an uncertain outcome before another attempt.

Set a per-call deadline, for example two seconds, within a longer workflow budget. After timeout record an unknown outcome. Query or replay through the same identity. Never infer that a timeout means no commit. Keep authentication fresh across restarts even when the recorded operation identity is unchanged.

### Production Controls

Protect histories and artifacts with tenant-specific access. Retain keys through the longest permitted recovery window. A receipt expiring before an old message can be redelivered reopens the duplication risk. Track age of prepared operations without acknowledgements, duplicate attempts, payload conflicts and manual recoveries. Test restoration of history and receiver data together. An acknowledged record in one restored database can outlive its counterpart in the other.

**Recovery across a deployment**

Suppose the recorded draft used model 1 and prompt 2, and the intake service has retired packet schema 2. The new worker accepts only `["model-1","prompt-2","packet-3"]`. Two tempting recovery paths are unsafe. Submitting the old request can violate the current contract. Relabeling the saved bytes with the new schema can change their meaning without review. The worker checks the supported version vector first. It then compares that vector and the exact payload against the committed preparation. Both checks precede receiver publication.

Quarantine incompatible runs. First reconcile any existing receipt under the original key. If intake accepted the packet, recover its acknowledgement through an authorized lookup. If intake establishes that no effect occurred, use a reviewed migration or prepare a new revision with fresh approval. If the outcome remains ambiguous, keep the case open. Record which decoder, operator and evidence justified the disposition.

The lab uses a conservative allowlist. A production team may allow reuse of a frozen draft after model retirement if the recorded bytes are independently verified and policy permits reuse. Never regenerate a reviewed packet silently. Historical records without a version vector need an explicit migration before replay.

### Testing and Evaluation

The retired-schema regression seeds a prepared record under packet schema 2. It tries the obsolete configuration and then a relabeled configuration. Both must leave one preparation, no acknowledgement and an empty receiver. A separate test changes each version component in turn.

The tests exercise a normal child exit and deliberate termination after preparation, receiver acceptance and acknowledgement. They also repeat an operation ten times, submit a changed payload, create a distinct revision and inject a conflicting receiver row. A successful check requires exactly one receiver row for each unique accepted operation.

For a thirty-minute exercise compare the protected receiver with a disposable baseline that appends on every request. Stop both workers after publication and count visible packets after restart. Then inspect whether evidence is reinterpreted during recovery. Require no duplicate packet and no silent content replacement. Add separate tests for concurrent attempts, power loss and disaster recovery before production.

### Quick Start

Start at the repository root.

```sh
cd patterns/exe-005-durable-execution
python3 main.py
sh verify.sh
```

The first child exits normally. The other three exit with code 23. All four recover to two history rows and one receiver row. Temporary directories are removed after each experiment. If a check fails, inspect subprocess permissions and confirm that Python can create SQLite files in the temporary directory.

## 7. Trade-offs & Consequences

Durability exchanges some execution speed and storage for a narrower recovery problem. The main design decision is which facts must survive the worker.

### Advantages

Stable operation identity allows safe replay against a cooperating receiver. Persisted evidence prevents an expensive model step from being repeated unnecessarily. Operators can distinguish a prepared packet from an accepted packet and focus on the missing acknowledgement.

### Disadvantages

History requires versioning, retention and access control. A receiver may not support idempotent submission. Restoring inconsistent snapshots can invalidate otherwise sound recovery assumptions. Old workflow definitions may need to remain executable while active requests drain.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Duplicate effect | Fresh key on retry | Two packets | Conflicting review | Group by case revision | Stable operation key | Reconcile duplicates |
| Lost acknowledgement | Worker exits after commit | Prepared only | Uncertain result | Receiver lookup | Idempotent receipt | Record confirmation |
| Changed replay | Model regenerated content | Same key, new value | Silent inconsistency | Digest comparison | Pin artifact | Review new revision |
| Expired receipt | Short retention | Old retry looks new | Repeated effect | Compare retention horizons | Preserve identity | Suspend old retries |

### Cost and Performance Implications

Assume 10,000 operations per day with two history records of 500 bytes each. Raw history grows by about 10 MB daily before indexes and backups. If 2% of workers restart and retaining an approved packet avoids a $0.05 regeneration, the saving is $10 daily. Compare that amount with the storage and transaction costs.

Three sequential commits at an illustrative 8 ms each add 24 ms before remote network time. A checkpoint after every small calculation could cost more than repeating the calculation. Place checkpoints at expensive decisions and externally visible boundaries.

### Security and Governance Implications

A replay must respect current permissions. A past authorization record is valuable evidence but may no longer authorize delivery. Keep sensitive packet contents in protected storage and use opaque handles where possible. Limit who may alter recovery history or force a new revision. Preserve an audit trail for manual conflict resolution.

### Production Readiness Checklist

- [ ] Identify the receiver's actual atomic effect.
- [ ] Stop a worker after acceptance and before acknowledgement.
- [ ] Reject the same key with changed content.
- [ ] Verify retention across the maximum replay horizon.
- [ ] Restore both stores and reconcile missing counterparts.

### Architectural Verdict

Use durable execution when repeating work is expensive or repeating an effect is risky. Bind every retried effect to a stable identity that the receiver can enforce. Require human reconciliation where the outcome remains unknowable.

## 8. Related Patterns

An accidental interruption and an intentional wait both need persisted progress. Only the intentional wait defines a specific signal that may resume work.

### Complementary Patterns

EXE-004 gives the caller a stable job handle. EXE-003 can carry the completion receipt. MEM-008 captures state at a recovery boundary.

### Alternative Patterns

Use a local transaction for one store. EXE-007 coordinates recovery across several separately committed business actions. A pure deterministic calculation can often be rerun without history.

### Conflicting Patterns

Uncontrolled model regeneration during replay can change the meaning of an approved operation. A generic retry wrapper that replaces the original operation key undermines duplicate protection.

### Pattern Variants

A checkpoint restores a snapshot and continues from it. History replay rebuilds workflow decisions from recorded events. A hybrid stores periodic snapshots plus later events to bound reconstruction time.

### Pattern Composition Example

The desk may intentionally pause before publishing a disputed packet. In that case a restart cannot substitute for permission to continue. Chapter 084 binds the resumption signal to the outstanding wait.

### Further Reading

- LangChain, [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence), describes checkpoints and recovery in a graph runtime. The companion implements an independent receipt protocol.
- SQLite, [SQLite Is Transactional](https://www.sqlite.org/transactional.html), describes transactional guarantees within a database. The two files in this exercise commit separately.

[Open the companion project](../../patterns/exe-005-durable-execution/README.md)

---

[← Previous](082-exe-004-asynchronous-job.md) · [Contents](../../README.md) · [Next →](084-exe-006-interrupt-and-resume.md)
