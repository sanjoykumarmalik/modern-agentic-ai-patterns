---
id: mem-005-shared-working-state
title: "MEM-005 · Shared Working State"
sidebar_label: "056 · Shared Working State"
sidebar_position: 56
description: "Coordinate concurrent updates through versioned common records."
---

# Chapter 056 · MEM-005 · Shared Working State

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | MEM-005 |
| Name | Shared Working State |
| Alternative names | Versioned case record, shared task state |
| Primary type | A · Adaptation of conventional distributed systems practice |
| Category | Memory and State Management |
| Secondary classifications | Coordination, optimistic concurrency control |
| Technical lineage | Conditional updates, compare-and-swap |
| Maturity | Practiced |
| Implementation complexity | Medium for one case, higher across stores |
| Architecture layer | Agent harness and transactional case service |
| Supported autonomy | A0 inspection, A1 proposals, bounded writes by authorized workers |
| Typical latency | One conditional write per contribution plus refresh on conflict |
| Typical cost | Transactional storage, evidence retention and rework on conflicts |

**Five-minute assessment.** Open a closed support case where an operator repeated a check. Compare the evidence timestamps with the case history. If both checks succeeded but saving the second erased the first, examine the write contract before changing the agent prompts. A single case owner with a queue may be enough. Use a common revision when several contributors must see and advance the same record independently.

## 2. Intent (The "Why")

Let several workers contribute to a case without silently discarding accepted work. Bind each proposed change to the revision the worker examined and decide explicitly what to do if the case has changed.

A prompt can ask a worker to preserve previous findings. It cannot show that worker a finding committed after the prompt was assembled. The store must test the revision and apply the change in one operation.

## 3. Motivation & Use Cases (The "When")

Chapter 055 established which method a service desk follows. Now two specialists can perform separate checks in parallel. The method tells each specialist what to verify. Who decides which findings survive?

### Real-World Scenario

A customer asks to change the destination for a replacement shipment. An identity specialist validates the requester. A second specialist checks the proposed delivery address. Both start with the same empty case.

The first saves a full form containing a successful identity check and a blank address result. The second saves a different full form containing a blank identity result and a successful address check. Each sees a successful save. The dispatch desk sees only one check and calls the customer again.

Reproduce the failure with two browser sessions and synthetic data. Pause both after reading the case. Save in each order. A reversal in which finding survives is powerful evidence of a stale replacement. Check the stored row as well as the interface, since a stale display can produce a similar symptom.

The improved desk accepts one field at a time. If the destination changes while the second specialist works, the service must reject evidence tied to the earlier address even when the address field is still empty.

### When to Use

- Workers finish at different times and need to observe each other's accepted findings.
- A downstream decision depends on a consistent combination of checks.
- The case service can enforce ownership and an atomic condition on writes.
- A worker can refresh inputs or hand the case to an operator after a conflict.

### When Not to Use

- A single workflow already owns every transition and workers only return values.
- The sole requirement is to record independent observations for later analysis. An append-only log may suffice.
- Writers cannot agree on an authority for the case. Resolve ownership before adding replicas.
- Most work invalidates another contribution. Serialize the dependent steps.

### Preconditions and Dependencies

Identify the case key, tenant, input revision, authorized source for each field and owner of exceptions. Specify which changes invalidate a finding. Obtain a store that can enforce the condition at mutation time. Agree on a maximum wait and a route for corrections to accepted results.

### Simpler Alternatives

Start with a parent process that waits for two results and writes once. This works if the parent can own recovery and nobody needs intermediate visibility. Independent field patches also prevent blank fields from erasing other fields. Add a shared revision when a change elsewhere in the record can invalidate the basis of a patch.

## 4. Structure & Participants (The "Who/What")

**Thirty-minute engineering assessment.** Trace a single proposal from the worker's read to the database predicate. Ask where a stale proposal can cross that boundary. Then trace how the caller learns whether its write committed.

