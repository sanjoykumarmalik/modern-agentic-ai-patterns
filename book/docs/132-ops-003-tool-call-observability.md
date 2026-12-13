---
id: ops-003-tool-call-observability
title: "OPS-003 · Tool Call Observability"
sidebar_label: "132 · Tool Call Observability"
sidebar_position: 132
description: "Record sanitized call outcomes, retries and dependency timings."
---

# Chapter 132 · OPS-003 · Tool Call Observability

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | OPS-003 |
| Name | Tool Call Observability |
| Alternative names | Tool invocation telemetry, attempt-level instrumentation |
| Primary type | D · Editorial synthesis |
| Category | Observability and Production Operations |
| Secondary classifications | Dependency diagnostics and retry accounting |
| Technical lineage | Client instrumentation, distributed tracing and event reconciliation |
| Maturity | Proposed |
| Implementation complexity | Medium with one adapter, high with nested retries or parallel dispatch |
| Architecture layer | Tool gateway, client adapter and telemetry pipeline |
| Supported autonomy | A0–A3 wherever a runtime invokes a tool |
| Typical latency impact | Low with bounded local projection and asynchronous export |
| Typical cost impact | Increases with attempts, retained detail and retention period |

**Ask for the slowest successful call.** In a scheduling assistant, the dashboard reports that the availability service returned slots in 140 milliseconds. The caller waited 1,040 milliseconds for the lookup. Both measurements are accurate. The dashboard kept only the successful attempt.

Before changing the model or scaling the service, find the other 900 milliseconds.

## 2. Intent (The "Why")

Preserve the relationship between one requested operation and every observed attempt so engineers can explain its outcome, delay and retry load without retaining customer content. A prompt cannot observe attempts hidden inside a client library or establish whether a response passed the adapter’s checks.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

A lead asks for a Friday appointment. The assistant requests available slots once. The scheduling adapter times out after 800 ms, waits 100 ms and tries again. A valid list arrives 140 ms later. The assistant can offer a slot. It has yet to book anything.

During a review, the platform team wants to know whether to change the retry policy. The product owner wants to know whether customers received usable choices. The dependency owner wants to know how much traffic arrived. Each needs a different unit of measurement.

| Question | Unit | What the example establishes |
|---|---|---|
| Did the assistant obtain usable availability? | Logical lookup | One successful lookup |
| How many attempts did the client start? | Adapter dispatch | Two |
| How many requests reached the service? | Server acceptance | Unknown without server evidence |
| How long did the caller wait inside the attempt window? | First start through last finish | 1,040 ms |
| Did the customer secure an appointment? | Confirmed booking | Outside this lookup |

The distinction matters during an incident. A client timeout can occur before a request reaches the service, while it is being processed, or after a response leaves the server. Counting two server executions from two client attempts would overstate what the evidence supports.

### When to Use

- A workflow reports healthy completion while response times or dependency traffic increase.
- Several teams share an adapter and need to distinguish a rejected request, an unusable response and a slow dependency.
- A tool migration changes timeouts, retries or validation rules. Operators need comparable measurements across versions.

### When Not to Use

Skip per-attempt retention for a local deterministic helper when aggregate duration and error counters answer every operational question. Avoid collecting call details if the tool name alone reveals restricted information and no approved projection exists.

### Preconditions and Dependencies

Identify the layer that actually dispatches requests. Establish a stable logical call reference, an attempt number assigned before dispatch, a closed-call record and a bounded vocabulary of outcomes. Use the same monotonic clock for every interval subtracted in the example. Agree on which component can declare a result usable.

### Simpler Alternatives

Start with a histogram of end-to-end lookup time and counters for starts, timeouts and accepted results. If the team only needs a capacity trend, stop there. Add correlation when someone needs to answer, “Which of the successful lookups needed another attempt?”

## 4. Structure & Participants (The "Who/What")

