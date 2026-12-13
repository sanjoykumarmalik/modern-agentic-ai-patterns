---
id: operating-a-multi-agent-enterprise-platform
title: "Operating a Multi-Agent Enterprise Platform"
sidebar_label: "172 · Operating a Multi-Agent Enterprise Platform"
sidebar_position: 172
description: "Register domain agents, enforce tenant scope and roll out a version by cohort."
---

# Chapter 172 · Operating a Multi-Agent Enterprise Platform

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**The platform dashboard reports a successful rollout. One small tenant has been unable to use the inventory specialist since the change. What would a fleet owner need to see before expanding?**

## Customer problem and operating objective

The final design brings the Enterprise Agent Fleet Platform from Chapter 010 into operation. Sales and inventory publish their own agents. Each domain controls local permissions. A platform team manages routing, observability and staged exposure. The goal is successful authorized work for every tenant.

The requested outcome is **Successful isolated runs per tenant**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Fleet operations lead |
| Required behavior | Register domain agents, enforce tenant scope and roll out a version by cohort |
| Must verify | Tenant identity, domain grant, release pin and cohort evidence |
| Illustrative release gate | At least 95% for each sufficiently observed tenant, no critical breach and a hold on undersampled cohorts |

## Options and rejection rationale

A single gateway and pinned workflow are enough for one accountable domain. Federation becomes justified when local decisions, contracts and release responsibilities genuinely differ. Shared platform standards must preserve each domain’s right to decline.

**Rejected shortcut.** One shared identity defeats domain accountability.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| PLT-002 · Agent Registry (Chapter 139) | Publish owned versioned agent contracts with deployment status. |
| PLT-007 · Federated Agent Architecture (Chapter 144) | Allow domain-owned agents to cooperate under shared contracts and local policy. |
| SEC-006 · Tenant Isolation (Chapter 118) | Scope storage, retrieval and execution to an independently verified tenant. |
| OPS-008 · Canary Deployment (Chapter 137) | Expose a small cohort and expand only while release criteria hold. |

```mermaid
flowchart TD
  A["Fleet gateway"] --> B["Resolve scoped registry"]
  B --> C{"Release and local grant match?"}
  C -->|Yes| D["Pin permitted domain version"]
  C -->|No| E["Decline or halt exposure"]
  D --> F["Tenant outcome ledger"]
  E --> F
```

## End-to-end execution

1. Register each domain release with an owner, immutable package, contract, allowed deployment scope and withdrawal path. Resolve only the authenticated tenant’s visible entries. Never substitute a different tenant’s available release.
2. Assign a stable eligible cohort at admission. The receiving domain intersects the delegated operation with current policy. Record the pinned version for the run and preserve independent identities for each hop.
3. Join domain receipts to the root request. Count distinct completed outcomes and isolation failures for each tenant. Compare mature candidate and stable cohorts. A critical incident freezes expansion immediately and triggers containment independently of the statistical review.

### Worked trace

Tenant A enters the candidate cohort for read. The registry maps that operation to v2 and the domain permits v2. A stable request remains on v1. A tenant B request cannot use A’s registry. A withdrawn local grant blocks the candidate even when the platform registry still advertises it.

### Bring the platform together

The gateway verifies identity and pins an admissible release. The harness decides which bounded work to request. The runtime owns waits, deadlines and cancellation. Its environment limits network paths and credentials. A domain gateway authorizes each delegated effect. The source system owns the final receipt. Operations joins those receipts to the root without copying domain content.

Keep three views. A tenant view shows outcome and failure rate, including unavailable routes. A release view compares stable and candidate behavior on equivalent work. A domain view shows local refusals, dependency performance and action reconciliation. A root that triggered three successful calls but failed to deliver its business result contributes one failed root, even though the domain view shows three successful calls.

### A release review with a small tenant

Tenant B has ten observations. Suppose the agreed minimum is fifty. Insufficient evidence alone prevents expansion. The six successes also warrant a targeted investigation. Check whether the candidate requests a capability unavailable to B, whether the stable version has the same problem and whether failures concentrate in one integration. A larger tenant’s success cannot repair a missing local grant.

## Failure injection and recovery

