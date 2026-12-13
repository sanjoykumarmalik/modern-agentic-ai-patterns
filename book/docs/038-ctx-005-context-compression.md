---
id: ctx-005-context-compression
title: "CTX-005 · Context Compression"
sidebar_label: "038 · Context Compression"
sidebar_position: 38
description: "Replace verbose history with a compact representation preserving key facts."
---

# Chapter 038 · CTX-005 · Context Compression

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | CTX-005 |
| Name | Context Compression |
| Alternative names | Context compaction, task-specific summarization |
| Primary type | P · Documented agent engineering practice |
| Category | Prompt and Context Engineering |
| Secondary classifications | Event folding, protected-field projection |
| Technical lineage | Prompt compression and structured conversation summaries |
| Maturity | Practiced |
| Implementation complexity | Medium when corrections and provenance must survive |
| Architecture layer | Context builder and state projection |
| Supported autonomy | A0 current-state summary, A1 downstream note |
| Typical latency | One local scan for typed events or an additional model call for prose |
| Typical cost | Extra preparation in exchange for potentially smaller repeated prompts |

**Five-minute assessment.** Ask the operator which single missing word could reverse the meaning of a summary. In this chapter the word is “rejected.” Keeping the date while dropping its disposition would preserve the most visible fact and invert the decision.

Chapter 037 selected complete records. Here the team needs information dispersed across several records and wants a shorter representation of their combined meaning.

## 2. Intent (The "Why")

Reduce the representation of a history while preserving the facts, qualifications and source references needed for a specified decision. Refuse the compressed result if a protected fact cannot fit.

A long prompt makes the model reconstruct current state from repeated events every time. An unconstrained summary can erase negation or close an issue that nobody resolved. A task-specific projection makes those losses testable. It cannot replace the original history for unrelated questions.

## 3. Motivation & Use Cases (The "When")

The delivery desk now handles long-running parcel investigations. A customer has rejected a proposed delivery date and requested a trace. The parcel subsequently reaches the depot.

### Real-World Scenario

A shift supervisor asks for the latest parcel status, the current date decision and any outstanding trace. The last message says “Thank you for checking the parcel history.” A recent-only preview misses the open trace. A short summary saying “Depot, 12 January” could be read as a confirmed appointment.

The desk already records verified carrier events, proposed dates, customer rejections and trace actions alongside the conversation. The FDE uses those normalized events to produce a compact handoff. Customer courtesy text is dispensable only because the source process has already captured the operative facts. A free-text refusal mislabeled as chatter would break that assumption.

Measure the proportion of handoffs with correct disposition, accurate status and every unresolved issue. Track how often the incoming operator must reopen the original ticket. Keep the original available for disputes and questions outside this contract.

### When to Use

Use compression for repeated readings of a growing history when the current decision has a stable information requirement. Typed event streams are particularly suitable when updates supersede specific fields and unresolved obligations have explicit closure events.

### When Not to Use

Avoid a compact-only view for forensic reconstruction, exact quotations, disputes about who said what or cases where the full sequence carries meaning. A short source can be smaller than the projected record. Do not pay to compress it solely because the pattern exists.

### Preconditions and Dependencies

Require an authorized, complete, ordered history for one ticket revision. Define the supported event vocabulary, a reliable normalization process, correction semantics and references that resolve against the pinned source. Establish which facts cannot be dropped under pressure.

### Simpler Alternatives

Use the original if it fits and performs well. Query a live status endpoint for a status-only question. Select a few source excerpts when each required fact already exists in a self-contained record. The fold is useful when later events alter the interpretation of earlier ones.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Ticket service | Freeze history | Authorized case | Ordered events | Source revision | Inconsistent replay |
| Event adapter | Normalize accepted actions | Verified records | Typed pairs | Mapping version | Lost qualification |
| Fold | Apply updates in order | Events | Current fields | Temporary projection | Incorrect state |
| Invariant checker | Enforce transition rules | Current field, next event | Update or hold | Rule version | Unsupported rejection |
| Size gate | Admit complete record | Encoded projection | Pack or hold | Byte policy | Silent omission |
| Reviewer | Compare summary and source | Cited fields | Disposition | Correction log | Undetected loss |

```mermaid
flowchart TD
  A["Authorized ordered history"] --> B["Read next typed event"]
  B --> C{"Transition valid?"}
  C -->|No| H["Hold for source review"]
  C -->|Yes| D["Update field and source reference"]
  D -->|More events| B
  D -->|End of snapshot| E{"Required status present?"}
  E -->|No| H
  E -->|Yes| F{"Protected record fits?"}
  F -->|No| H
  F -->|Yes| G["Compact handoff"]
  G --> I["Reviewer checks cited originals"]
```

