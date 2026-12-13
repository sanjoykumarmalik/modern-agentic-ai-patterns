---
id: eva-006-execution-based-verification
title: "EVA-006 · Execution-Based Verification"
sidebar_label: "099 · Execution-Based Verification"
sidebar_position: 99
description: "Run a candidate against controlled fixtures and inspect outcomes."
---

# Chapter 099 · EVA-006 · Execution-Based Verification

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EVA-006 |
| Name | Execution-Based Verification |
| Alternative names | Behavioral checking, executable fixture verification |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Verification, Evaluation and Quality |
| Secondary classifications | Functional testing, state transition checks |
| Technical lineage | Test execution against independent expected behavior |
| Maturity | Practiced |
| Implementation complexity | Medium for pure functions, high for external side effects |
| Architecture layer | Engineering evaluation harness and isolated runtime |
| Supported autonomy | A0 evidence production with no release rights |
| Typical latency impact | Fixture setup plus bounded execution and comparison |
| Typical cost impact | Worker time, fixture maintenance and failure diagnosis |

**Five-minute assessment.** Write the expected actions for two deliveries of the same timer event at minute 240. If the team can agree only on the final queue, ask how it would notice that the customer received two transfer messages. Decide what must be observed before choosing the test runner.

## 2. Intent (The "Why")

Evaluate a candidate by running it against controlled inputs and comparing what it actually does with independently specified outcomes. Include the sequence of effects when the final state alone can hide an error.

A model can explain the four-hour rule correctly and still emit a strict greater-than comparison in the implementation. Reading the explanation gives little evidence about that boundary. Executing the candidate at the boundary provides direct, reproducible evidence for that case. A finite suite cannot prove every untested behavior.

## 3. Motivation & Use Cases (The "When")

In [Cross-Model Verification](098-eva-005-cross-model-verification.md) the team checked how suppliers understood a transfer notice. The next complaint concerns a ticket that remained at the first desk after exactly four hours. An engineer shows that the workflow transfers at the next polling interval. The customer asks whether the original implementation meets the agreed rule.

### Real-World Scenario

At a fictional distributor a pending amendment enters desk D2 at 09:00 UTC. The first timer observation at or after 13:00 UTC should request transfer to F9 once. An already resolved case should stay closed. Delivery retries may repeat the same observation. The input clock measures elapsed whole minutes from entry.

An assistant generates a candidate rule. A conventional review sees a constant of 240 and the expected queue operation. The FDE asks for three traces. At minute 239 the worker must wait. At minute 240 it must transfer if pending. At the same minute on redelivery it must wait after the first accepted transfer. Two candidates that look equivalent on a happy-path demonstration diverge here.

Measure escaped timing defects and duplicate requests per 1,000 eligible cases. Track engineering minutes spent reproducing failures. A green test badge has little business value if the chosen assertions overlook the complaint.

### When to Use

Choose execution when an observable result can settle a question about code, queries, data transformations or workflow decisions. It works particularly well when reviewers can specify counterexamples and a disposable test environment can capture intended effects without contacting production.

### When Not to Use

Avoid executing unknown code in the application process. If adequate isolation is unavailable, use approved test doubles, static inspection or manual review until a safe execution path exists. Do not infer customer satisfaction or legal adequacy from a functional test. Those outcomes require their own evidence.

### Preconditions and Dependencies

Agree on an oracle, meaning an independently trusted description of the expected result. Define fixture ownership, candidate identity, supported runtime, effect capture, limits and cleanup. Distinguish policy time from scheduler behavior. A worker that receives no event at minute 240 cannot act then. The scheduler's delivery guarantee needs a separate integration test.

### Simpler Alternatives

