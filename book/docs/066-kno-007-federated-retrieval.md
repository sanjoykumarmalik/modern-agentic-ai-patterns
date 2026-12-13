---
id: kno-007-federated-retrieval
title: "KNO-007 · Federated Retrieval"
sidebar_label: "066 · Federated Retrieval"
sidebar_position: 66
description: "Query independently governed sources and merge permitted results."
---

# Chapter 066 · KNO-007 · Federated Retrieval

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | KNO-007 |
| Name | Federated Retrieval |
| Alternative names | Federated search, distributed evidence retrieval |
| Primary type | A · Adaptation of distributed query processing |
| Category | Knowledge Retrieval and Grounding |
| Secondary classifications | Source authority, parallel reads |
| Technical lineage | Federated query and enterprise search |
| Maturity | Practiced |
| Implementation complexity | Medium for stable adapters, high across independent policy domains |
| Architecture layer | Retrieval broker and departmental gateways |
| Supported autonomy | A0 retrieval and A1 suggestions only |
| Typical latency | Parallel source calls followed by validation and merge |
| Typical cost | Fan-out traffic, adapter operation and evidence normalization |

**Five-minute assessment.** Ask each department which fact it alone can attest to. Then unplug one source. Can the desk explain exactly which conclusion is still justified? If the application silently treats an unavailable training register as evidence of missing training, fix the result contract before adding another source.

## 2. Intent (The "Why")

Query independently governed repositories and combine permitted results without transferring ownership of their facts. One prompt cannot determine which records were omitted by an unavailable source or which department has authority over a field. Federation makes those boundaries explicit. It does not create a transactionally consistent view across independent systems.

## 3. Motivation & Use Cases (The "When")

The reviewer in Chapter 065 identified the assigned supervisor. An auditor now requests the policy requirement, the corresponding training receipt and any relevant incident note. Policy, learning and operations teams maintain separate repositories. The audit desk has a shared case reference but different permissions in each system.

### Real-World Scenario

A pilot search ranks a ticket mentioning training above the actual learning record. The ticket says the supervisor planned to attend. The auditor needs a completion receipt. A second defect appears when a slow training lookup silently disappears and the interface labels the employee untrained.

The customer defines the packet narrowly. Policy and training evidence are mandatory. The incident note provides optional context. Missing required evidence prevents a completed packet. Missing optional evidence permits a limited packet with the two required citations. A returned row belonging to the wrong case or tenant blocks the entire packet for investigation.

Measure packets accepted by the audit desk without manual recollection, incorrect claims of absence and time spent switching systems. Record how often each source prevented completion.

### When to Use

Use federation when departments retain control over data, one request needs independent facts, permissions vary by repository and copying all material into one index would undermine freshness or ownership. The starting request must contain enough information to issue the independent queries.

### When Not to Use

Avoid parallel federation when the first lookup supplies a key needed by the second. Do not use it to bypass a departmental denial. If a workflow demands a legally or operationally authoritative point-in-time snapshot, obtain a coordinated export or another approved consistency mechanism.

### Preconditions and Dependencies

Agree on case mapping, an authority matrix, scope propagation, timeout semantics, evidence formats and acceptable partial answers. Identify a source owner for each adapter. Define a common audit revision or an explicit method for reconciling independent source versions.

### Simpler Alternatives

If one system already maintains a verified audit packet, retrieve it directly. If access and freshness requirements permit replication, a governed materialized view can simplify repeated reads. A list of deep links may suffice for infrequent manual reviews.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Audit desk request] --> B[Broker binds case and permitted sources]
  B --> C[Policy adapter]
  B --> D[Training adapter]
  B --> E[Optional incident adapter]
  C --> F[Collect typed outcomes]
  D --> F
  E --> F
  F --> G{Scope and field authority valid?}
  G -->|no| H[Block and investigate]
  G -->|yes| I{Required evidence present?}
  I -->|no| J[Incomplete packet]
  I -->|yes| K[Return full or limited citations]
  J --> L[Owner reconciles missing evidence]
  L -->|new authorized request| B
