---
id: ops-008-canary-deployment
title: "OPS-008 · Canary Deployment"
sidebar_label: "137 · Canary Deployment"
sidebar_position: 137
description: "Expose a small cohort and expand only while release criteria hold."
---

# Chapter 137 · OPS-008 · Canary Deployment

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | OPS-008 |
| Name | Canary Deployment |
| Alternative names | Cohort ramp |
| Primary type | A · Adaptation |
| Category | Observability and Production Operations |
| Secondary classifications | Regional waves with local baselines |
| Technical lineage | Progressive delivery |
| Maturity | Established |
| Implementation complexity | Medium |
| Architecture layer | Operations |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Primarily outside the request path |
| Typical cost impact | Additional stable cohort map processing and verification |

**A prompt revision fails on four cases in its first hundred. Should the next cohort see it?**

## 2. Intent (The "Why")

Expose a small cohort and expand only while release criteria hold. A single generated answer cannot establish the state of the stable cohort map or prove that the outcome owner applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — roll out a prompt revision.

### Real-World Scenario

The stable release failed on four of two hundred comparable cases. The candidate’s excess is two percentage points. A policy owner accepts equality at that boundary, applies an absolute five percent ceiling and reserves an immediate stop for a critical incident. The release decision depends on all three conditions.

### When to Use

Choose this pattern for reversible exposure under measured risk. The strongest signal is a decision that changes when a change to the matured counts occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for irreversible uncontained effects. Missing evidence about the stable cohort map is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish a stable comparator, mature outcomes and a tested fallback. Agree on who may change the matured counts and how changes reach the release controller.

### Simpler Alternatives

For an internal prototype use a manual release to a test account. Stage real traffic when a residual risk can only be observed in service and rollback has been rehearsed.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Router | stable cohort map | Pin eligible traffic | Unreliable input |
| Outcome owner | matured counts | Close matching windows | Wrong branch |
| Release controller | exposure decision | Compare both limits | Unverified disposition |
| Incident lead | Exception record | Route new work to stable | Unresolved case |

```mermaid
flowchart TD
  A["Router"] --> B["Pin eligible traffic"]
  B --> C{"Close matching windows?"}
  C -->|Yes| D["Compare both limits"]
  C -->|No| E["Route new work to stable"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about matured counts. The upper path belongs to the release controller. The exception path belongs to the incident lead. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from stable cohort map to exposure decision. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Router — pin eligible traffic.
2. Outcome owner — close matching windows.
3. Release controller — compare both limits.

Close the agreed observation window. Candidate failure is four percent and control failure is two percent. Both groups reach the illustrative 100-case floor. Advance one approved increment and start a fresh observation window.

### Failure and Recovery Path

One additional candidate failure raises excess to three percentage points. Restore stable routing for new work. Find open candidate runs by release pin and decide whether each can finish safely. Reconcile committed effects separately.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the incident lead with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Prepare the stop sequence before exposure.** Give the operator a list of affected release pins, an independently reachable routing control and a query for outstanding effects. Rehearse with a harmless test tenant. After closing admission, confirm that no fresh pin points to the candidate. Inspect queued work separately. A delayed callback can still arrive after the router reports zero candidate traffic.

The fixture takes aggregate counts. Build those counts from distinct eligible outcomes using the same maturity rule in both arms. Count an unresolved case according to a rule chosen before release. Silently excluding unresolved cases rewards a candidate that simply delays difficult decisions. If you inspect the same accumulating sample many times, involve the evaluation owner in choosing a sequential analysis plan. A deterministic operational stop and an inference about long-run quality answer different questions.

**The design decision.** Assign a stable unit such as tenant or conversation. Per-request randomization can switch a conversation between incompatible policies. If one tenant dominates the cohort, 100 requests can represent only one independent exposure. The sample floor in this exercise is an operating rule with no statistical confidence guarantee.

A practical review starts with the stable cohort map. Ask the router to identify the exact version available when the decision was made. Then ask the release controller to recover the corresponding exposure decision. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the outcome owner interface. Run it against the examples before connecting a live router.

### State Model

The caller supplies `n`, `bad`, `control_n`, `control_bad`, `breach`, `closed`. The function retains no state between calls. In a deployed version the release controller keeps the exposure decision under an operation-specific key.

### Input and Output Contracts

```json
{
  "n": 100,
  "bad": 4,
  "control_n": 200,
  "control_bad": 4,
  "breach": false,
  "closed": true
}
```

The positional fixture follows the parameter order in the function. Its first result is `"advance one step"`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Report the cohort identifier and observed outcome. Do not change routing or recommend promotion from a partial window.
```

