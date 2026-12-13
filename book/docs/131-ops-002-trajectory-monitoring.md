---
id: ops-002-trajectory-monitoring
title: "OPS-002 · Trajectory Monitoring"
sidebar_label: "131 · Trajectory Monitoring"
sidebar_position: 131
description: "Compare observed action sequences with expected paths and bounds."
---

# Chapter 131 · OPS-002 · Trajectory Monitoring

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | OPS-002 |
| Name | Trajectory Monitoring |
| Alternative names | Execution path monitoring, sequence conformance checking |
| Primary type | D · Editorial synthesis |
| Category | Observability and Production Operations |
| Secondary classifications | Process conformance and bounded action monitoring |
| Technical lineage | Finite-state recognition over observable workflow events |
| Maturity | Proposed |
| Implementation complexity | Medium for ordered events, high for concurrent workflows |
| Architecture layer | Runtime event stream and operations analytics |
| Supported autonomy | A0–A3 with a separate contract for each operation |
| Typical latency impact | Comparable with asynchronous checks |
| Typical cost impact | Higher for event retention and conformance analysis |

**Start with a forbidden shortcut.** Ask the process owner which visible action would be unacceptable even if the final answer happened to be correct. Write down the evidence that distinguishes a shortcut from a missing observation.

## 2. Intent (The "Why")

Compare observed actions with a versioned set of acceptable paths and limits. Flag the earliest supported divergence and distinguish it from missing evidence.

A correct final sentence can hide a skipped check or repeated expensive reads. A collection of independent spans may show that every dependency succeeded without establishing that the required step preceded publication. Trajectory monitoring examines observable actions. It cannot infer private reasoning or prove a missing event never happened.

## 3. Motivation & Use Cases (The "When")

A benefits help desk has two approved responses to a policy question. It may answer after reading and verifying the relevant guide, or it may refer the case to a specialist. A dashboard treats both as completed work.

### Real-World Scenario

During a pilot, one release sometimes sends a confident answer immediately after retrieval. A different release retrieves the same material three or four times. The service remains available. Only a joint review of tool receipts and publication records reveals the unexpected paths.

The field team defines a small observable vocabulary. A successful read must precede a passed check, and a passed check must precede the recorded reply. Referral is valid even when the guide is unavailable. The pilot permits at most two reads. Monitor deviations per complete run, event gaps and time to investigate. The example concerns workflow evidence and provides no benefits advice.

### When to Use

Use this pattern when several valid paths lead to different terminal states, when a step limit is operationally meaningful or when a release can change behavior without changing its API. It works best with a small, explicit vocabulary agreed with operators.

### When Not to Use

Avoid imposing one exact sequence on a legitimate parallel investigation. A simple count is enough if the only question is how many calls occurred. Do not rely on retrospective monitoring to stop an unauthorized publication. The sender must enforce its own preconditions.

### Preconditions and Dependencies

Obtain an authoritative event producer, stable run and attempt identifiers, an ordering contract, event completeness signals and a versioned description of legal transitions. Identify which events represent completed work. A request to validate and a passed validation require distinct meanings.

### Simpler Alternatives

Use a state transition assertion inside a single service if it owns every action. A dashboard comparing the number of checks and replies is a useful early warning, though equal totals cannot show whether each reply had its own check.

## 4. Structure & Participants (The "Who/What")

The monitor consumes an independent event projection. It does not drive the workflow. That separation lets operators replay an older run against the policy that was effective at the time.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Harness | Emit completed actions | Execution receipts | Ordered events | Run sequence | Invisible transition |
| Normalizer | Map versions to vocabulary | Typed events | Action labels | Mapping revision | Misclassified behavior |
| Stream assembler | Group and order | Run ID and sequence | Closed window | Watermark | Incomplete evidence |
| Monitor | Compare transitions | Actions and bounds | Earliest finding | Current state | False alert |
| Operator | Investigate deviations | Finding and references | Disposition | Incident record | Unresolved risk |
| Policy owner | Review allowed behavior | Approved process change | New contract | Version history | Policy drift |