```

The broker dispatches only permitted branches. A source can independently deny a request after dispatch. The collector binds each response to its original branch so an incident note cannot pose as a training receipt. A new request after reconciliation repeats authorization.

| Component | Responsibility | Inputs | Outputs | Owns | Failure implication |
|---|---|---|---|---|---|
| Broker | Scope and dispatch | Case, grants | Allowed queries | Request budget | Excess disclosure |
| Policy adapter | Identify applicable rule | Case and revision | Requirement citation | Policy history | Wrong obligation |
| Training adapter | Locate verified completion | Authorized subject mapping | Completion citation | Learning record | Unsupported completion |
| Incident adapter | Supply context | Case | Optional note | Incident history | Reduced context |
| Collector | Preserve outcomes | Results or faults | Source envelopes | Request trace | False absence |
| Merger | Apply authority matrix | Envelopes and scope | Packet disposition | Release rule | Misleading conclusion |

## 5. Collaboration & Execution Flow (The "How")

The three repositories all use local identifier 17. Preserving the source namespace is necessary even when the numeric values happen to match.

### Successful Execution

1. The broker authenticates the auditor, resolves northern case D and pins audit revision 4. The case mapping supplies each adapter's local lookup arguments.
2. It checks permitted destinations and sends three independent reads with only the fields each source needs.
3. The incident note arrives first. The collector records `incident/17` without treating it as a completion.
4. The training and policy replies arrive in either order. Each carries the expected tenant, case, audit revision and field type.
5. The merger verifies both required authorities and retains the optional result. It sorts the namespaced identifiers deterministically.
6. The desk receives a completed evidence packet. The auditor still checks whether the completion satisfies the policy dates and course requirements. Packet completeness alone cannot establish compliance.

### Failure and Recovery Path

When the training service times out, the collector records a timeout. When an authorized training query succeeds with no match, the collector records empty. Both produce an incomplete public packet. Internally, the first goes to service recovery and the second to the learning-record owner for reconciliation. Neither justifies a negative assertion about the employee.

When only the incident branch times out, release a limited packet. If that same branch instead returns another tenant's record, suppress the whole response and initiate incident review. An optional source can still cause a mandatory security stop.

### Termination Conditions

Dispatch at most one call to each of three sources in the exercise. Finish after all dispatched calls return or signal an error. No model or retry loop participates. A live broker should set a common cutoff, cancel pending work, ignore late results and bound the total number of transport attempts. Stop on revoked authority or invalid scope. Missing mandatory evidence cannot be converted to success by extending generation time.

## 6. Implementation & Prompt Mechanics

Treat the merge as a business rule. The policy owner defines obligation, the learning service supplies completion and the case repository contributes context. Ranking signals cannot substitute for this mapping.

### Implementation Strategy

Create one adapter per authority. Translate the shared case key to source-native identifiers inside the permitted boundary. Normalize transport results into successful records, empty responses, denials and timeouts. Associate each future with the destination chosen at dispatch. Keep the detailed operational outcome in a restricted trace and expose only the permitted result to the user.

The lab uses a thread pool and in-memory adapters. It simulates a timeout by raising an exception. It does not implement network cancellation or a real cross-system snapshot.

### State Model

```python
from typing import Literal, TypedDict

class Envelope(TypedDict):
    source: str
    status: Literal["ok", "empty", "denied", "timeout"]
    tenant: str
    case: str
    audit_revision: int
    field: str
    local_id: str