The execution path produces evidence at two points. A dispatch ledger records how many attempts started. The adapter emits a completion receipt for each observed result. Losing the final receipt must leave a discrepancy that a reviewer can see.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Harness | Identify one lookup | Approved intent | Call reference | Run and call scope | Distinct requests merge |
| Dispatcher | Number starts and close window | Call and retry decision | Expected count | Dispatch ledger | Missing tail becomes invisible |
| Client adapter | Time and classify attempts | Start and result | Typed receipt | Attempt timer | Hidden retries distort measurements |
| Projector | Select approved fields | Typed receipt | Small event | Schema revision | Sensitive fields escape |
| Reconciler | Compare receipts with starts | Closed count and events | Summary, gap or conflict | Per-call window | False success or double count |
| Service owner | Investigate changes | Cohort metrics and traces | Remediation decision | Incident record | Wrong team tunes the wrong layer |

```mermaid
flowchart TD
  A["One availability lookup"] --> B["Record attempt start"]
  B --> C["Invoke and classify"]
  C --> D["Project receipt"]
  C --> E{"Another attempt approved?"}
  E -->|Yes| B
  E -->|No| F["Close dispatch count"]
  D --> G["Reconcile after collection window"]
  F --> G
  G --> H{"Evidence complete and consistent?"}
  H -->|Yes| I["Publish call summary"]
  H -->|Missing| J["Report evidence gap"]
  H -->|Conflict| K["Quarantine for review"]
```

The retry decision belongs to the dispatcher. The reconciler has no credentials for the scheduling service. Replaying an incident therefore cannot initiate a new lookup through this component.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

Follow call `c001` on a single adapter clock. Zero marks the first dispatch. The numbers are synthetic.

| Time in ms | Event | Evidence available |
|---:|---|---|
| 0 | Start attempt 1 | Ledger count reaches one |
| 800 | Client deadline expires | Receipt 1 records timeout |
| 900 | Start attempt 2 | Ledger count reaches two |
| 1,040 | Adapter accepts the returned slots | Receipt 2 records ok |
| After close | Compare both receipts with the ledger | One success, two attempts, one retry |

The intervals explain the discrepancy. Active time is 800 + 140 = 940 ms. Elapsed time is 1,040 − 0 = 1,040 ms. The remaining 100 ms fell between attempts. In this scenario the dispatcher deliberately waited. In a trace without a scheduler event, label those 100 ms **inter-attempt time**. Queueing, worker scheduling and policy checks could all contribute.

### Failure and Recovery Path

For `c004`, the ledger says two attempts started. Only the first timeout arrives. A reducer that takes the last visible outcome would report failure. A reducer that counts successful final receipts alone would drop the call altogether.

Keep the call open until the agreed collection deadline. Then publish a gap and retain the missing ordinal in restricted diagnostic state. If receipt 2 arrives later, recompute against the original ledger and replace the earlier summary by key and revision. An append-only metrics pipeline needs a correction mechanism or a separate late-arrival series. Simply incrementing the success counter again changes the denominator.

A different problem occurs when two receipts claim attempt 2 with different end times. Keep both restricted references for investigation and quarantine the summary. Arrival order cannot resolve that dispute.

### Termination Conditions

The teaching reducer runs once for a closed call. It returns a complete summary, returns a gap, or raises a validation error. The caller must route errors to a restricted review path. A live implementation also needs an expiry for calls that never close. Compare admitted calls with closed calls so a missing ledger entry cannot disappear from coverage reporting.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Instrument the lowest client boundary you control. First run a synthetic timeout and compare observed starts with the test server’s request count. If an SDK retries internally, instrument its attempt hook or label the measurement as an SDK invocation. Document the remaining blind spot.

For this lab, one adapter owns a read-only lookup and dispatches sequentially. Only a timeout can precede a retry. The adapter may stop after any timeout. Three attempts and 60 seconds are fixture bounds chosen to reject malformed input. They are not recommended service settings.

### State Model

```python
# One run, one operation version, one closed window
expected = 2
by_number = {}  # attempt ordinal to approved receipt
```

