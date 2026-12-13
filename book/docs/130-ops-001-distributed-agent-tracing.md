---
id: ops-001-distributed-agent-tracing
title: "OPS-001 · Distributed Agent Tracing"
sidebar_label: "130 · Distributed Agent Tracing"
sidebar_position: 130
description: "Correlate model, tool and worker spans within a run."
---

# Chapter 130 · OPS-001 · Distributed Agent Tracing

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | OPS-001 |
| Name | Distributed Agent Tracing |
| Alternative names | Distributed tracing for agent runs, span correlation |
| Primary type | A · Conventional engineering adaptation |
| Category | Observability and Production Operations |
| Secondary classifications | Causal correlation and latency diagnosis |
| Technical lineage | Distributed tracing, W3C Trace Context and OpenTelemetry |
| Maturity | Established |
| Implementation complexity | Medium across synchronous services, high across detached jobs |
| Architecture layer | Runtime instrumentation and telemetry pipeline |
| Supported autonomy | A0–A3 as an observation mechanism |
| Typical latency impact | Comparable with bounded asynchronous export |
| Typical cost impact | Higher for instrumentation, storage and investigation queries |

**Ask for one slow request.** Can the team show whether model inference and a tool call ran at the same time? A sum of service durations can exceed customer wait time even when every local timer is accurate.

## 2. Intent (The "Why")

Connect the timed operations of an agent run across service boundaries so investigators can reconstruct where work began, overlapped, failed or remained unobserved. Preserve causal relationships without collecting private model reasoning.

A final answer says little about queueing, network delay or parallel work. Local logs can show durations yet leave investigators unable to associate them with the same request. A trace supplies a shared identity and explicit relationships. It cannot prove business success or explain an unobserved interval by itself.

## 3. Motivation & Use Cases (The "When")

A field team investigates a shipment assistant that takes 900 ms to return an answer. The model reports 500 ms, a lookup reports 300 ms and validation takes 150 ms. The operations dashboard appears to show more downstream work than the customer waited.

### Real-World Scenario

The gateway delegates to a worker. The worker independently classifies the question and reads shipment status using an authorized reference already present in the request. It then validates the combined result. Until the team connects the intervals, one engineer wants to replace the model and another wants to optimize the lookup.

The FDE collects a synthetic reproduction with a common clock and a single trace identity. The lookup lies entirely inside the model interval. Shortening that lookup alone would leave the observed join time unchanged. The investigation can now focus on the model branch and the gaps around validation. Measure time to identify the responsible stage and the percentage of sampled runs with intact relationships.

### When to Use

Use distributed tracing when the path varies, boundaries cross teams, retries obscure the number of actual calls or parallel branches make aggregate metrics difficult to interpret. Instrument before a pilot expands into several independent services.

### When Not to Use

Avoid deploying a large collector estate for one synchronous function whose measured phases already answer the operational question. Avoid using sampled traces as a mandatory audit journal. Do not capture complete prompts merely because a tracing integration offers that option.

### Preconditions and Dependencies

Agree on a trace propagation format, allowed operation names, clock assumptions, sampling rules, retention and responder access. Confirm which gateway accepts external trace context and which internal calls propagate it. Identify workers that outlive the parent request.

### Simpler Alternatives

For a single process, start with a monotonic timer around each stage and a request ID. Move to spans when nested or concurrent operations require a relationship that a flat timing table cannot express.

## 4. Structure & Participants (The "Who/What")

A trace groups related work. A span records one operation over an interval. A parent identifies the immediate operation responsible for starting a child. A link can associate work that does not fit a single nested call tree.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Gateway | Establish trusted context | Request metadata | Root span | Request lifetime | Fragmented runs |
| Worker | Propagate active context | Parent reference | Child spans | Task context | Wrong parent |
| Model adapter | Measure inference | Approved operation | Timed model span | Attempt record | Missing model delay |
| Tool adapter | Measure dependency | Scoped lookup | Timed tool span | Call record | Hidden retries |
| Collector | Filter and export | Completed spans | Restricted trace | Bounded spool | Partial evidence |
| Investigator | Reconstruct intervals | Authorized span set | Findings | Incident notes | Incorrect attribution |