```

The lab stores the source as the map key and the last five fields as an array for successful replies. Failed replies have no row. Revision 4 represents a shared audit cut in the exercise. In a live installation maintain source-specific revisions and the mapping to that cut. Equal local version numbers do not establish equivalence.

### Input and Output Contracts

A fixture supplies adapter modes in policy, training and incident order followed by the destinations permitted for this simulation. Production grants must come from a trusted authorization service.

```json
[["ok","ok","timeout"],["policy","training","incident"]]
```

```json
{"state":"limited","citations":["policy/17","training/17"]}
```

`complete` includes all three sources. `limited` includes the two required ones. `incomplete` and `blocked` expose no citations in this conservative release policy. A source outside the allowlist receives no call. A source returning the wrong scope, revision or field triggers a block.

### Prompt Design

An optional presentation assistant can explain a validated packet. Do not pass denied-source names or raw adapter errors into it.

```text
System: Summarize an audit packet for an authorized reviewer.
For complete or limited packets list only the supplied citations.
Label a limited packet as lacking optional context.
For all other states say that the packet could not be completed.
Never infer training status from absence. Never declare compliance.
Do not request another source or reveal access decisions.
Packet: {{released_packet}}
```

Check the citation set after rendering. A deterministic template is sufficient for these four states. The assistant is useful only if the desk also needs controlled localization or a longer explanation.

### Control Logic

```text
bind the common case and allowed destinations
send independent queries only to those destinations
collect one outcome per branch, retaining its identity
reject returned rows outside scope or field authority
withhold a packet missing any required record
otherwise release namespaced citations and flag optional gaps
```

### Reference Implementation

The merge function consumes replies keyed by the source assigned to each future. Arrival order has no effect on output order.

```python
def merge(replies,scope):
    found={}
    for source in SOURCES:
        status,row=replies.get(source,("timeout",None))
        if status!="ok":
            continue
        if (type(row) is not list or len(row)!=5 or row[:3]!=scope
            or row[3]!=CFG["facts"][source] or type(row[4]) is not str
            or not row[4].isalnum()):
            return {"state":"blocked","citations":[]}
        found[source]=source+"/"+row[4]
    if any(s not in found for s in CFG["required"]):
        return {"state":"incomplete","citations":[]}
    return {"state":"complete" if len(found)==len(SOURCES) else "limited",
            "citations":sorted(found.values())}
