---
id: fin-007-request-batching
title: "FIN-007 · Request Batching"
sidebar_label: "128 · Request Batching"
sidebar_position: 128
description: "Group compatible independent requests within a waiting limit."
---

# Chapter 128 · FIN-007 · Request Batching

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-007 |
| Name | Request Batching |
| Alternative names | Microbatching, bounded request aggregation |
| Primary type | A · Adaptation of conventional engineering |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Queue management, amortization and result correlation |
| Technical lineage | Batch processing of independent records |
| Maturity | Established |
| Implementation complexity | Medium for a local queue, high with durable job recovery |
| Architecture layer | Model gateway and inference submission adapter |
| Supported autonomy | A0 classification in this example, separate authority for later actions |
| Typical latency impact | Higher waiting time, potentially higher throughput |
| Typical cost impact | Conditional on utilization, billing rules and retry scope |

**Begin with the oldest item.** Ask how long it may wait if no other record ever arrives. That answer determines whether a timer is a convenience or a correctness requirement.

## 2. Intent (The "Why")

Group compatible independent requests for submission while bounding how long any item waits and preserving a separate result for each request. Amortize eligible overhead without mixing customer context or losing individual outcomes.

One large prompt containing several cases changes the inference task and exposes records to one another. A batch interface carries separately identified inputs. It still needs an application contract for correlation, partial failure and deadline handling.

## 3. Motivation & Use Cases (The "When")

A service desk classifies overnight correspondence by topic. During the evening hundreds of independent messages arrive together. By early morning only a few arrive each hour.

### Real-World Scenario

The service currently submits one inference request per message. An initial batching experiment waits for three messages before dispatch. At low volume, the last item waits until the next shift. A second defect appears when returned results are assigned by file position and two messages receive each other's topics.

The FDE agrees on a maximum wait before submission, records immutable message references and separates workspaces. Measure time from intake to a correctly attached label. Track waiting time separately from provider execution because a timely submission can still produce a late answer.

### When to Use

Use batching for independent items with a common endpoint, schema, processing policy and a tolerable queue delay. Examples include nightly classification, offline evaluation and enrichment of approved catalogs. Confirm that the serving interface actually benefits from grouped work.

### When Not to Use

Avoid holding a live user interaction to fill an offline job. Do not group dependent steps where one answer determines the next input. Avoid mixing data classes that require different processing environments. Do not assume every provider discounts every batch.

### Preconditions and Dependencies

Require a durable intake ledger, unique item identifiers, reliable timers, known size limits, a compatible execution interface and a per-item reconciliation process. Establish the destination for oversized items and the action when a provider's minimum job size exceeds the waiting allowance.

### Simpler Alternatives

Send each item separately with a bounded concurrency pool. This removes the fill delay and simplifies recovery. A scheduled export is sufficient when every record has the same nightly deadline and no intermediate waiting guarantee is needed.

## 4. Structure & Participants (The "Who/What")

Each open group has its own capacity and oldest-item timer. A group is sealed before submission so later arrivals cannot change the manifest under review.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Ingress | Validate and deduplicate | Message reference | Eligible item | Item ledger | Duplicate or missing work |
| Grouper | Partition compatible items | Scope and endpoint | Open group | Membership | Incorrect mixing |
| Timer | Enforce oldest wait | First arrival | Flush event | Due time | Stranded item |
| Submitter | Seal and transmit | Manifest and payloads | Job receipt | Submission key | Uncertain job state |
| Provider | Execute independent items | Identified requests | Results and errors | Job status | Partial completion |
| Reconciler | Join by identifier | Manifest and output | Per-item outcome | Completion ledger | Misattached label |

```mermaid
flowchart TD
  A["Independent messages"] --> B{"Eligible and unique?"}
  B -->|No| H["Reject or report prior status"]
  B -->|Yes| C["Scoped open group"]
  T["Oldest item timer"] --> D{"Seal group?"}
  C --> D
  D -->|Wait| C
  D -->|Full or due| E["Persist manifest and submit"]
  E --> F["Independent inference records"]
  F --> G{"Join by item ID"}
  G -->|Valid| I["Store individual label"]
  G -->|Missing| J["Reconcile before retry"]
  G -->|Unknown or duplicate| K["Quarantine output"]
  J -->|Approved retry only| C
```

