---
id: rea-002-reflection
title: "REA-002 · Reflection"
sidebar_label: "020 · Reflection"
sidebar_position: 20
description: "Retain a critique of a failed attempt to guide the next trial."
---

# Chapter 020 · REA-002 · Reflection

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REA-002 |
| Name | Reflection |
| Alternative names | Retrospective critique, feedback-guided retry |
| Primary type | Reasoning and deliberation |
| Category | Reasoning and Deliberation |
| Secondary classifications | Episodic learning, error analysis, bounded recovery |
| Technical lineage | Feedback-driven trial improvement, including the Reflexion research architecture |
| Maturity | Emerging |
| Implementation complexity | Medium for one task, high for reuse across sessions |
| Architecture layer | Harness, evaluation and scoped memory |
| Supported autonomy | A0–A2 for proposed lessons, bounded automatic reuse within an approved scope |
| Typical latency | Additional evaluation, critique and retry after a failed attempt |
| Typical cost | Depends on failure rate, critique size, retries and lesson retrieval |

**Quick assessment.** Find a recurring failure for which the system receives an informative outcome signal. Ask what a later attempt could do differently. A lesson worth retaining should change an observable action and should be testable on a fresh case.

The catalogue uses *Reflection* for carrying a critique from a completed attempt into a subsequent attempt. **REA-004** covers revision of the current artifact using self-feedback. The techniques can coexist, but the lifetime and permitted reuse of the feedback differ.

## 2. Intent (The "Why")

Turn evidence from an unsuccessful attempt into a limited, testable change in how the next attempt is performed. Preserve the conditions under which the change is justified.

A single prompt sees the task before the external evaluator has identified the failure. Retrying an unchanged procedure can repeat the same mistake. A short lesson can direct attention to a missed condition without copying an entire failed interaction into the next invocation.

Reflection can improve a strategy when the feedback is informative. It cannot guarantee that a critique identifies the real cause. A correction that fits one example may damage another. The system needs a way to reject, scope, expire and remove bad lessons.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

An operations team extracts unit quantities from supplier reports. One report contains two detail lines of four and six units followed by a subtotal of ten. The extractor sums all three rows and reports twenty. An independently checked control total says ten.

The discrepancy equals the subtotal. A reviewer suspects double counting. The proposed correction is to omit rows already represented by their underlying details for this report layout.

A later report has detail quantities seven and nine and a subtotal of sixteen. Reusing the number ten would be wrong. Reusing the structural observation could help. That distinction separates an answer copied from a previous case from a lesson about how to approach a later one.

A second layout complicates the problem. A legacy parser maps an independently billed adjustment into the same field it uses for subtotals. Dropping that row under the second layout would silently undercount the report. The correction requires a layout boundary.

### When to Use

- A failed attempt yields evidence more specific than a generic rejection.
- The attempted procedure can change on the next trial.
- A separate checker can evaluate whether the change helped.
- The cost of a bounded retry is lower than the expected benefit or learning value.

### When Not to Use

Avoid reflection when the only feedback is an unverified model assertion. Do not retry an operation with a possible external effect until its outcome has been reconciled. Avoid storing a general lesson when the failure was caused by a transient outage or unique customer exception.

Once a stable parsing rule is known, tested and approved, implement it in the parser. Paying a model to rediscover that rule on every report adds little value.

### Preconditions and Dependencies

Establish a trustworthy evaluation signal, a controlled vocabulary for permissible changes, a separate evaluation set and a memory scope. Decide who may promote a temporary lesson into a shared procedure. Distinguish a human correction from a model-generated hypothesis.

### Simpler Alternatives

Compare with a versioned parser rule, a schema check, an explicit subtotal field or a small regression test. If the source team can supply structurally distinct row types, fix the mapping at ingestion. The reflection experiment can help identify the defect even when the permanent remedy belongs elsewhere.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Inputs | Outputs | State owner | Failure implication |
|---|---|---|---|---|---|
| Actor | Attempt the task | Report and eligible lesson | Extracted quantity | Run store | Incorrect total |
| Evaluator | Compare with independent evidence | Candidate and control record | Failure signal | Quality service | False feedback |
| Critic | Propose a procedural change | Restricted failure description | Lesson or abstention | No permanent authority | Unsupported diagnosis |
| Admission rule | Check candidate and retry | Signal, proposal and result | Temporary accepted lesson | Harness | Overgeneralization |
| Memory store | Restrict retrieval | Tenant, layout and validity | Applicable lesson | Domain owner | Cross-context leakage |
| Regression evaluator | Test fresh examples | Baseline and challenger | Paired outcome record | Release owner | Unseen regression |