```

The adapter uses the same local ID at all three sources to expose accidental deduplication. The public disposition deliberately collapses several failure states. Persist the separate outcome codes in authorized operational telemetry before discarding the request map.

### Tool and Integration Contracts

Define `fetch(source_scope, local_case, audit_cut, deadline)` for each destination. Authenticate the broker and enforce the delegated caller's rights at the source. Require a matching request ID, source revision and evidence reference. Validate typed fields before merge. Preserve empty versus denied even if both look identical on the user interface.

For an illustrative 1.5-second request, reserve 200 ms for merge and display. Limit each adapter to the remaining common read window and configure its transport timeout. A timeout on waiting for a future does not necessarily stop its underlying connection. Use cancellable transports and discard late replies by request generation.

### Production Controls

Limit concurrent requests per department, isolate slow connectors and avoid broad service credentials. Never send a full incident narrative to a training repository that needs only an employee and course key. Verify source access again when resolving citations. Track per-source empty rates, denials, latency and incomplete packet counts. Cache only within a matching principal scope, audit cut and policy revision.

For structured AWS data, Athena Federated Query is one possible read layer over supported connectors. Keep the authority and completeness rules in the application and test each connector's actual access behavior before relying on it.

### Testing and Evaluation

The suite exercises 216 combinations of six outcomes across three sources. It also checks all six arrival orders at the merger, ensures disallowed adapters are never called and rejects an otherwise valid row claiming another field. Ten fixture replays cover common desk scenarios.

For a thirty-minute field assessment, collect one accepted packet manually. Replay with a denied grant, a delayed required source, an empty required result and a foreign optional row. Inspect the actual outbound request set and the private outcome trace. Require no unauthorized dispatch and no inference of noncompletion from missing evidence. Test a real hanging connector separately in staging.

### Quick Start

From the repository root, enter `patterns/kno-007-federated-retrieval` before running these commands.

```sh
python3 main.py
sh verify.sh
```

The first result contains three distinct citations ending in 17. The second is limited. Cases three and four share the incomplete disposition for different internal reasons. In the eighth case a foreign incident row blocks the entire result. Remove incident from the allowed list in that fixture and observe that the branch is skipped. Restore the input before verification.

## 7. Trade-offs & Consequences

Federation preserves local ownership while placing the cost of coordination on each query. Make partial-result policy visible to the customer before promising a response time.

### Advantages

Each team retains its source of truth. Independent reads can overlap. Namespaced citations preserve provenance, and typed outcomes give operations teams a specific destination to investigate.

### Disadvantages

An outage at one required source affects the entire packet. Permission differences complicate caching. Local identifiers can collide and independent revision histories can drift. Parallel calls shorten elapsed time without reducing aggregate source traffic.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| False absence | Timeout mapped to empty | Employee appears untrained | Unfair attribution | Compare adapter outcomes | Preserve fault type | Requery and correct |
| Lost citation | Local ID collision | One result instead of three | Missing evidence | Namespace test | Prefix by source | Rebuild packet |
| Authority inversion | Ticket ranked first | Planned course treated as complete | Unsupported finding | Field owner check | Typed source rules | Retrieve official receipt |
| Mixed revisions | Uncoordinated reads | Incompatible facts | Invalid audit | Validate audit cut | Pin source versions | Reconcile snapshot |

### Cost and Performance Implications

With three independent reads taking 100, 250 and 400 ms, serial execution takes 750 ms before merge. Ideal parallel elapsed time approaches 400 ms plus coordination. If the optional branch is slow, a cutoff can release a limited result sooner. Measure the effect on the audit team's follow-up work.

For 1,000 requests with both mandatory destinations allowed and optional access on 600, expect 2,600 calls. At 0.002 illustrative units per call that costs 5.2 units. If 800 packets are accepted, source cost is 0.0065 units per accepted packet. Include denied calls, broker capacity and manual follow-up in the operating estimate.

### Security and Governance Implications

Federation can disclose a sensitive association simply by sending a query to another department. Check the permitted purpose before dispatch and redact identifiers in traces. A deep link must reauthorize its viewer. Keep cross-department evidence retention aligned with the original source restrictions.

### Production Readiness Checklist

- [ ] Capture proof that excluded sources receive no request.
- [ ] Distinguish empty, denied and timed-out replies internally.
- [ ] Preserve identical local IDs from separate authorities.
- [ ] Block a wrong-scope optional result.
- [ ] Test cancellation, late replies and source revision drift.

### Architectural Verdict

Choose federation when independent authorities must contribute to a common answer and the customer can define what a missing source means. If the answer must always arrive from an immutable coordinated snapshot, build and validate that snapshot before serving the query.

## 8. Related Patterns

Source selection, cross-source collection and ranking within one source solve different problems.

### Complementary Patterns

KNO-011 selects eligible destinations. MEM-007 controls cached results. KNO-003 can repair a deficient packet within the same approved authority.

### Alternative Patterns

KNO-006 follows dependent keys. KNO-001 can query one consolidated source. A precomputed audit export can provide a stable review boundary.

### Conflicting Patterns

A single global ranking that lets a note outrank an official receipt violates field authority. A fallback identity with broader grants changes the security boundary during failure.

### Pattern Variants

A strict federation requires all sources. A required-plus-optional design supports limited answers. A search-oriented variant returns separate ranked lists with source labels where there is no defensible common scoring scale.

### Pattern Composition Example

The auditor receives an official requirement and training citation, then searches incident notes for a specific error code and descriptions of the same symptom. Chapter 067 combines lexical and semantic evidence within that search while preserving the departmental boundary.

### Further Reading

- W3C, [SPARQL 1.1 Federated Query](https://www.w3.org/TR/sparql11-federated-query/), specifies querying remote services and handling service failures. The audit dispositions here are local application rules.
- AWS, [Use Amazon Athena Federated Query](https://docs.aws.amazon.com/athena/latest/ug/federated-queries.html), describes querying data in place across supported sources through connectors.

[Open the companion project](../../patterns/kno-007-federated-retrieval/README.md)

---

[← Previous](065-kno-006-multi-hop-retrieval.md) · [Contents](../../README.md) · [Next →](067-kno-008-hybrid-retrieval.md)