```mermaid
sequenceDiagram
    participant I as Identity worker
    participant S as Case service
    participant D as Case store
    participant A as Address worker
    I->>S: Read case
    S-->>I: Revision 0
    A->>S: Read case
    S-->>A: Revision 0
    I->>S: Identity pass at 0
    S->>D: Fill empty identity if revision 0
    D-->>S: Committed revision 1
    S-->>I: Applied
    A->>S: Address pass at 0
    S->>D: Fill empty address if revision 0
    D-->>S: Zero rows changed
    S-->>A: Conflict
    A->>S: Refresh case
    S-->>A: Revision 1 and current inputs
    alt Same destination and valid evidence
        A->>S: Address pass at 1
        S->>D: Fill empty address if revision 1
        D-->>S: Committed revision 2
        S-->>A: Applied
    else Destination changed
        A->>A: Discard finding and repeat check
    end
```

| Participant | Owns | Must never assume |
|---|---|---|
| Worker | A finding and the inputs it examined | A successful check guarantees a successful write |
| Case service | Caller binding, validation, conditional update | Caller-supplied role proves authority |
| Store | Durable record and atomic predicate | An empty field implies fresh evidence |
| Harness | Retry limits, reconciliation and escalation | Every conflict can be retried |
| Dispatch policy | Independent release decision | Two checks constitute dispatch approval |

The diagram includes the refresh decision a production caller makes. The replay supplies that decision as the next event so either path can be examined without a live customer system.

## 5. Collaboration & Execution Flow (The "How")

The trigger is a completed check against a previously read snapshot. Each attempt returns an outcome. The case can remain open after a worker stops.

### Successful Execution

1. Bind both workers to one case and immutable destination revision. Both read revision zero.
2. Apply the identity result. Increment the revision in the same write.
3. Reject the address worker's old revision. Leave both fields unchanged.
4. Refresh the case. Compare destination, evidence validity, authority and procedure version with the original inputs.
5. If still valid and the field is empty, submit the address result against revision one.
6. Compute readiness from the committed pair. Present the case for an independent release decision.

| Attempt | Expected revision | Outcome | Stored revision | Identity | Address | Ready |
|---|---:|---|---:|---|---|---|
| Identity passes | 0 | applied | 1 | pass | empty | no |
| Address passes | 0 | conflict | 1 | pass | empty | no |
| Address resubmitted | 1 | applied | 2 | pass | pass | yes |

### Failure and Recovery Path

Change the incident slightly. While the address worker is checking apartment 17, the customer corrects the number to 71. A retry loop that merely fetches the new revision can now attach a valid finding to the wrong apartment. The revision check worked. The caller reused invalid evidence.

Keep a fingerprint or immutable reference for the exact inputs checked. In this example, bind address evidence to the normalized address, subject and validation policy. Recheck changed inputs. If a field already has a result, compare receipt IDs. Return the original outcome for a known identical request. Route incompatible evidence to correction review.

When a connection drops after submission, query the receipt before retrying. A conflict alone cannot distinguish a previous successful commit from another worker's contribution.

### Termination Conditions

Stop the attempt after an accepted update, invalid input or conflict. The fixture accepts at most eight attempts and two successful writes. In a pilot, permit one refresh per contribution, then transfer unresolved work to a named queue. End automatic progression on a negative finding. Expire abandoned cases under the customer’s own case policy. The replay can still collect evidence after a failure, but readiness remains false.

## 6. Implementation & Prompt Mechanics

Build the write boundary first. Add language generation only if operators need help interpreting the resulting record.

### Implementation Strategy

Use one row for one immutable request. Keep the worker-specific mutation narrow. Test the revision and empty target field in the same statement. Derive readiness at read time. Make corrections explicit by superseding the request and preserving the original decision history.

The fixture fixes the request at ID 1. Production systems must scope reads and writes to tenant, case and request generation. A replacement request gets a fresh generation even if a business case number is reused.

### State Model

| Field | Initial value | Transition rule |
|---|---|---|
| revision | 0 | Increment once per accepted contribution |
| identity | null | Identity worker fills once with pass or fail |
| address | null | Address worker fills once with pass or fail |
| ready | false | Derived from two passes |
| outcomes | Empty sequence | One entry per attempted mutation in replay order |