### Control Logic

```pseudocode
read stable cohort map from Router
Pin eligible traffic
Close matching windows
if requirements hold: Compare both limits
otherwise: Route new work to stable
record exposure decision
```

### Reference Implementation

```python
def decide(n, bad, control_n, control_bad, breach, closed):
    if breach:
        return "stop"
    if not (0 <= bad <= n and 0 <= control_bad <= control_n):
        return "invalid counts"
    if not closed or min(n, control_n) < 100:
        return "hold"
    delta = bad * control_n - control_bad * n
    if bad * 100 > 5 * n or 100 * delta > 2 * n * control_n:
        return "rollback"
    return "advance one step"
```

### Tool and Integration Contracts

The router supplies a versioned stable cohort map. The outcome owner must reject an unknown revision before invoking the decision. Pass the resulting exposure decision by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Keep cohort assignment separate from model output. Restrict changes to release operators and preserve the policy revision active when the window opened.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"advance one step"` |
| 2 | bad = `5` | `"rollback"` |
| 3 | n = `9`, bad = `0`, breach = `true`, closed = `false` | `"stop"` |
| 4 | n = `99`, bad = `0`, control_bad = `0` | `"hold"` |
| 5 | bad = `6`, control_n = `100`, control_bad = `6` | `"rollback"` |

Give both arms six failures per hundred. Relative excess disappears while absolute failure still breaches the ceiling. Now inject a critical event before the floor is reached.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for stable cohort map with a recorded, authorized test double. Repeat the negative case at the actual outcome owner boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/ops-008-canary-deployment
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the outcome owner and incident lead.

### Advantages

The team can explain how the matured counts changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The stable cohort map and exposure decision have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing stable cohort map | Router | Defer the decision |
| Contradictory matured counts | Outcome owner | Freeze the affected revision |
| Missing exposure decision | Release controller | Reconcile before repeating |
| Unresolved exception | Incident lead | Route new work to stable |

### Cost and Performance Implications

Measure excess failures, absolute failures and delayed outcomes by cohort. At 10,000 daily eligible runs, a one percent stage yields 100 observations per day before exclusions. A seven-day reopening period delays a defensible decision.

### Security and Governance Implications

Limit access to the exposure decision by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s matured counts cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm a stable comparator, mature outcomes and a tested fallback with the service owner.
- [ ] Router can identify the authoritative stable cohort map.
- [ ] Outcome owner can reproduce the rejection case.
- [ ] Release controller can reconcile the exposure decision after an interrupted run.
- [ ] Incident lead has rehearsed the response — route new work to stable.

### Architectural Verdict

Adopt Canary Deployment for reversible exposure under measured risk once the team can demonstrate a stable comparator, mature outcomes and a tested fallback. Revisit the choice if the incident lead cannot resolve the exception path.

## 8. Related Patterns

HUM-005 changes authority. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

OPS-007 · Shadow Deployment (Chapter 136) and PLT-006 · Agent Lifecycle Management (Chapter 143) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

For an internal prototype use a manual release to a test account.

### Conflicting Patterns

Combining this design with EVA-009 · Outcome-Based Evaluation (Chapter 102) requires an explicit owner for the matured counts. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Cohort ramp is the form illustrated here. Consider regional waves with local baselines when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the stable cohort map before applying OPS-008. Link the resulting exposure decision to the run evidence. Route an unresolved discrepancy to the incident lead before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)
- [Shadow tests - Amazon SageMaker AI](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/ops-008-canary-deployment/README.md)

---

[← Previous](136-ops-007-shadow-deployment.md) · [Contents](../../README.md) · [Next →](138-plt-001-enterprise-agent-gateway.md)
