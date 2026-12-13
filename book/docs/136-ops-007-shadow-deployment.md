---
id: ops-007-shadow-deployment
title: "OPS-007 · Shadow Deployment"
sidebar_label: "136 · Shadow Deployment"
sidebar_position: 136
description: "Mirror permitted inputs to a side-effect-free candidate."
---

# Chapter 136 · OPS-007 · Shadow Deployment

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | OPS-007 |
| Name | Shadow Deployment |
| Alternative names | Live paired replay |
| Primary type | A · Adaptation |
| Category | Observability and Production Operations |
| Secondary classifications | Delayed replay of permitted snapshots |
| Technical lineage | Traffic mirroring |
| Maturity | Established |
| Implementation complexity | High |
| Architecture layer | Operations |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Primarily outside the request path |
| Typical cost impact | Additional eligible sample processing and verification |

**A candidate planner produces excellent drafts. Can it be evaluated against live demand without sending a second message?**

## 2. Intent (The "Why")

Mirror permitted inputs to a side-effect-free candidate. A single generated answer cannot establish the state of the eligible sample or prove that the mirror worker applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — compare a new planner offline from user decisions.

### Real-World Scenario

The existing service owns customer replies. A new planner adds a stock lookup before drafting. A replay against today’s inventory would make yesterday’s plan look incorrect. Capture the permitted observation at the same decision point and give the candidate a fixture with the same effective time.

### When to Use

Choose this pattern for representative paired comparisons. The strongest signal is a decision that changes when a change to the fixture snapshot occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for unapproved copying or unisolated execution. Missing evidence about the eligible sample is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish an independent worker and a frozen observation. Agree on who may change the fixture snapshot and how changes reach the comparator.

### Simpler Alternatives

Use an offline fixture set while production inputs cannot be mirrored. Mirror only when changing input distributions make historical examples inadequate.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Traffic owner | eligible sample | Check reuse permission | Unreliable input |
| Mirror worker | fixture snapshot | Run without live capabilities | Wrong branch |
| Comparator | paired plans | Classify differences | Unverified disposition |
| Release owner | Exception record | Disable mirror immediately | Unresolved case |

```mermaid
flowchart TD
  A["Traffic owner"] --> B["Check reuse permission"]
  B --> C{"Run without live capabilities?"}
  C -->|Yes| D["Classify differences"]
  C -->|No| E["Disable mirror immediately"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about fixture snapshot. The upper path belongs to the comparator. The exception path belongs to the release owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from eligible sample to paired plans. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Traffic owner — check reuse permission.
2. Mirror worker — run without live capabilities.
3. Comparator — classify differences.

The primary drafts from supplied context. The candidate requests one fixture read and drafts. Both fit the two-step limit. Record a paired difference for review. The original service alone returns a response.

### Failure and Recovery Path

A candidate requests send. Deny the action at the adapter and isolate the worker if it attempts an external connection. Confirm the live sender ledger contains no shadow receipt. Remove the mirror feed until the environment owner demonstrates containment.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the release owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Define the unit of comparison before sampling.** One pair consists of an eligible input, an observation snapshot, the primary decision and a candidate decision or terminal failure. For 1,000 eligible mirrors, imagine 950 completed pairs and 19 differences. The difference rate among completed pairs is two percent. If all 50 missing candidates would have differed, the proportion across the sample could reach 6.9 percent. Count missing pairs before interpreting agreement.

Review the direction of each difference. A candidate that refuses an unauthorized request where the primary would proceed may represent an improvement. A candidate that matches an incorrect primary is still incorrect. Have reviewers label a sample of agreements as well as differences. The exercise checks proposed steps against a small allowlist. It cannot establish process isolation, block a network write or evaluate the factual quality of the draft.

**The design decision.** Filter before copying. Even an unused queue is a new data destination. A stubbed sender must return a clearly synthetic acknowledgement so downstream decisions cannot be mistaken for real commitments. Measure primary queue delay during the experiment because shared capacity can still affect customers.

A practical review starts with the eligible sample. Ask the traffic owner to identify the exact version available when the decision was made. Then ask the comparator to recover the corresponding paired plans. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the mirror worker interface. Run it against the examples before connecting a live traffic owner.

### State Model

The caller supplies `permitted`, `isolated`, `limit`, `plan`, `baseline`. The function retains no state between calls. In a deployed version the comparator keeps the paired plans under an operation-specific key.

### Input and Output Contracts

```json
{
  "permitted": true,
  "isolated": true,
  "limit": 2,
  "plan": [
    "fixture_read",
    "draft"
  ],
  "baseline": [
    "draft"
  ]
}
```

The positional fixture follows the parameter order in the function. Its first result is `"review difference"`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Draft a plan using only the supplied observation. Mark any requested external action as a proposal for offline review.
```

