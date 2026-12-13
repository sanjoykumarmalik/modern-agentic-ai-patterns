---
id: plt-002-agent-registry
title: "PLT-002 · Agent Registry"
sidebar_label: "139 · Agent Registry"
sidebar_position: 139
description: "Publish owned versioned agent contracts with deployment status."
---

# Chapter 139 · PLT-002 · Agent Registry

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | PLT-002 |
| Name | Agent Registry |
| Alternative names | Snapshot lookup |
| Primary type | A · Adaptation |
| Category | Enterprise Agent Platform Architecture |
| Secondary classifications | Subscription-based local mirrors |
| Technical lineage | Service catalogue |
| Maturity | Practiced |
| Implementation complexity | Medium |
| Architecture layer | Platform |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Additional synchronous checks |
| Typical cost impact | Additional owned manifest processing and verification |

**Search returns three specialists. Only the oldest has an active owner, the right region and a compatible response contract.**

## 2. Intent (The "Why")

Publish owned versioned agent contracts with deployment status. A single generated answer cannot establish the state of the owned manifest or prove that the registry applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — find an approved specialist.

### Real-World Scenario

A logistics workflow expects contract major one. Release five changes the shape of the delivery estimate. Release six still speaks major one but has been withdrawn. Sorting all entries by version before checking eligibility would select a route the caller cannot use.

### When to Use

Choose this pattern for independent publishers and changing versions. The strongest signal is a decision that changes when a change to the approved snapshot occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for fixed integrations. Missing evidence about the owned manifest is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish an authoritative owner list and compatibility policy. Agree on who may change the approved snapshot and how changes reach the resolver.

### Simpler Alternatives

Pin an endpoint in reviewed configuration for a single stable provider. Use a registry when teams publish independently and consumers need traceable compatibility decisions.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Publisher | owned manifest | Declare contract and region | Unreliable input |
| Registry | approved snapshot | Filter eligible releases | Wrong branch |
| Resolver | version pin | Select within compatibility | Unverified disposition |
| Domain steward | Exception record | Withdraw disputed entry | Unresolved case |

```mermaid
flowchart TD
  A["Publisher"] --> B["Declare contract and region"]
  B --> C{"Filter eligible releases?"}
  C -->|Yes| D["Select within compatibility"]
  C -->|No| E["Withdraw disputed entry"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about approved snapshot. The upper path belongs to the resolver. The exception path belongs to the domain steward. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from owned manifest to version pin. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Publisher — declare contract and region.
2. Registry — filter eligible releases.
3. Resolver — select within compatibility.

Query one authorized agent family in the EU partition for major one. Version four is active. Five speaks another contract and six is disabled. Pin four and record the snapshot revision beside the run.

### Failure and Recovery Path

Two publishers claim the same active release number. Quarantine the ambiguous identity and request a signed manifest comparison. Never break the tie by response order. With no valid entry, defer the work.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the domain steward with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Resolve once and explain the exclusions.** In a restricted diagnostic view, record how many entries survive visibility, contract compatibility, location, ownership and release-state checks. Suppose nine visible entries become four compatible releases, two regional releases and zero owned active releases. The next call goes to the domain steward. Relaxing the location filter would send work outside the agreed scope without restoring an accountable owner.

Keep the caller-facing result coarse. Listing the names of excluded specialists can reveal services that a caller has no right to discover. The exercise assumes the visible set was prepared by a trusted service. Its active flag stands for an approved lifecycle decision. Before delivery, recheck that the chosen release has not been withdrawn. A lookup made five minutes ago can be excellent incident evidence and still be too old to authorize a new invocation.

**The design decision.** Separate discovery eligibility from runtime health. An approved release can have no working instances. Resolve an owned logical identifier to an approved revision first. Let a health-aware router choose an instance inside that revision. Withdrawal must reach caches before the stated revocation deadline.

A practical review starts with the owned manifest. Ask the publisher to identify the exact version available when the decision was made. Then ask the resolver to recover the corresponding version pin. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the registry interface. Run it against the examples before connecting a live publisher.

### State Model

The caller supplies `entries`, `region`, `major`. The function retains no state between calls. In a deployed version the resolver keeps the version pin under an operation-specific key.

### Input and Output Contracts

```json
{
  "entries": [
    [
      4,
      "eu",
      1,
      "desk",
      true
    ],
    [
      5,
      "eu",
      2,
      "desk",
      true
    ],
    [
      6,
      "eu",
      1,
      "desk",
      false
    ]
  ],
  "region": "eu",
  "major": 1
}
```

The positional fixture follows the parameter order in the function. Its first result is `4`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Request a capability by contract name. Do not invent an endpoint or treat a discovered capability as permission to invoke it.
```