For a constant lookup table, compare entries directly. For a simple expression, a truth table and ordinary unit tests may be sufficient. Introduce a separate evaluation service when many generated candidates need repeatable execution under the same controls and an auditable release decision.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Evidence |
|---|---|---|
| Service owner | Transfer semantics | Reviewed action histories |
| Candidate registry | Exact artifact under test | Digest and build metadata |
| Fixture loader | Input bounds and oracle integrity | Suite revision |
| Worker | Controlled execution | Observed actions or fault |
| Comparator | Ordered outcome comparison | Failing case IDs and traces |
| Release owner | Disposition of results | Decision on the tested artifact |

```mermaid
flowchart TD
  A["Reviewed histories"] --> B["Fixture loader"]
  B --> C["Event inputs"]
  B --> D["Expected actions"]
  E["Candidate registry"] --> F["Controlled worker"]
  C --> F
  F --> G["Observed actions"]
  G --> H["Comparator"]
  D --> H
  H --> I["Evidence report"]
  I --> J["Release review"]
```

The candidate receives the clock, pending flag and simulated transfer state. It never receives the expected answer. The comparator is outside the candidate interface. In the offline lab trusted functions share a Python process for convenience. That arrangement provides no isolation for arbitrary generated programs.

## 5. Collaboration & Execution Flow (The "How")

1. Freeze the selected candidate and obtain the independently reviewed suite.
2. Validate each history and its expected action count. Reject an empty suite.
3. Start each history with no prior transfer. Preserve state across events within that history.
4. Invoke the candidate for each observation and record its action before updating simulated state.
5. Compare the complete ordered list with the oracle. Capture faults as failed execution.
6. Assemble evidence for the exact candidate and withhold acceptance if any mandatory history differs.

### Successful Execution

The history fixture supplies minutes zero, 239, 240 and 280 with pending true throughout. The worker returns wait, wait, transfer and wait. The fourth observation intentionally still reports pending. The local transfer record prevents an additional request while the external status catches up. The next fixture starts with fresh state.

### Failure and Recovery Path

The late candidate tests strictly greater than 240. It passes a poll at 248 and fails the exact edge. On the long history it eventually requests transfer at 280. A check of final state alone would incorrectly pass that run.

The repeat candidate ignores the moved flag. Both deliveries at 241 request transfer. Save this trace as a regression case and repair the decision rule. A runtime fault is different again. The runner records fault, stops that history and continues independent cases. A failed runner or missing report must block release rather than produce an empty success.

### Termination Conditions

The fixture runner accepts up to 100 histories with at most 20 observations each. The known local functions return immediately. General execution also needs an external wall-clock limit and resource enforcement. End the run on deadline or containment failure, preserve partial evidence and require an explicit rerun decision.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes writing the boundary history before viewing code, ten comparing the four supplied candidates and ten removing the edge case. Observe which other history still catches the late candidate. Then remove both boundary observations in a temporary suite to demonstrate how a weak test can certify the wrong behavior.

### Implementation Strategy

Use trusted, hand-written candidate variants to test the verification machinery. The companion never loads user-supplied code. The correct variant captures the intended local rule. The other three are deliberately faulty implementations. This approach tests whether the suite detects known defects before anyone trusts it to grade new candidates.

### State Model

Each case is a unique string key, a list of elapsed-minute and pending-flag pairs, and a list of expected action strings. The simulated state is one boolean indicating that a transfer has been accepted. A wait leaves that state unchanged. A transfer sets it to true.

Production state must distinguish requested, accepted and unknown outcomes. The exercise assumes a successful in-memory effect. It cannot establish idempotency across processes or resolve a lost acknowledgement.

### Input and Output Contracts

```json
["redelivery",[[241,true],[241,true]],["transfer","wait"]]
```

For the repeat variant against this case alone the output is

```json
{"kind":"repeat","status":"fail","failures":[["redelivery",["transfer","transfer"]]]}
```

Status is pass or fail. Each failure contains the case key and observed history. Look up expected actions in the versioned fixture. Reject malformed input, duplicate keys, unsupported actions and unequal event and oracle lengths. A validation exception invalidates the run.

### Prompt Design