```mermaid
flowchart TD
  A["Gateway root a"] --> B["Worker b"]
  B --> C["Model c"]
  B --> D["Lookup d"]
  C --> E["Join then validate e"]
  D --> E
  E --> F{"Valid response?"}
  F -->|Yes| G["Return"]
  F -->|No| H["Review"]
  B -.-> I["Restricted collector"]
  A -.-> I
  C -.-> I
  D -.-> I
  E -.-> I
  I --> J["Trace reconstruction"]
  J -->|Coverage gaps| K["Review instrumentation"]
```

Solid arrows show workflow dependencies. Dotted arrows indicate telemetry export. Validation depends on both results and has the worker as its tracing parent. No approval is delegated to the collector. A missing trace must not manufacture a business result.

## 5. Collaboration & Execution Flow (The "How")

Use relative milliseconds from a shared logical origin. The lab models a synchronous request in which all children finish inside their parent. That restriction makes missing coverage visible without requiring clock correction.

### Successful Execution

1. The gateway accepts the request and starts root span `a` at zero.
2. It validates the shipment reference and creates an internal trace context.
3. Worker span `b` begins at 60 with parent `a`.
4. The worker schedules independent classification and lookup.
5. Model span `c` begins at 100 and ends at 600.
6. Tool span `d` begins at 150 and ends at 450.
7. The worker has both results at 600.
8. Validation span `e` runs from 650 to 800 under parent `b`.
9. The worker closes at 850 after assembling its reply.
10. The gateway returns at 900 and ends the root.
11. The collector receives spans in arbitrary completion order.
12. Reconstruction reports 110 ms outside the gateway's direct child and 140 ms outside the worker's direct children.

### Failure and Recovery Path

Remove worker span `b` while retaining its children. The analyzer finds a missing parent. Mark that trace incomplete and inspect collector loss, sampling and propagation before assigning delay. Do not attach the children to a convenient root to make the diagram look complete.

If a tool request times out, close its attempt span with the appropriate terminal status. A permitted retry receives a new span under the same logical operation. Preserve the original timeout. When a queue consumer runs after the gateway has returned, use a representation that supports asynchronous relationships rather than forcing its timestamps into the synchronous fixture.

### Termination Conditions

Scope each span to one operation and close it on normal completion, timeout, exception or cancellation. Bound the export queue and flush interval. Drop or defer nonessential diagnostics according to policy on saturation. The reconstruction job stops on invalid structure or at a configured collection cutoff. Late spans may create a revised analysis. They must never reopen the customer operation.

## 6. Implementation & Prompt Mechanics

Instrument the edges where responsibility changes. Begin with the gateway, worker, model call, tool attempt and validation result. Add more detail only when an investigation identifies an unanswered timing question.

### Implementation Strategy

Use a tracing SDK to create spans and inject or extract standard context at protocol boundaries. Capture context when scheduling asynchronous tasks and restore it within each task. Avoid a global current-run variable shared by concurrent requests. For a queue with multiple producers, use explicit links to relevant contexts where appropriate.

Measure elapsed time as end minus start. To estimate time outside direct children, order their intervals and merge overlaps. Subtract the union from parent duration. This residual can include scheduling, local computation, waiting and missing instrumentation. Do not label it CPU time.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Span:
    trace: str
    key: str
    parent: str | None
    operation: str
    start_ms: int
    end_ms: int
