---
id: rel-006-loop-detection
title: "REL-006 · Loop Detection"
sidebar_label: "108 · Loop Detection"
sidebar_position: 108
description: "Detect repeated action and state combinations without meaningful progress."
---

# Chapter 108 · REL-006 · Loop Detection

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-006 |
| Name | Loop Detection |
| Alternative names | Repeated-state detection, cycle guard |
| Primary type | D · Editorial synthesis |
| Category | Reliability and Resilience |
| Secondary classifications | Progress measurement, execution termination |
| Technical lineage | Cycle detection applied to agent actions and verified task state |
| Maturity | Proposed |
| Implementation complexity | Medium for typed reads, high for open-ended tasks |
| Architecture layer | Agent harness before tool dispatch |
| Supported autonomy | A1 through A3 within an already authorized task |
| Typical latency impact | One key lookup per proposed action |
| Typical cost impact | Bounded state storage in exchange for avoided calls |

**Five-minute assessment.** Ask the agent operator to underline the new evidence obtained between two identical tool calls. A different request ID, a longer explanation or a later timestamp usually says little about progress. A new document revision or a valid next-page cursor can change what the same operation will return.

## 2. Intent (The "Why")

Detect a return to an equivalent action in an equivalent task state and intervene before paying for another unproductive dispatch. Preserve legitimate repetition when verified evidence or a meaningful input changes.

A model can alternate between tools while describing each choice in different words. A simple consecutive-repeat counter misses that behavior. The harness needs a domain definition of progress and a separate hard budget for sequences that never repeat exactly.

## 3. Motivation & Use Cases (The "When")

The supplier portal tries the primary and secondary readers from [Dependency Fallback](107-rel-005-dependency-fallback.md). Both are unavailable. The adviser asks to check the primary again, then proposes another route to the same search function. The trace grows, but the supplier still has no new case evidence.

### Real-World Scenario

During a field investigation the team discovers two tool names, find and lookup, pointing to the same search operation over a fixed case and query. The agent switches between them after empty responses. The dashboard shows diverse tool usage because it groups by exposed name. The customer sees a spinner.

Another workflow calls find three times with cursors p1, p2 and p3. Those are different pages of an approved search. Blocking the second call would hide valid evidence. A third workflow repeats the first query after a verified adjustment to the case. The case revision has advanced and the new search is useful.

The team defines the progress key for this constrained workflow as canonical operation, validated cursor and trusted evidence revision. Tenant, case, task and query are fixed by the surrounding run. Measure duplicate calls avoided and productive continuations incorrectly stopped.

### When to Use

Use this pattern when tools have stable contracts, repeated calls are costly and valid progress can be observed independently of the model. It is useful for empty retrieval cycles, alternating agent handoffs and repeated attempts to obtain a missing prerequisite.

### When Not to Use

Do not treat every repeated operation as a defect. Polling an asynchronous job can be intentional. A temporary network failure can justify a controlled retry. A repeated write with unknown outcome requires reconciliation even when the planner has changed its wording. Avoid aggressive equivalence rules where small changes materially alter the task.

### Preconditions and Dependencies

Establish one run identity, a trusted tool registry, a typed representation of inputs, a source of progress evidence and an intervention path. Decide which fields change the meaning of a request. Require a durable step limit so novel but unproductive proposals cannot consume unlimited work.

### Simpler Alternatives

For a fixed sequence of two lookups, write a workflow that allows each operation once. For repeated calls to one deterministic endpoint a last-key check may suffice. Use a history of keys when the planner can alternate among several tools and return to an earlier state.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Evidence |
|---|---|---|
| Planner | Propose an allowed action | Typed operation and inputs |
| Tool registry | Resolve aliases to semantics | Versioned operation identity |
| State owner | Confirm material change | Evidence revision and valid cursors |
| Cycle guard | Record first visits and block repeats | First index and recurrence distance |
| Budget controller | Bound all attempts | Remaining steps and spend |
| Recovery handler | Explain missing progress | Limited answer or review task |

```mermaid
flowchart TD
  P["Proposed read"] --> B["Check hard budget"]
  B -->|Available| K["Build canonical key"]
  K --> S["Seen in this task"]
  S -->|Yes| R["Stop and report recurrence"]
  S -->|No| D["Record and dispatch"]
  D --> E["Validate observation"]
  E -->|More work| P
  E -->|Done| F["Return result"]
  B -->|Exhausted| R
```

The guard runs before dispatch. Only the state owner can advance the revision after a meaningful observation. The planner cannot erase a previous visit by adding a nonce. The separate budget remains effective when every proposed key is unique.

## 5. Collaboration & Execution Flow (The "How")

