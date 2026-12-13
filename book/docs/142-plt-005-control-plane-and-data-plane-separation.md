---
id: plt-005-control-plane-and-data-plane-separation
title: "PLT-005 · Control Plane and Data Plane Separation"
sidebar_label: "142 · Control Plane and Data Plane Separation"
sidebar_position: 142
description: "Distribute versioned operating policy independently of request processing."
---

# Chapter 142 · PLT-005 · Control Plane and Data Plane Separation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | PLT-005 |
| Name | Control Plane and Data Plane Separation |
| Alternative names | Leased snapshot |
| Primary type | A · Adaptation |
| Category | Enterprise Agent Platform Architecture |
| Secondary classifications | Fresh online decision for sensitive effects |
| Technical lineage | Distributed control planes |
| Maturity | Practiced |
| Implementation complexity | High |
| Architecture layer | Platform |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Primarily outside the request path |
| Typical cost impact | Additional approved revision processing and verification |

**A policy publisher is unreachable. Can an active worker finish the next read under its last verified revision?**

## 2. Intent (The "Why")

Distribute versioned operating policy independently of request processing. A single generated answer cannot establish the state of the approved revision or prove that the distributor applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — keep runs isolated from administrative changes.

### Real-World Scenario

A fleet has revision eight installed. Revision nine arrives without its tool restrictions. Applying the routing half immediately could direct work to an agent governed by yesterday’s permissions. Waiting indefinitely on the publisher can halt every request.

### When to Use

Choose this pattern for independently deployed worker fleets. The strongest signal is a decision that changes when a change to the verified candidate occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for one locally configured process. Missing evidence about the approved revision is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish verified snapshots, bounded time uncertainty and a revocation path. Agree on who may change the verified candidate and how changes reach the worker.

### Simpler Alternatives

Use a single configuration transaction for a small service. Separate distribution when many workers must keep serving during bounded administrative outages.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Administrator | approved revision | Publish complete snapshot | Unreliable input |
| Distributor | verified candidate | Check completeness and sequence | Wrong branch |
| Worker | active local pin | Enforce expiry and floor | Unverified disposition |
| Operations owner | Exception record | Stop affected operations | Unresolved case |

```mermaid
flowchart TD
  A["Administrator"] --> B["Publish complete snapshot"]
  B --> C{"Check completeness and sequence?"}
  C -->|Yes| D["Enforce expiry and floor"]
  C -->|No| E["Stop affected operations"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about verified candidate. The upper path belongs to the worker. The exception path belongs to the operations owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from approved revision to active local pin. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Administrator — publish complete snapshot.
2. Distributor — check completeness and sequence.
3. Worker — enforce expiry and floor.

Revision eight is valid until tick twenty. At tick nineteen a complete verified nine arrives with expiry thirty. Install it atomically and bind the next decision to nine. The publisher need not participate in the read.

### Failure and Recovery Path

An incomplete nine arrives at nineteen. Keep eight only while permitted. At twenty the worker holds unless a valid replacement exists. An independent revocation signal takes precedence even if nine is available.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the operations owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Run a partition drill.** Disconnect one worker from the publisher, issue a newer generation and send a read to both the disconnected worker and a healthy peer. Record which revisions answer and when the disconnected worker stops. Reconnect it with an older snapshot queued ahead of the correct one. Confirm that the revision never moves backward and that a partial package never becomes visible.

The local function receives one decision time and a trusted active revision. A real worker needs a safe way to estimate expiry after a restart. If the clock cannot be trusted, hold the affected operation until time or a fresh lease is available. Measure convergence separately from availability. Reporting that all healthy workers updated quickly hides the one partitioned worker whose stale grant may matter most. Keep missing acknowledgements in the denominator.

**The design decision.** Define how a disconnected worker learns the minimum safe revision. A cached floor cannot prove that no emergency occurred. For sensitive actions require a fresh revocation check or a short lease with an explicit maximum exposure. Roll back content by issuing a higher revision carrying approved prior rules.

A practical review starts with the approved revision. Ask the administrator to identify the exact version available when the decision was made. Then ask the worker to recover the corresponding active local pin. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the distributor interface. Run it against the examples before connecting a live administrator.

### State Model

The caller supplies `active`, `proposed`, `now`, `minimum`, `revoked`. The function retains no state between calls. In a deployed version the worker keeps the active local pin under an operation-specific key.

### Input and Output Contracts

```json
{
  "active": [
    8,
    20
  ],
  "proposed": [
    9,
    30,
    true,
    true
  ],
  "now": 19,
  "minimum": 8,
  "revoked": false
}
```

The positional fixture follows the parameter order in the function. Its first result is `9`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Report that the operation is paused when policy is unavailable. Never request a weaker policy revision to finish a task.
```

