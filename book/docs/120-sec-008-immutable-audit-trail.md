---
id: sec-008-immutable-audit-trail
title: "SEC-008 · Immutable Audit Trail"
sidebar_label: "120 · Immutable Audit Trail"
sidebar_position: 120
description: "Retain protected action evidence under a defined retention policy."
---

# Chapter 120 · SEC-008 · Immutable Audit Trail

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | SEC-008 |
| Name | Immutable Audit Trail |
| Alternative names | Write-once audit records, retention-protected event history |
| Primary type | A · Adaptation of conventional engineering |
| Category | Security, Safety and Governance |
| Secondary classifications | Evidence preservation, integrity verification and reconciliation |
| Technical lineage | Write-once storage and linked event digests |
| Maturity | Established |
| Implementation complexity | High across independent writers, retention owners and reviewers |
| Architecture layer | Governance at action admission, execution and evidence storage |
| Supported autonomy | A0–A3 where evidence is required, A2 in the example |
| Typical latency impact | Higher when receipt durability is on the critical path |
| Typical cost impact | Higher for retained copies, independent verification and retrieval |

**Field test.** Ask the team to reconstruct a disputed release after the live case has been corrected. Then ask how an investigator knows that the last receipt is present. A list of internally consistent events answers only part of the question.

## 2. Intent (The "Why")

Retain a protected, independently verifiable account of consequential decisions and effects for a defined period. Make corrections visible as later records and distinguish a missing event from an event reporting failure.

The assistant's final answer cannot establish who approved a release or whether a connector accepted it. A protected record preserves what the writer asserted. It cannot make a false assertion true or supply an event that nobody recorded.

## 3. Motivation & Use Cases (The "When")

A support supervisor disputes whether an outbound replacement notice was approved before it left the service desk. The current case screen shows the corrected wording and a recent timestamp.

### Real-World Scenario

The desk stores one mutable status per notice. An operator approved version 4, a sender returned a receipt, and a later correction produced version 5. By afternoon, the screen shows only the correction. Ordinary diagnostic traces were sampled. Neither source can reliably establish the order of events.

An investigator needs the approved candidate reference, operator authority, policy revision, sender receipt and later correction. The proposed service retains minimal evidence separately from the operational case. Measure the fraction of disputed releases reconstructable from independent records, the time to assemble them and the number of unresolved gaps. The scenario is illustrative.

### When to Use

Use protected history when the customer requires a defined retention period, independent investigation, separation of evidence custody from application administration, or reconstruction across several systems. Ask which decisions must stop if the evidence writer is unavailable.

### When Not to Use

Do not retain every conversation by default. Avoid an irreversible retention setting while the owner cannot state what belongs in the record or when it may expire. For short-lived debugging, sampled traces and ordinary access controls may be sufficient.

### Preconditions and Dependencies

Agree on an event vocabulary, trusted time source, actor identifiers, approval references, idempotency keys and a retention schedule. Assign separate responsibility for writing, setting retention, reading evidence and validating integrity. Ensure a downstream system can confirm an effect independently.

### Simpler Alternatives

Start with the authoritative application's existing audit facility. Test whether it preserves prior versions, covers all execution paths, enforces the required retention and supports independent retrieval. Add an external trail only for an identified gap.

## 4. Structure & Participants (The "Who/What")

Separate evidence creation, preservation and checking. An append-only API is one interface control. The storage service must independently enforce retention for the protected versions.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Action gateway | Bind intent to approval | Candidate and authority | Proposed and approved events | Intent key | Hold dispatch |
| Evidence writer | Validate and order | Minimal receipts | Sequenced records | Stream head | Stop or reconcile |
| Retained store | Protect versions | Sealed records | Durable references | Retention metadata | Evidence unavailable |
| Independent custodian | Pin checkpoints | Stream count and digest | Trusted anchor | Anchor history | Tail uncertain |
| Sender | Perform authorized effect | Approved intent | External receipt | Delivery status | Outcome unknown |
| Verifier | Reconcile and inspect | Versions, anchor, receipts | Findings | Review report | Investigate gaps |