```mermaid
flowchart TD
  A["Harness and sender receipts"] --> B["Assemble one run"]
  B --> C{"Next sequence present?"}
  C -->|No| G["Evidence gap"]
  C -->|Yes| D{"Transition and limit valid?"}
  D -->|No| F["Record first divergence"]
  D -->|Yes| E["Advance observed state"]
  E -->|More events| C
  E -->|Window closed| H{"Recognized terminal?"}
  H -->|No| I["Incomplete"]
  H -->|Yes| J["Answered or referred"]
  F --> K["Operator review"]
  G --> K
  I --> K
  K -->|Approved mapping correction| B
```

A missing sequence and an unexpected action have different routes. The review loop permits a replay with an approved correction while preserving the original finding. Neither a monitor decision nor a replay grants the sender permission to act.

## 5. Collaboration & Execution Flow (The "How")

Use one ordered run for a policy question. Every `check` in the teaching vocabulary means the evidence validator returned a pass for the current candidate. A failed check must lead to a separately modeled exception or referral.

### Successful Execution

1. The harness starts a run and binds its policy revision.
2. The admission service records `open` at sequence 1.
3. The retrieval service returns a permitted guide and records `read` at 2.
4. The monitor moves from active to loaded and counts one read.
5. A validator compares the proposed answer with the evidence.
6. Its passed receipt becomes `check` at 3.
7. The monitor records checked state.
8. The separately authorized channel publishes the answer.
9. Its receipt becomes `reply` at 4.
10. The assembler confirms there are no missing sequence numbers.
11. The monitor closes the window as answered with one read.
12. Operations counts a conforming trajectory. A separate outcome measure determines whether the user was helped.

### Failure and Recovery Path

For `open, read, reply` with contiguous numbers, the first unexpected action is position three. Retrieve the publication and check receipts before assigning a cause. A mapping change may have dropped the event before sequencing.

For events numbered 1 and 3, report a gap at 2. There is insufficient evidence to claim a skipped check. If the missing event arrives within the allowed lateness window, rebuild the sequence and supersede the earlier provisional finding. Retain the distinction between an evidence repair and a change in actual behavior.

### Termination Conditions

The replay stops at the first missing position, invalid transition or excess read. At the end of a closed window, only answered and referred are complete. An event after either terminal is unexpected. Live monitors must cap open runs, event count, allowed lateness and replay attempts. The harness owns real-time cancellation, tool budgets and publication enforcement.

## 6. Implementation & Prompt Mechanics

Translate the customer process into a small accepted language. Write valid examples and single-change counterexamples before implementing the recognizer.

### Implementation Strategy

Use `open` to enter the active state. A read moves to loaded. One more read is allowed. A passed check moves to checked and a reply finishes. Referral can occur from active, loaded or checked. This defines seven complete paths for the chosen two-read limit.

Assign sequence numbers at the serialized decision owner. Separate tool attempts from completed reads. A transport retry need not indicate a second business read. Use a different sequence per run and attempt after restart. For independent branches, capture prerequisite relationships and evaluate partial ordering instead of inventing a global timestamp order.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Event:
    run_id: str
    attempt: int
    sequence: int
    action: str
    contract_revision: str
    receipt_ref: str
```

The monitor retains last accepted sequence, state, read count and first finding. For higher-stakes workflows bind evidence and publication to the same candidate revision. A check of an earlier answer must not satisfy a later edit. The local fixture assumes a single immutable candidate and one serialized stream.

### Input and Output Contracts

A fixture is a closed list of sequence and action pairs. The producer starts at one. The demonstration uses a trusted configuration limiting completed reads to two.

```json
[[1,"open"],[2,"read"],[3,"reply"]]
```

```json
{"result":"unexpected","at":3}
```

A gap points to the expected position. A transition or bound finding identifies the first offending position. Completed and incomplete snapshots report the number of reads. Normalize duplicate delivery by stable event identity upstream. The checker treats any remaining sequence mismatch as unreliable ordering.

### Prompt Design

A deterministic monitor handles the sequence. An optional assistant may summarize a finding for an operator.

```text
System: Describe only the supplied observed actions and rule result.
State the first affected position. Distinguish a gap from an observed
unexpected action. Never infer that a missing observation proves omission.
Name one receipt the operator should inspect. Do not speculate about intent.
Task: Prepare a diagnostic note from this approved event projection.
Projection: {{sanitized_finding}}
```

The instruction separates observation from attribution. Populate the position and allowed next actions from the monitor. Do not send full case histories to a narrative model or let it change the finding.

### Control Logic

```pseudocode
initialize start state and zero completed reads
for each event in the closed ordered window
    verify the next expected sequence
    reject unknown or disallowed transitions
    update the read count and enforce its monitored bound
    move to the destination state