Withdraw v2 in the inventory domain while the registry cache remains warm. Verify the domain refuses it. Close new exposure, inspect active pins and reconcile any pending effects. Restore a verified stable route only where the domain still authorizes it. Retain denials in the affected tenant’s service report.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Report the tenant-scoped disposition, release reference and unresolved domain result. Never route through another tenant to complete a request.
```

### First input and decision function

```json
{
  "tenant": "A",
  "contract": "read",
  "registry": {
    "A": {
      "stable": [
        "read",
        "v1"
      ],
      "candidate": [
        "read",
        "v2"
      ]
    }
  },
  "local": [
    "v1",
    "v2"
  ],
  "cohort": true,
  "incidents": 0
}
```

```python
def decide(tenant, contract, registry, local, cohort, incidents):
    if incidents:
        return "halt expansion"
    choices = registry.get(tenant,{})
    release = "candidate" if cohort else "stable"
    pin = choices.get(release)
    if not pin or contract != pin[0] or pin[1] not in local:
        return "deny route"
    return [tenant,pin[1]]
```

### Run from the repository root

```bash
cd field-scenarios/operating-a-multi-agent-enterprise-platform
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["A","v2"]` |
| 2 | tenant = `"B"`, registry = `{"A":{"stable":["read","v1"]}}`, local = `["v1"]`, cohort = `false` | `"deny route"` |
| 3 | registry = `{"A":{"stable":["read","v1"]}}`, local = `["v1"]`, cohort = `false` | `["A","v1"]` |
| 4 | registry = `{"A":{"candidate":["read","v2"]}}`, local = `["v1"]` | `"deny route"` |
| 5 | registry = `{}`, local = `[]`, incidents = `1` | `"halt expansion"` |

### Field exercise

Increase A to 99,000 successes out of 100,000 while leaving B unchanged. Show why the aggregate improves while the release decision for B cannot change.

## Evaluation and operating economics

**Outcome definition.** Distinct successful isolated runs divided by eligible runs within each tenant and release window.

**Illustrative scorecard.** Tenant A completed 990 of 1,000 and B completed 6 of 10. The combined 996 of 1,010 is about 98.6%, but B achieved only 60%.

**Acceptance decision.** At least 95% for each sufficiently observed tenant, no critical breach and a hold on undersampled cohorts. A rate threshold alone cannot waive the separate controls in the envelope.

At 1,010 roots averaging three domain calls, the fleet performs 3,030 downstream calls. Attribute shared spend once. Track p95 by tenant, total cost per successful root and the spread of failures across domains.

## Governance and controlled rollout

Run a shadow cohort, then a limited live cohort with separate per-tenant gates. Drill withdrawal during a durable wait. A missing sample or unhealthy tenant stops expansion. A verified isolation failure also requires immediate containment and incident review.

### Handover checklist

- [ ] Fleet operations lead has accepted responsibility for exceptions.
- [ ] Verify the following against current records — tenant identity, domain grant, release pin and cohort evidence.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.

## Closing the field engagement

Return to the customer with four items. Show the baseline and verified change in outcomes. Demonstrate the failure that most threatens that outcome. Identify who can stop the system and who owns recovery. Leave a reproducible test that will fail if the next release breaks the agreement.

The appointment case in Chapter 169 illustrates the standard. One customer intent, one authorized slot and one reconciled booking are enough to explain the result. The enterprise platform must preserve that explanation when thousands of agents and dozens of domains participate. If the team can account for every internal call but cannot tell the customer whether the appointment exists, the architecture is unfinished.

Treat the catalogue as a set of design choices. Keep a pattern when the customer’s evidence justifies its cost and operating burden. Remove it when a simpler design passes the same tests. Carry the incident, the revised decision and the new regression case back to the platform team so the next deployment starts with better evidence.

## Further reading

- [Overview - Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Use multi-agent collaboration with Amazon Bedrock Agents - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html)

[Open the companion project](../../field-scenarios/operating-a-multi-agent-enterprise-platform/README.md)

---

[← Previous](171-enterprise-employee-onboarding.md) · [Contents](../../README.md) · [Next →](appendix-a-complete-pattern-quick-reference.md)