The number of populated fields equals the revision because this miniature model permits no other mutations. Remove that assertion if the same revision also tracks edits or withdrawals. Preserve the stronger invariant that a rejected mutation leaves the entire row unchanged.

### Input and Output Contracts

One replay contains one to eight update attempts for one bound case. Each event is a triple of authenticated role, expected revision and checked result. Identity owns the identity field. Address owns the address field. Results are pass or fail. Revision starts at zero.

The output contains a status per attempted write, final revision, both fields and ready. Null means unrecorded. Only two pass results produce ready. Each role can fill its own field once. Later changes need a separate correction process.

The first fixture uses the order shown above.

```json
[
  [
    "identity",
    0,
    "pass"
  ],
  [
    "address",
    0,
    "pass"
  ],
  [
    "address",
    1,
    "pass"
  ]
]
```

The expected result follows.

```json
{
  "outcomes": [
    "applied",
    "conflict",
    "applied"
  ],
  "revision": 2,
  "identity": "pass",
  "address": "pass",
  "ready": true
}
```

An invalid event is recorded without a write. An invalid batch length raises `ValueError` before the replay begins. A database exception propagates to the caller. Do not classify an infrastructure failure as a stale revision.

### Prompt Design

A deterministic view is sufficient for two fields. If a customer needs a narrative handoff, supply only the authorized committed projection to a read-only summarizer.

```text
System
Summarize a checked internal case snapshot. Copy revision, completed
check names and outstanding check names. Never change a check or infer
that the case is approved. If either evidence result is negative, flag
review. Return a short operator note.
Task
Current snapshot: {{snapshot_json}}
```

For revision one in the trace, a suitable note is “Revision 1. Identity passed. Address check outstanding.” Reject any note that invents approval, changes a result or omits a failure. Render the fields directly on disagreement. The model receives no write tool.

### Control Logic

The decision on refresh is more important than the retry delay.

| Refreshed observation | Next action |
|---|---|
| Same receipt already committed | Return prior outcome |
| Different receipt occupies field | Reconcile or request correction |
| Empty field, relevant inputs changed | Repeat the underlying check |
| Empty field, same inputs, permission withdrawn | Stop and record denial |
| Empty field, valid evidence, authorized and within budget | Submit once at refreshed revision |
| Unknown commit and no reliable receipt | Hold for reconciliation |

A client-side read followed by an unconditional update has a race between the two calls. Enforce the final check again at the store even after the refresh decision.

### Reference Implementation

The companion uses Python and SQLite. The role becomes a column name only after exact allowlist validation. Result and revision are bound values. The surrounding transaction completes before the function returns success.

```python
import json
import sqlite3
from pathlib import Path

def setup(db):
    db.execute("CREATE TABLE cases(id INTEGER PRIMARY KEY, revision INTEGER, "
               "identity TEXT, address TEXT)")
    with db:
        db.execute("INSERT INTO cases VALUES(1,0,NULL,NULL)")

def write(db, event):
    if type(event) is not list or len(event)!=3:
        return "invalid"
    role, version, result = event
    if (role not in ("identity","address") or type(version) is not int
            or not 0 <= version <= 2 or result not in ("pass","fail")):
        return "invalid"
    sql = ("UPDATE cases SET "+role+"=?,revision=revision+1 "
           "WHERE id=1 AND revision=? AND "+role+" IS NULL")
    with db:
        changed = db.execute(sql,(result,version)).rowcount
    return "applied" if changed==1 else "conflict"

def run(x, cfg):
    if (type(cfg["max_events"]) is not int or not 1<=cfg["max_events"]<=8
            or type(x) is not list or not 1<=len(x)<=cfg["max_events"]):
        raise ValueError("bad replay length")
    db = sqlite3.connect(":memory:")
    try:
        setup(db)
        outcomes = [write(db,event) for event in x]
        v,i,a = db.execute("SELECT revision,identity,address FROM cases").fetchone()
        return dict(outcomes=outcomes,revision=v,identity=i,address=a,
                    ready=i=="pass" and a=="pass")
    finally:
        db.close()
```

