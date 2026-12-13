---
id: sec-007-sensitive-data-redaction
title: "SEC-007 · Sensitive Data Redaction"
sidebar_label: "119 · Sensitive Data Redaction"
sidebar_position: 119
description: "Remove or tokenize restricted values before crossing a boundary."
---

# Chapter 119 · SEC-007 · Sensitive Data Redaction

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | SEC-007 |
| Name | Sensitive Data Redaction |
| Alternative names | Field suppression, selective masking, privacy filtering |
| Primary type | A · Conventional engineering adaptation |
| Category | Security, Safety and Governance |
| Secondary classifications | Data minimization and telemetry transformation |
| Technical lineage | Logging hygiene and controlled projections of restricted records |
| Maturity | Established |
| Implementation complexity | Low for fixed fields, high for free text and reversible mappings |
| Architecture layer | Governance at instrumentation, storage and export boundaries |
| Supported autonomy | A0–A3 as a constraint on information flow |
| Typical latency impact | Higher local processing, potentially lower export time |
| Typical cost impact | Conditional on inspection method and avoided storage |

**Ask the on-call engineer to write the query first.** If the query groups failures by operation and elapsed-time band, design an event that answers exactly that question. A customer note has no role in that calculation.

## 2. Intent (The "Why")

Remove, generalize or substitute restricted values before sending a record to a destination with a narrower purpose. Preserve the evidence needed for that purpose and test that changes to suppressed values cannot change the exported record.

A model can summarize a case while copying its most distinctive detail. A logger can serialize the original exception before a later cleanup job runs. The control belongs at the first point that can produce an unauthorized copy. Redaction cannot establish anonymity or recover data already disclosed.

## 3. Motivation & Use Cases (The "When")

A service desk is trying to determine whether slow replies originate in account lookup or response drafting. Its shared dashboard currently receives the full exception object.

### Real-World Scenario

In a restricted console, an operator opens a case containing contact details and a narrative. A lookup fails. The diagnostic library includes the original request in a nested error field. On-call staff need counts by route, status and delay. They have no operational reason to read the narrative.

The pilot moves event construction into the restricted service. It keeps the detailed case in the existing case system and emits a small observation. Compare the resulting timeout counts with an authorized local tally. Also record suppressed events. A dashboard can look healthier simply because a new error format stopped passing validation.

### When to Use

Use this pattern when the consumer needs a strict subset of a richer record. Examples include tool timing, evaluation labels and aggregate outcome reporting. Prefer fixed output vocabularies when a downstream query can be expressed entirely in categories.

### When Not to Use

Avoid shipping a transformed copy when a local counter answers the question. Avoid deleting information from the authoritative record to make an export safe. Where a reviewer needs exact content, provide authorized access to the original in its approved environment.

### Preconditions and Dependencies

Identify the producer, first serializer, retry queue, exporter and final audience. Inventory automatic trace attributes, exception handlers and diagnostic sampling. Obtain owner approval for the permitted fields and a procedure for schema changes. Establish a restricted way to investigate dropped events without logging their payloads.

### Simpler Alternatives

Increment a local timeout counter tagged by a server-defined operation. If the team can resolve incidents with that signal, stop there. The event projection earns its place when analysts need joint distributions of operation, outcome and duration across several systems.

## 4. Structure & Participants (The "Who/What")

Place the projector before a shared queue or trace collector. A downstream filter is useful defense in depth, but any earlier buffer containing a raw event belongs inside the restricted environment.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Instrumented service | Measure operation | Result and timer | Restricted event | Original case | Raw logging creates another copy |
| Policy owner | Approve output domain | Consumer queries | Rules and version | Policy history | Suspend incompatible export |
| Projector | Build minimal event | Restricted fields | New object or drop | No retained input | Missing observation |
| Export adapter | Serialize permitted object | Projection | Metric or event | Bounded safe spool | Count loss |
| Operations team | Compare coverage | Counts and drops | Investigation | Dashboard | Misleading incident picture |