### Control Logic

```pseudocode
read approved revision from Administrator
Publish complete snapshot
Check completeness and sequence
if requirements hold: Enforce expiry and floor
otherwise: Stop affected operations
record active local pin
```

### Reference Implementation

```python
def decide(active, proposed, now, minimum, revoked):
    if revoked:
        return "stop"
    revision, until = active
    if proposed:
        seq, expiry, verified, complete = proposed
        if verified and complete and seq > revision and expiry > now:
            revision, until = seq, expiry
    if revision < minimum or until <= now:
        return "hold"
    return revision
```

### Tool and Integration Contracts

The administrator supplies a versioned approved revision. The distributor must reject an unknown revision before invoking the decision. Pass the resulting active local pin by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Verify signatures, target environment, time bounds and the complete dependency set before activation. Persist the highest trusted generation across restarts and isolate administrative credentials.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `9` |
| 2 | proposed = `[9,30,true,false]` | `8` |
| 3 | proposed = `[7,40,true,true]`, now = `20` | `"hold"` |
| 4 | proposed = `null`, now = `10`, minimum = `9` | `"hold"` |
| 5 | revoked = `true` | `"stop"` |

Keep the proposed revision incomplete and move time from nineteen to twenty. Next raise the minimum to nine at tick ten. Both paths must hold for different reasons.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for approved revision with a recorded, authorized test double. Repeat the negative case at the actual distributor boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/plt-005-control-plane-and-data-plane-separation
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the distributor and operations owner.

### Advantages

The team can explain how the verified candidate changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The approved revision and active local pin have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing approved revision | Administrator | Defer the decision |
| Contradictory verified candidate | Distributor | Freeze the affected revision |
| Missing active local pin | Worker | Reconcile before repeating |
| Unresolved exception | Operations owner | Stop affected operations |

### Cost and Performance Implications

Measure time from publication to the last worker acknowledgement and count decisions on expired state. A 30-second lease with a five-second uncertainty allowance leaves at most 25 seconds of usable local time under the illustrative early-expiry rule.

### Security and Governance Implications

Limit access to the active local pin by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s verified candidate cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm verified snapshots, bounded time uncertainty and a revocation path with the service owner.
- [ ] Administrator can identify the authoritative approved revision.
- [ ] Distributor can reproduce the rejection case.
- [ ] Worker can reconcile the active local pin after an interrupted run.
- [ ] Operations owner has rehearsed the response — stop affected operations.

### Architectural Verdict

Adopt Control Plane and Data Plane Separation for independently deployed worker fleets once the team can demonstrate verified snapshots, bounded time uncertainty and a revocation path. Revisit the choice if the operations owner cannot resolve the exception path.

## 8. Related Patterns

PLT-006 governs promotion. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

PLT-006 · Agent Lifecycle Management (Chapter 143) and SEC-009 · Emergency Stop (Chapter 121) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Use a single configuration transaction for a small service.

### Conflicting Patterns

Combining this design with SEC-001 · Policy-Enforced Execution (Chapter 113) requires an explicit owner for the verified candidate. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Leased snapshot is the form illustrated here. Consider fresh online decision for sensitive effects when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the approved revision before applying PLT-005. Link the resulting active local pin to the run evidence. Route an unresolved discrepancy to the operations owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Overview - Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/plt-005-control-plane-and-data-plane-separation/README.md)

---

[← Previous](141-plt-004-enterprise-context-layer.md) · [Contents](../../README.md) · [Next →](143-plt-006-agent-lifecycle-management.md)