Waiting is event driven. The timer advances even when arrivals stop. A missing record is investigated against its original manifest. Only a confirmed retry enters another group, retaining the original business identity.

## 5. Collaboration & Execution Flow (The "How")

The simulator uses five logical ticks of maximum wait, three items per group and ten size units. East and west are independent partitions with a common model and schema.

### Successful Execution

1. At tick zero, admit east item `a` of size four. Its group is due at tick five.
2. At tick one, west item `b` starts a separate timer due at six.
3. East items `c` and `d` arrive at ticks two and three, each of size three.
4. Seal east at tick three with ten units and three identifiers.
5. Persist a manifest containing `a`, `c` and `d`.
6. East item `e` starts a fresh group at tick four with size eight.
7. At tick six, flush west even though only one item arrived.
8. East item `f` requires five units. Seal the existing eight-unit group before admitting it.
9. Reject oversized `g` and suppress a duplicate submission of `f`.
10. At tick eleven flush the original `f` group before considering new arrival `h`.
11. Flush `h` at tick sixteen even without another arrival.
12. Join returned labels by manifest ID and close only the confirmed records.

### Failure and Recovery Path

Suppose results arrive for `d` and `a` in that order with no result for `c`. The reconciler attaches both known results correctly and marks `c` unresolved. It checks job completion and output partitions before reissuing work. Replaying the whole group could charge again for successful items.

When a response carries an unknown ID or a duplicate, quarantine that output and inspect the manifest. An uncertain submission is handled by looking up the job receipt. A failed connection alone does not establish that the job was never created.

### Termination Conditions

Seal on count limit, size limit, imminent overflow or oldest-item deadline. Stop admission on invalid size, revoked access or exhausted queue capacity. A job supervisor owns the separate execution deadline and caps item retries. End each item in a confirmed outcome, a documented rejection or an exception queue. A cancelled item must not be delivered merely because its group completed.

## 6. Implementation & Prompt Mechanics

Implement the queue and the result join independently. Test the first with a logical clock and the second with deliberately shuffled responses. Both can be exercised before choosing a provider.

### Implementation Strategy

Build a compatibility key from tenant, approved model revision, schema, inference parameters, destination and handling policy. Use a distinct group per key. Estimate size according to the actual service limit, including serialization overhead. Start the timer when the first item arrives. Never extend it because a newer item joined.

Serialize admission and timer handling per group. If an item would overflow capacity, seal the existing group first. If the item cannot fit alone, reject or route it to a separately approved path. When several conditions coincide, process expired groups before arrivals at the same tick.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Manifest:
    batch_id: str
    scope: str
    item_ids: tuple[str, ...]
    payload_digests: tuple[str, ...]
    due_tick: int
    attempt: int