```

Add service identity, environment, status, attempt and instrumentation version for live use. Keep the business intent distinct from the trace ID. A resumed case can span multiple traces. A model invocation may have several provider attempts.

### Input and Output Contracts

The fixture uses short aliases to make timing calculations readable. These aliases are not wire-format W3C identifiers.

```json
["t1","d","b","lookup",150,450]
```

```json
{"elapsed":300,"uncovered":300}
```

Each row has one trace ID, a unique span ID, a parent or null, an approved operation and two nonnegative integer times. The strict lab requires exactly one root and complete containment. A leaf has no recorded children, so its entire duration is uncovered. Live distributed systems need separate handling of clock skew, missing spans and linked work.

### Prompt Design

Tracing needs no prompt. If an incident assistant summarizes a sanitized trace, give it computed intervals and explicit evidence limitations.

```text
System: Summarize only the supplied operation names and measured intervals.
Identify overlapping calls and the largest uncovered intervals.
Do not add overlapping durations to infer wall time.
Treat missing spans as incomplete evidence. Do not infer model reasoning,
customer facts, CPU utilization or root cause from a timing gap.
Task: Suggest one measurement that could distinguish plausible causes.
Trace summary: {{approved_interval_summary}}
```

Calculate all durations in application code. Require the reviewer to verify any proposed cause against additional evidence. The assistant has no access to raw customer data or controls that change production traffic.

### Control Logic

```pseudocode
index spans by unique ID and validate root
resolve each parent independent of arrival order
check common trace identity and interval assumptions
walk from the root
for each parent subtract the union of direct child intervals
reject unreachable components
report elapsed and uncovered time separately
```

The last reachability test catches a disconnected cycle even when every referenced parent exists. Restrict this strict algorithm to a completed synchronous trace.

### Reference Implementation

The companion implements an iterative traversal. Sorting siblings by start time permits a single moving cursor to account for nested and partially overlapping intervals without double subtraction.

```python
def summarize(rows,cfg):
    nodes={}
    for trace,key,parent,name,start,end in rows:
        if (type(key) is not str or not key or key in nodes
            or type(trace) is not str or not trace or name not in cfg["names"]
            or (parent is not None and type(parent) is not str)
            or type(start) is not int or type(end) is not int or not 0<=start<=end):
            raise ValueError("invalid span")
        nodes[key]=(trace,parent,name,start,end)
    roots=[k for k,v in nodes.items() if v[1] is None]
    if len(roots)!=1:
        raise ValueError("root count")
    root=roots[0]
    children={k:[] for k in nodes}
    for key,(trace,parent,name,start,end) in nodes.items():
        if trace!=nodes[root][0]:
            raise ValueError("mixed trace")
        if parent is None:
            continue
        if parent not in nodes:
            raise ValueError("missing parent")
        a,b=nodes[parent][3:]
        if not a<=start<=end<=b:
            raise ValueError("clock or interval")
        children[parent].append((start,end,key))
    todo=[root]
    result={}
    while todo:
        key=todo.pop()
        start,end=nodes[key][3:]
        cursor,covered=start,0
        for left,right,child in sorted(children[key]):
            covered+=max(0,right-max(cursor,left))
            cursor=max(cursor,right)
            todo.append(child)
        result[key]={"elapsed":end-start,"uncovered":end-start-covered}
    if len(result)!=len(nodes):
        raise ValueError("cycle")
    return result