### Control Logic

```pseudocode
read owned manifest from Publisher
Declare contract and region
Filter eligible releases
if requirements hold: Select within compatibility
otherwise: Withdraw disputed entry
record version pin
```

### Reference Implementation

```python
def decide(entries, region, major):
    eligible = [version for version, area, api, owner, live in entries
                if area == region and api == major and owner and live]
    if len(eligible) != len(set(eligible)):
        return "conflict"
    return max(eligible) if eligible else "unavailable"
```

### Tool and Integration Contracts

The publisher supplies a versioned owned manifest. The registry must reject an unknown revision before invoking the decision. Pass the resulting version pin by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Filter visibility before discovery. Restrict publication to the owning namespace and retain immutable release digests. Integer revisions in the lab are ordered within one family only.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `4` |
| 2 | entries = `[[7,"eu",1,"",true]]` | `"unavailable"` |
| 3 | entries = `[[7,"eu",1,"desk",true],[7,"eu",1,"ops",true]]` | `"conflict"` |
| 4 | entries = `[[3,"eu",1,"desk",true],[5,"eu",1,"desk",true]]` | `5` |

Add a higher active revision in another region. It must have no effect. Duplicate version four under another owner to reproduce an ambiguous publication.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for owned manifest with a recorded, authorized test double. Repeat the negative case at the actual registry boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/plt-002-agent-registry
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the registry and domain steward.

### Advantages

The team can explain how the approved snapshot changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The owned manifest and version pin have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing owned manifest | Publisher | Defer the decision |
| Contradictory approved snapshot | Registry | Freeze the affected revision |
| Missing version pin | Resolver | Reconcile before repeating |
| Unresolved exception | Domain steward | Withdraw disputed entry |

### Cost and Performance Implications

Count compatible resolutions per authorized query and measure withdrawal propagation. A 60-second cache across 20 consumers can leave 20 stale copies. Measure the last acknowledgement under a stalled consumer.

### Security and Governance Implications

Limit access to the version pin by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s approved snapshot cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm an authoritative owner list and compatibility policy with the service owner.
- [ ] Publisher can identify the authoritative owned manifest.
- [ ] Registry can reproduce the rejection case.
- [ ] Resolver can reconcile the version pin after an interrupted run.
- [ ] Domain steward has rehearsed the response — withdraw disputed entry.

### Architectural Verdict

Adopt Agent Registry for independent publishers and changing versions once the team can demonstrate an authoritative owner list and compatibility policy. Revisit the choice if the domain steward cannot resolve the exception path.

## 8. Related Patterns

TOL-003 lists operations. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

TOL-003 · Tool Registry and Discovery (Chapter 046) and PLT-001 · Enterprise Agent Gateway (Chapter 138) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Pin an endpoint in reviewed configuration for a single stable provider.

### Conflicting Patterns

Combining this design with PLT-006 · Agent Lifecycle Management (Chapter 143) requires an explicit owner for the approved snapshot. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Snapshot lookup is the form illustrated here. Consider subscription-based local mirrors when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the owned manifest before applying PLT-002. Link the resulting version pin to the run evidence. Route an unresolved discrepancy to the domain steward before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Overview - Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/plt-002-agent-registry/README.md)

---

[← Previous](138-plt-001-enterprise-agent-gateway.md) · [Contents](../../README.md) · [Next →](140-plt-003-agent-factory.md)
