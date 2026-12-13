---
id: plt-004-enterprise-context-layer
title: "PLT-004 · Enterprise Context Layer"
sidebar_label: "141 · Enterprise Context Layer"
sidebar_position: 141
description: "Provide permission-aware context assembly through shared interfaces."
---

# Chapter 141 · PLT-004 · Enterprise Context Layer

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | PLT-004 |
| Name | Enterprise Context Layer |
| Alternative names | Request-time projection |
| Primary type | D · Editorial synthesis |
| Category | Enterprise Agent Platform Architecture |
| Secondary classifications | Precomputed views with revocation checks |
| Technical lineage | Shared context services |
| Maturity | Proposed |
| Implementation complexity | High |
| Architecture layer | Platform |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Additional synchronous checks |
| Typical cost impact | Additional purpose grant processing and verification |

**Shipping needs a delivery zone. The customer service record also contains a name and an old address. Which fields should reach the agent?**

## 2. Intent (The "Why")

Provide permission-aware context assembly through shared interfaces. A single generated answer cannot establish the state of the purpose grant or prove that the domain source applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — reuse governed customer context.

### Real-World Scenario

Several agents independently assemble account context. One caches an entire customer record and reuses it for marketing. Another selects the newest address even when the user has changed accounts. A shared boundary can answer a narrower question for a verified purpose.

### When to Use

Choose this pattern for repeated purpose-specific projections. The strongest signal is a decision that changes when a change to the scoped references occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for one adequate domain endpoint. Missing evidence about the purpose grant is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish verified tenant, purpose and field grants. Agree on who may change the scoped references and how changes reach the assembler.

### Simpler Alternatives

Use an authorized domain API directly if it already returns the exact projection. Add an assembly layer when several sources and consumer policies must agree on the same facts.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Policy owner | purpose grant | Select permitted fields | Unreliable input |
| Domain source | scoped references | Filter by tenant and age | Wrong branch |
| Assembler | minimal projection | Check required coverage | Unverified disposition |
| Data steward | Exception record | Resolve conflicting current facts | Unresolved case |

```mermaid
flowchart TD
  A["Policy owner"] --> B["Select permitted fields"]
  B --> C{"Filter by tenant and age?"}
  C -->|Yes| D["Check required coverage"]
  C -->|No| E["Resolve conflicting current facts"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about scoped references. The upper path belongs to the assembler. The exception path belongs to the data steward. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from purpose grant to minimal projection. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Policy owner — select permitted fields.
2. Domain source — filter by tenant and age.
3. Assembler — check required coverage.

The verified purpose ship permits zone. The domain source supplies a foreign zone, a local zone and a local name in the test fixture. Only the fresh local zone reference z2 survives. The required field is present.

### Failure and Recovery Path

Two local sources claim different current zones. Defer fulfillment and ask the domain steward to resolve authority. When the only record has expired, refresh from the approved system or return insufficient evidence.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the data steward with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Agree on the meaning of missing.** A denied field, a stale field and a genuinely absent field may all produce an empty projection. Only the last one can support a statement that a customer has no recorded preference. Return a generic inability to complete the lookup to the requesting agent. Retain more precise reasons in a restricted service diagnostic when the data owner permits it.

Run a two-request isolation test against a warm cache. First request the zone for tenant A under the shipping purpose. Without clearing the worker, request the same local account number under tenant B and then under a different purpose. Check the returned references, cache metrics and model input. An empty response alone does not prove that the first customer’s data stayed outside the second request. The fixture models the final field projection and deliberately omits the cache.

**The design decision.** Enforce filtering at the source as well as in assembly. The mixed fixture is a negative test for the second boundary. Key caches by identity scope, purpose, policy revision and source generation. A purpose change invalidates the old projection even if the account stays the same.

A practical review starts with the purpose grant. Ask the policy owner to identify the exact version available when the decision was made. Then ask the assembler to recover the corresponding minimal projection. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the domain source interface. Run it against the examples before connecting a live policy owner.

### State Model

The caller supplies `scope`, `purpose`, `allowed`, `rows`, `required`. The function retains no state between calls. In a deployed version the assembler keeps the minimal projection under an operation-specific key.

### Input and Output Contracts

```json
{
  "scope": "A",
  "purpose": "ship",
  "allowed": {
    "ship": [
      "zone"
    ]
  },
  "rows": [
    [
      "B",
      "zone",
      "z9",
      true
    ],
    [
      "A",
      "zone",
      "z2",
      true
    ],
    [
      "A",
      "name",
      "u1",
      true
    ]
  ],
  "required": [
    "zone"
  ]
}
```

The positional fixture follows the parameter order in the function. Its first result is `{"zone": "z2"}`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Use only the approved delivery-zone reference. If it is unavailable, request a refresh through the authorized workflow.
```