In a shared deployment, scope the key by tenant, run, logical call and execution generation. The short references in the lab are unique only within its fixture. A recovery worker must preserve the original key when redelivering evidence. A fresh user lookup receives a fresh key even if the arguments match.

### Input and Output Contracts

One approved completion event looks like this.

```json
{"call":"c001","tool":"slots.v2","attempt":2,"start_ms":900,"end_ms":1040,"outcome":"ok"}
```

The independent close record supplies the expected count. With both receipts, the reducer emits the following summary.

```json
{"call":"c001","status":"ok","attempts":2,"retries":1,"active_ms":940,"gap_ms":100,"elapsed_ms":1040,"outcomes":{"timeout":1,"ok":1}}
```

Here `gap_ms` measures time between observed attempts. A `status` of `gap` means missing evidence and carries no duration. Use a longer field name such as `inter_attempt_ms` in dashboards where operators might confuse the two.

| Outcome | Authority | Interpretation |
|---|---|---|
| ok | Adapter validator | Returned data meets the lookup contract |
| invalid | Adapter validator | Response arrived but failed validation |
| timeout | Client timer | No usable completion observed before the deadline |
| denied | Downstream access decision | Dispatched attempt received a refusal |

A gateway refusal before dispatch belongs in admission metrics. Recording it as attempt 1 would inflate dependency traffic. A valid empty list can be an accepted lookup even when the customer still needs a different date.

### Prompt Design

Keep diagnostic events out of the model context. Return only the business result the agent is permitted to use. For a scheduling assistant, the following instruction establishes the boundary.

```text
Offer only slots returned by the current validated lookup.
If availability is unknown, say that it could not be confirmed.
If the list is empty, ask for another date.
Describe a booking as confirmed only after the booking service confirms it.
```

A lost telemetry event need not invalidate a result the adapter already verified. Conversely, a perfect trace cannot turn an invalid slot list into a usable response.

### Control Logic

```pseudocode
read the closed dispatch count from the ledger
project each receipt to approved fields
reject mixed calls, conflicting copies and unexpected ordinals
collapse identical copies
if a required receipt is absent, return an evidence gap
order receipts by ordinal and check the sequential retry contract
measure elapsed time and sum observed attempt intervals
publish one summary under the logical call key
```

### Reference Implementation

The companion project implements the following reducer. Its `project` function constructs a new object from approved fields. It validates the registered tool, local identifier, timing bounds, ordinal and outcome. The example deliberately includes private sentinel values in the raw fixture to test that they disappear before export.

```python
def close_call(call, events, expected):
    """expected comes from an independent dispatch ledger for a closed call."""
    if type(expected) is not int or not 1 <= expected <= 3:
        raise ValueError("invalid dispatch count")
    by_number = {}
    for raw in events:
        event = project(raw)
        if event["call"] != call:
            raise ValueError("mixed calls")
        n = event["attempt"]
        if n in by_number and event != by_number[n]:
            raise ValueError("conflicting receipt")
        by_number[n] = event
    if set(by_number) - set(range(1, expected + 1)):
        raise ValueError("unexpected attempt")
    if len(by_number) != expected:
        return {"call": call, "status": "gap"}
    ordered = [by_number[i] for i in range(1, expected + 1)]
    for left, right in zip(ordered, ordered[1:]):
        if left["end_ms"] > right["start_ms"]:
            raise ValueError("overlap")
        if left["outcome"] != "timeout":
            raise ValueError("retry after terminal")
    elapsed = ordered[-1]["end_ms"] - ordered[0]["start_ms"]
    active = sum(e["end_ms"] - e["start_ms"] for e in ordered)
    return dict(call=call, status=ordered[-1]["outcome"], attempts=expected,
                retries=expected-1, active_ms=active, gap_ms=elapsed-active,
                elapsed_ms=elapsed, outcomes=dict(Counter(e["outcome"] for e in ordered)))
```

