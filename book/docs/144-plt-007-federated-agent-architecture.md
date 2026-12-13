---
id: plt-007-federated-agent-architecture
title: "PLT-007 · Federated Agent Architecture"
sidebar_label: "144 · Federated Agent Architecture"
sidebar_position: 144
description: "Allow domain-owned agents to cooperate under shared contracts and local policy."
---

# Chapter 144 · PLT-007 · Federated Agent Architecture

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | PLT-007 |
| Name | Federated Agent Architecture |
| Alternative names | Bilateral delegation |
| Primary type | D · Editorial synthesis |
| Category | Enterprise Agent Platform Architecture |
| Secondary classifications | Brokered exchange with local refusal |
| Technical lineage | Domain federation |
| Maturity | Proposed |
| Implementation complexity | High |
| Architecture layer | Platform |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Additional synchronous checks |
| Typical cost impact | Additional delegated scope processing and verification |

**Sales needs a stock answer. The warehouse accepts read requests but refuses the sales agent’s authority to reserve inventory.**

## 2. Intent (The "Why")

Allow domain-owned agents to cooperate under shared contracts and local policy. A single generated answer cannot establish the state of the delegated scope or prove that the receiving gateway applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — coordinate independently governed business units.

### Real-World Scenario

Two domains operate under different service owners. Sales can negotiate a delivery date. Inventory alone controls reservations. A central planner that forwards its entire permission set would erase the boundary the warehouse team is responsible for enforcing.

### When to Use

Choose this pattern for independent decision authorities. The strongest signal is a decision that changes when a change to the local contract occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for a fixed service integration. Missing evidence about the delegated scope is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish a common envelope, local policy and bounded delegation. Agree on who may change the local contract and how changes reach the domain worker.

### Simpler Alternatives

Prefer a typed service call when the remote task is a fixed lookup. Federate when the receiving domain must choose its own method and retain independent refusal rights.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Origin domain | delegated scope | Send bounded request | Unreliable input |
| Receiving gateway | local contract | Intersect authority | Wrong branch |
| Domain worker | owned result | Return limited decision | Unverified disposition |
| Origin owner | Exception record | Resolve declined handoff | Unresolved case |

```mermaid
flowchart TD
  A["Origin domain"] --> B["Send bounded request"]
  B --> C{"Intersect authority?"}
  C -->|Yes| D["Return limited decision"]
  C -->|No| E["Resolve declined handoff"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about local contract. The upper path belongs to the domain worker. The exception path belongs to the origin owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from delegated scope to owned result. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Origin domain — send bounded request.
2. Receiving gateway — intersect authority.
3. Domain worker — return limited decision.

Sales offers read and write. Inventory allows read. The required operation is read, so the receiver accepts only that capability and consumes one of two hops. Sales retains ownership of the customer response.

### Failure and Recovery Path

Inventory asks sales to perform the same unresolved task. Detect the repeated domain before dispatch and return a bounded decline. If a required capability falls outside the intersection, stop without partially fulfilling the request.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the origin owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Make refusal part of the contract.** Inventory can return available, unavailable, unable to determine or declined. A declined request says nothing about stock. Sales must not translate that result into an out-of-stock message. Retain a domain receipt, the requested capability and a permitted reason category. When a second domain must participate, give it a fresh audience-specific grant within the original scope.

The teaching function takes an intersection of capability names. A real grant must also bind resource, tenant, caller, purpose, time and allowed onward delegation. Two grants that both say read can still refer to different warehouses. Test a request with a valid capability name and the wrong warehouse identifier. The receiving gateway must reject it before starting a worker. If the sender cannot distinguish refusal from a timeout, repair the protocol before adding retries.

**The design decision.** A path check limits cycles within one branch. It does not bound a tree of distinct requests. Reserve a shared call allowance before fan-out and bind each delegation to an audience, expiry, purpose and parent request. The receiving domain still evaluates its own current policy.

A practical review starts with the delegated scope. Ask the origin domain to identify the exact version available when the decision was made. Then ask the domain worker to recover the corresponding owned result. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the receiving gateway interface. Run it against the examples before connecting a live origin domain.

### State Model

The caller supplies `path`, `target`, `delegated`, `local`, `required`, `hops`. The function retains no state between calls. In a deployed version the domain worker keeps the owned result under an operation-specific key.

### Input and Output Contracts

```json
{
  "path": [
    "sales"
  ],
  "target": "stock",
  "delegated": [
    "read",
    "write"
  ],
  "local": [
    "read"
  ],
  "required": [
    "read"
  ],
  "hops": 2
}
```

The positional fixture follows the parameter order in the function. Its first result is `["stock", ["read"], 1]`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Request only the capability required by this case. Treat a domain refusal as final for that route and return control to the origin.
```

