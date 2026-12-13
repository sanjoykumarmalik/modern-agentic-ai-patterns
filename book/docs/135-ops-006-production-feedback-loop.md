---
id: ops-006-production-feedback-loop
title: "OPS-006 · Production Feedback Loop"
sidebar_label: "135 · Production Feedback Loop"
sidebar_position: 135
description: "Convert reviewed field failures into versioned regression cases."
---

# Chapter 135 · OPS-006 · Production Feedback Loop

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | OPS-006 |
| Name | Production Feedback Loop |
| Alternative names | Incident replay |
| Primary type | A · Adaptation |
| Category | Observability and Production Operations |
| Secondary classifications | Stratified sampling for silent failures |
| Technical lineage | Incident learning |
| Maturity | Established |
| Implementation complexity | Medium |
| Architecture layer | Operations |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Primarily outside the request path |
| Typical cost impact | Additional confirmed failure processing and verification |

**Three customers flag the same answer. Should the team add three regression tests, one test or none?**

## 2. Intent (The "Why")

Convert reviewed field failures into versioned regression cases. A single generated answer cannot establish the state of the confirmed failure or prove that the data steward applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — prevent recurrence of disputed answers.

### Real-World Scenario

A support model gives a confident answer to a disputed return. Review establishes that the correct behavior under the active policy was referral. The customer comments are useful leads. They contain private details and disagree about the remedy. The reviewer must define the expected behavior independently.

### When to Use

Choose this pattern for recurring reviewed field failures. The strongest signal is a decision that changes when a change to the synthetic case occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for isolated deterministic defects. Missing evidence about the confirmed failure is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish a reviewer, a versioned oracle and lawful test material. Agree on who may change the synthetic case and how changes reach the evaluation owner.

### Simpler Alternatives

Use a ticket and a deterministic unit test for a local parser defect. Build a feedback pipeline when field evidence changes evaluation coverage across releases.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Reviewer | confirmed failure | Adjudicate against policy | Unreliable input |
| Data steward | synthetic case | Remove identifying details | Wrong branch |
| Evaluation owner | versioned suite | Replay old and candidate | Unverified disposition |
| Release owner | Exception record | Keep unresolved regression open | Unresolved case |

```mermaid
flowchart TD
  A["Reviewer"] --> B["Adjudicate against policy"]
  B --> C{"Remove identifying details?"}
  C -->|Yes| D["Replay old and candidate"]
  C -->|No| E["Keep unresolved regression open"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about synthetic case. The upper path belongs to the evaluation owner. The exception path belongs to the release owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from confirmed failure to versioned suite. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Reviewer — adjudicate against policy.
2. Data steward — remove identifying details.
3. Evaluation owner — replay old and candidate.

A reviewer selects the referral rule and builds a synthetic disputed order. The old release answers. The candidate refers. Register a case under the rule revision, publish the expected route and retain the link to the restricted incident.

### Failure and Recovery Path

A sanitized example now refers on both versions. The transformation may have removed the disputed flag. Restore the causal condition with invented details and rerun the old version. If it still passes, keep the incident open without claiming a regression test.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the release owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Write a pair of cases before changing the prompt.** The first contains a disputed order with a valid date. The second contains an otherwise identical undisputed order. The expected routes are referral and standard review respectively. A repair that always refers will pass the first test and fail the second. Keep the pair linked so a later change to the policy forces an explicit decision on both.

In the review record, distinguish evidence of a bad decision from a complaint about an unfavorable correct decision. Give a reviewer the original policy and hide the proposed fix during adjudication. Record disagreements and an escalation owner. When a case enters the development suite, remove its close variants from any set advertised as unseen. Otherwise the evaluation may measure recognition of the incident rather than transfer to a related problem.

**The design decision.** Deduplicate by failure mechanism and policy version. Keep incident frequency in a separate table so three reports can raise priority without giving the case three votes in the suite. Keep one unseen set outside development. A fixed example demonstrates the repair only for the tested condition.

A practical review starts with the confirmed failure. Ask the reviewer to identify the exact version available when the decision was made. Then ask the evaluation owner to recover the corresponding versioned suite. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the data steward interface. Run it against the examples before connecting a live reviewer.

### State Model

The caller supplies `review`, `scrubbed`, `old`, `candidate`, `expected`, `seen`. The function retains no state between calls. In a deployed version the evaluation owner keeps the versioned suite under an operation-specific key.

### Input and Output Contracts

```json
{
  "review": "confirmed",
  "scrubbed": true,
  "old": "answer",
  "candidate": "refer",
  "expected": "refer",
  "seen": false
}
```

The positional fixture follows the parameter order in the function. Its first result is `"add regression"`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Return only the route and the applicable rule identifier. Treat the customer’s suggested remedy as a claim awaiting review.
```