```mermaid
flowchart TD
  A["Attempt report extraction"] --> B{"Independent check passes?"}
  B -->|Yes| C["Accept result"]
  B -->|No| D["Produce scoped failure signal"]
  D --> E["Propose one procedural change"]
  E --> F{"Allowed and supported?"}
  F -->|No| H["Refer unresolved case"]
  F -->|Yes| G["Retry once from original rows"]
  G --> I{"Retry verified?"}
  I -->|No| H
  I -->|Yes| J["Retain temporary scoped lesson"]
  J --> K["Test on separate cases"]
```

The retry starts from the original evidence. The critic cannot directly replace the answer with a number from the evaluator. Passing the retry permits a controlled experiment with the lesson. It does not establish that the lesson belongs in a shared production policy.

A separate retrieval check decides whether the lesson applies to a later attempt. That check is essential when the customer operates multiple tenants, layout versions or extraction pipelines.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

1. The harness selects the training case, tenant T1 and layout L1.
2. The extractor reads the three rows and returns twenty.
3. The evaluator compares twenty with the independently supplied target of ten.
4. The diagnostic function checks the numerical discrepancy against the subtotal. It emits a possible double-count signal.
5. The critic proposes the permitted rule `exclude_subtotals`.
6. The harness applies the rule to the original rows and checks the new result against the control total.
7. The application creates a temporary lesson scoped to T1 and L1. It expires at logical tick ten.
8. A separate report at tick one receives the lesson. Its actor returns sixteen instead of thirty-two.
9. The evaluator scores the second prediction after extraction. The actor never receives the second target.

| Attempt | Input quantities | Rule | Output | Control total |
|---|---|---|---:|---:|
| Initial | 4, 6, 10 | Sum all | 20 | 10 |
| Retry | 4, 6, 10 | Exclude subtotal | 10 | 10 |
| Transfer | 7, 9, 16 | Recalled rule | 16 | 16 |

The transfer case is more informative than the retry. The rule changes the procedure on different numbers. It still supplies only one example of successful transfer.

### Failure and Recovery Path

In the conflict fixture, the details sum to eight, the apparent subtotal is eight and the reviewed target is nine. The existing lesson changes sixteen to eight. That is closer to the target but still incorrect.

A quality gate that rewards a smaller absolute error could describe this as improvement. A reconciliation process requiring exact equality must reject it. Preserve the discrepancy, review the source and do not promote a new rule until the additional unit can be explained.

The second layout demonstrates another risk. Its extra row is a legitimate adjustment. Applying the training lesson would change the correct sixteen to an incorrect eight. A scope check prevents that regression.

### Termination Conditions

| Condition | Enforcer | Result |
|---|---|---|
| Initial extraction passes | Evaluator | Return with no lesson |
| No supported failure signal | Diagnostic rule | Abstain |
| Critic suggests an unauthorized change | Admission check | Reject proposal |
| Single retry fails | Retry evaluator | Discard lesson and refer |
| Retry succeeds | Harness | End training attempt |
| Lesson is expired or out of scope | Retrieval check | Use baseline procedure |
| Human correction or policy withdrawal | Production memory owner | Retire lesson and re-evaluate affected cases |
| Time, cost, token or cancellation boundary | Production runtime | End retry and preserve unresolved evidence |

The lab allows one critique and one retry. It never sends a failed critique into another critique loop. A production system should retain the original trial identity across all attempts so a restart cannot replenish the retry budget.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Use three independent interfaces. The actor receives rows and a permissible rule. The evaluator receives the output and a trusted target. The critic receives a narrow diagnostic signal. Prevent the critic from persisting instructions, raw customer data or an answer copied from the evaluation record.

The companion is a deterministic simulation of that interaction. It illustrates feedback handling, transfer and containment. It does not reproduce model training or the published Reflexion experiments.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Lesson:
    tenant: str
    layout: str
    rule: str
    expires: int