The fold keeps each field's latest relevant transition. A carrier update changes status only. It cannot confirm a date or close a trace. The gate measures the entire remaining record and returns no partial summary on overflow.

## 5. Collaboration & Execution Flow (The "How")

The first fixture has seven events. References are one-based positions in an immutable synthetic snapshot.

### Successful Execution

1. Intake binds a single ticket and checks the history limit. Event 1 establishes transit.
2. Event 2 records 12 January 2027 as proposed. The fold records both the date and the proposal state.
3. Event 3 opens a trace. Event 4 is a courtesy note and changes no protected field.
4. Event 5 replaces transit with depot and moves the status citation to position 5. The trace remains open.
5. Event 6 rejects the exact pending date. The fold checks that a matching proposal exists and changes the disposition to rejected with citation 6.
6. Event 7 adds another courtesy note. The final record occupies 76 bytes under the lab serializer and fits the 144-byte cap.
7. The incoming operator sees depot, a rejected date and an open trace. The source references permit inspection of all three claims. No delivery date has been confirmed.

### Failure and Recovery Path

Case 5 proposes 12 January and rejects 13 January. Returning either date as settled would invent a relationship. The fold returns conflict and discards the candidate. Ask the desk to reconcile the source records.

Case 12 reaches delivered while a trace remains open. The customer may still require an explanation. Only an explicit close event removes the trace. If the business later permits automatic closure, version that rule and replay the affected histories before rollout.

### Termination Conditions

The code consumes at most 100 records once. Unsupported transitions, malformed dates, contradictory rejection and absent status stop the handoff. A failed size check returns budget with the required bytes. No recursive shortening is allowed.

In production suspend on a missing sequence, changed source permission or expired snapshot. The runtime enforces a deadline and operator cancellation. Bound any optional model call by tokens and money. Stop repeated attempts that cannot preserve the mandatory fields. Escalate to the full authorized view when permitted.

## 6. Implementation & Prompt Mechanics

Define compression quality as preservation of decision-relevant answers. Measure size separately.

### Implementation Strategy

Write the protected questions before designing the output. What is the latest carrier status? Was the latest proposed date rejected? Is a trace still open? Give each question an independent state field and define which events may change it.

The example permits one active proposal and one trace. A new date supersedes the prior date decision. A rejection must refer to the currently proposed date. A later carrier update replaces only status. More complex cases need keyed collections for several parcels, competing proposals or multiple investigations.

### State Model

```python
from typing import NamedTuple

class ProjectionRef(NamedTuple):
    case_revision: str
    through_sequence: int
    rule_version: str
    record_digest: str
```

Store the projection under the same authorization policy as the source. For incremental folding, commit the last processed sequence with the record. A correction to an earlier event invalidates projections beyond that position. Rebuild from a trusted checkpoint preceding the correction or replay the original history.

### Input and Output Contracts

The input is a chronological list of one to 100 normalized events for one authorized ticket revision. Every event is a pair of event kind and string value. Absolute one-based positions are source references. Status is transit, depot or delivered. A date or reject event carries a canonical calendar date. An open or close event names the single supported issue, trace. Note carries dispensable chatter classified upstream.

The result contains status, record and bytes. Compact returns a record with current state and optional date decision and open issue. Bytes counts only the canonical compact JSON record in UTF-8. Invalid, missing, conflict and budget return a null record. Only budget reports the rejected candidate size.

```json
[
  [
    "status",
    "transit"
  ],
  [
    "date",
    "2027-01-12"
  ],
  [
    "open",
    "trace"
  ],
  [
    "note",
    "Thank you for checking the parcel history."
  ],
  [
    "status",
    "depot"
  ],
  [
    "reject",
    "2027-01-12"
  ],
  [
    "note",
    "Thank you for checking the parcel history."
  ]
]
```

The expected result follows.

```json
{
  "status": "compact",
  "record": {
    "status": [
      "depot",
      5
    ],
    "date": [
      "rejected",
      "2027-01-12",
      6
    ],
    "open": [
      "trace",
      3
    ]
  },
  "bytes": 76
}
```

A date tuple contains disposition, canonical date and citation. An absent date means no date event is represented. An absent trace means no trace remains open under the supported event rules. Neither absence proves that an upstream adapter captured every customer statement.