1. Bind a history to one tenant, case, task and query revision.
2. Check step, time and spend allowances before admitting the proposal.
3. Resolve the canonical operation and validate material arguments against trusted state.
4. Build a key using the current evidence revision and look up its first visit.
5. If present, stop and record the distance from that visit. Otherwise reserve the visit atomically and dispatch.
6. Validate returned evidence, update the state only when justified and decide whether further work remains.

### Successful Execution

A search of page p1 yields an approved next cursor p2. The next call retains the same operation and evidence revision but changes its cursor. It is admitted. The same applies to p3. If a later observation changes the case from revision zero to one, the original empty-cursor search can run again.

### Failure and Recovery Path

The primary reader runs at index zero and the backup at index one. The next proposal is primary with unchanged evidence. The guard finds the original key at zero and reports a distance of two. The proposed third call is never dispatched. Return the available guidance and identify the unavailable fact, or transfer the case to a staffed desk.

A repeated key is evidence of recurrence under the chosen abstraction. It does not mathematically prove that all future behavior would repeat. If an upstream service recovered without a revision change, the guard may suppress a useful read. Let the health controller issue a verified recovery event or schedule a bounded retry outside the planning loop.

### Termination Conditions

Stop on the first repeated key in the lab, or when a sixth dispatch is proposed against a five-call budget. End of supplied input is reported separately. It does not mean the customer's goal was achieved. In production, terminal outcomes should distinguish completion, blocked progress, exhausted resources and pending external events.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes grouping tool aliases, ten comparing an alternating failure with valid pagination and ten changing the progress definition. Ask which legitimate requests become indistinguishable if the cursor is removed, and which loops escape if the timestamp is added.

### Implementation Strategy

Use a per-run dictionary of exact typed keys and the first admitted position. The lab fixes the search text and case outside the key. A production key must include any changing query, filter, language, effective identity or policy revision that affects the result. Normalize only equivalences the tool owner guarantees.

### State Model

Each proposal contains a registered target, a cursor string and a nonnegative integer revision. The revision cannot decrease. The simulator accepts these as replay data. In production, derive the revision from a trusted observation and validate that the cursor was actually issued for this query.

The history retains at most the configured number of admitted calls. A persisted workflow should checkpoint this history with the step counter and in-flight dispatch records. After restart reconcile an outstanding call before deciding that its reserved key represents completed work.

### Input and Output Contracts

```json
[["primary","",1],["backup","",1],["primary","",1]]
```

```json
{"status":"loop","calls":["primary","backup"],"first":0,"period":2}
```

The output includes admitted operations, a zero-based first occurrence and the number of admitted steps since that visit. Period is a diagnostic distance. For budget and input_end the two diagnostic fields are null. Unknown aliases and regressing revisions invalidate the replay.

### Prompt Design

```text
System: Propose one evidence-gathering action for the current case.
Task: Use a tool from the supplied registry and an issued page cursor
only. If the required fact cannot be obtained, return BLOCKED and name
the missing fact. Do not invent a cursor, change the case identifier or
claim a new source revision. Return only the action and its arguments.
Available operations: {{registry}}
Validated observations: {{evidence}}
```

A blocked response gives the agent a way to terminate without fabricating progress. The application validates cursors and computes the key. After a confirmed recurrence, the controller routes the case without requesting another unrestricted proposal.

### Control Logic

```text
Reject a proposal when the dispatch budget is spent
Resolve trusted operation, material inputs and current evidence
If the same key exists, report its first visit and stop
Otherwise reserve the key and dispatch under the same run
Advance evidence only for a verified material change
```

Keep transport retries beneath this boundary. They share one logical operation and retain their own attempt budget.

### Reference Implementation

```python
def detect(steps, cfg):
    seen = {}
    last = 0
    calls = []
    status = "input_end"
    for target, cursor, revision in steps:
        if len(calls) >= cfg["limit"]:
            status = "budget"
            break
        if type(revision) is not int or revision < last:
            raise ValueError("stale evidence revision")
        if target not in cfg["aliases"] or type(cursor) is not str:
            raise ValueError("invalid proposal")
        last = revision
        operation = cfg["aliases"][target]
        key = (operation,cursor,revision)
        if key in seen:
            return dict(status="loop", calls=calls, first=seen[key],
                        period=len(calls)-seen[key])
        seen[key] = len(calls)
        calls.append(operation)
    return dict(status=status,calls=calls,first=None,period=None)
```

The helper stores tuple keys directly. Rewording a rationale has no effect because prose is absent from the input. The example does not infer semantic equivalence between arbitrary natural-language queries. Such a feature needs independent evaluation for false matches.

### Tool and Integration Contracts

Expose `reserve_visit(run, step, canonical_args, evidence_revision)` through the state owner. Return admitted, already_reserved or repeated. Distinguish delivery of the same step ID from a new planner step proposing an old action. The former should resume or return the original result.