### Control Logic

```pseudocode
read delegated scope from Origin domain
Send bounded request
Intersect authority
if requirements hold: Return limited decision
otherwise: Resolve declined handoff
record owned result
```

### Reference Implementation

```python
def decide(path, target, delegated, local, required, hops):
    if target in path or hops <= 0:
        return "stop delegation"
    scope = set(delegated) & set(local)
    if not required or not set(required) <= scope:
        return "decline"
    return [target, sorted(set(required)), hops - 1]
```

### Tool and Integration Contracts

The origin domain supplies a versioned delegated scope. The receiving gateway must reject an unknown revision before invoking the decision. Pass the resulting owned result by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Authenticate both domains, verify tenant continuity and prevent onward delegation outside the original grant. Keep domain-local evidence under its owner and expose only a receipt reference.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["stock",["read"],1]` |
| 2 | delegated = `["write"]` | `"decline"` |
| 3 | path = `["sales","stock"]`, target = `"sales"`, delegated = `["read"]` | `"stop delegation"` |
| 4 | delegated = `["read"]`, hops = `0` | `"stop delegation"` |

Ask for write while sales offers it and the local policy grants read. Then allow read but put the target in the path. Observe how authority and termination differ.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for delegated scope with a recorded, authorized test double. Repeat the negative case at the actual receiving gateway boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/plt-007-federated-agent-architecture
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the receiving gateway and origin owner.

### Advantages

The team can explain how the local contract changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The delegated scope and owned result have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing delegated scope | Origin domain | Defer the decision |
| Contradictory local contract | Receiving gateway | Freeze the affected revision |
| Missing owned result | Domain worker | Reconcile before repeating |
| Unresolved exception | Origin owner | Resolve declined handoff |

### Cost and Performance Implications

Count accepted domain results per eligible request, declines by reason and calls per root. Three children each creating three grandchildren produce twelve downstream calls. A two-hop limit alone permits all twelve.

### Security and Governance Implications

Limit access to the owned result by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s local contract cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm a common envelope, local policy and bounded delegation with the service owner.
- [ ] Origin domain can identify the authoritative delegated scope.
- [ ] Receiving gateway can reproduce the rejection case.
- [ ] Domain worker can reconcile the owned result after an interrupted run.
- [ ] Origin owner has rehearsed the response — resolve declined handoff.

### Architectural Verdict

Adopt Federated Agent Architecture for independent decision authorities once the team can demonstrate a common envelope, local policy and bounded delegation. Revisit the choice if the origin owner cannot resolve the exception path.

## 8. Related Patterns

MAC-003 assumes nested authority. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

MAC-003 · Hierarchical Agent Teams (Chapter 073) and SEC-003 · Delegated Authorization (Chapter 115) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Prefer a typed service call when the remote task is a fixed lookup.

### Conflicting Patterns

Combining this design with PLT-002 · Agent Registry (Chapter 139) requires an explicit owner for the local contract. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Bilateral delegation is the form illustrated here. Consider brokered exchange with local refusal when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the delegated scope before applying PLT-007. Link the resulting owned result to the run evidence. Route an unresolved discrepancy to the origin owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Overview - Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [Use multi-agent collaboration with Amazon Bedrock Agents - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/plt-007-federated-agent-architecture/README.md)

---

[← Previous](143-plt-006-agent-lifecycle-management.md) · [Contents](../../README.md) · [Next →](145-from-customer-symptoms-to-pattern-candidates.md)