```mermaid
flowchart TD
  A["Proposed notice"] --> B{"Exact approval valid?"}
  B -->|No| X["Withhold"]
  B -->|Yes| C["Append pre-dispatch evidence"]
  C --> D{"Protected write confirmed?"}
  D -->|No| X
  D -->|Yes| E["Sender with intent key"]
  E --> F["Append outcome or unknown"]
  F --> G["Retained versions"]
  C --> G
  G --> H["Independent checkpoint"]
  H --> I{"Verify and reconcile"}
  G --> I
  E -->|External receipt| I
  I -->|Gap| J["Investigate and append finding"]
  J --> G
  I -->|Match| K["Close review"]
```

The sender waits for durable evidence of authority. A later outcome failure cannot undo a delivery. Reconciliation closes that gap with a new finding. The independent checkpoint protects a specific prefix of the stream. Events beyond it need a later checkpoint.

## 5. Collaboration & Execution Flow (The "How")

Consider release `r8` in the service desk stream. The exercise compresses the production receipt to four fields so an engineer can inspect every byte that contributes to its digest.

### Successful Execution

1. The operator proposes candidate `p4` for release `r8`.
2. The gateway validates the actor, tenant and candidate reference.
3. The writer assigns event `e1` to the proposal.
4. A separate approval service verifies consent and provides an approval reference.
5. The writer appends `e2` for the approved candidate.
6. The gateway confirms the required records are protected before dispatch.
7. The sender accepts the intent key and returns a delivery receipt.
8. The writer appends `e3` recording release of `p4`.
9. The desk later corrects the case to `p5`. Event `e4` describes that correction.
10. The custodian pins count four and the final digest for this stream.
11. The verifier rebuilds the history and compares it with the checkpoint and external evidence.
12. The investigator reports that version 4 was released. A correction alone provides no evidence that version 5 was ever sent.

### Failure and Recovery Path

Assume the sender accepts the notice just before the evidence service becomes unavailable. Mark the intent unresolved in the operational store. Query the sender with the same intent key. If it confirms acceptance, append a reconciliation event carrying the original occurrence time, later recording time and receipt reference. Never backdate the append sequence or create a second delivery to make the log complete.

If no independent confirmation is possible, preserve the unknown state and assign an investigation. An intact digest chain containing only the proposal and approval would still be incomplete as a business record.

### Termination Conditions

Admission ends on missing approval, exhausted evidence budget, cancellation, deadline or failed protected write. The dispatcher permits a single business intent. A reconciler applies a fixed attempt limit and escalates unresolved cases. A verifier stops at the selected checkpoint or first mismatch and reports the affected range. No model inference is required.

## 6. Implementation & Prompt Mechanics

Make retention a storage property and verification a separate operation. The local exercise isolates verification so that its limitations can be demonstrated without provisioning infrastructure.

### Implementation Strategy

Partition by tenant and stream. Give one sequencer authority to advance each stream head, using conditional writes against the previous revision. Deduplicate event IDs and reject conflicting reuse. Seal batches with sequence ranges and version references. Keep an independently protected manifest of the expected count and head for each completed range.

Define whether admission requires a sealed batch or an individually protected write. If evidence must be protected before an action, an ordinary outbox awaiting archival leaves a gap. Wait for a protected receipt or withhold the action. Retain the outbox for recovery if useful.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Evidence:
    stream: str
    event_id: str
    intent: str
    actor_ref: str
    candidate_ref: str
    approval_ref: str
    kind: str
    occurred_at: str
    recorded_at: str
    policy_revision: str
    external_receipt: str | None
