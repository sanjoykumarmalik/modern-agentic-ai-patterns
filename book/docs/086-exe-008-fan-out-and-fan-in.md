---
id: exe-008-fan-out-and-fan-in
title: "EXE-008 · Fan-Out and Fan-In"
sidebar_label: "086 · Fan-Out and Fan-In"
sidebar_position: 86
description: "Dispatch independent work and join under a completeness rule."
---

# Chapter 086 · EXE-008 · Fan-Out and Fan-In

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EXE-008 |
| Name | Fan-Out and Fan-In |
| Alternative names | Scatter-gather, fixed parallel branches |
| Primary type | A · Adaptation |
| Category | Workflow and Execution Control |
| Secondary classifications | Concurrent reads, completeness policy |
| Technical lineage | Parallel workflow branches and result aggregation |
| Maturity | Established |
| Implementation complexity | Medium with independent reads, high across external services |
| Architecture layer | Execution runtime and result collector |
| Supported autonomy | A0 orchestration for A1 preparation |
| Typical latency impact | Slowest required response or collection deadline |
| Typical cost impact | Sum of branch work plus collection and timeout handling |

**Five-minute assessment.** Ask the service lead which missing result prevents a recommendation. Then ask whether a negative answer counts as a response. That distinction separates an incomplete packet from a complete packet that says the visit cannot proceed.

## 2. Intent (The "Why")

Dispatch a predefined set of independent tasks and join their responses under an explicit completeness rule. A sequential prompt can spend unnecessary time waiting for unrelated reads. Running the reads concurrently introduces the risk of treating whichever results arrive first as sufficient.

Fan-in makes the completion rule explicit. It cannot guarantee that records remain current between the checks and a later reservation. A readiness report is only an observation.

## 3. Motivation & Use Cases (The "When")

The service operation in Chapter 085 can avoid many compensations by checking prerequisites before creating holds. The adviser needs slot availability, kit availability and agreement eligibility. A preliminary estimate is useful but optional. The current interface displays a green indicator as soon as three responses arrive.

### Real-World Scenario

During a pilot the estimate is fast and the contract lookup is slow. The screen shows three successful responses from scheduling, stock and estimating. An adviser assumes that coverage has been confirmed. In another case all three required sources answer, but inventory reports no stock. Staff incorrectly retry the successful inventory lookup as though it had timed out.

The FDE replaces the response count with a named set. The desk sees ready when every mandatory answer is affirmative, blocked when the complete set includes a negative and review when required evidence is missing. The goal is fewer false-ready packets without unnecessarily waiting for optional information.

### When to Use

Use this pattern when every request needs the same independently executable checks. The branches should have explicit identities and comparable validity windows. It is especially useful for read-only preflight checks and multi-source diagnostics where the parent owns the final interpretation.

### When Not to Use

Avoid parallelization when a branch needs another branch's result or when requests compete to modify the same resource. Use MAC-001 for request-specific assignments and EXE-002 for deeper dependency chains. A majority vote is inappropriate when each branch answers a different mandatory question.

### Preconditions and Dependencies

Define the branch manifest, common case revision, deadline, accepted result values and duplicate policy. Separate optional from mandatory checks. Verify that all participants can safely run together within customer capacity. Decide whether an early negative should stop work or whether the desk needs a complete diagnostic report.

### Simpler Alternatives

A serial checklist is often preferable when a cheap negative answer eliminates expensive later reads. Compare serial short-circuiting against parallel completion on the actual request distribution. A combined service endpoint can be simpler when one authoritative system already provides every field.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Freeze case and branch manifest] --> B[Slot check]
  A --> C[Kit check]
  A --> D[Terms check]
  A --> E[Optional estimate]
  B --> F[Collect by branch and deadline]
  C --> F
  D --> F
  E --> F
  F --> G{All required replies present?}
  G -->|No| H[Review missing evidence]
  G -->|Yes| I{All required answers yes?}
  I -->|No| J[Blocked with complete evidence]
  I -->|Yes| K[Ready for reservation review]