After projection, identical copies are interchangeable for this calculation. A difference in an excluded field cannot be detected here. Use protected source receipts if a separate audit process needs to establish the identity of the original messages.

### Tool and Integration Contracts

The availability adapter owns response validation. It records the end of an attempt after validation, so active time includes client processing. Measure connection setup, server execution and local validation separately if owners need to isolate those costs.

Keep booking writes on a separate contract. If a booking response times out after the remote service commits, another write could create a duplicate. Resolve the business effect using the operation’s durable reference and the booking service’s reconciliation procedure. A timeout counter cannot authorize a retry.

### Production Controls

- Generate correlation references inside the runtime. Never accept model-generated metric labels or copy request bodies, headers, URLs or exception messages into diagnostics.
- Keep detailed identifiers in access-controlled traces. Aggregate metrics by bounded dimensions such as registered tool version, operation and outcome.
- Bound the export queue. Count dropped receipts independently and exercise exporter outages. Where durable audit is required, provide a separate durable record with explicit failure behavior.
- Reconcile complete windows before sampling detailed traces. Retaining only failures destroys the denominator for success rates.
- Version the timing boundary. Moving validation outside the timer can produce an apparent improvement without reducing customer wait.

### Testing and Evaluation

The four fixtures form a small diagnostic cohort. Calculate the metrics by hand before running the code.

| Call | Recorded starts | Visible outcomes | Classification | Elapsed ms |
|---|---:|---|---|---:|
| c001 | 2 | timeout, ok | Recovered | 1,040 |
| c002 | 1 | ok | First-attempt success | 120 |
| c003 | 1 | invalid | Unusable response | 90 |
| c004 | 2 | timeout, missing | Evidence gap | Unknown |

**Coverage** is 3/4, or 75%. **Success among complete calls** is 2/3. Across all four calls, the success fraction lies between 2/4 and 3/4 because the last outcome is unknown. Publishing 2/3 without coverage hides how much the missing result matters.

**Dispatch amplification** is 6/4 = 1.5 starts per logical call using the independent ledger. Counting only visible receipts gives 5/4 = 1.25. The missing event reduces the observed load precisely when operators need an accurate count.

**Recovered success** accounts for one of the two confirmed successes. Removing retries might reduce traffic, but this trace alone cannot predict customer behavior under a new policy. Compare matched cohorts and track successful lookups within the customer’s latency budget.

The test suite checks reordering, duplicates, missing prefixes and tails, mixed identities, invalid retries, interval overlap, projection and all four fixture outcomes. A grid varies first duration, intervening wait and second duration from zero through nine milliseconds, covering 1,000 combinations.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The exercise runs offline with the standard library.

```bash
cd patterns/ops-003-tool-call-observability
python3 main.py
sh verify.sh
```

Expect four summaries in the order `ok`, `ok`, `invalid`, `gap`. In a working copy, change the second start of `c001` from 900 to 950 and leave the end at 1,040. Predict which numbers change. Active time falls to 890 ms, inter-attempt time rises to 150 ms and elapsed time stays constant. The golden-output check should fail until you restore the fixture.

For a second exercise, supply the missing receipt for `c004` with a validated result. Coverage becomes 100%, success becomes 75% and amplification remains 1.5. The extra evidence describes a dispatch the ledger already counted.

## 7. Trade-offs & Consequences

### Advantages

A single investigation can explain customer wait, quantify repeated requests and separate a bad response from a missing observation. An owner can also verify whether an apparent latency improvement came from the service or a change to measurement.

### Disadvantages

Independent start and completion records require reconciliation. Late events complicate dashboards, and a second producer introduces another failure mode. Even sanitized timings can reveal usage patterns.

### Failure Modes and Mitigations