```

Use UTC timestamps with defined precision. Sequence represents append order within a stream. Cross-service order needs causal references. Record the predecessor event for a correction and keep the referenced evidence available for its approved lifetime.

### Input and Output Contracts

The local row contains event ID, intent, kind and candidate. Each value must be a nonempty string. IDs are unique in a batch. The production writer must additionally enforce allowed transitions, issue authenticated receipts and validate required fields by kind.

```json
["e3","r8","released","p4"]
```

With the supplied stream configuration and four fixture events, the checkpoint is:

```json
{"count":4,"head":"f3b590f6b6452fb7853127a9b1a6fa31e0f0d4a81952c2d71140b5b55d8ced30"}
```

A verifier must obtain this expected value from the independent custodian. Computing both sides from the file under review establishes no independent evidence.

### Prompt Design

An investigator may ask for a narrative after deterministic checks. Keep the model away from evidence writes.

```text
System: Summarize the supplied verified event references in append order.
Cite each event ID. Distinguish proposal, approval, delivery and correction.
If a receipt is missing or verification failed, identify the unresolved
range. Never infer delivery from an approval or a later correction.
Task: Produce a short review note for the named intent.
Intent: {{intent_ref}}
Verified references and findings: {{approved_review_projection}}
```

The distinction between delivery and approval prevents a common narrative error. Validate cited IDs against the supplied set. Keep generated notes separate from the evidence and require a reviewer to resolve discrepancies.

### Control Logic

```pseudocode
validate event and reserve its identity
append under expected stream revision
confirm protection and capture storage version
advance checkpoint through independent custody
verify retained prefix against trusted count and head
reconcile actions against receipts from outside the stream
append findings without changing earlier records
```

A lost acknowledgement calls for a lookup by event ID. When the stored content matches, return the original receipt. Conflicting content requires investigation.

### Reference Implementation

The companion uses SHA-256 over fixed JSON serialization. Include `import hashlib, json` before this excerpt when copying it. The first predecessor binds the configured stream and format to the history.

```python
def digest(obj):
    raw=json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()

def build(events,cfg):
    head=digest(cfg)
    seen=set()
    rows=[]
    for i,event in enumerate(events,1):
        if (type(event) is not list or len(event)!=4
                or any(type(x) is not str or not x for x in event)
                or event[0] in seen):
            raise ValueError("invalid receipt")
        seen.add(event[0])
        row={"seq":i,"previous":head,"event":event.copy()}
        head=digest(row)
        rows.append(row)
    return rows,{"count":len(rows),"head":head}

def verify(rows,anchor,cfg):
    try:
        rebuilt,end=build([r["event"] for r in rows],cfg)
        return digest(rows)==digest(rebuilt) and digest(end)==digest(anchor)
    except (KeyError,TypeError,ValueError):
        return False