### Control Logic

```pseudocode
read eligible sample from Traffic owner
Check reuse permission
Run without live capabilities
if requirements hold: Classify differences
otherwise: Disable mirror immediately
record paired plans
```

### Reference Implementation

```python
def decide(permitted, isolated, limit, plan, baseline):
    if not (permitted and isolated):
        return "skip"
    if len(plan) > limit:
        return "over budget"
    if any(step not in ("fixture_read", "draft") for step in plan):
        return "blocked effect"
    return "same" if plan == baseline else "review difference"
```

### Tool and Integration Contracts

The traffic owner supplies a versioned eligible sample. The mirror worker must reject an unknown revision before invoking the decision. Pass the resulting paired plans by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Remove live credentials, writable shared caches and external egress. Obtain scope approval before copying. Keep candidate artifacts out of production memory and billing systems.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"review difference"` |
| 2 | plan = `["send"]`, baseline = `["send"]` | `"blocked effect"` |
| 3 | isolated = `false`, plan = `["draft"]`, baseline = `[]` | `"skip"` |
| 4 | limit = `1`, plan = `["draft","draft"]`, baseline = `[]` | `"over budget"` |
| 5 | limit = `1`, plan = `["draft"]` | `"same"` |

Insert a send into both plans. Equal plans still trigger the effect check. Next disable isolation and verify that the harness skips execution entirely.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for eligible sample with a recorded, authorized test double. Repeat the negative case at the actual mirror worker boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/ops-007-shadow-deployment
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the mirror worker and release owner.

### Advantages

The team can explain how the fixture snapshot changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The eligible sample and paired plans have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing eligible sample | Traffic owner | Defer the decision |
| Contradictory fixture snapshot | Mirror worker | Freeze the affected revision |
| Missing paired plans | Comparator | Reconcile before repeating |
| Unresolved exception | Release owner | Disable mirror immediately |

### Cost and Performance Implications

At 2% of 50,000 eligible requests, the candidate sees 1,000 requests. At 0.4 cents each this adds four dollars plus storage. Report paired coverage, blocked effects and primary p95 delay alongside quality.

### Security and Governance Implications

Limit access to the paired plans by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s fixture snapshot cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm an independent worker and a frozen observation with the service owner.
- [ ] Traffic owner can identify the authoritative eligible sample.
- [ ] Mirror worker can reproduce the rejection case.
- [ ] Comparator can reconcile the paired plans after an interrupted run.
- [ ] Release owner has rehearsed the response — disable mirror immediately.

### Architectural Verdict

Adopt Shadow Deployment for representative paired comparisons once the team can demonstrate an independent worker and a frozen observation. Revisit the choice if the release owner cannot resolve the exception path.

## 8. Related Patterns

OPS-008 serves real traffic. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

OPS-008 · Canary Deployment (Chapter 137) and TOL-008 · Sandboxed Tool Execution (Chapter 051) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Use an offline fixture set while production inputs cannot be mirrored.

### Conflicting Patterns

Combining this design with EVA-007 · Continuous Evaluation (Chapter 100) requires an explicit owner for the fixture snapshot. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Live paired replay is the form illustrated here. Consider delayed replay of permitted snapshots when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the eligible sample before applying OPS-007. Link the resulting paired plans to the run evidence. Route an unresolved discrepancy to the release owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Shadow tests - Amazon SageMaker AI](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html)
- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/ops-007-shadow-deployment/README.md)

---

[← Previous](135-ops-006-production-feedback-loop.md) · [Contents](../../README.md) · [Next →](137-ops-008-canary-deployment.md)