```

Persist immutable item-to-digest mappings and source revisions. Keep a mutable execution ledger beside the manifest for submitted, completed, failed and unknown states. A duplicate ID with changed content is a conflict. The simulation assumes immutable IDs and uses a single in-memory deduplication set.

### Input and Output Contracts

The row specifies arrival tick, authorized scope, item key and positive size. Input must be in nondecreasing time order.

```json
[6,"east","f",5]
```

This arrival causes a capacity flush of the earlier item:

```json
[6,"east",["e"],"capacity"]
```

Each output row records a logical time, scope, identifiers and reason. Only `full`, `timer` and `capacity` represent groups for dispatch. The `oversize` and `duplicate` rows are intake decisions. A provider adapter should map local references to unique opaque record IDs within each manifest.

### Prompt Design

Use an independent prompt for every input record. Avoid concatenating multiple customer messages into one conversation.

```text
System: Classify one service message using exactly one label.
Allowed labels are delivery, returns, invoice and review.
Use review if several issues compete or evidence is insufficient.
Do not quote the message. Return only the label.
Task: Classify the following approved message.
Message: {{single_message}}
```

The fixed vocabulary simplifies validation. The transport carries the record identifier outside the prompt so a generated identifier cannot redirect another user's result. The label remains a proposal until the downstream workflow accepts it.

### Control Logic

```pseudocode
on arrival or timer wakeup seal every expired group
reject a duplicate or an item larger than the total capacity
seal the compatible group before an overflow
admit the item without moving the oldest deadline
seal immediately at either exact capacity limit
persist the manifest and submit once
reconcile returned identifiers before committing individual outcomes
```

For a real queue, maintain a timer heap or scheduled wakeups keyed by group generation. Ignore a stale timer belonging to an already sealed group. The offline simulator advances directly to the relevant deadlines.

### Reference Implementation

This reference uses a single logical clock. It emits due events at their scheduled tick, including a final drain after the last input. It scans all open groups at each arrival for clarity.

```python
def batches(rows,cfg):
    bins,seen,out={},set(),[]
    clock=-1
    def flush(scope,tick,reason):
        b=bins.pop(scope)
        out.append([tick,scope,b["ids"],reason])
    for now,scope,key,size in rows:
        if (type(now) is not int or now<0 or now<clock
            or type(size) is not int or size<1):
            raise ValueError("bad time or size")
        clock=now
        for s in list(bins):
            due=bins[s]["due"]
            if due<=now:
                flush(s,due,"timer")
        if (scope,key) in seen:
            out.append([now,scope,[key],"duplicate"])
            continue
        seen.add((scope,key))
        if size>cfg["units"]:
            out.append([now,scope,[key],"oversize"])
            continue
        if scope in bins and bins[scope]["used"]+size>cfg["units"]:
            flush(scope,now,"capacity")
        b=bins.setdefault(scope,dict(due=now+cfg["wait"],ids=[],used=0))
        b["ids"].append(key)
        b["used"]+=size
        if len(b["ids"])==cfg["count"] or b["used"]==cfg["units"]:
            flush(scope,now,"full")
    for s in list(bins):
        flush(s,bins[s]["due"],"timer")
    return sorted(out,key=lambda x:x[0])
```

The companion also provides `reconcile(ids, pairs)`. It rejects unknown and duplicate returned identifiers, restores manifest order and uses a null marker for missing results. Valid labels therefore exclude null. The lab assumes all groups are independently authorized and uses one model configuration.

### Tool and Integration Contracts

For Amazon Bedrock batch inference, prepare authorized JSON Lines records with explicit `recordId` and `modelInput` fields in the appropriate model format. Store files in the approved S3 location and limit the service role to required input and output access. The documentation warns that output ordering can differ from input ordering. Join on identifiers.

Check current model support and job limits before submission. The five-tick microbatch is independent of managed asynchronous job timing. If the provider requires more records than the queue can accumulate by its deadline, use a qualified individual path or return a clear deferral. Do not silently extend the wait.

### Production Controls

Persist the sealed manifest before issuing a billable job. Bound queued bytes per tenant and reserve capacity for small groups. Recheck permission on delayed submissions and before delivery. If an expired item has already reached an external service, suppress delivery and reconcile the resulting cost.

Monitor oldest age, fill ratio, partial failures, duplicate suppression and time to final attachment. Stop an affected partition when result identities conflict. Roll back to individual requests only after accounting for all submitted manifests.

### Testing and Evaluation

The companion explores 108 arrival and size combinations, verifies each accepted ID appears once and checks the maximum logical wait. Additional tests cover two tenants sharing a local ID, an invalid clock, a missing result and duplicate output.

Compare against bounded individual submission on the same trace. Require no cross-item assignments, no oversize dispatch and no wait beyond the agreed simulation bound. In integration testing, measure actual timer drift, provider queue time and recovery after process restart. Evaluate classification accuracy separately from transport correctness.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-007-request-batching
python3 main.py
sh verify.sh
```

Seven output rows describe five batches and two intake exceptions. Run `python3 -m unittest test_main.Batch.test_order` to exercise the shuffled result join. Change the waiting limit in a disposable copy and inspect the first group to flush before restoring the configuration.