The in-memory replay models a chosen ordering. The companion also opens two connections to a temporary database, synchronizes the writers at a barrier and verifies that exactly one wins at revision zero. The losing field can be filled after a refresh because the test fixes all evidence inputs.

### Tool and Integration Contracts

Expose a scoped read returning the current representation and a strong entity tag. For an HTTP adapter, require `If-Match` on the patch and return `412 Precondition Failed` for a stale tag. A current tag with an already occupied field is a distinct business conflict. The small fixture combines both as `conflict`.

Derive the writable field from the authenticated service identity. Resolve evidence by reference and verify its binding. Commit a request receipt and audit event with the mutation. Store a digest of the request under the receipt key so reuse with different content cannot appear successful. Keep notifications downstream of commit.

### Production Controls

- Enforce tenant and request generation in the actual update predicate. Scope receipt lookup the same way.
- Use a consistent refresh read. An old replica can waste every retry.
- Track applied, invalid, conflicting and uncertain outcomes separately. Record observed and expected revisions without raw customer data.
- Treat a late negative correction as a reason to suspend release. Recheck the active generation at dispatch.
- Roll back by routing new work to a single writer while preserving the same conditional update boundary for work already in flight.

### Testing and Evaluation

Run the 12 supplied histories, the concurrent test and the ordered-pair evaluation. The evaluator explores 144 pairs from two roles, three revisions and two results. It checks revision cardinality and readiness. Exact fixtures additionally check preserved fields and status order.

| Pilot challenge | Pass condition |
|---|---|
| Pause both workers after reading, then reverse completion order | Exactly one first write wins in either order |
| Retry a failure as a success | Original failure survives |
| Change destination between check and retry | Old evidence cannot populate the new request |
| Lose the response after commit | Receipt lookup finds one committed mutation |
| Use the same case number in another tenant | Neither record nor receipt crosses scope |

The last three require the production adapter. A local race test gives no evidence about those controls.

For a pilot, compare matched sets of parallel cases before and after rollout. Divide cases with a repeated check caused by missing saved evidence by all eligible cases. Audit a sample of claimed savings against source receipts. Track false readiness and time to resolution alongside repeats. A reduction in repeats is harmful if the desk simply stops investigating missing evidence.

### Quick Start

Start at the repository root. Use Python 3.11 or newer.

```sh
cd patterns/mem-005-shared-working-state
python3 -m src.demo
sh scripts/check.sh
```

Inspect the first output for `applied, conflict, applied`. Then remove the final event in a separate experiment.

```sh
python3 - <<'PY'
import json
from pathlib import Path
from src.demo import run
events = json.loads(Path("examples/input.json").read_text())[0]
print(run(events[:2], {"max_events": 8}))
PY
```

Expect revision one, identity pass, address null and readiness false. Change the third event's result to `fail` and replay all three. Explain to the operator why revision two can still require review.

## 7. Trade-offs & Consequences

A conservative common revision trades additional refreshes for a clear decision point whenever the case changes.

### Advantages

Accepted work survives stale submissions. Partial progress is visible to a replacement worker. The revision trace helps operators distinguish a failed check from a failed save. The workflow can use inexpensive deterministic writes without sending the whole history to a model.

### Disadvantages

Independent contributions may conflict unnecessarily. An active case can consume a disproportionate share of retries. Write-once fields make corrections more expensive. A single revision cannot explain what changed unless the service retains history or input references.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Lost finding | Full replacement | Completed field vanishes | Repeat work | Compare receipts with row | Conditional patch | Rebuild from verified evidence |
| Incorrect reuse | Blind refresh | New address inherits pass | Wrong release | Compare input references | Bind evidence to inputs | Suspend and recheck |
| Stalled case | Repeated stale reads | Same version on retry | Queue delay | Refresh age | Consistent read and cap | Single writer |
| Ambiguous commit | Response lost | Duplicate submissions | Confusing history | Receipt lookup | Atomic receipt | Reconcile before retry |
| False readiness | Count completed fields | Failed check appears green | Premature release | Negative fixture | Require both passes | Hold affected cases |

