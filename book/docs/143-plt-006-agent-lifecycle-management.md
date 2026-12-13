---
id: plt-006-agent-lifecycle-management
title: "PLT-006 · Agent Lifecycle Management"
sidebar_label: "143 · Agent Lifecycle Management"
sidebar_position: 143
description: "Promote, pin and retire complete agent versions with rollback rules."
---

# Chapter 143 · PLT-006 · Agent Lifecycle Management

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | PLT-006 |
| Name | Agent Lifecycle Management |
| Alternative names | Pinned drain |
| Primary type | D · Editorial synthesis |
| Category | Enterprise Agent Platform Architecture |
| Secondary classifications | Reviewed state conversion |
| Technical lineage | Release management |
| Maturity | Proposed |
| Implementation complexity | High |
| Architecture layer | Platform |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Primarily outside the request path |
| Typical cost impact | Additional approved package processing and verification |

**A customer approves a proposal on Tuesday. By Wednesday the tool schema and prompt have changed. Which release should resume the run?**

## 2. Intent (The "Why")

Promote, pin and retire complete agent versions with rollback rules. A single generated answer cannot establish the state of the approved package or prove that the runtime applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — retire an incompatible tool contract.

### Real-World Scenario

The production alias now points at v3. A paused request was prepared by v2 and contains a field v3 interprets differently. Moving the alias back would affect every new request while doing nothing to restore an already transformed record.

### When to Use

Choose this pattern for long-lived work across upgrades. The strongest signal is a decision that changes when a change to the active run index occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for short single-version jobs. Missing evidence about the approved package is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish a release manifest and reliable reference accounting. Agree on who may change the active run index and how changes reach the retirement worker.

### Simpler Alternatives

Pin one immutable package manually for short-lived jobs. Use lifecycle management when active work can outlive a release or several artifacts must change together.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Release owner | approved package | Pin compatible target | Unreliable input |
| Runtime | active run index | Resume approved generation | Wrong branch |
| Retirement worker | dependency counts | Drain remaining references | Unverified disposition |
| Service owner | Exception record | Hold incompatible work | Unresolved case |

```mermaid
flowchart TD
  A["Release owner"] --> B["Pin compatible target"]
  B --> C{"Resume approved generation?"}
  C -->|Yes| D["Drain remaining references"]
  C -->|No| E["Hold incompatible work"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about active run index. The upper path belongs to the retirement worker. The exception path belongs to the service owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from approved package to dependency counts. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Release owner — pin compatible target.
2. Runtime — resume approved generation.
3. Retirement worker — drain remaining references.

Approve v3 for new work. An existing v2 request resumes on v2 while that package remains eligible. The retirement job observes one reference and keeps the v2 reader available until the run closes.

### Failure and Recovery Path

A rollback target cannot read state written by v3. Hold affected work and test a conversion on a copy. If the old release has been revoked, even a valid pin must wait for an approved recovery plan.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the service owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Separate reader retirement from traffic retirement.** New traffic can move to v3 today while the v2 state reader remains available for weeks. Keep an inventory of the last writer, minimum reader and migration path for each persisted format. An old reader may be needed for incident reconstruction after interactive use ends. Decide whether an offline reader is sufficient before leaving an old service running.

The retirement branch assumes a trusted, already fenced count of references. To produce it, close new admissions for the target version, observe queue watermarks, enumerate suspended work and check scheduled callbacks. Repeat the count after the longest allowed redelivery interval. If the system has an unbounded callback lifetime, introduce an explicit expiry or retain a translator. A successful rollback rehearsal must include a record written by the candidate, not just an empty target database.

**The design decision.** Include model configuration, prompt, tools, policy dependencies, state schema and evaluator revision in the package manifest. Count delayed messages, dead letters and scheduled callbacks before retirement. A zero count is meaningful only after preventing new references and waiting for in-flight writers.

A practical review starts with the approved package. Ask the release owner to identify the exact version available when the decision was made. Then ask the retirement worker to recover the corresponding dependency counts. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the runtime interface. Run it against the examples before connecting a live release owner.

### State Model

The caller supplies `event`, `pinned`, `target`, `approved`, `compatible`, `open_runs`. The function retains no state between calls. In a deployed version the retirement worker keeps the dependency counts under an operation-specific key.

### Input and Output Contracts

```json
{
  "event": "new",
  "pinned": null,
  "target": "v3",
  "approved": [
    "v2",
    "v3"
  ],
  "compatible": true,
  "open_runs": 1
}
```

The positional fixture follows the parameter order in the function. Its first result is `"v3"`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Report the recorded run version and the pending action. Do not reinterpret an old approval against a changed proposal.
```

