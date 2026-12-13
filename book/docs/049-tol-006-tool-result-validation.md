---
id: tol-006-tool-result-validation
title: "TOL-006 · Tool Result Validation"
sidebar_label: "049 · Tool Result Validation"
sidebar_position: 49
description: "Check returned data for schema, scope and freshness before reuse."
---

# Chapter 049 · TOL-006 · Tool Result Validation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | TOL-006 |
| Name | Tool Result Validation |
| Alternative names | Response contract checking, tool result verification |
| Primary type | A · Adaptation of contract validation |
| Category | Tool Use and Enterprise Integration |
| Secondary classifications | Scope binding, freshness checks, output projection |
| Technical lineage | Typed service responses and invocation correlation |
| Maturity | Established |
| Implementation complexity | Medium with independent request and time bindings |
| Architecture layer | Tool return path before context or state updates |
| Supported autonomy | A0 checked observation, separate authority for downstream effects |
| Typical latency | One local check after the provider reply |
| Typical cost | No inference required, possible fresh lookup after a stale result |

**Five-minute assessment.** Give the team a successful response containing the expected fields and the wrong account. Then restore the correct account but use yesterday's timestamp. Ask where each result would be stopped before an assistant could quote it.

Chapter 048 decided whether a call could leave the gateway. The return path needs its own decision about which observations may enter the rest of the system.

## 2. Intent (The "Why")

Accept a tool response only when it satisfies the agreed structure, matches the intended resource and invocation, and remains sufficiently current for the decision. Release the smallest approved projection.

A transport success can carry an application error, a cached observation for another account or a delayed reply to an earlier attempt. A model reading that response may have no independent record of the expected identity. The harness can compare both sides of the interaction before exposing the result.

## 3. Motivation & Use Cases (The "When")

A customer success desk checks whether a service account is open or paused. The account state can change during a support conversation.

### Real-World Scenario

An operator opens account C01 and then switches to C02. A delayed response for the first screen arrives after the second request. Both accounts are in the same tenant. A tenant-only check passes. The dashboard now risks displaying C01's status next to C02.

Another incident occurs without a screen change. The desk requests a refresh after a correction. An older response for C01 arrives after the refresh. The account matches, yet the request identity does not. A valid timestamp alone cannot distinguish the two attempts.

The FDE binds each request to a tenant, account and correlation identifier. A trusted clock checks the observation age. The operator sees only the verified state and its observation time. Measure wrong-account displays, stale results accepted and the percentage of valid requests resolved without a second lookup.

### When to Use

Use this gate whenever a tool result can influence a user-visible statement, a durable memory entry or a subsequent action. It matters especially when responses arrive asynchronously, provider caches exist or identifiers are unique only within a tenant.

### When Not to Use

Do not treat a shape check as verification of external truth. If the source cannot identify which account a bulk result belongs to, change the integration contract before relying on it. Avoid freshness thresholds that the source cannot support or whose meaning the business has not defined.

### Preconditions and Dependencies

Require a trusted invocation record, a known provider, a response schema, a stable identity comparison and a precise definition of observation time. Establish how clock skew is handled, when freshness must be evaluated and who investigates scope mismatches.

### Simpler Alternatives

A typed client can implement these checks locally. For static reference data an immutable version may be more useful than an age limit. A synchronous lookup with one outstanding request may need less correlation machinery, but it still needs resource identity and a well-defined response contract.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Invocation store | Preserve expected binding | Authorized call | Tenant, account, attempt | Pending record | Wrong comparison |
| Adapter | Interpret provider outcome | Transport and body | Success envelope | Protocol mapping | Error mistaken for data |
| Schema checker | Enforce field contract | Parsed body | Typed observation | Schema revision | Malformed value |
| Binding checker | Compare identity | Observation and pending record | Scope decision | Correlation rule | Misattributed reply |
| Freshness gate | Test observation age | Trusted clock, timestamp | Time decision | Age policy | Stale state |
| Projection | Release allowed fields | Verified result | Minimal record | Export schema | Extra data exposure |