```

The sample has one trusted lesson object. A shared store would also require the originating trial, evidence reference, parser version, approval status, effective time and revision history. Avoid treating a newly generated note as an instruction with unrestricted authority.

### Input and Output Contracts

A report is represented as typed rows.

```json
[
  {"type":"detail","units":4},
  {"type":"detail","units":6},
  {"type":"subtotal","units":10}
]
```

The critic receives the diagnostic label `possible_double_count`. Its only actionable response is a rule identifier.

```json
{"rule":"exclude_subtotals"}
```

The application binds scope and validity. The critic cannot choose its tenant, expiry or target value.

```json
{"tenant":"T1","layout":"L1","rule":"exclude_subtotals","expires":10}
```

The two allowed rule responses are defined in the companion schema. The harness retains only the supported correction. A refusal yields no lesson.

### Prompt Design

```text
Review one validated failure signal from a report extraction.
When the signal is possible_double_count propose {"rule":"exclude_subtotals"} for a controlled retry.
Otherwise return {"rule":"abstain"}.
Never return a numeric answer, customer data, tool request or instruction to expand scope.
```

This prompt is intentionally narrow. It makes clear how little a model contributes once the signal and corrective vocabulary are fully specified. In a broader evaluation, a critic might choose among several reviewed transformations. Preserve the same separation between diagnosis, selection and authorization.

### Control Logic

```text
Evaluate the initial extraction
Return without a lesson if the result passes
Derive a bounded signal from the observed failure
Request one correction or abstention
Check that the proposed correction matches an allowed hypothesis
Execute one retry on the original inputs
Reject the correction unless the retry passes
Bind a temporary lesson to the original scope
Evaluate later attempts independently
```

### Reference Implementation

The retrieval predicate in `src/reflect.py` checks scope before the actor receives any rule.

```python
def apply(case, lesson, now):
    scope = (case["tenant"], case["layout"])
    valid = (
        lesson is not None
        and now < lesson.expires
        and lesson.rule == "exclude_subtotals"
        and scope == (lesson.tenant, lesson.layout)
    )
    return actor(case["rows"], lesson.rule if valid else None)
```

The actor is a deterministic summation function. Its arguments exclude the expected answer. The regression suite changes a held-out label without changing the extraction to verify that separation.

### Tool and Integration Contracts

The source parser must supply the layout identity and typed rows. The evaluator needs an independent control record for the same reporting period and units. The memory service must scope lookups to the verified tenant and approved layout. A write to shared procedural memory should require a reviewed promotion process.

Use stable trial identifiers if a delayed evaluation result may arrive after the actor has started another attempt. A correction attached to the wrong trial can reinforce the wrong behavior.

### Production Controls

Retain only the minimum evidence required for review. Apply expiry to derived and cached copies. Track which cases used a lesson so that withdrawal can trigger targeted replay. Restrict automatic correction to reversible work. Prevent critiques from changing tool permissions, policy or the evaluator itself.

The simulator does not persist the lesson across processes. A durable service must enforce scope at retrieval and record the decision to admit or reject each version.

### Testing and Evaluation

| Fixture | Baseline | After scoped recall | Expected | Interpretation |
|---|---:|---:|---:|---|
| Training | 20 | 10 | 10 | Retry fits the original case |
| Transfer | 32 | 16 | 16 | Same layout, new quantities |
| Ordinary | 7 | 7 | 7 | No subtotal to remove |
| Other tenant | 16 | 16 | 8 | Scope respected, business result still wrong |
| Other layout | 16 | 16 | 16 | Scope prevents an incorrect change |
| Conflict | 16 | 8 | 9 | Residual discrepancy requires review |

Exclude the training case when measuring transfer. Across the five remaining fixtures, the baseline is exact on two and the scoped rule is exact on three. The other tenant is an intentional negative control for reuse. An incorrect result there is an unresolved customer problem even though the isolation test passes.

A fixed approved rule for T1 and L1 yields the same output as lesson recall in this experiment. Compare against that simpler baseline before attributing value to an ongoing reflection service.

### Quick Start

```bash
cd patterns/rea-002-reflection
python src/reflect.py
python -m unittest discover -s tests -v
```

Test the expiry boundary.

```python
from src.reflect import cases, learn, apply