```text
System: Propose a pure decision function for independent engineering review.
Task: Given elapsed whole minutes, whether the case is pending and
whether a transfer has already been accepted, return wait or transfer.
Transfer once on the first pending observation at or after four elapsed
hours. Never call a queue or read the system clock. Return the function
and declared inputs only. Do not supply or modify the acceptance suite.
```

The pure interface separates policy from infrastructure. Keeping expected histories under service-owner control reduces the chance that the same misunderstanding supplies both implementation and tests. Treat any generated code as untrusted. This prompt is optional and its output is never executed by the lab.

### Control Logic

```text
For each bounded case start a fresh effect record
Apply each event to the candidate with the current local state
Capture the action or terminate that history on a fault
Compare the ordered observations with the independent expected actions
Pass only a complete suite with no differences
```

Observe the raw requested actions before an idempotent adapter can hide duplicates. Test the adapter separately for its own behavior.

### Reference Implementation

```python
def candidate(kind, minute, pending, moved):
    due = minute >= 240
    if kind == "late":
        due = minute > 240
    if kind == "broken":
        raise RuntimeError("synthetic candidate fault")
    if due and pending and (not moved or kind == "repeat"):
        return "transfer"
    return "wait"

def verify(kind, cases):
    if kind not in ("correct", "late", "repeat", "broken"):
        raise ValueError("unknown fixture")
    if not 1 <= len(cases) <= 100:
        raise ValueError("invalid suite size")
    failures = []
    seen = set()
    for key, events, expected in cases:
        if type(key) is not str or not key or key in seen:
            raise ValueError("invalid case")
        seen.add(key)
        if type(events) is not list or not 1 <= len(events) <= 20:
            raise ValueError("invalid history")
        if type(expected) is not list or len(expected) != len(events):
            raise ValueError("missing oracle")
        if any(x not in ("wait","transfer") for x in expected):
            raise ValueError("bad oracle")
        actual = []
        moved = False
        for minute, pending in events:
            if type(minute) is not int or minute < 0 or type(pending) is not bool:
                raise ValueError("bad event")
            try:
                action = candidate(kind, minute, pending, moved)
            except RuntimeError:
                actual.append("fault")
                break
            actual.append(action)
            moved = moved or action == "transfer"
        if actual != expected:
            failures.append([key, actual])
    return dict(kind=kind, status="fail" if failures else "pass", failures=failures)
```

The incorrect variants are controls for the suite. Passing the companion's unit tests means the harness distinguished those variants as expected. Only one of the four candidate reports should say pass.

### Tool and Integration Contracts

A production runner might expose `verify(artifact_digest, suite_digest, runtime_profile, run_id)`. Resolve all references in an authorized registry. Return a signed report containing identities, runtime version, terminal status, elapsed time and bounded output references. Repeated requests with the same run ID must refer to the same immutable inputs.

Use a separate disposable execution boundary for unfamiliar programs following [Sandboxed Tool Execution](051-tol-008-sandboxed-tool-execution.md). Set explicit memory, process, output and wall-clock limits. A sample two-second per-case limit and a 30-second suite deadline can coexist. Stop at whichever limit applies first.

### Production Controls

Keep production credentials and live service endpoints out of the runner. Use a fake clock, a recording queue and disposable state. Preserve expected data outside the candidate's writable area. Verify cleanup, bound retries for infrastructure faults and distinguish those faults from candidate defects. A rerun must retain the original failure in the evidence trail.

### Testing and Evaluation

The six histories run against four variants. Late fails edge and history. Repeat fails redelivery and history. Broken fails all six. The test suite also probes every minute from zero through 480 with both pending states and a repeated delivery, giving 962 two-event histories.