```

The diagram shows the successful transport paths. Missing replies are represented by unfilled positions when the collector closes. An optional estimate cannot fill the terms position. A negative estimate does not veto the required checks in this example.

| Participant | Responsibility | Input | Output | Owns | Failure implication |
|---|---|---|---|---|---|
| Planner | Freeze expected identities | Case revision | Manifest | Required set | Missing obligation |
| Dispatcher | Issue independent reads | Manifest, scoped inputs | Branch requests | Capacity | Excess concurrency |
| Adapters | Validate source replies | Requested check | Yes or no | Local truth | Misclassified error |
| Collector | Bind responses | Branch, receipt time | Accepted set | Uniqueness | Duplicate weight |
| Join policy | Interpret completeness | Accepted set | Disposition | Readiness | False approval |
| Adviser | Assess next step | Packet | Reservation request | Business action | Stale commitment |

## 5. Collaboration & Execution Flow (The "How")

Treat the manifest as the original promise to the desk. Every required branch must have a named position even if the adapter never starts.

### Successful Execution

1. Freeze the case scope and the four branch identities. The required set contains slot, kit and terms. Estimate is optional.
2. Submit the four read requests independently under the same deadline. Supply each adapter only the fields it needs.
3. Kit responds yes at tick one. Slot responds yes at tick two. The collector still lacks terms.
4. Terms responds yes at tick three. The supplied snapshot now contains every mandatory affirmative result.
5. At collection close, produce ready with the three included names. The missing estimate has no effect on eligibility.
6. Revalidate current availability when requesting an actual hold. Concurrent reads do not reserve inventory or guarantee that another adviser has not taken the slot.

### Failure and Recovery Path

Delay terms until tick five, the exclusive cutoff. The collector ignores that reply and returns review with terms missing. A late callback may help a new attempt after validation. It cannot mutate a closed result.

Now return no for terms before the deadline. With both other required results present, the packet is blocked. No retry is justified merely because the answer is unfavorable. If another mandatory result is absent, this exercise prioritizes the missing-evidence report. A separate operating policy could report both known blockers and unresolved checks.

Two inconsistent timely replies for the same branch produce review. Do not use last arrival as an authority rule. Check the source revisions and request a new snapshot.

### Termination Conditions

The lab inspects at most twelve submitted rows and rejects oversized batches. It accepts only observations strictly before tick five. There is no retry. The live collector closes at a fixed deadline or after every required result has a final, immutable receipt under a documented early-close rule. Cancel outstanding optional calls where possible. Stop immediately on loss of authorization and prevent late changes to the closed packet.

## 6. Implementation & Prompt Mechanics

Build the collector from named obligations. Keep the scheduler and completeness rule separate so different execution environments can exercise the same acceptance tests.

### Implementation Strategy

The `dispatch` helper returns a fixed manifest. The exercise supplies timestamped observations instead of starting network tasks. The `join` function receives a closed collection, evaluates eligible timestamps and deduplicates identical branch results. A production dispatcher could use a bounded asynchronous executor with one task per branch. The collector must still confirm the run and branch identity before accepting a result.

If the system waits for all branches unconditionally, a slow optional estimate can delay the reply. A useful alternative is a separate optional request with a shorter deadline. Publish an estimate later only if the product permits clearly versioned supplemental information.

### State Model

```python
from typing import TypedDict

class Manifest(TypedDict):
    required: list[str]
    optional: list[str]
    deadline: int