Use a conditional write to protect concurrent proposals. If the store times out, read the reservation under its original key before issuing another request. Do not clear the whole history to recover one ambiguous step.

### Production Controls

Bound history by the execution limit. Avoid storing raw sensitive arguments in general traces. Use scoped digests for correlation and a protected record for authorized diagnosis. Monitor recurrence distance, blocked tools, subsequent human reversals and total calls per successful task. Alert when many runs begin looping on the same tool revision.

### Testing and Evaluation

The six fixtures cover alias repetition, a two-step cycle, valid pagination, new evidence, budget exhaustion and a three-step recurrence. The matrix enumerates 1,024 five-proposal sequences across four names representing three operations. Every constant-state sequence must repeat. The test independently identifies the earliest duplicate and checks the reported distance.

Compare with a consecutive-repeat detector and a budget-only baseline on labeled traces. Require every seeded alternating loop to stop before redispatch and every valid pagination example to continue. Investigate false stops after deployment. A lower average tool count alone can mean the system is abandoning useful tasks.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-006-loop-detection
sh verify.sh
python3 main.py
```

Expect loop, loop, input_end, input_end, budget and loop. Change the third cursor in the pagination example from p3 to p1. The last proposal should now be blocked at distance two. Restore the fixture before verification.

## 7. Trade-offs & Consequences

The guard saves work by deciding that two states are equivalent. Every field added to or removed from that equivalence changes the kinds of mistakes it can make.

### Advantages

- Alternating operations are detected even when adjacent calls differ.
- Canonical tool identity prevents superficial aliases from resetting progress.
- A short recurrence report gives operators a reproducible starting point.

### Disadvantages

An overly coarse key blocks useful investigation. An overly detailed key misses loops. Defining progress for free-form research can require more effort than enforcing a conservative step limit.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| Timestamp changes on every call | Unique keys with identical results | Remove incidental fields |
| Cursor omitted | Pagination repeatedly blocked | Include validated cursor |
| Artificial revision advances | New version without evidence change | Move revision control to state owner |
| Concurrent duplicate proposals | Two dispatches under one key | Use atomic reservation |
| Restart resets history | Same cycle after every resume | Persist visits with checkpoint |

### Cost and Performance Implications

With five permitted calls at an illustrative $0.02 each, stopping after two avoids at most $0.06 per affected run. Across 2,000 such runs that is $120 before storage, model and support effects. A single unnecessary human escalation can erase the saving from many small loops. Compare total cost per completed customer task.

### Security and Governance Implications

Scope history to the authorized run. Never reveal that another tenant previously searched for the same subject. Bind cursor validity to its case and query. A detected cycle cannot justify bypassing permissions, switching identities or executing a mutation.

### Production Readiness Checklist

- [ ] Define which observations constitute progress.
- [ ] Test aliases, alternating tools and pagination.
- [ ] Separate delivery retries from new planner proposals.
- [ ] Restore history and spent budget after interruption.
- [ ] Review false stops and verify a useful blocked response.

### Architectural Verdict

Use exact recurrence detection where operation identity and task progress are well defined. Pair it with an external budget and an accountable exit. Avoid claiming that every repeated action is an error.

## 8. Related Patterns

The guard recognizes repeated states. Other controls handle productive repetition, external waiting and resource consumption.

### Complementary Patterns

[Autonomous Agent Loop](013-arc-002-autonomous-agent-loop.md) supplies the decision cycle. [State Checkpointing](059-mem-008-state-checkpointing.md) preserves visits. REL-007 in Chapter 109 limits unique but unproductive work.

### Alternative Patterns

A deterministic workflow prevents unnecessary branches by construction. [Interrupt and Resume](084-exe-006-interrupt-and-resume.md) is preferable when the next useful fact must come from another person.

### Conflicting Patterns

An unconstrained planner that can mint its own progress markers defeats the key. Clearing history whenever the agent changes its explanation has the same effect.

### Pattern Variants

A rolling history limits memory but misses longer cycles. An observation-based guard detects distinct calls returning the same empty evidence. A handoff guard tracks assignment between agents against a shared unresolved task.

### Pattern Composition Example

Try the primary and backup once under a common deadline. If the planner returns to the original reader without new evidence, stop and present a limited response. If it instead proposes an endless series of new searches, Chapter 109 enforces a resource ceiling.

### Further Reading

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents) discusses environmental feedback and stopping conditions. The canonical key and first-visit rule are this handbook's synthesis.
- [Amazon Builders' Library, Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) provides the contrasting treatment of intentional transport retries.

[Open the companion project](../../patterns/rel-006-loop-detection/README.md)

---

[← Previous](107-rel-005-dependency-fallback.md) · [Contents](../../README.md) · [Next →](109-rel-007-execution-budget.md)