classify a recognized terminal or report incomplete
```

For live traffic, buffer a bounded amount of disorder and close only after a terminal signal and completeness watermark or a documented timeout. Record the contract revision used at every evaluation.

### Reference Implementation

The runnable function checks a serialized window. It reports the first divergence and stops, which prevents a single unexpected transition from producing a misleading series of secondary alerts.

```python
def inspect(events,cfg):
    state,reads="start",0
    edges={"start":{"open":"active"},
           "active":{"read":"loaded","refer":"referred"},
           "loaded":{"read":"loaded","check":"checked","refer":"referred"},
           "checked":{"reply":"answered","refer":"referred"}}
    for i,(seq,action) in enumerate(events,1):
        if type(seq) is not int or seq!=i:
            return {"result":"gap","at":i}
        if type(action) is not str or action not in edges.get(state,{}):
            return {"result":"unexpected","at":i}
        if action=="read":
            reads+=1
            if reads>cfg["max_reads"]:
                return {"result":"bound","at":i}
        state=edges[state][action]
    if state in ("answered","referred"):
        return {"result":state,"reads":reads}
    return {"result":"incomplete","reads":reads}
```

The state table intentionally has no outgoing edges from terminal states. A second reply therefore fails even if the preceding four events were accepted. The test suite constructs the permitted complete sequences independently of the state table.

### Tool and Integration Contracts

Publish `append_event(run_ref, attempt, sequence, action, receipt_ref)` from a trusted service identity. Reject unsupported event shapes at ingestion. Deduplicate using a producer-issued event ID and investigate conflicting payloads. Protect the sequence assignment and the business receipt under a consistent write protocol where available.

Expose `inspect_window(run_ref, contract_revision)` to authorized operations personnel. Bound retrieval time and return an evidence-unavailable disposition when the source cannot establish completeness. Keep a separate policy gate at the sender for real-time prevention.

### Production Controls

Partition streams by tenant and run. Pin the transition contract at admission. For a new release, evaluate old and proposed mappings on the same sanitized events before changing alert rules. Store original findings and subsequent corrections as separate records.

Monitor evidence gaps, incomplete windows, bounds exceeded and unexpected transitions independently. Page on consequential confirmed divergence according to the incident plan. Route a collector outage to telemetry owners. Sampling individual events inside a run can create artificial gaps, so retain whole selected sequences or use a dedicated event stream.

### Testing and Evaluation

The companion enumerates all 3,906 strings of length zero through five over the five-action vocabulary. Exactly seven should be accepted as complete under the example rule. Additional fixtures cover sequence loss, an unknown event and a second terminal action.

Compare against a reply-count dashboard. Construct two runs whose total checks and replies match while one has an extra check and the other lacks one. Evaluate detection by run. Require no false rejection of agreed legal paths and no classification of missing evidence as confirmed misconduct. Test delayed events and replay deduplication in the deployed assembler.

### Quick Start

Start at the repository root.

```bash
cd patterns/ops-002-trajectory-monitoring
python3 main.py
sh verify.sh
```

The eight outcomes begin with answered, unexpected and gap. The fourth crosses the read limit. The fifth is a valid referral. Change the configured maximum to one and observe the last two-read example become a bound violation. Restore the two-read contract before running the full language test.

## 7. Trade-offs & Consequences

A trajectory contract turns an operational expectation into a testable claim. Its reliability depends on what each event actually means and whether the observation channel is complete.

### Advantages

The first divergence points investigators toward a specific receipt. Explicit legal alternatives prevent legitimate referral from appearing as failure. Versioned replay helps separate instrumentation changes from behavioral regressions.

### Disadvantages

Event volume grows with path length. Overly rigid contracts create noise when workflows evolve. A valid sequence can still contain incorrect evidence or a bad answer. Missing data can make a clean-looking dashboard misleading.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| False shortcut | Lost event | Sequence jumps | Misplaced escalation | Gap counter | Whole-run capture | Reassemble receipts |
| Missed edit | Check lacks revision | Old check accepted | Unverified publication | Candidate mutation test | Bind references | Review affected replies |
| False loop | Retry counted as new read | Bound alarms rise | Alert fatigue | Attempt comparison | Normalize completions | Replay corrected mapping |
| Wrong rule | Mixed releases | New path rejected | Unnecessary rollback | Contract inventory | Pin revision | Reevaluate by version |

### Cost and Performance Implications

At 50,000 runs per day and four events per run, a 200-byte projection creates 40 MB daily before indexing. At a hypothetical $1 per GB, raw ingestion is four cents daily. If one percent of windows need two minutes of manual review, that is 1,000 staff minutes per day. Review quality can dominate storage cost.

The serialized checker uses one pass and constant state per active run. Buffering disorder adds memory proportional to pending events. Bound that buffer and measure the fraction of windows that close before all receipts arrive.

### Security and Governance Implications

Collect action names, revisions and protected receipt references. Keep content, private reasoning and sensitive attributes outside the monitor. A conforming sequence is diagnostic evidence. Authorization remains with the resource owner. Limit who can relax a path contract and retain the reason for each change.

### Production Readiness Checklist

- [ ] Agree on every completed action and permitted terminal.
- [ ] Verify missing events and invalid transitions have separate labels.
- [ ] Replay duplicate delivery and a delayed terminal.
- [ ] Confirm candidate references survive edits.
- [ ] Test one real alert through investigation and closure.

### Architectural Verdict

Use trajectory monitoring when action order or repeated work matters independently of the final answer. Start with the smallest contract that detects a known failure and retain a distinct outcome for incomplete evidence.

## 8. Related Patterns

A monitor observes behavior. The execution engine and resource gateways remain responsible for preventing invalid effects.

### Complementary Patterns

OPS-001 in Chapter 130 supplies causal context. OPS-003 in Chapter 132 distinguishes physical calls from logical actions. OPS-006 in Chapter 135 turns confirmed deviations into regression cases.

### Alternative Patterns

EXE-001 in Chapter 079 enforces state transitions directly. REL-006 in Chapter 108 detects repeated states during execution. Use those controls when immediate prevention is required.

### Conflicting Patterns

Flattening EXE-008 concurrency from Chapter 086 into a single arrival order produces false violations. Individual span sampling can erase mandatory evidence. Use explicit dependencies or complete decision events.

### Pattern Variants

A finite-state checker handles ordered events. A partial-order checker validates prerequisites across parallel branches. Statistical path monitoring highlights uncommon sequences for review but needs independent evidence before classifying them as violations.

### Pattern Composition Example

For a policy assistant, accept referral as an intentional completion, check the order of retrieval and validation, and investigate any early reply against the sender receipt. Feed confirmed misses into the regression suite while keeping actual publication under SEC-001 in Chapter 113.

### Further Reading

- [OpenTelemetry, Traces](https://opentelemetry.io/docs/concepts/signals/traces/) describes span events and relationships that can inform a workflow projection.
- [W3C, Trace Context](https://www.w3.org/TR/trace-context/) specifies cross-service correlation. The ordered decision stream and accepted language in this chapter are additional application contracts.

[Open the companion project](../../patterns/ops-002-trajectory-monitoring/README.md)

---

[← Previous](130-ops-001-distributed-agent-tracing.md) · [Contents](../../README.md) · [Next →](132-ops-003-tool-call-observability.md)