```mermaid
flowchart TD
  A["Restricted case service"] --> B["Measure route and duration"]
  P["Approved field policy"] --> C{"Known shape and values?"}
  B --> C
  C -->|No| D["Increment local drop count"]
  C -->|Yes| E["Build fresh bounded object"]
  E --> F{"Destination contract valid?"}
  F -->|No| D
  F -->|Yes| G["Shared telemetry queue"]
  G --> H["Dashboard"]
  D --> I["Owner reviews schema change"]
  I -->|Approved revision for future events| P
```

Only the lower export branch crosses into shared infrastructure. An owner can approve a revised contract for subsequent observations. The drop branch retains no raw payload for automatic replay.

## 5. Collaboration & Execution Flow (The "How")

Consider a timeout where an upstream exception includes a synthetic case reference. Follow the event separately from the customer request, which has its own success or failure state.

### Successful Execution

1. The harness starts an internal timer for the drafting operation.
2. The adapter maps the timeout to an approved status.
3. The restricted handler receives elapsed time 1,050 ms and a nested detail.
4. It loads the current export contract for operational telemetry.
5. The projector verifies the input field names and required values.
6. It discards the entire error subtree without flattening it.
7. The timer becomes the `slow` category.
8. The adapter verifies that the new object has exactly three permitted fields.
9. Only this object enters the exporter.
10. A failed enqueue increments a local loss count.
11. The handler releases the transient object and ends the attempt.
12. Operations sees a slow draft timeout. No customer reference appears in that event.

### Failure and Recovery Path

A client update adds `new_field`. The projector returns null and the adapter emits no event. Count one schema failure using a constant label. Avoid using the unfamiliar key itself as the label, since even a field name may contain sensitive information.

Investigate through a synthetic reproduction in the restricted environment. If the new field is unnecessary, explicitly classify it as discarded, add regression tests and deploy a reviewed policy. Reconcile the gap in historical statistics without moving raw failed events into the dashboard.

### Termination Conditions

One projection per observation, no model call and no recursion into discarded subtrees. Enforce a byte limit and nesting limit before parsing at a wire boundary. Stop export on cancellation, unknown rules, invalid types, destination mismatch or exhausted queue capacity. A nonessential telemetry failure must not loop inside the business operation. Mandatory audit evidence requires a separate failure policy.

## 6. Implementation & Prompt Mechanics

Treat the export as a function with a measurable information budget. Two routes, three statuses and three bands yield only 18 possible successful bodies in this example. That makes a complete vocabulary review feasible.

### Implementation Strategy

Construct a fresh object from approved values. Removing a few named keys from a clone leaves every unanticipated field available to the next serializer. Building from scratch also prevents a later mutation of the source error dictionary from altering the exported record.

Use server-owned route labels. Map known exception classes to a fixed status. Measure duration locally. Reject unknown fields here to surface contract drift. Another defensible design ignores all additional fields while counting version mismatches independently. Choose that behavior explicitly if stable telemetry matters more than immediate drift detection.

### State Model

```python
from typing import Literal, TypedDict

class Observation(TypedDict):
    route: Literal["lookup", "draft"]
    status: Literal["ok", "timeout", "held"]
    band: Literal["fast", "medium", "slow"]
```

The projection is stateless. The surrounding adapter owns policy version, attempted count, dropped count and export failures. Store these counters separately from event bodies. Never attach the original event as an exception attribute.

### Input and Output Contracts

The input requires `route`, `status` and integer `ms`. Only `note`, `contact` and `error` may accompany them. Their values are discarded regardless of shape.

```json
{"route":"draft","status":"timeout","ms":1050,"error":{"detail":"case-SYN42"}}
```

```json
{"route":"draft","status":"timeout","band":"slow"}
```

Accept zero through 60,000 milliseconds inclusive. Below 100 is fast, from 100 through 999 is medium and the remainder is slow. Null in the fixture output denotes a suppressed event. Do not send a literal null record to the destination. Reject duplicate keys at the parser if JSON originates outside the service.

