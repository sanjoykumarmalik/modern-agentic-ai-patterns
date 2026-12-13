---
id: plt-003-agent-factory
title: "PLT-003 · Agent Factory"
sidebar_label: "140 · Agent Factory"
sidebar_position: 140
description: "Generate deployable agent projects from tested templates and controls."
---

# Chapter 140 · PLT-003 · Agent Factory

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | PLT-003 |
| Name | Agent Factory |
| Alternative names | Manifest generation |
| Primary type | D · Editorial synthesis |
| Category | Enterprise Agent Platform Architecture |
| Secondary classifications | Repository scaffolding with managed overlays |
| Technical lineage | Project scaffolding |
| Maturity | Proposed |
| Implementation complexity | Medium |
| Architecture layer | Platform |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Primarily outside the request path |
| Typical cost impact | Additional declared capabilities processing and verification |

**Three teams start from the same example repository. By release day only one still runs the required evaluation suite.**

## 2. Intent (The "Why")

Generate deployable agent projects from tested templates and controls. A single generated answer cannot establish the state of the declared capabilities or prove that the generator applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — onboard a new product team.

### Real-World Scenario

A returns team asks for lookup and draft tools. The platform group wants each generated project to include a no-write policy and a pinned evaluation pack. Copying a starter directory makes it hard to distinguish a local customization from a silently outdated control.

### When to Use

Choose this pattern for repeatable onboarding with managed upgrades. The strongest signal is a decision that changes when a change to the pinned template occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for a single exploratory project. Missing evidence about the declared capabilities is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish a pinned template catalogue and independent build checks. Agree on who may change the pinned template and how changes reach the build service.

### Simpler Alternatives

Offer a reviewed example for a one-off experiment. Invest in a generator when repeated teams need the same controls and an owner can maintain the upgrade path.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Product owner | declared capabilities | Submit minimal specification | Unreliable input |
| Generator | pinned template | Normalize allowed tools | Wrong branch |
| Build service | candidate manifest | Compare generated state | Unverified disposition |
| Template owner | Exception record | Review upgrade differences | Unresolved case |

```mermaid
flowchart TD
  A["Product owner"] --> B["Submit minimal specification"]
  B --> C{"Normalize allowed tools?"}
  C -->|Yes| D["Compare generated state"]
  C -->|No| E["Review upgrade differences"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about pinned template. The upper path belongs to the build service. The exception path belongs to the template owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from declared capabilities to candidate manifest. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Product owner — submit minimal specification.
2. Generator — normalize allowed tools.
3. Build service — compare generated state.

Template t3 accepts the returns owner. Two lookup requests collapse to one. Sorting places draft before lookup. The manifest includes the write restriction and evaluation revision. Regenerating the same specification produces no difference.

### Failure and Recovery Path

A project has locally changed its policy. Emit a reviewable difference without overwriting the repository. If a specification asks for send, reject generation and direct the team to a separate capability review.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the template owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Prove that the generated project fails correctly.** Generate a clean returns project, run its tests and record the template digest. In a disposable branch, introduce a send request into the allowed workflow. The independent build check should reject the change. Restore the branch, remove the check itself and run the protected pipeline again. A pipeline that turns green after its check is removed has no enforceable control.

The local function generates a manifest. To turn that manifest into a repository, map each approved tool to a versioned adapter, add an empty configuration example, register the evaluation fixture and produce an inventory of generated files. Compare the candidate inventory with the last generated inventory and the current working tree. A file modified both by the team and by the generator requires a merge decision. Preserve local code until its owner accepts the proposed change.

**The design decision.** Treat the template, generator and evaluation pack as independently versioned inputs. Maintain a small collection of representative projects and regenerate all of them before publishing a template. A mandatory file can exist while its check is disabled. Require an intentionally failing build to prove enforcement.

A practical review starts with the declared capabilities. Ask the product owner to identify the exact version available when the decision was made. Then ask the build service to recover the corresponding candidate manifest. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the generator interface. Run it against the examples before connecting a live product owner.

### State Model

The caller supplies `template`, `owner`, `tools`, `existing`. The function retains no state between calls. In a deployed version the build service keeps the candidate manifest under an operation-specific key.

### Input and Output Contracts

```json
{
  "template": "t3",
  "owner": "returns",
  "tools": [
    "lookup",
    "draft",
    "lookup"
  ],
  "existing": null
}
```

The positional fixture follows the parameter order in the function. Its first result is `["t3", "returns", ["draft", "lookup"], "deny-write", "eval-v2"]`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Describe the smallest set of tools needed by the workflow. Send any request for a new capability to the template owner.
```