### Prompt Design

The fold needs no model. If an operator prefers a sentence, use a downstream instruction such as the following.

```text
System
Produce an internal status sentence using only the supplied compact record.
Copy the parcel status and the source number. Describe a rejected date as
rejected, never confirmed. Include any open issue with its source number.
Return null if a status is missing. Do not infer a delivery date from the
carrier status. No tools or messages.
Task
Compact record: {{record_json}}
```

The explicit rejection instruction addresses polarity loss. Check every emitted date, disposition and citation against the structured record. For this vocabulary a deterministic sentence renderer is preferable. A model-generated sentence must never replace the source used to build the next projection.

### Control Logic

```text
start with an empty projection
scan normalized events in chronological order
apply each transition only to its own field
reject inconsistent references and unmatched trace actions
require current status
encode all protected fields with their source positions
return the complete record if it fits or hold the case
```

The compact record is a current view. It omits closed trace history and earlier carrier positions deliberately. Route historical questions back to source records.

### Reference Implementation

The reference core uses a canonical compact JSON encoding for byte measurements. It handles the supplied normalized vocabulary and performs no free-text extraction.

```python
import json
from pathlib import Path
from datetime import date

def encode(record):
    return json.dumps(record, sort_keys=True, separators=(",",":"),
                      ensure_ascii=False).encode()

def run(x, cfg):
    def stop(reason, size=0):
        return dict(status=reason, record=None, bytes=size)

    if type(cfg["bytes"]) is not int or cfg["bytes"] <= 0:
        raise ValueError("bad byte cap")
    if type(x) is not list or not 1 <= len(x) <= 100:
        return stop("invalid")
    state = {}
    for i, pair in enumerate(x, 1):
        if (type(pair) is not list or len(pair) != 2
                or any(type(v) is not str or not 1 <= len(v) <= 300 for v in pair)):
            return stop("invalid")
        kind, value = pair
        if kind == "note":
            continue
        if kind == "status" and value in ("transit","depot","delivered"):
            state["status"] = [value,i]
        elif kind in ("date","reject"):
            try:
                if date.fromisoformat(value).isoformat() != value:
                    return stop("invalid")
            except ValueError:
                return stop("invalid")
            if kind == "reject":
                prior = state.get("date")
                if not prior or prior[:2] != ["proposed",value]:
                    return stop("conflict")
            state["date"] = ["proposed" if kind == "date" else "rejected",value,i]
        elif kind == "open" and value == "trace" and "open" not in state:
            state["open"] = [value,i]
        elif kind == "close" and value == "trace" and "open" in state:
            del state["open"]
        else:
            return stop("invalid")
    if "status" not in state:
        return stop("missing")
    size = len(encode(state))
    if size > cfg["bytes"]:
        return stop("budget", size)
    return dict(status="compact", record=state, bytes=size)
```

### Tool and Integration Contracts

Define `events(case_ref, revision, after_sequence) -> EventPage` and `resolve(case_ref, revision, position) -> SourceEvent`. Require a consistent watermark across pages. A timeout before the final page yields an incomplete history and must block publication. Verify stable ordering and event identity before folding.

Use a conditional write keyed by case, revision and rule version. A replay of identical inputs should reproduce the same record digest. If two workers disagree, quarantine the candidate and compare their normalization and serializer versions.

### Production Controls

Apply access filtering before reading content. Do not combine event histories across tenants or independent cases. Limit event bytes before decoding and check the actual model token budget after serialization. The simulator's byte cap governs one artifact only.

Monitor compression ratio, unsupported transition count, missing status rate and corrections to rejected dates. Sample apparently successful records, including those with very high compression. A large reduction may mean the adapter mislabeled meaningful text as chatter. Disable projection reuse after a mapping defect and reconstruct affected records.

### Testing and Evaluation

The evaluator measures the original normalized array and the compact record using the same serializer.

| Fixture | Source bytes | Record bytes | Interpretation |
|---|---:|---:|---|
| 1 | 212 | 76 | Three protected fields remain |
| 3 | 44 | 59 | Explicit disposition adds overhead |
| 11 | 3,281 | 23 | Sixty courtesy notes collapse away |

These numbers exclude response wrappers. They are byte counts, not model token counts. The third case shows why compression should be conditional.

**Thirty-minute engineering assessment.** Set the cap to 75 and replay case 1. Confirm that the output contains no partial record. Restore the cap and insert a new proposal after rejection. Check the new citation. Then classify an operative refusal as a note and observe that the fold cannot detect the upstream error.