### Prompt Design

No model is needed for projection. An optional incident summarizer can consume approved aggregate counts after the export boundary.

```text
System: Summarize only the supplied operational counts.
Name the route and status with the largest count. Report ties.
Mention the dropped count. If observations are missing, state that
the distribution is incomplete. Never infer a customer or root cause.
Task: Produce two sentences for the shift handover.
Approved counts: {{grouped_counts}}
Dropped observations: {{dropped_count}}
```

The missing-data instruction guards against overstating coverage. Compute maxima in code and validate reported counts. Do not add a raw example to help the summarizer explain an anomaly.

### Control Logic

```pseudocode
validate policy at startup
for each bounded observation
    require known shape and server vocabulary
    convert duration to one approved band
    construct only the three permitted fields
    verify destination contract and enqueue once
on any rejection count loss without attaching event data
```

Check the actual serialized envelope too. A middleware layer might add account identifiers as headers after the function has returned.

### Reference Implementation

The following function runs with the companion configuration. Its strict integer test rejects Boolean values, which Python otherwise treats as integers. The subset comparisons ensure all required keys exist and no unexpected key is present.

```python
def project(event, cfg):
    required = {"route","status","ms"}
    known = required | {"contact","note","error"}
    if type(event) is not dict or not required <= event.keys() <= known:
        return None
    route, status, ms = (event[k] for k in ("route","status","ms"))
    if type(route) is not str or route not in cfg["routes"]:
        return None
    if type(status) is not str or status not in cfg["statuses"]:
        return None
    if type(ms) is not int or not 0 <= ms <= cfg["max_ms"]:
        return None
    band = "fast" if ms < 100 else "medium" if ms < 1000 else "slow"
    return {"route":route,"status":status,"band":band}
```

The lab assumes a reviewed local configuration. Validate that configuration against the destination's approved vocabulary before starting a deployed adapter. Do not let callers expand the vocabulary by supplying their own configuration.

### Tool and Integration Contracts

Give the producer a write-only `emit_observation(observation)` interface to one approved destination. Do not accept an arbitrary event dictionary in that interface. Disable automatic body capture for this path and inspect exporter error callbacks. A short bounded enqueue timeout keeps telemetry separate from user-facing latency.

For an AWS deployment, a service can publish bounded aggregate metrics to a dedicated CloudWatch namespace. Grant only the required publishing capability and review dimensions separately. A raw trace sent elsewhere by a default instrumentation library would still violate the design. The companion creates no resources.

### Production Controls

Where correlation is genuinely needed, consider a purpose-scoped pseudonym derived inside the restricted service with managed key material. Define rotation, access and deletion procedures. A stable pseudonym enables linkage and deserves protection. If authorized reversal is required, isolate the mapping service and audit each lookup. Omit identifiers entirely for the dashboard in this exercise.

Canary a new policy with synthetic markers. Compare counts before and after transport, including dead-letter handling. Stop the exporter on a marker escape. Preserve investigation evidence under restricted access and review downstream copies before reopening.

### Testing and Evaluation

Vary discarded values while holding permitted values fixed. The output must remain identical. The companion checks 72 such combinations and tests both sides of each duration boundary. A marker test checks the serialized results for synthetic text. Extend it to headers, traces, queue retries and collector diagnostics in integration testing.

Require all approved fixture counts to reconcile and zero marker escapes in the test suite. Compare against a local counter baseline. Measure coverage as delivered observations divided by attempted observations. A lower incident count paired with lower coverage is inconclusive.

### Quick Start

Start at the repository root.

```bash
cd patterns/sec-007-sensitive-data-redaction
python3 main.py
sh verify.sh
```

The first two outputs are fast lookup and slow draft. Three nulls follow. The final two bands are slow and medium. Replace the error detail with another nested object and repeat verification. The expected output should remain unchanged.

## 7. Trade-offs & Consequences

Reducing what leaves the service also changes what investigators can reconstruct. Agree on those losses before choosing a projection.