### Control Logic

```pseudocode
read purpose grant from Policy owner
Select permitted fields
Filter by tenant and age
if requirements hold: Check required coverage
otherwise: Resolve conflicting current facts
record minimal projection
```

### Reference Implementation

```python
def decide(scope, purpose, allowed, rows, required):
    if purpose not in allowed:
        return "deny"
    result = {}
    for tenant, field, ref, fresh in rows:
        if tenant == scope and field in allowed[purpose] and fresh:
            if field in result:
                return "resolve conflict"
            result[field] = ref
    return result if set(required) <= set(result) else "insufficient"
```

### Tool and Integration Contracts

The policy owner supplies a versioned purpose grant. The domain source must reject an unknown revision before invoking the decision. Pass the resulting minimal projection by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Derive required fields from a server-owned contract. Never trust caller-supplied scope or freshness. Keep source permissions enforceable after assembly and through cache reuse.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `{"zone":"z2"}` |
| 2 | purpose = `"ads"`, rows = `[]`, required = `[]` | `"deny"` |
| 3 | rows = `[["A","zone","z2",false]]` | `"insufficient"` |
| 4 | rows = `[["A","zone","z2",true],["A","zone","z3",true]]` | `"resolve conflict"` |

Replace ship with ads while keeping the same customer. Then inject two fresh local zones. Distinguish a missing grant from a conflict between authorized sources.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for purpose grant with a recorded, authorized test double. Repeat the negative case at the actual domain source boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/plt-004-enterprise-context-layer
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the domain source and data steward.

### Advantages

The team can explain how the scoped references changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The purpose grant and minimal projection have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing purpose grant | Policy owner | Defer the decision |
| Contradictory scoped references | Domain source | Freeze the affected revision |
| Missing minimal projection | Assembler | Reconcile before repeating |
| Unresolved exception | Data steward | Resolve conflicting current facts |

### Cost and Performance Implications

Track complete authorized projections per eligible request. Two independent 60 and 90 ms reads cost 150 ms in series or at least 90 ms in parallel before assembly. Measure the slower branch and refresh rate.

### Security and Governance Implications

Limit access to the minimal projection by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s scoped references cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm verified tenant, purpose and field grants with the service owner.
- [ ] Policy owner can identify the authoritative purpose grant.
- [ ] Domain source can reproduce the rejection case.
- [ ] Assembler can reconcile the minimal projection after an interrupted run.
- [ ] Data steward has rehearsed the response — resolve conflicting current facts.

### Architectural Verdict

Adopt Enterprise Context Layer for repeated purpose-specific projections once the team can demonstrate verified tenant, purpose and field grants. Revisit the choice if the data steward cannot resolve the exception path.

## 8. Related Patterns

KNO-007 combines search results. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

CTX-007 · Context Isolation (Chapter 040) and OPS-004 · Context Provenance Tracking (Chapter 133) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Use an authorized domain API directly if it already returns the exact projection.

### Conflicting Patterns

Combining this design with KNO-007 · Federated Retrieval (Chapter 066) requires an explicit owner for the scoped references. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Request-time projection is the form illustrated here. Consider precomputed views with revocation checks when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the purpose grant before applying PLT-004. Link the resulting minimal projection to the run evidence. Route an unresolved discrepancy to the data steward before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Effective context engineering for AI agents  Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Overview - Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/plt-004-enterprise-context-layer/README.md)

---

[← Previous](140-plt-003-agent-factory.md) · [Contents](../../README.md) · [Next →](142-plt-005-control-plane-and-data-plane-separation.md)