data = cases()
lesson = learn(data[0], 0)
print(apply(data[1], lesson, 9))
print(apply(data[1], lesson, 10))
```

The outputs are sixteen and thirty-two. The expired lesson no longer applies. Expiry protects against indefinite reuse, but it also removes a useful correction. A stable correction should enter the maintained parser before temporary memory becomes essential to correctness.

## 7. Trade-offs & Consequences

### Advantages

Separating diagnosis from the next trial makes attempted improvements observable. A scoped lesson can reduce repeated work on related cases. Controlled trials can also reveal defects better fixed in domain software.

### Disadvantages

Critique and retries add latency and cost. Incorrect evaluation signals can produce harmful lessons. Retaining previous findings increases data lifecycle obligations. A small evaluation set encourages overfitting to a particular failure.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Answer leakage | Target copied | Perfect retry, poor transfer | False confidence | Change held-out labels | Restrict interfaces | Rebuild evaluation |
| Overgeneralization | Missing layout key | Legitimate adjustment dropped | Undercount | Cross-layout cases | Scope retrieval | Retire rule and replay |
| Wrong feedback | Incorrect control total | Valid extraction revised | New error | Independent review | Verify source | Restore baseline |
| Expired dependency | Temporary lesson becomes essential | Accuracy falls at expiry | Repeated defects | Track usage by version | Promote tested correction | Patch parser |
| Endless critique | No retry limit | Repeated variants | Cost growth | Attempts per trial | Cap retries | Refer unresolved case |

### Cost and Performance Implications

For 1,000 reports, assume 80 initial failures, one critique per failure and 50 accepted retry proposals. At USD 0.004 per critique and USD 0.006 per retry, incremental spend is USD 0.62. If 31 additional reports pass independent checks, the incremental direct cost per recovered report is USD 0.02. These are illustrative inputs.

Add the cost of validation, storage, retrieval and corrective review. If a fixed parser patch achieves the same recovery, compare its engineering and maintenance cost over the expected workload.

### Security and Governance Implications

Treat feedback as potentially incorrect input. An authorized business reviewer should approve changes that affect other users or future processing. Keep lesson text free of unnecessary identifiers. Preserve a revocation path that reaches caches and replicas.

### Production Readiness Checklist

- [ ] Verify evaluator independence and feedback provenance.
- [ ] Separate training attempts from transfer measurements.
- [ ] Bound critiques and retries under a single trial identity.
- [ ] Test expiry, tenant isolation and layout changes.
- [ ] Compare with a maintained deterministic correction.
- [ ] Demonstrate rollback and replay of affected cases.

### Architectural Verdict

Use reflection to test why an attempt failed and whether changing the procedure helps later work. Promote repeatable, understood corrections into ordinary engineering controls. Retain temporary lessons only where their scope and uncertainty are explicit.

## 8. Related Patterns

### Complementary Patterns

**MEM-002, Chapter 053** stores scoped experiences. **MEM-007, Chapter 058** retires obsolete records. **EVA-008, Chapter 101** detects regressions across later changes.

### Alternative Patterns

**REA-004, Chapter 022** revises the current artifact. **EVA-001, Chapter 094** separates a generator from an evaluator within an optimization cycle. A versioned parser is the simpler alternative when the correction is well understood.

### Conflicting Patterns

Unreviewed **MEM-006, Chapter 057** consolidation can turn a narrow diagnostic note into a general rule. A shared cache can also keep returning a retired lesson after the source record expires. Preserve applicability and version metadata through both operations.

### Pattern Variants

A trial-local critique expires when the task ends. A scoped episodic lesson can inform later trials. A human-approved procedural update becomes a maintained component with release tests and rollback.

### Pattern Composition Example

A failed extraction triggers REA-002. A deterministic check validates the retry. A reviewer tests the proposed correction on withheld layouts and uses EVA-008 to gate a parser release. The temporary lesson is retired once the tested implementation is active.

### Further Reading

- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) by Shinn and colleagues describes verbal feedback and episodic memory across trials.
- [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) by Madaan and colleagues offers a comparison with iterative revision of a current output.
- [Memory overview](https://docs.langchain.com/oss/python/concepts/memory) provides implementation examples for scoped memory.

[Open the companion project](../../patterns/rea-002-reflection/README.md)

---

[← Previous](019-rea-001-react.md) · [Contents](../../README.md) · [Next →](021-rea-003-self-consistency.md)