### Control Logic

```pseudocode
read approved package from Release owner
Pin compatible target
Resume approved generation
if requirements hold: Drain remaining references
otherwise: Hold incompatible work
record dependency counts
```

### Reference Implementation

```python
def decide(event, pinned, target, approved, compatible, open_runs):
    if event == "retire":
        return "drain" if open_runs else "retire"
    if event == "resume":
        return pinned if pinned in approved else "hold"
    if event in ("new", "rollback") and target in approved and compatible:
        return target
    return "hold"
```

### Tool and Integration Contracts

The release owner supplies a versioned approved package. The runtime must reject an unknown revision before invoking the decision. Pass the resulting dependency counts by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Require current authorization on every effect regardless of release pin. Maintain immutable manifests, restrict alias mutation and preserve migration evidence separately from customer data.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"v3"` |
| 2 | event = `"resume"`, pinned = `"v2"` | `"v2"` |
| 3 | event = `"rollback"`, pinned = `"v3"`, target = `"v2"`, approved = `["v2"]`, compatible = `false`, open_runs = `0` | `"hold"` |
| 4 | event = `"retire"`, pinned = `"v2"`, approved = `["v3"]` | `"drain"` |
| 5 | event = `"resume"`, pinned = `"v2"`, approved = `["v3"]`, open_runs = `0` | `"hold"` |

Revoke v2 while leaving a paused v2 record. Verify it holds. Then simulate a compatible rollback for new work without rewriting that record.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for approved package with a recorded, authorized test double. Repeat the negative case at the actual runtime boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/plt-006-agent-lifecycle-management
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the runtime and service owner.

### Advantages

The team can explain how the active run index changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The approved package and dependency counts have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing approved package | Release owner | Defer the decision |
| Contradictory active run index | Runtime | Freeze the affected revision |
| Missing dependency counts | Retirement worker | Reconcile before repeating |
| Unresolved exception | Service owner | Hold incompatible work |

### Cost and Performance Implications

Measure resumes on the intended revision and age of the oldest open reference. If 60 runs drain at five per hour with no new arrivals, twelve hours is an ideal estimate. A single paused approval can extend that interval.

### Security and Governance Implications

Limit access to the dependency counts by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s active run index cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm a release manifest and reliable reference accounting with the service owner.
- [ ] Release owner can identify the authoritative approved package.
- [ ] Runtime can reproduce the rejection case.
- [ ] Retirement worker can reconcile the dependency counts after an interrupted run.
- [ ] Service owner has rehearsed the response — hold incompatible work.

### Architectural Verdict

Adopt Agent Lifecycle Management for long-lived work across upgrades once the team can demonstrate a release manifest and reliable reference accounting. Revisit the choice if the service owner cannot resolve the exception path.

## 8. Related Patterns

OPS-008 stages exposure. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

PLT-002 · Agent Registry (Chapter 139) and OPS-008 · Canary Deployment (Chapter 137) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Pin one immutable package manually for short-lived jobs.

### Conflicting Patterns

Combining this design with EXE-005 · Durable Execution (Chapter 083) requires an explicit owner for the active run index. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Pinned drain is the form illustrated here. Consider reviewed state conversion when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the approved package before applying PLT-006. Link the resulting dependency counts to the run evidence. Route an unresolved discrepancy to the service owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)
- [Persistence - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/durable-execution)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/plt-006-agent-lifecycle-management/README.md)

---

[← Previous](142-plt-005-control-plane-and-data-plane-separation.md) · [Contents](../../README.md) · [Next →](144-plt-007-federated-agent-architecture.md)