```

The verifier reconstructs every sequence and predecessor from the event list. Comparing serialized digests also distinguishes a Boolean from an integer sequence. The sample fixes Python serialization and simple value types. For multiple languages, agree on canonical encoding and publish cross-language test vectors. The in-memory implementation provides neither protected storage nor a signature.

### Tool and Integration Contracts

Use `append(event_id, expected_head, event)` with a scoped writer and `read_version(stream, sequence, version_ref)` with a separate reviewer identity. Protect checkpoints under an independent authority and verify the custodian's identity. Bind each checkpoint to the stream, batch range and format. Require freshness evidence so an old valid checkpoint cannot silently stand in for today's expected range.

On AWS, evaluate S3 Object Lock for retained object versions. Governance mode permits specially authorized bypass. Compliance mode imposes stronger restrictions for the retention period. Confirm the exact version ID, mode and retention date after writing. Reading only the latest key can select a different version. Test lifecycle behavior with disposable synthetic objects and approved retention settings before adopting an enduring policy.

### Production Controls

Keep encryption keys available throughout authorized retention. Separate writer and retention administration. Restrict access to manifests, receipts and any mapping back to personal information. Track age of the latest independent checkpoint, gap count, duplicate IDs, pending reconciliation and retrieval latency.

Use synthetic releases to rehearse evidence restoration. Pause new consequential dispatches if mandatory evidence cannot be secured. Preserve existing versions during rollback. A new writer revision starts with a documented transition from the last verified checkpoint.

### Testing and Evaluation

Compare the mutable case view with the retained history after a correction. The former shows version 5. The latter should identify the approved and released version as 4. Exercise edits to every fixture field, truncation, reversal, duplicate receipts and a fully recomputed alternate history.

Require detection of all modified fixtures against the trusted checkpoint. Also demonstrate that replacing both the history and its checkpoint passes local verification. This test locates the trust boundary. In deployment, separately test retention enforcement, missing final events, stale manifests, access separation and sender reconciliation.

### Quick Start

Start at the repository root.

```bash
cd patterns/sec-008-immutable-audit-trail
python3 main.py
sh verify.sh
```

Expect count four and only `original` to verify among six histories. Inspect `test_trust_limit` to see why an independently retained checkpoint matters. No protected bucket or cloud trail is created.

## 7. Trade-offs & Consequences

The evidence path adds cost on every action to answer a question that may arise only months later. Make the expected reconstruction explicit.

### Advantages

Investigators can distinguish what was proposed, what was authorized and what was observed. Corrections remain visible. Independent checkpoints support repeatable integrity checks after storage migration.

### Disadvantages

Protected mistakes can persist. A synchronous receipt adds latency and another dependency. Checkpoint custody, key availability, retention expiry and restoration need named operators.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Missing tail | Last batch absent | Short count | Incomplete review | Independent manifest | Pin expected range | Restore retained version |
| Unrecorded effect | Writer unavailable after send | Approval without outcome | Duplicate risk | Sender reconciliation | Stable intent key | Append confirmed finding |
| False assurance | Same principal replaces anchor | Alternate history verifies | Unreliable investigation | Custody review | Separate authority | Compare external receipts |
| Lost access | Key retired early | Read failure | Evidence unavailable | Restore drill | Align key lifetime | Recover under approved procedure |

### Cost and Performance Implications

Assume 50,000 releases daily, three 800-byte receipts per release and 365 days of steady retention. One full copy occupies 43.8 GB before indexes and replication. At a hypothetical $0.03 per GB-month, storage alone is about $1.31 per month at steady state. A second protected copy doubles that component. Price requests, keys, verification, retrieval and operator time separately.

Two sequential pre-dispatch acknowledgements at an assumed 25 ms each add 50 ms before the sender runs. Batching lowers request count but increases waiting time. Measure cost per reconstructable release using independently reconciled releases as the denominator.

### Security and Governance Implications

Minimize before retention. Keep private model reasoning, raw prompts and unrestricted tool payloads outside the trail. Agree on correction, hold, access and expiry procedures with the accountable owner. Verify that deleting an operational record does not accidentally break required evidence links. Reassess the design if retention and deletion objectives conflict.

### Production Readiness Checklist

- [ ] Retrieve a protected historical version after a correction.
- [ ] Verify an independently obtained, current checkpoint.
- [ ] Reconcile a timed-out send without duplicating delivery.
- [ ] Demonstrate separation of writer and evidence custodian.
- [ ] Rehearse key recovery, hold management and authorized expiry.

### Architectural Verdict

Require protected receipts when the customer must reconstruct consequential actions independently of mutable application state. Use the linked digest as a verification aid. Obtain immutability from an enforced retention mechanism.

## 8. Related Patterns

A useful trail joins several independent sources of evidence around one business intent.

### Complementary Patterns

HUM-003 in Chapter 090 establishes consent. TOL-007 in Chapter 050 gives retries a stable intent key. SEC-007 in Chapter 119 limits what enters retained records.

### Alternative Patterns

OPS-001 in Chapter 130 supports performance investigations where ordinary traces suffice. A source system's existing protected journal can eliminate a duplicate evidence pipeline.

### Conflicting Patterns

Applying diagnostic sampling to mandatory receipts creates unexplained gaps. Restoring a runtime checkpoint under MEM-008 in Chapter 059 must never rewind a separately committed audit stream.

### Pattern Variants

Individual protected receipts minimize the unsealed interval. Sealed batches reduce storage requests. Independently signed manifests allow a reviewer to verify selected ranges without granting the reviewer write access.

### Pattern Composition Example

For a replacement notice, retain a minimized approval reference, send once, append the delivery receipt and reconcile by intent. If evidence protection fails across the fleet, use SEC-009 in Chapter 121 to suspend affected dispatches while keeping investigation access available.

### Further Reading

- [Amazon S3, Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) explains version-level protection, retention modes and legal holds.
- [AWS CloudTrail, Validating log file integrity](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html) illustrates digest-based validation. The local fixture is a separate teaching implementation and does not validate CloudTrail files.

[Open the companion project](../../patterns/sec-008-immutable-audit-trail/README.md)

---

[← Previous](119-sec-007-sensitive-data-redaction.md) · [Contents](../../README.md) · [Next →](121-sec-009-emergency-stop.md)