```mermaid
flowchart TD
  A["Provider reply"] --> B{"Application success?"}
  B -->|No| H["Withhold and classify error"]
  B -->|Yes| C{"Valid response contract?"}
  C -->|No| H
  C -->|Yes| D{"Scope and invocation match?"}
  R["Trusted pending invocation"] --> D
  D -->|No| Q["Quarantine mismatch"]
  D -->|Yes| E{"Observation current?"}
  T["Service clock and age policy"] --> E
  E -->|No| S["Hold for refresh or review"]
  E -->|Yes| F["Project state and observation time"]
  F --> G["Update bound case view"]
```

The expected binding arrives from a separate store. Comparing the reply against an identifier taken from the reply itself would prove nothing. The final update must still be conditional on the case view belonging to the same pending invocation.

## 5. Collaboration & Execution Flow (The "How")

The lab uses integer clock values to avoid timezone formatting distractions. Request q7 expects account C01 in north. The current time is 100 and the maximum acceptable age is ten units.

### Successful Execution

1. Before dispatch the harness saves the expected tuple north, C01 and q7. It associates the ten-unit policy with the question.
2. The adapter receives an application success envelope. A Boolean true permits processing. An error body is never interpreted as a business observation.
3. The parser checks the exact five fields and validates their types. State is open and observed is 95.
4. The resource check confirms north and C01. The request check matches q7.
5. The time calculation gives 100 minus 95, or five units. This is within the inclusive limit.
6. The projection returns open and 95. The desk can report that the account was observed open at that time. The result grants no authority to modify the account.

### Failure and Recovery Path

Case 3 is a well-formed response for C02. It returns scope with a null record. Do not display the other account's state or insert it into a shared conversation. Preserve the invocation reference for restricted investigation.

Case 5 is for C01 but carries q6. Drop it as a superseded response. Case 6 was observed at 89 and is eleven units old. A fresh read under the current binding may resolve that failure. Different reasons lead to different recovery procedures.

### Termination Conditions

The local checker terminates on the first invalid boundary. An error envelope, schema failure, scope mismatch, wrong request, future timestamp or expired observation releases no record. An observation exactly ten units old passes. Future dates fail under the example's zero-skew rule.

A live harness can permit one authorized refresh for stale reads within the original deadline. Stop if the observation watermark remains unchanged, the request is canceled, the principal loses access or the operator takes over. Enforce time, call and cost limits before refreshing. Do not automatically retry scope mismatches.

## 6. Implementation & Prompt Mechanics

Record the expected state before calling the provider. Treat comparison, projection and conditional publication as independent checks.

### Implementation Strategy

Normalize a provider's transport and application statuses into one unambiguous envelope. A network success and an application error can occur together. Decode the raw response strictly and enforce a maximum body size. Avoid passing verbose error details into the model.

Compare identifiers without lossy conversion. When two providers use different account keys, the adapter must verify their correspondence against the trusted mapping before returning a canonical record. Decide whether the timestamp represents source observation, cache insertion or response transmission. Only the first answers the desk's freshness question.

### State Model

```python
from typing import NamedTuple

class ExpectedRead(NamedTuple):
    tenant: str
    account: str
    request: str
    maximum_age: int
    view_revision: int

class Observation(NamedTuple):
    state: str
    observed: int
```

In production retain the provider identity, schema version and authorized purpose with the expected read. Keep a separate record of which attempt is current. The view revision can change after validation, so a conditional write must check it again before publication.

### Input and Output Contracts

The synthetic transport envelope contains ok and data. Only Boolean true permits inspection of data. A success object requires tenant, account, request, observed and state. Observed is an integer timestamp in the same synthetic clock as now. State is open or paused. The authenticated invocation binding supplies the expected tenant, account, request, current time and maximum age.

Output contains status and record. Only verified exports state and observed. Invalid, upstream, schema, scope, correlation, future and stale export null. An age exactly equal to the configured maximum is allowed.

```json
{
  "ok": true,
  "data": {
    "tenant": "north",
    "account": "C01",
    "request": "q7",
    "observed": 95,
    "state": "open"
  }
}
```

The expected result follows.

```json
{
  "status": "verified",
  "record": {
    "state": "open",
    "observed": 95
  }
}
```

The simulator assumes that transport authentication and strict JSON decoding have already occurred. A real adapter must enforce both. Scope and correlation should come from independently verified bindings. Repeating an identifier supplied by an untrusted source cannot establish authenticity.

### Prompt Design