### Control Logic

```pseudocode
read declared capabilities from Product owner
Submit minimal specification
Normalize allowed tools
if requirements hold: Compare generated state
otherwise: Review upgrade differences
record candidate manifest
```

### Reference Implementation

```python
def decide(template, owner, tools, existing):
    if template != "t3" or not owner or set(tools) - {"lookup","draft"}:
        return "reject spec"
    manifest = [template, owner, sorted(set(tools)), "deny-write", "eval-v2"]
    if existing is None:
        return manifest
    return "unchanged" if existing == manifest else "review diff"
```

### Tool and Integration Contracts

The product owner supplies a versioned declared capabilities. The generator must reject an unknown revision before invoking the decision. Pass the resulting candidate manifest by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Generate no credentials or active deployment permissions. Enforce controls again in the build service. Keep customization points separate from managed files and record generator provenance.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["t3","returns",["draft","lookup"],"deny-write","eval-v2"]` |
| 2 | tools = `["send"]` | `"reject spec"` |
| 3 | tools = `[]`, existing = `["t2"]` | `"review diff"` |
| 4 | tools = `[]`, existing = `["t3","returns",[],"deny-write","eval-v2"]` | `"unchanged"` |

Reorder the tool list and duplicate lookup. Compare the generated bytes. Next remove deny-write from the existing manifest and verify regeneration requests review.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for declared capabilities with a recorded, authorized test double. Repeat the negative case at the actual generator boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/plt-003-agent-factory
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the generator and template owner.

### Advantages

The team can explain how the pinned template changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The declared capabilities and candidate manifest have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing declared capabilities | Product owner | Defer the decision |
| Contradictory pinned template | Generator | Freeze the affected revision |
| Missing candidate manifest | Build service | Reconcile before repeating |
| Unresolved exception | Template owner | Review upgrade differences |

### Cost and Performance Implications

Measure time to the first passing build and the fraction of generated projects applying a mandatory fix. Ten teams saving four hours each justify at most forty hours of initial work before considering maintenance.

### Security and Governance Implications

Limit access to the candidate manifest by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s pinned template cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm a pinned template catalogue and independent build checks with the service owner.
- [ ] Product owner can identify the authoritative declared capabilities.
- [ ] Generator can reproduce the rejection case.
- [ ] Build service can reconcile the candidate manifest after an interrupted run.
- [ ] Template owner has rehearsed the response — review upgrade differences.

### Architectural Verdict

Adopt Agent Factory for repeatable onboarding with managed upgrades once the team can demonstrate a pinned template catalogue and independent build checks. Revisit the choice if the template owner cannot resolve the exception path.

## 8. Related Patterns

PLT-002 records deployed versions. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

PLT-002 · Agent Registry (Chapter 139) and EVA-008 · Regression Evaluation (Chapter 101) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Offer a reviewed example for a one-off experiment.

### Conflicting Patterns

Combining this design with PLT-006 · Agent Lifecycle Management (Chapter 143) requires an explicit owner for the pinned template. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Manifest generation is the form illustrated here. Consider repository scaffolding with managed overlays when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the declared capabilities before applying PLT-003. Link the resulting candidate manifest to the run evidence. Route an unresolved discrepancy to the template owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Overview - Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/plt-003-agent-factory/README.md)

---

[← Previous](139-plt-002-agent-registry.md) · [Contents](../../README.md) · [Next →](141-plt-004-enterprise-context-layer.md)