### Advantages

Small enumerated outputs are easy to review and cheap to aggregate. Whole-subtree suppression works even as the internal structure of an error evolves. Deterministic projection adds no inference dependency.

### Disadvantages

Precise elapsed times and individual correlation disappear. Strict input contracts can suppress useful observations during rollout. Coarse categories can still identify a rare event when joined with timestamps and other systems.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Raw copy | Logger runs first | Marker in local spool | Exposure | End-to-end marker test | Instrument before serialization | Pause forwarding and inventory copies |
| Label leak | Free-form route | Cardinality spike | Sensitive dashboard | Vocabulary audit | Fixed enum | Remove unsafe dimension and investigate |
| Missing failures | Schema changes | Drop count rises | False service health | Reconcile totals | Version contracts | Update projector and annotate gap |
| Reintroduced data | Exporter enrichment | Extra headers | Unapproved linkage | Capture final envelope | Restrict metadata | Roll back exporter |

### Cost and Performance Implications

Assume a million events daily, 2,000 bytes each before projection and 80 bytes after serialization. Payload falls from 2 GB to 0.08 GB per day in decimal units. At an illustrative $0.50 per GB, gross ingestion savings are $0.96 daily. At 30 microseconds per projection, the processor consumes 30 CPU seconds per day. Include transport overhead, policy maintenance and incident investigation effort before claiming savings.

A local aggregate counter may cost less still. Compare the cost per correctly diagnosed incident and time to isolate a failing route. The byte calculation alone cannot justify a new pipeline.

### Security and Governance Implications

Approve information flows per destination. A restricted engineer console and a shared operations dashboard can require different projections of the same event. Protect drop counters against accidental high-cardinality labels. Evaluate rare combinations and small groups before distributing reports. Restrict retention even when direct identifiers are absent.

### Production Readiness Checklist

- [ ] Confirm the consumer query works on the reduced vocabulary.
- [ ] Inspect serializers, headers and failure spools.
- [ ] Vary nested sensitive fields and compare complete output bytes.
- [ ] Reconcile attempted, suppressed, failed and delivered counts.
- [ ] Rehearse stopping export while the case service continues.

### Architectural Verdict

For known diagnostic questions, export only the answers' building blocks. Keep exceptional investigation inside the original access boundary. Introduce reversible identifiers only when an approved workflow demonstrably needs them.

## 8. Related Patterns

Separate the decision to release a record from the transformation applied to its contents.

### Complementary Patterns

SEC-006 in Chapter 118 scopes source access. SEC-005 in Chapter 117 determines disposition. OPS-003 in Chapter 132 uses sanitized tool observations to diagnose operational failures.

### Alternative Patterns

Local metrics avoid per-event export. An authorized restricted viewer can answer rare case-specific questions without maintaining a second copy.

### Conflicting Patterns

Broad capture under OPS-001 in Chapter 130 can duplicate payloads before projection. SEC-008 in Chapter 120 can make an accidental disclosure difficult to correct if raw content enters retained evidence. Minimize before committing.

### Pattern Variants

Suppression omits a field, generalization reduces precision and masking reveals selected characters. Tokenization substitutes a reference whose mapping requires separate protection. Free-text detection introduces missed spans and unnecessary removals, so evaluate it on representative language and formats.

### Pattern Composition Example

For a returns assistant, approve the reply, measure the send outcome, project the operation into the dashboard and write a separate minimal approval receipt. When timeouts rise, investigate with scoped source access and keep raw correspondence out of the incident summary.

### Further Reading

- [OpenTelemetry, Handling sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/) discusses collection minimization and transformations in telemetry pipelines.
- [OWASP, Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) covers data exclusions and testing logging failures. The specific event contract and timing bands are local design choices.

[Open the companion project](../../patterns/sec-007-sensitive-data-redaction/README.md)

---

[← Previous](118-sec-006-tenant-isolation.md) · [Contents](../../README.md) · [Next →](120-sec-008-immutable-audit-trail.md)