Require exact preservation of protected facts on a labeled set, zero invented confirmations and successful citation lookup for every retained field. Compare operator decisions using full history, recent-only history and the compact view. Report errors by event type.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/ctx-005-context-compression
python3 -m src.demo
sh scripts/check.sh
```

Case 1 retains an open trace at source 3 and a rejection at source 6. The test script checks byte boundaries and prints the three size comparisons. The exercise uses no external service.

## 7. Trade-offs & Consequences

A shorter representation trades historical detail for a faster answer to a narrower set of questions.

### Advantages

The same verified projection can serve repeated handoffs. A typed fold makes corrections inspectable and prevents an unrelated status update from silently closing a trace. Exact source pointers give the operator a path back to evidence.

### Disadvantages

An incomplete event model can erase exceptions. Source normalization and correction handling require ongoing work. A compact record can grow larger than its input and its apparent clarity can discourage necessary source review.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Lost negation | Store only date | Rejected date appears active | Wrong promise | Polarity tests | Preserve disposition | Rebuild and withdraw draft |
| Silent closure | Delivery implies closure | Trace disappears | Unresolved complaint | Independent issue test | Explicit close | Restore trace |
| Broken reference | Reordered source | Citation points elsewhere | Lost trust | Revision check | Immutable snapshot | Recompute positions |
| Overcompression | Drop field to fit | Open issue absent | Missed handoff | Byte boundary test | All-or-hold gate | Full review |

### Cost and Performance Implications

Assume a history of 2,000 model tokens, a verified projection of 250 tokens and four subsequent reads. Reusing the projection saves 7,000 input tokens across those reads before accounting for construction. A model compressor consuming 2,000 input and 250 output tokens adds a separate charge. Use actual input and output prices. A local fold instead incurs CPU and storage cost.

For one read a model compressor may increase total cost and delay the answer. Compare full cost per correct handoff, including source reopens. Measure latency on both the first build and subsequent reuse.

### Security and Governance Implications

A summary can expose the same sensitive facts as the original. Propagate revocation and retention rules to projections, caches and derived drafts. Keep source references scoped. Do not grant broader readership merely because the output is short.

### Production Readiness Checklist

- [ ] Agree on protected questions and unsupported uses.
- [ ] Validate normalized events against original transcripts.
- [ ] Test negation, supersession and unmatched closures.
- [ ] Resolve every citation against the pinned revision.
- [ ] Reject a record one byte beyond the cap without losing fields.
- [ ] Rebuild after source corrections and permission changes.

### Architectural Verdict

Use a typed projection for repeated current-state questions with dependable event capture. Preserve the original for history and disputes. If the short view grows or loses essential qualifications, keep the full authorized evidence.

## 8. Related Patterns

Compression changes representation. Storage, selection and retrieval remain independent choices.

### Complementary Patterns

[CTX-004 · Chapter 037](./037-ctx-004-context-selection.md) narrows the eligible history. [CTX-006 · Chapter 039](./039-ctx-006-context-offloading.md) keeps the original available behind a scoped reference. [CTX-009 · Chapter 042](./042-ctx-009-context-budgeting.md) sets the capacity available to the result.

### Alternative Patterns

[CTX-008 · Chapter 041](./041-ctx-008-progressive-context-disclosure.md) reveals more detail on demand without rewriting the underlying records. A current-status API may remove the need to summarize a history at all.

### Conflicting Patterns

Feeding a generated summary repeatedly into [REA-004 · Chapter 022](./022-rea-004-self-refinement.md) can amplify omissions. Rebuild protected facts from the source before allowing any wording revision.

### Pattern Variants

Extractive compression retains selected spans. Abstractive compression generates shorter prose. A structured fold applies explicit state transitions. Token-level compression removes portions of model input and needs separate task-level evaluation.

### Pattern Composition Example

The desk selects one case history, folds verified events into a cited record and keeps the transcript accessible through a scoped handle. A request for historical detail opens the original. A status handoff uses the projection.

### Further Reading

- Jiang et al., [LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models](https://arxiv.org/abs/2310.05736), present a prompt compression method. The deterministic event fold here is a different technique.
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), discusses compaction and preserving useful context over long interactions.

[Open the companion project](../../patterns/ctx-005-context-compression/README.md)

---

[← Previous](037-ctx-004-context-selection.md) · [Contents](../../README.md) · [Next →](039-ctx-006-context-offloading.md)