Observation = tuple[str, str, int]
```

Store a manifest digest and run generation with each observation. Require unique branch names and disjoint required and optional sets. Reject an empty mandatory set unless the product explicitly defines what an optional-only report means. Use a trusted clock and immutable source revisions in a deployed adapter.

### Input and Output Contracts

A response row identifies its branch, normalized outcome and server receipt tick. The following input lacks timely terms evidence.

```json
[["kit","yes",1],["slot","yes",2],["terms","yes",5]]
```

```json
{"state":"review","missing":["terms"]}
```

An invalid or conflicting batch yields review without a missing list. A complete batch yields ready or blocked plus the sorted included names. Preserve detailed branch outcomes in the protected case view so an adviser can see which condition failed. The compact example focuses only on the join decision.

### Prompt Design

The readiness decision requires no model. An optional assistant can prepare a short explanation after the collector has finalized it.

```text
System: Explain a completed service preflight to an adviser.
Report the supplied disposition exactly. Distinguish a negative answer
from a missing reply. Label the estimate as optional. Never infer that
a missing check passed or that a slot or kit has been reserved.
Use only the approved branch outcomes and do not initiate another call.
Disposition: {{state}}
Branch outcomes: {{validated_results}}
Missing required checks: {{missing}}
```

Render the actual disposition from the application. The prompt helps describe it. Prevent the model from changing required membership, extending the deadline or retrying a substantive negative result.

### Control Logic

```pseudocode
freeze the required and optional branch sets
dispatch bounded independent calls
collect authenticated results for the current run until closure
ignore late replies and collapse identical retries
hold conflicting or invalid observations
review missing required branches
otherwise require every mandatory answer to be affirmative
```

### Reference Implementation

The companion provides the following deterministic join. Its input fixtures contain well-formed triples. Validate structure and clock types in an external adapter before using it with remote data.

```python
def join(rows, cfg):
    required = set(cfg["required"])
    allowed = required.union(cfg["optional"])
    seen = {}
    if len(rows)>12:
        return {"state":"review"}
    for name, result, tick in rows:
        if tick >= cfg["deadline"]:
            continue
        if name not in allowed or result not in ("yes","no") or tick < 0:
            return {"state":"review"}
        if name in seen and seen[name]!=result:
            return {"state":"review"}
        seen[name] = result
    missing = sorted(required - seen.keys())
    if missing:
        return {"state":"review","missing":missing}
    state = "ready" if all(seen[k]=="yes" for k in required) else "blocked"
    return {"state":state,"included":sorted(seen)}