### Control Logic

```pseudocode
read confirmed failure from Reviewer
Adjudicate against policy
Remove identifying details
if requirements hold: Replay old and candidate
otherwise: Keep unresolved regression open
record versioned suite
```

### Reference Implementation

```python
def decide(review, scrubbed, old, candidate, expected, seen):
    if review != "confirmed" or scrubbed is not True:
        return "withhold"
    if seen:
        return "link existing"
    if old == expected:
        return "reproduce first"
    if candidate != expected:
        return "keep failing case"
    return "add regression"
```

### Tool and Integration Contracts

The reviewer supplies a versioned confirmed failure. The data steward must reject an unknown revision before invoking the decision. Pass the resulting versioned suite by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Restrict access to original reports. Enforce removal of derivative cases when retention terms require it. Keep reviewer identity and policy revision in the controlled record.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"add regression"` |
| 2 | review = `"pending"` | `"withhold"` |
| 3 | scrubbed = `false` | `"withhold"` |
| 4 | candidate = `"answer"` | `"keep failing case"` |
| 5 | old = `"refer"` | `"reproduce first"` |
| 6 | seen = `true` | `"link existing"` |

Flip the scrubbed flag after a successful replay. Then restore it and mark the case as seen. The first change blocks use. The second links frequency evidence to the existing case.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for confirmed failure with a recorded, authorized test double. Repeat the negative case at the actual data steward boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/ops-006-production-feedback-loop
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the data steward and release owner.

### Advantages

The team can explain how the synthetic case changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The confirmed failure and versioned suite have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing confirmed failure | Reviewer | Defer the decision |
| Contradictory synthetic case | Data steward | Freeze the affected revision |
| Missing versioned suite | Evaluation owner | Reconcile before repeating |
| Unresolved exception | Release owner | Keep unresolved regression open |

### Cost and Performance Implications

Track confirmed incidents with reproducible sanitized cases and subsequent recurrence per eligible run. At eight review minutes each, 30 incidents consume four reviewer hours before replay costs. Measure time from confirmation to suite inclusion.

### Security and Governance Implications

Limit access to the versioned suite by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s synthetic case cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm a reviewer, a versioned oracle and lawful test material with the service owner.
- [ ] Reviewer can identify the authoritative confirmed failure.
- [ ] Data steward can reproduce the rejection case.
- [ ] Evaluation owner can reconcile the versioned suite after an interrupted run.
- [ ] Release owner has rehearsed the response — keep unresolved regression open.

### Architectural Verdict

Adopt Production Feedback Loop for recurring reviewed field failures once the team can demonstrate a reviewer, a versioned oracle and lawful test material. Revisit the choice if the release owner cannot resolve the exception path.

## 8. Related Patterns

EVA-007 samples production. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

EVA-007 · Continuous Evaluation (Chapter 100) and EVA-008 · Regression Evaluation (Chapter 101) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Use a ticket and a deterministic unit test for a local parser defect.

### Conflicting Patterns

Combining this design with OPS-002 · Trajectory Monitoring (Chapter 131) requires an explicit owner for the synthetic case. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Incident replay is the form illustrated here. Consider stratified sampling for silent failures when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the confirmed failure before applying OPS-006. Link the resulting versioned suite to the run evidence. Route an unresolved discrepancy to the release owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation.html)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/ops-006-production-feedback-loop/README.md)

---

[← Previous](134-ops-005-cost-attribution.md) · [Contents](../../README.md) · [Next →](136-ops-007-shadow-deployment.md)