### Cost and Performance Implications

Suppose 1,000 cases need two accepted writes each. If 150 incur one stale attempt and all refreshes succeed, the service processes 2,150 write attempts and 150 additional reads. At an illustrative 20 ms per refresh and 30 ms per replacement write, recovery adds 50 ms to each affected path, excluding queueing and repeated checks. The average across all cases is 7.5 ms. The affected operators experience the full delay.

If avoided repeat calls save 40 staff minutes while conflict review consumes 15, the net saving is 25 minutes per 1,000 cases before infrastructure costs. Replace those assumptions with observed handling times. Measure cost per correctly resolved case.

### Security and Governance Implications

A shared record need not expose all underlying evidence. Show the address worker only the status and inputs required for that task. Use opaque evidence references in logs, restrict access to the resolver and audit corrections. Revoke access to historical snapshots when the assignment ends. A valid revision proves neither authorization nor the truth of a finding.

### Production Readiness Checklist

- [ ] Demonstrate the original lost update with synthetic cases.
- [ ] Verify that all write paths enforce the same predicate.
- [ ] Exercise stale evidence, superseded requests and access withdrawal.
- [ ] Reconcile an uncertain commit using a scoped receipt.
- [ ] Confirm the downstream release service checks the active request.
- [ ] Test correction, operator takeover and single-writer rollback.
- [ ] Agree on repeat-work, latency and false-readiness thresholds.

### Architectural Verdict

Choose a case-wide revision if changes can affect several findings and conflicts are inexpensive. If most retries merely confirm disjoint changes, consider per-field revisions with a shared input generation. If work cannot safely overlap, use a single owner.

## 8. Related Patterns

The common record specifies how contributions become visible. Separate mechanisms decide who should work next and which facts should survive the case.

### Complementary Patterns

[MEM-004 · Chapter 055](./055-mem-004-procedural-memory.md) supplies the approved procedure. [TOL-007 · Chapter 050](./050-tol-007-idempotent-tool-execution.md) addresses duplicate requests after an uncertain response. [MEM-008 · Chapter 059](./059-mem-008-state-checkpointing.md) preserves execution progress at a recovery boundary.

### Alternative Patterns

[ARC-003 · Chapter 014](./014-arc-003-workflow-with-agent-steps.md) can collect results in a parent workflow. [MAC-006 · Chapter 076](./076-mac-006-blackboard.md) uses contributions to determine which specialist should act next. That scheduling decision is outside the versioned write contract.

### Conflicting Patterns

A session summary from [MEM-001 · Chapter 052](./052-mem-001-session-memory.md) must never replace the authoritative case row. Similarly, a parallel worker that writes back its entire private snapshot can erase a peer's contribution. Restrict it to a typed patch.

### Pattern Variants

Use a whole-case revision for coupled decisions. Use field revisions plus an input generation for independent checks. An append-only contribution ledger can support reconstruction when audit history matters more than immediate read simplicity.

### Pattern Composition Example

A service desk retrieves the procedure, runs two checks and commits their receipts under a common generation. After a restart the harness reads the latest case before scheduling missing work. A release service evaluates the current request separately. Chapter 057 examines which repeated observations deserve a place in longer-lived memory.

### Further Reading

- SQLite, [UPDATE](https://www.sqlite.org/lang_update.html), describes how the selection condition limits affected rows. Inspect the predicate in the example before adapting the schema.
- IETF, [RFC 9110, Section 13.1.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1), explains conditional requests with `If-Match` and prevention of lost updates.

[Open the companion project](../../patterns/mem-005-shared-working-state/README.md)

---

[← Previous](055-mem-004-procedural-memory.md) · [Contents](../../README.md) · [Next →](057-mem-006-memory-consolidation.md)