```

The set difference identifies missing obligations regardless of reply order. The final conjunction considers mandatory branches only. An optional negative is informational. A contradictory optional response still signals an integrity problem under this conservative policy. A product that isolates optional results can handle those faults separately.

### Tool and Integration Contracts

Define `check(run_id, branch, case_revision, projection, deadline)` and `observe(run_id, branch, result, source_revision, received_at)`. Derive receipt time at the collector. Authenticate each adapter for its own branch. A duplicate transport delivery should preserve the original result and identity. Reject a result from another attempt even if the branch name matches.

An AWS Step Functions Parallel state can express fixed parallel branches. If an optional lookup can fail, model its expected failure as a controlled branch result and design the downstream join explicitly. Do not assume the workflow engine understands the business distinction between missing and negative evidence.

### Production Controls

Cap total in-flight calls across all cases. Reserve capacity for required checks before optional work. Set a shared deadline and per-branch budgets. Track branch latency, deadline misses, conflicting results and time from the last mandatory response to publication. Retain a manifest version and map every accepted answer back to the source record. Revalidate time-sensitive observations before committing an effect.

### Testing and Evaluation

The suite enumerates three possibilities for each of four branches, yielding 81 evidence combinations. For each combination it permutes the delivered rows and checks the same disposition. Other tests exercise cutoff equality, duplicate and conflicting answers, unknown branches, optional negatives and excessive input.

For a thirty-minute exercise replay a slow mandatory branch while optional results arrive first. Compare a naive count-based collector with named membership. Count false-ready decisions, unnecessary retries of negatives and time waiting on optional work. Require no ready result with a missing mandatory check. Test actual cancellation, clock handling and concurrency separately in staging.

### Quick Start

Start at the repository root.

```sh
cd patterns/exe-008-fan-out-and-fan-in
python3 main.py
sh verify.sh
```

The first replay is ready without an estimate. The second reports missing terms. The third is blocked. The fourth holds conflicting terms replies. Increase the deadline to six and inspect the changed second result. Restore five before checking the expected file.

## 7. Trade-offs & Consequences

A parallel request can shorten a complete investigation but may consume unnecessary capacity for cases that could have stopped early.

### Advantages

Independent work can overlap. Named replies make gaps explicit. The same join can be tested without remote services. Optional evidence can enrich a packet without changing the mandatory decision rule.

### Disadvantages

Burst concurrency grows with the branch count. One unreliable required source can dominate availability. Cancellation may arrive after remote work has already consumed resources. A fixed manifest can become expensive when several checks rarely contribute.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| False ready | Count replaces identities | Estimate fills terms gap | Bad recommendation | Missing-set check | Named manifest | Withdraw packet |
| Hidden denial | Negative treated as timeout | Same lookup repeated | Waste and delay | Compare status codes | Separate no from absent | Display blocker |
| Conflicting retries | Source changed | One branch says yes and no | Ambiguous readiness | Revision check | Freeze snapshot | Recheck |
| Slow optional work | Unconditional barrier | Estimate delays review | Missed target | Last-required timing | Short optional deadline | Release permitted partial view |

### Cost and Performance Implications

Suppose slot, kit and terms take 120, 180 and 350 ms. Serial completion takes 650 ms. Ideal parallel completion takes 350 ms before aggregation. If the estimate takes another 900 ms from launch and the collector waits for it, the parallel interface can be slower than the mandatory serial baseline.

Assume 30% of requests fail a cheap terms check. Checking terms first on 1,000 cases and then issuing two other mandatory reads for the remaining 700 uses 2,400 reads. Full parallel dispatch uses 3,000 mandatory reads. Compare the 600 extra reads against reduced waiting on eligible cases.

### Security and Governance Implications

Each branch receives a separate minimum projection. Protect the combined packet as a distinct data product. Never allow an estimate adapter to assert agreement eligibility. Record which identity supplied each result and ensure a cancelled case cannot still trigger a reservation through a delayed callback.

### Production Readiness Checklist

- [ ] Test optional success with a missing required result.
- [ ] Distinguish timely negative answers from failed calls.
- [ ] Replay duplicate, conflicting and late observations.
- [ ] Bound concurrency across simultaneous requests.
- [ ] Recheck live resource availability before reservation.

### Architectural Verdict

Use fixed parallel branches when the required work is stable and latency matters. Write the join rule in terms of evidence identity and meaning. Keep a serial short-circuit path where early rejection saves substantial work.

## 8. Related Patterns

Fan-out assigns different operations to a fixed input. Map-reduce repeats a common operation over partitions of a larger input and combines partial results.

### Complementary Patterns

EXE-003 delivers correlated responses. EXE-001 closes the collector. EXE-007 controls any subsequent reservations that require compensation.

### Alternative Patterns

MAC-001 decides which work is needed dynamically. EXE-002 supports several levels of prerequisites. A serial checklist can stop immediately after a decisive negative.

### Conflicting Patterns

A voting rule cannot replace mandatory branch membership. Unbounded retries inside each branch multiply load and can exceed the parent's deadline.

### Pattern Variants

An all-required join waits for every mandatory result. A quorum join fits interchangeable replicas under an explicit consistency policy. An early-exit join can stop on a decisive negative if the customer does not require a complete diagnostic report.

### Pattern Composition Example

The desk now wants a weekly count of missing evidence across thousands of cases. The same calculation must run over many partitions. Chapter 087 covers how to combine those partial results without double counting.

### Further Reading

- AWS, [Parallel workflow state](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html), describes parallel branches and result aggregation.
- Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents), distinguishes parallel subtasks from dynamic orchestration. The mandatory membership policy is specific to this example.

[Open the companion project](../../patterns/exe-008-fan-out-and-fan-in/README.md)

---

[← Previous](085-exe-007-saga-and-compensation.md) · [Contents](../../README.md) · [Next →](087-exe-009-map-reduce.md)
