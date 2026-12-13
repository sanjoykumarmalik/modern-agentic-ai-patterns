---
id: plt-001-enterprise-agent-gateway
title: "PLT-001 · Enterprise Agent Gateway"
sidebar_label: "138 · Enterprise Agent Gateway"
sidebar_position: 138
description: "Admit and route run requests through a shared policy boundary."
---

# Chapter 138 · PLT-001 · Enterprise Agent Gateway

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | PLT-001 |
| Name | Enterprise Agent Gateway |
| Alternative names | Central admission |
| Primary type | A · Adaptation |
| Category | Enterprise Agent Platform Architecture |
| Secondary classifications | Regional gateways with partitioned intent ownership |
| Technical lineage | API gateway |
| Maturity | Practiced |
| Implementation complexity | High |
| Architecture layer | Platform |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Additional synchronous checks |
| Typical cost impact | Additional verified tenant processing and verification |

**A client loses the admission response and retries while the last worker is busy. Should the gateway refuse the second request?**

## 2. Intent (The "Why")

Admit and route run requests through a shared policy boundary. A single generated answer cannot establish the state of the verified tenant or prove that the gateway applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — unify access to internal agents.

### Real-World Scenario

Two portals submit returns to one agent fleet. Each portal once implemented its own quota and routing logic. On a release day the first request lands on revision seven. The retry would land on eight. A stable admission record lets the second portal recover the first run.

### When to Use

Choose this pattern for multiple entry channels. The strongest signal is a decision that changes when a change to the scoped intent index occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for one in-process caller. Missing evidence about the verified tenant is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish authenticated scope and an atomic admission store. Agree on who may change the scoped intent index and how changes reach the runtime.

### Simpler Alternatives

Keep one local middleware check for a single entry point. Adopt a gateway when multiple channels need the same admission rules and run identity.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Identity service | verified tenant | Establish caller scope | Unreliable input |
| Gateway | scoped intent index | Resolve prior admission | Wrong branch |
| Runtime | pinned run record | Consume reservation once | Unverified disposition |
| Platform operator | Exception record | Reconcile pending admission | Unresolved case |

```mermaid
flowchart TD
  A["Identity service"] --> B["Establish caller scope"]
  B --> C{"Resolve prior admission?"}
  C -->|Yes| D["Consume reservation once"]
  C -->|No| E["Reconcile pending admission"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about scoped intent index. The upper path belongs to the runtime. The exception path belongs to the platform operator. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from verified tenant to pinned run record. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Identity service — establish caller scope.
2. Gateway — resolve prior admission.
3. Runtime — consume reservation once.

A verified tenant submits a read under key k with fingerprint p. The approved route resolves to r7. Reserve capacity and store the pin together. After a lost reply the same tenant repeats k and p. Return the original handle even if fresh capacity is zero.

### Failure and Recovery Path

The same key appears with fingerprint q. Refuse the collision without starting work. If the record is pending after a crash, reconcile it with the runtime before permitting any new reservation.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the platform operator with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Test the crash between acceptance and launch.** Have two channels submit the same request concurrently. Pause one worker just after the reservation becomes durable. The second must find a pending record, return its reference and avoid consuming another unit. Restart the first worker. A delivery worker may publish the launch message twice, so the runtime must also recognize the same run identity. Count admissions, launch deliveries and distinct running instances separately.

In the lab, the prior record is already scoped and the preferred revision is a simple string. There is no concurrency control in a dictionary lookup. A deployed admission service needs a conditional insert on the scoped key and an atomic quota update or a recoverable reservation protocol. If a worker holds capacity after a crash, expire the lease only after checking whether the runtime accepted the work.

**The design decision.** Scope the intent index by tenant, actor and operation. Compute the fingerprint over canonical business input on the server. A route must remain authorized on resume even when its preferred revision changes. Separate permission to inspect an existing run from permission to create a new one.

A practical review starts with the verified tenant. Ask the identity service to identify the exact version available when the decision was made. Then ask the runtime to recover the corresponding pinned run record. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the gateway interface. Run it against the examples before connecting a live identity service.

### State Model

The caller supplies `identity`, `requested`, `routes`, `remaining`, `seen`. The function retains no state between calls. In a deployed version the runtime keeps the pinned run record under an operation-specific key.

### Input and Output Contracts

```json
{
  "identity": "A",
  "requested": [
    "A",
    "read",
    "k",
    "p"
  ],
  "routes": {
    "read": "r7"
  },
  "remaining": 1,
  "seen": {}
}
```

The positional fixture follows the parameter order in the function. Its first result is `"pin r7"`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Supply the requested operation and typed business arguments. Leave tenant selection, version pins and budget reservations to the gateway.
```