Use the following optional instruction after the checked projection. A simple formatter is sufficient for the two states in this example.

```text
System
Prepare an internal account-status sentence from one validated record.
Copy its state and observation time exactly. Do not extrapolate a later
state. If the record is absent, return null. Do not execute actions.
Task
Validated record: {{record_json}}
```

The observation time keeps the answer tied to the evidence. A null record must stop the normal answer path. An upstream error is never an invitation to infer the most likely account state. The model should receive no rejected provider payload.

### Control Logic

```text
load expected invocation and current clock
verify envelope and application success
validate exact response fields and types
compare tenant and resource
match current request identity
reject future or expired observations
construct minimal verified record
publish only if the same invocation still owns the view
```

A downstream action may require a newer observation than an informational answer. Recompute age at the moment of use and enforce the relevant contract again.

### Reference Implementation

This Python gate accepts a parsed synthetic envelope and an independently supplied binding. It returns a new object and never forwards the original provider dictionary.

```python
import json
from pathlib import Path

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, record=None)

    if (any(type(cfg[k]) is not int or cfg[k]<0 for k in ("now","age"))
            or any(type(cfg[k]) is not str or not cfg[k].strip()
                   for k in ("tenant","account","request"))):
        raise ValueError("bad binding")
    if type(x) is not dict or set(x)!={"ok","data"} or type(x["ok"]) is not bool:
        return stop("invalid")
    if not x["ok"]:
        return stop("upstream")
    r = x["data"]
    if (type(r) is not dict or set(r)!={"tenant","account","request","observed","state"}
            or any(type(r[k]) is not str or not r[k].strip()
                   for k in ("tenant","account","request"))
            or type(r["observed"]) is not int or r["observed"]<0
            or r["state"] not in ("open","paused")):
        return stop("schema")
    if r["tenant"]!=cfg["tenant"] or r["account"]!=cfg["account"]:
        return stop("scope")
    if r["request"]!=cfg["request"]:
        return stop("correlation")
    age = cfg["now"] - r["observed"]
    if age < 0:
        return stop("future")
    if age > cfg["age"]:
        return stop("stale")
    return dict(status="verified", record={"state":r["state"],"observed":r["observed"]})
```

### Tool and Integration Contracts

Use `validate_reply(expected, envelope, now) -> Verdict` and `publish_if_current(view_revision, request_id, observation)`. The first function is replayable. The second must reject a result if another request has superseded it. Record duplicate responses under the same correlation key without applying them twice.

An MCP tool can declare an output schema for structured content. Check that schema through the appropriate adapter and then enforce application-specific identity and time rules. When the tool also returns human-readable text, do not let contradictory free text override the checked structure.

### Production Controls

Bound response bytes, nesting and processing time before validation. Use the service's clock and an explicitly agreed skew tolerance. Keep separate metrics for upstream error, invalid shape, wrong scope, old request and expired data. Alert quickly on unexpected cross-tenant replies and quarantine the affected adapter until investigated.

Use a single overall deadline for the read and any permitted refresh. Do not cache a rejected result. Cache a verified result only with scope, purpose and observation time, then recheck permission and age on reuse. Remove customer details from general telemetry.

### Testing and Evaluation

The evaluator constructs two tenants, two accounts, two request IDs and fifteen timestamps from 88 through 102. That produces 120 structurally valid success bodies. Only the exact binding at timestamps 90 through 100 passes, giving eleven verified records. A shape-only gate would accept all 120.

**Thirty-minute engineering assessment.** Compare the exact boundary with a record one unit older. Change the pending request while preserving account and time. Then place an apparently valid record inside an unsuccessful envelope. Inspect the projected result after each change.