## 7. Trade-offs & Consequences

Batching can lower submission overhead while increasing the time before an individual answer becomes useful. The business deadline includes both stages.

### Advantages

Compatible requests share submission overhead. A manifest provides a concrete recovery unit. Per-item correlation allows successful records to close without waiting for a replacement answer to every failure.

### Disadvantages

Sparse arrivals incur waiting without much amortization. Larger jobs can delay small records, accumulate sensitive data in staging and complicate cancellation. A single malformed record may affect job acceptance depending on the provider.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Stranded item | Count-only trigger | Oldest age rises | Missed shift | Idle arrival test | Independent timer | Flush overdue group |
| Wrong label | Positional join | Swapped classifications | Misrouted ticket | Shuffled responses | Manifest ID join | Quarantine and rematch |
| Double charge | Entire job replayed | Repeated successful IDs | Avoidable spend | Usage reconciliation | Item receipts | Retry unresolved subset |
| Oversize submission | Byte estimates omitted | Job rejected | Queue delay | Serialized size check | Bound count and size | Repack valid items |

### Cost and Performance Implications

The nine arrivals include one duplicate and one oversized item. Seven valid items produce five groups. If submission costs four units and each processed item costs two, individual execution costs 42 units. Grouped execution costs 34 before staging and reconciliation. With no per-job overhead or discount, the same grouping may save nothing.

Logical waits for the seven items in arrival order are 3, 5, 1, 0, 2, 5 and 5 ticks. Their mean is three ticks. Add actual provider queue time, inference and result delivery when comparing the service objective. These figures are synthetic.

### Security and Governance Implications

Keep identifiers opaque and scoped. Encrypt staged files under the customer's approved controls and restrict output readers. Apply retention to failed jobs and temporary exports as well as successful ones. Do not issue tool actions directly from a batch label without current authorization.

### Production Readiness Checklist

- [ ] Flush a final singleton without a new arrival.
- [ ] Test overflow, duplicate IDs and identical IDs across scopes.
- [ ] Reorder results and remove one record.
- [ ] Recover a submission with an uncertain receipt.
- [ ] Compare full delivery time and cost with individual execution.

### Architectural Verdict

Batch independent requests only when compatibility, waiting limits and item identity survive the entire journey. Keep a simpler submission path for sparse or urgent work.

## 8. Related Patterns

Batching changes how independent requests travel. Each item retains its own acceptance criteria and identity.

### Complementary Patterns

FIN-006 in Chapter 127 determines whether a request can afford the wait. REL-010 in Chapter 112 bounds intake under pressure. EXE-004 in Chapter 082 tracks an asynchronous job.

### Alternative Patterns

A bounded worker pool sends items individually. EXE-009 in Chapter 087 partitions one larger task and reduces its components into a combined result, a different outcome contract.

### Conflicting Patterns

A shared retry policy under REL-001 in Chapter 103 can replay successful records when attached to a whole manifest. Reconcile individual results before calculating the retry set.

### Pattern Variants

Count-based batching seals at a fixed number. Size-aware batching accounts for heterogeneous inputs. Timed microbatching protects sparse traffic. Offline scheduled jobs trade longer waiting for larger groups where the business deadline permits.

### Pattern Composition Example

For overnight correspondence, group approved messages by workspace and classification policy, seal each manifest, run independent prompts and validate labels by ID. Escalate unresolved records and calculate cost per correctly attached label under FIN-008 in Chapter 129.

### Further Reading

- [Amazon Bedrock, Batch inference](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference.html) documents asynchronous processing of multiple prompts.
- [Amazon Bedrock, Format and upload batch inference data](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-data.html) specifies input fields and explains why record order cannot serve as identity.

[Open the companion project](../../patterns/fin-007-request-batching/README.md)

---

[← Previous](127-fin-006-latency-aware-scheduling.md) · [Contents](../../README.md) · [Next →](129-fin-008-cost-per-successful-outcome.md)