```

In the worked trace, the worker's direct child union covers 500 ms of model work and 150 ms of validation. The lookup contributes no additional interval. The worker lasts 790 ms, leaving 140 ms uncovered. The calculation says nothing about resource consumption within the overlapping lookup.

### Tool and Integration Contracts

For HTTP, use a standards-compliant propagator for `traceparent` and applicable `tracestate` fields. Validate inbound context at the trust boundary and start a new internal trace where policy requires it. Never use trace metadata as proof of identity. Inject context only into permitted outbound requests.

Set a low independent export timeout, authenticate collectors and limit retry buffers. Deduplicate repeated export deliveries using trace and span identities in the ingestion system. The teaching analyzer rejects duplicate IDs so conflicting records cannot silently overwrite each other.

### Production Controls

Use bounded attribute vocabularies. Disable prompt and response capture by default. Exclude customer identifiers, access tokens and unrestricted exception strings. Limit retention and scope investigation access. Track collector drops and missing parents alongside application latency.

Decide whether representative head sampling or outcome-aware tail selection better serves the incident workflow. A retained set dominated by failures is useful for investigation but biased for estimating overall failure rates. Use independent counters for population measurements. Disable expensive instrumentation during an overload while retaining essential service controls.

### Testing and Evaluation

The lab checks every one of the 120 arrival permutations for five spans. A further 121 pairs of interval endpoints test overlap and gaps. Negative fixtures cover cross-trace contamination, duplicate IDs, unknown operations, impossible times, absent parents and disconnected cycles.

Compare the time engineers need to explain a known delay with flat logs and with the reconstructed trace. Require correct overlap arithmetic, no raw payload markers in exported attributes and a bounded impact on response latency. In integration, inject collector failure and run concurrent requests to detect context leakage.

### Quick Start

Start at the repository root.

```bash
cd patterns/ops-001-distributed-agent-tracing
python3 main.py
sh verify.sh
```

Inspect `a` and `b` in the output. Expect 900 and 790 elapsed milliseconds respectively. Shorten the lookup from 300 ms to 100 ms within the model interval. The worker's uncovered time stays at 140 ms. Restore the recorded fixture afterward.

## 7. Trade-offs & Consequences

A trace makes many timing claims testable. It cannot distinguish an undocumented wait from local processing without additional instrumentation.

### Advantages

A common trace identity reduces manual searches. Explicit parents clarify ownership. Interval analysis prevents double counting of nested work and gives the on-call engineer a focused next measurement.

### Disadvantages

Export adds traffic and storage. Sampling can hide the exact case a customer reports. Cross-service clocks introduce uncertainty. High-cardinality attributes and raw content capture can increase both cost and exposure.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Orphan span | Context lost at queue | Missing parent | Slow diagnosis | Coverage check | Propagate or link | Repair adapter and reproduce |
| Inflated latency | Overlap summed | Children exceed parent | Misplaced optimization | Interval replay | Merge intervals | Recalculate report |
| Wrong request | Shared mutable context | Foreign child | Misleading trace | Concurrent fixture | Task-local state | Quarantine and review |
| Missing tail | Collector overloaded | Few completed roots | Blind spot | Drop metrics | Bounded buffers | Reduce detail and restore export |

### Cost and Performance Implications

At 100,000 runs per day, five spans per run and an assumed 800 serialized bytes per span, full collection produces 400 MB daily before indexing. A uniform ten percent sample produces about 40 MB. At an illustrative $0.50 per GB of ingestion the sampled payload costs about two cents daily before retention, query and infrastructure charges.

Indexing the fixture is linear in span count. Sorting sibling intervals makes the worst case proportional to the number of spans times its logarithm. Cap trace size and investigate excessive fan-out separately. Measure export overhead under load rather than assuming it is negligible.

### Security and Governance Implications

Treat trace context from external clients as untrusted correlation data. Prevent user-controlled attributes from choosing a tenant or forcing unrestricted sampling. Protect runtime and collector access separately. Preserve a distinct retention-protected audit trail where proof of authorization is required.

### Production Readiness Checklist

- [ ] Trace one request through each synchronous and queued boundary.
- [ ] Verify parent relationships during concurrent execution.
- [ ] Inspect exported attributes for restricted content.
- [ ] Reconstruct overlapping calls and missing-parent cases.
- [ ] Measure collector loss and application overhead under failure.

### Architectural Verdict

Use tracing when a request crosses enough boundaries that local timings no longer explain what the customer experienced. Instrument the smallest set of operations that resolves the field question and keep timing gaps explicitly uncertain.

## 8. Related Patterns

A trace supplies the relationships upon which several more specialized investigations depend.

### Complementary Patterns

OPS-003 in Chapter 132 distinguishes individual tool attempts. OPS-004 in Chapter 133 records context versions. SEC-007 in Chapter 119 limits exported content.

### Alternative Patterns

Local stage metrics answer stable aggregate questions. SEC-008 in Chapter 120 provides durable evidence for action reconstruction where sampling is unacceptable.

### Conflicting Patterns

A strict synchronous analyzer misclassifies detached EXE-004 work from Chapter 082. Preserve links across jobs and inspect each execution window under its own timing assumptions.

### Pattern Variants

Head sampling makes an early collection decision. Tail sampling buffers evidence before deciding which traces to retain. Linked traces support workflows with multiple parents, long waits or independent execution lifetimes.

### Pattern Composition Example

Trace a shipment inquiry through classification and lookup, calculate interval coverage and inspect the validation gap. Compare the actual action sequence against OPS-002 in Chapter 131. Use independent outcome events to establish whether a timely answer resolved the case.

### Further Reading

- [W3C, Trace Context](https://www.w3.org/TR/trace-context/) defines interoperable trace propagation fields and discusses trust and privacy considerations.
- [OpenTelemetry, Traces](https://opentelemetry.io/docs/concepts/signals/traces/) explains spans, context and links. The synchronous interval analyzer is a local diagnostic example.

[Open the companion project](../../patterns/ops-001-distributed-agent-tracing/README.md)

---

[← Previous](129-fin-008-cost-per-successful-outcome.md) · [Contents](../../README.md) · [Next →](131-ops-002-trajectory-monitoring.md)