Require zero cross-scope exports, zero stale or future records under the stated policy and acceptance of every valid boundary case. In staging race an old reply against a new view revision. Measure valid responses withheld by clock skew and the cost of extra reads. The lab does not test concurrent publication.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/tol-006-tool-result-validation
python3 -m src.demo
sh scripts/check.sh
```

The first two fixtures return open at 95 and paused at 90. The evaluator reports eleven verified replies. Reduce age to four in a copy to see the first result become stale.

## 7. Trade-offs & Consequences

The central trade-off is the value of a current observation against the cost of withholding information that might still be useful under another policy.

### Advantages

The agent sees a smaller, well-defined record. Operators can distinguish stale data from misattribution. The same checker can protect conversation context, dashboards and durable state before any of them use the observation.

### Disadvantages

A strict checker can reject harmless provider extensions. Clock drift creates false alarms. Older systems may lack source observation times. A verified record can still describe a source that is itself wrong.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong account shown | Tenant-only match | C02 enters C01 view | Incorrect disclosure | Resource check | Bind full identity | Quarantine response |
| Old reply wins | Race between reads | q6 replaces q7 | Stale decision | Attempt comparison | Conditional update | Refresh current view |
| Cache timestamp reused | Wrong clock source | Old record looks recent | Incorrect answer | Audit origin timestamp | Require observation time | Requery source |
| Provider drift | New state code | Schema failures rise | Reduced coverage | Version tests | Explicit vocabulary | Review mapping |

### Cost and Performance Implications

Suppose 10,000 lookups yield 300 stale but otherwise valid observations. One refresh each adds 300 reads, a three percent increase. If 240 become current, 60 remain unresolved. Count the unresolved cases in operator workload even when the system returns no misleading answer.

At an assumed 150 ms per refresh the added aggregate provider time is 45 seconds. Each affected request waits for its own refresh. A local checker adds no model calls. Compare total read, review and incident costs per correctly answered status inquiry.

### Security and Governance Implications

A scope failure can indicate a serious data-handling defect. Keep rejected bodies away from the assistant, broad logs and unrelated support agents. Preserve only authorized diagnostic evidence. Verify access at publication as well as dispatch. The age policy governs operational use and does not define a data-retention period.

### Production Readiness Checklist

- [ ] Bind the expected tenant, resource and request before dispatch.
- [ ] Check application error signals before interpreting a body.
- [ ] Test exact freshness boundaries and future timestamps.
- [ ] Confirm that rejected fields never enter context or cache.
- [ ] Race an older reply against a changed view.
- [ ] Rehearse disabling a provider after a scope mismatch.

### Architectural Verdict

Use a return-path gate for every business observation that can affect a customer or a subsequent action. Prefer a narrow local checker. If the source cannot establish identity or time, limit the claims the assistant can make.

## 8. Related Patterns

Result validation is distinct from the decision to issue a call and from recovery of an uncertain write.

### Complementary Patterns

[TOL-001 · Chapter 044](./044-tol-001-typed-tool-invocation.md) binds request arguments. [TOL-004 · Chapter 047](./047-tol-004-tool-adapter.md) translates source identities. [TOL-005 · Chapter 048](./048-tol-005-tool-execution-gateway.md) provides a shared enforcement point before and after dispatch.

### Alternative Patterns

[REA-008 · Chapter 026](./026-rea-008-generate-and-verify.md) checks proposed answers against independent evidence. A trusted domain client can perform the same result predicates locally when a separate gateway is unnecessary.

### Conflicting Patterns

A [REL-004 · Chapter 106](./106-rel-004-graceful-degradation.md) degraded response can accidentally present stale information as current. Define an explicit historical response class and prohibit it for actions requiring fresh evidence.

### Pattern Variants

Shape validation checks fields. Correlation validation binds a response to its invocation. Temporal validation checks the observation window. Semantic validation adds domain-specific constraints beyond those implemented here.

### Pattern Composition Example

A desk reads a ticket after a label update. The gateway checks account, request and observation age. If the write response was lost, [TOL-007 · Chapter 050](./050-tol-007-idempotent-tool-execution.md) uses the original business intent to determine whether that particular operation took effect. A matching current label alone cannot establish causality.

### Further Reading

- Model Context Protocol, [Tools specification, 18 June 2025](https://modelcontextprotocol.io/specification/2025-06-18/server/tools), describes tool result content and optional output schemas. Scope and age checks in this chapter are additional application requirements.
- JSON Schema, [Understanding JSON Schema — Objects](https://json-schema.org/understanding-json-schema/reference/object), explains field requirements and restrictions on extra properties.

[Open the companion project](../../patterns/tol-006-tool-result-validation/README.md)

---

[← Previous](048-tol-005-tool-execution-gateway.md) · [Contents](../../README.md) · [Next →](050-tol-007-idempotent-tool-execution.md)