| Symptom | Likely explanation | First check |
|---|---|---|
| Fast final attempts, slow calls | Earlier timeouts or long waits | Compare elapsed, active and inter-attempt time |
| Starts rise while logical volume holds steady | Repeated dispatch | Break down attempt ordinals by client version |
| Server requests exceed adapter starts | Hidden SDK retries or mismatched scope | Replay one instrumented request against a test service |
| Success rises as coverage falls | Missing evidence may be selective | Compare gap rates by outcome source and deployment |
| Active time exceeds elapsed time | Parallel attempts or incompatible clocks | Inspect intervals before aggregating |
| Same call appears twice after recovery | Redelivery counted as a new call | Check stable keys and summary revisions |

### Cost and Performance Implications

For an illustrative 100,000 daily calls at 1.5 starts per call, 150,000 projected receipts of 300 bytes each produce 45 MB per day in decimal units. Thirty days consume 1.35 GB before indexing, replication, compression, close records or summaries. Measure encoded sizes in the real pipeline. An attempt spike creates an export spike even at constant customer demand.

### Security and Governance Implications

Restrict access to timing data and correlation keys. A tool label can reveal the nature of a customer interaction even after text removal. Review new labels before release and inspect rejected-event handling. A dead-letter queue that stores raw invalid messages can undo the privacy benefit of the projector.

### Production Readiness Checklist

- [ ] Demonstrate one hidden retry or prove the monitored adapter sees every dispatch in scope.
- [ ] Reconcile started, closed, complete, missing and conflicting calls.
- [ ] Verify that duplicate delivery leaves both call and attempt counts unchanged.
- [ ] Inject a lost final receipt and a late correction.
- [ ] Confirm that invalid payloads and exception text stay out of exports.
- [ ] Verify that an exporter outage follows the agreed operational policy.
- [ ] Assign separate owners for dependency performance and evidence loss.

### Architectural Verdict

Adopt this pattern when a successful tool result can conceal expensive or unreliable execution. Start with one high-volume operation. Require the dashboard to show elapsed time, first-attempt success, dispatch amplification and evidence coverage together. If the team cannot establish a trustworthy start count, publish the observed count with its limitation.

## 8. Related Patterns

### Complementary Patterns

OPS-001 in Chapter 130 places the lookup inside a distributed run. OPS-002 in Chapter 131 checks whether the agent followed an allowed path. TOL-006 in Chapter 049 defines when the returned data is acceptable.

### Alternative Patterns

A service with a single client and no retry layer may need only client latency and outcome metrics. If the question concerns the order of business actions, use OPS-002 and keep the repeated transport attempts below that level.

### Conflicting Patterns

REL-001 in Chapter 103 can obscure attempts when implemented inside an uninstrumented client. Parallel hedged requests violate this example’s sequential timing rule. For intervals spanning 0–800 and 600–900 ms, summed work is 1,100 ms and the time covered by their union is 900 ms. Subtracting summed work from elapsed time would invent a negative wait.

### Pattern Variants

A streaming adapter can record time to first usable item and time to final completion. An asynchronous tool can separate submission, acceptance and business completion. A parallel implementation can measure the union of active intervals while preserving summed attempt time for resource analysis.

### Pattern Composition Example

The scheduling assistant uses TOL-005 in Chapter 048 to admit a lookup. REL-001 permits another read after a timeout within the remaining deadline. OPS-003 records both attempts. OPS-002 sees one completed lookup. A later booking uses TOL-007 in Chapter 050 to protect the write. An operator can now distinguish three very different events — a repeated read, a second agent decision and a repeated booking request.

### Further Reading

- [OpenTelemetry, Traces](https://opentelemetry.io/docs/concepts/signals/traces/) for representing the relationship between a logical call and its child attempts.
- [W3C, Trace Context](https://www.w3.org/TR/trace-context/) for carrying trace context across services. The dispatch ledger, outcome vocabulary and reconciliation rules are local design choices.

[Open the companion project](../../patterns/ops-003-tool-call-observability/README.md)

---

[← Previous](131-ops-002-trajectory-monitoring.md) · [Contents](../../README.md) · [Next →](133-ops-004-context-provenance-tracking.md)