For a customer pilot, compare review alone with review plus fixture execution on blinded seeded changes. Require detection of all agreed timing and duplicate-effect defects, no unexpected failures on the approved implementation and a separate concurrent delivery test against the real persistence adapter. Track review time and escaped incidents after rollout.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-006-execution-based-verification
sh verify.sh
python3 main.py
```

Expect one passing candidate and three failing controls. In a temporary copy replace the edge minute with 241 while leaving its expected action unchanged. The late candidate now fails only history. Restore the fixture before checking expected output.

## 7. Trade-offs & Consequences

Execution turns a disputed interpretation into a visible difference. The strength of that evidence depends on the oracle, the realism of the environment and the observations retained.

### Advantages

- Boundary errors yield compact reproductions.
- A captured action history makes duplicate requests visible.
- Faulty controls demonstrate which defects a suite can detect.

### Disadvantages

Fixtures become stale when business rules evolve. A simplified worker can miss scheduling races and storage failures. Executing generated programs safely costs more than running trusted functions.

### Failure Modes and Mitigations

| Failure | Signal | Recovery |
|---|---|---|
| Test accepts eventual transfer | Late variant passes | Assert exact event history |
| Shared state between cases | Outcome changes with order | Reinitialize each case |
| Candidate sees oracle | Suspicious success on hidden checks | Separate worker and comparator |
| Worker exceeds limit | Missing terminal record | Stop worker and invalidate run |
| Candidate changes after verification | Release digest differs | Retest exact artifact |

### Cost and Performance Implications

Four candidates and six cases produce 24 comparisons. With a hypothetical one-second worker startup per comparison, startup alone consumes 24 worker-seconds. One worker per candidate reduces that to four seconds only if resetting state between histories is reliable. Compare cost per correctly rejected defect and elapsed review time before choosing reuse.

### Security and Governance Implications

Treat test inputs and captured output as potentially sensitive. Use synthetic records and limit report access. Bind release decisions to artifact and suite hashes. Require a separate reviewer for changes to critical oracles. Never let a generated candidate modify the definition of success.

### Production Readiness Checklist

- [ ] Review deadline semantics with the actual service owner.
- [ ] Fail an empty suite and a missing worker response.
- [ ] Detect strict-boundary and duplicate-transfer defects.
- [ ] Inspect resource cleanup and isolation for the actual runtime.
- [ ] Verify scheduler delivery and persistent deduplication independently.

### Architectural Verdict

Use execution-based verification when controlled behavior can answer the acceptance question. Trust this exercise for the local decision rule only. The delivery system still needs operational evidence.

## 8. Related Patterns

Verification asks whether a particular behavior occurred. Containment, release comparison and live monitoring address adjacent questions.

### Complementary Patterns

[Deterministic Validation](096-eva-003-deterministic-validation.md) validates the fixture contract. [Durable Execution](083-exe-005-durable-execution.md) provides the persistence boundary to test in later integration work.

### Alternative Patterns

Static validation is cheaper for disallowed configurations. Human review is appropriate for ambiguous acceptance criteria. A model-based critique can suggest missing scenarios before the service owner approves them.

### Conflicting Patterns

Executing a candidate against live customer queues creates effects merely to discover what the candidate does. A candidate-generated oracle can reproduce the same misunderstanding and mask the defect.

### Pattern Variants

Property checks explore a range of inputs. Differential execution compares two implementations on identical events. Mutation testing introduces deliberate faults to measure suite sensitivity. The supplied variants illustrate that last technique on a small scale.

### Pattern Composition Example

Run the timing histories before rollout, compare future revisions against retained examples and sample real transfer outcomes after deployment. Chapter 100 explains how live evidence can uncover populations missing from an otherwise successful fixture suite.

### Further Reading

- [Chen et al., Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374) describes functional evaluation of generated programs using tests.
- [Python unittest documentation](https://docs.python.org/3/library/unittest.html) describes test fixtures and organization. The queue histories and deliberately faulty implementations are specific to this exercise.

[Open the companion project](../../patterns/eva-006-execution-based-verification/README.md)

---

[← Previous](098-eva-005-cross-model-verification.md) · [Contents](../../README.md) · [Next →](100-eva-007-continuous-evaluation.md)