### Control Logic

```pseudocode
read verified tenant from Identity service
Establish caller scope
Resolve prior admission
if requirements hold: Consume reservation once
otherwise: Reconcile pending admission
record pinned run record
```

### Reference Implementation

```python
def decide(identity, requested, routes, remaining, seen):
    tenant, operation, key, fingerprint = requested
    if identity != tenant or operation not in routes:
        return "deny"
    if key in seen:
        return "resume" if seen[key] == fingerprint else "conflict"
    if remaining < 1:
        return "busy"
    return "pin " + routes[operation]
```

### Tool and Integration Contracts

The identity service supplies a versioned verified tenant. The gateway must reject an unknown revision before invoking the decision. Pass the resulting pinned run record by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Use verified identity and a tenant-specific route map. Reserve and enqueue via a transactional record and durable outbox. Recheck tool permissions independently at execution.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"pin r7"` |
| 2 | identity = `"B"` | `"deny"` |
| 3 | remaining = `0`, seen = `{"k":"p"}` | `"resume"` |
| 4 | requested = `["A","read","k","q"]`, seen = `{"k":"p"}` | `"conflict"` |
| 5 | remaining = `0` | `"busy"` |

Set capacity to zero and compare a matching replay with a fresh intent. Repeat under another tenant. No prior handle may be disclosed across the boundary.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for verified tenant with a recorded, authorized test double. Repeat the negative case at the actual gateway boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/plt-001-enterprise-agent-gateway
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the gateway and platform operator.

### Advantages

The team can explain how the scoped intent index changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The verified tenant and pinned run record have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing verified tenant | Identity service | Defer the decision |
| Contradictory scoped intent index | Gateway | Freeze the affected revision |
| Missing pinned run record | Runtime | Reconcile before repeating |
| Unresolved exception | Platform operator | Reconcile pending admission |

### Cost and Performance Implications

Track distinct started runs per accepted intent and admission p95. At 500 arrivals per second, two checks each create 1,000 checks per second. Include denied traffic when sizing the gateway.

### Security and Governance Implications

Limit access to the pinned run record by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s scoped intent index cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm authenticated scope and an atomic admission store with the service owner.
- [ ] Identity service can identify the authoritative verified tenant.
- [ ] Gateway can reproduce the rejection case.
- [ ] Runtime can reconcile the pinned run record after an interrupted run.
- [ ] Platform operator has rehearsed the response — reconcile pending admission.

### Architectural Verdict

Adopt Enterprise Agent Gateway for multiple entry channels once the team can demonstrate authenticated scope and an atomic admission store. Revisit the choice if the platform operator cannot resolve the exception path.

## 8. Related Patterns

TOL-005 mediates individual calls. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

TOL-005 · Tool Execution Gateway (Chapter 048) and SEC-002 · Identity Propagation (Chapter 114) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Keep one local middleware check for a single entry point.

### Conflicting Patterns

Combining this design with PLT-002 · Agent Registry (Chapter 139) requires an explicit owner for the scoped intent index. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Central admission is the form illustrated here. Consider regional gateways with partitioned intent ownership when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the verified tenant before applying PLT-001. Link the resulting pinned run record to the run evidence. Route an unresolved discrepancy to the platform operator before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Overview - Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [Making retries safe with idempotent APIs – AWS Builder Center](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/plt-001-enterprise-agent-gateway/README.md)

---

[← Previous](137-ops-008-canary-deployment.md) · [Contents](../../README.md) · [Next →](139-plt-002-agent-registry.md)
