---
id: ops-004-context-provenance-tracking
title: "OPS-004 · Context Provenance Tracking"
sidebar_label: "133 · Context Provenance Tracking"
sidebar_position: 133
description: "Record source versions and selection decisions without copying sensitive text."
---

# Chapter 133 · OPS-004 · Context Provenance Tracking

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
| --- | --- |
| Pattern ID | OPS-004 |
| Name | Context Provenance Tracking |
| Alternative names | Per-block lineage |
| Primary type | D · Editorial synthesis |
| Category | Observability and Production Operations |
| Secondary classifications | Snapshot lineage for fixed corpora |
| Technical lineage | Data provenance |
| Maturity | Proposed |
| Implementation complexity | Medium |
| Architecture layer | Operations |
| Supported autonomy | A0–A3, subject to the operation’s grant |
| Typical latency impact | Additional synchronous checks |
| Typical cost impact | Additional edition register processing and verification |

**A returns assistant quotes seven days. The current manual says fourteen. Search logs show both editions. Which edition crossed the model boundary?**

## 2. Intent (The "Why")

Record source versions and selection decisions without copying sensitive text. A single generated answer cannot establish the state of the edition register or prove that the selector applied the agreed rule.

## 3. Motivation & Use Cases (The "When")

Start with the operational question behind the request — explain a stale response.

### Real-World Scenario

The support lead wants to rebuild the index. First compare the retrieval list, the selector’s choices and the final serialized request. A stale snippet may have survived in a summary even when search returned the right page. A citation generated after the answer cannot distinguish those paths.

### When to Use

Choose this pattern for ordered or transformed evidence. The strongest signal is a decision that changes when a change to the ordered references occurs while the request stays the same.

### When Not to Use

Prefer a smaller design for a single fixed source. Missing evidence about the edition register is a reason to repair the evidence path before adding automation.

### Preconditions and Dependencies

Establish a source revision and the final request manifest. Agree on who may change the ordered references and how changes reach the request adapter.

### Simpler Alternatives

Keep a single document revision with the response when a fixed template always uses one source. Add a selection record when ranking, compression or truncation can displace evidence.

## 4. Structure & Participants (The "Who/What")

| Participant | State owned | Decision | Failure consequence |
| --- | --- | --- | --- |
| Source steward | edition register | Resolve effective revision | Unreliable input |
| Selector | ordered references | Apply access, freshness and size | Wrong branch |
| Request adapter | dispatch manifest | Compare outgoing order | Unverified disposition |
| Knowledge owner | Exception record | Rebuild affected assembly | Unresolved case |

```mermaid
flowchart TD
  A["Source steward"] --> B["Resolve effective revision"]
  B --> C{"Apply access, freshness and size?"}
  C -->|Yes| D["Compare outgoing order"]
  C -->|No| E["Rebuild affected assembly"]
  D --> F["Record disposition"]
  E --> F
```

Read the fork as a decision about ordered references. The upper path belongs to the request adapter. The exception path belongs to the knowledge owner. Both paths leave a disposition that operations can reconcile.

## 5. Collaboration & Execution Flow (The "How")

Walk one case from edition register to dispatch manifest. Keep the decision, the resulting action and the evidence of completion separate.

### Successful Execution

1. Source steward — resolve effective revision.
2. Selector — apply access, freshness and size.
3. Request adapter — compare outgoing order.

A protected catalogue maps P to editions 7 and 8. The first costs four units but is obsolete. The second costs five of six units. A restricted record leaves no source reference. Q needs two units and loses its place. The adapter reports exactly P at edition 8.

### Failure and Recovery Path

The assembler truncates the last block after selection. Reconcile the ordered references at serialization. On mismatch, withhold the evidence-dependent reply and rebuild once from the pinned editions. A second discrepancy goes to the knowledge owner.

### Termination Conditions

Run the decision once for a closed input. A missing prerequisite blocks the affected operation. Assign exceptions to the knowledge owner with a deadline and a case reference. A new decision requires fresh evidence or a changed input. Replaying a test has no external effect.

## 6. Implementation & Prompt Mechanics

**Find the last point of agreement.** Make four columns on the incident worksheet for discovered, eligible, selected and dispatched references. Put P at 8 through each column. If it never appears in discovered, inspect ingestion and search. If it disappears at eligibility, inspect the effective date and permissions under the original identity. If it disappears at selection, reproduce the ranking and remaining budget. If the adapter drops it, inspect serialization and provider limits. Only after it survives all four checks should the investigation move to answer generation.

A reference list cannot detect a serializer substituting the wrong bytes under a correct label. For a higher-assurance deployment, have the authorized adapter bind each rendered block to its revision using an integrity check inside the trusted boundary. Keep customer text out of the incident worksheet. Do not assume a short content hash anonymizes predictable content.

**The design decision.** A compressed paragraph can have several parents. Give it an independent transformation revision and record edges to each permitted input. When a parent is withdrawn, invalidate derived material as well as direct cache entries. A matching manifest establishes inclusion only. Demonstrating support for a claim requires a separate check.

A practical review starts with the edition register. Ask the source steward to identify the exact version available when the decision was made. Then ask the request adapter to recover the corresponding dispatch manifest. If either side can supply only today’s state, preserve the uncertainty in the incident report.

### Implementation Strategy

Build the smallest independently testable decision first. Bind it to the selector interface. Run it against the examples before connecting a live source steward.

### State Model

The caller supplies `candidates`, `budget`, `sent`. The function retains no state between calls. In a deployed version the request adapter keeps the dispatch manifest under an operation-specific key.

### Input and Output Contracts

```json
{
  "candidates": [
    [
      "P",
      "7",
      4,
      true,
      false
    ],
    [
      "P",
      "8",
      5,
      true,
      true
    ],
    [
      "X",
      "1",
      1,
      false,
      true
    ],
    [
      "Q",
      "3",
      2,
      true,
      true
    ]
  ],
  "budget": 6,
  "sent": [
    "P@8"
  ]
}
```

The positional fixture follows the parameter order in the function. Its first result is `["P@7/stale", "P@8/included", "restricted", "Q@3/budget"]`. The remaining cases below specify the other branches. Inputs are synthetic and prevalidated. The function models one decision inside the wider workflow.

### Prompt Design

If a model participates, give it this bounded role. The Python decision runs independently of the instruction.

```text
Use the supplied evidence references for each claim. If the applicable return period is missing, request a current edition.
```

### Control Logic

```pseudocode
read edition register from Source steward
Resolve effective revision
Apply access, freshness and size
if requirements hold: Compare outgoing order
otherwise: Rebuild affected assembly
record dispatch manifest
```

### Reference Implementation

```python
def decide(candidates, budget, sent):
    selected, record = [], []
    for key, version, size, permitted, current in candidates:
        if not permitted:
            record.append("restricted")
            continue
        ref = key + "@" + version
        if not current:
            reason = "stale"
        elif size > budget:
            reason = "budget"
        else:
            reason = "included"
            selected.append(ref)
            budget -= size
        record.append(ref + "/" + reason)
    return record if sent == selected else ["assembly mismatch"]
```

### Tool and Integration Contracts

The source steward supplies a versioned edition register. The selector must reject an unknown revision before invoking the decision. Pass the resulting dispatch manifest by reference across service boundaries. Recheck authority at the component that commits any effect.

### Production Controls

Edition history can disclose a confidential investigation. Suppress even restricted counts outside the review boundary. Use opaque handles, short retention and an independently authorized resolver.

### Testing and Evaluation

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["P@7/stale","P@8/included","restricted","Q@3/budget"]` |
| 2 | candidates = `[["P","8",5,true,true]]`, budget = `5`, sent = `["P@7"]` | `["assembly mismatch"]` |
| 3 | candidates = `[["X","1",1,false,true]]`, budget = `1`, sent = `[]` | `["restricted"]` |
| 4 | candidates = `[["P","8",5,true,true]]`, budget = `5` | `["P@8/included"]` |

Replace the outgoing edition with P at 7 while retaining the candidate list. Then change only the budget from six to seven. Q now fits, so the outgoing list must also change.

Repeat each case with an unchanged input. The runner compares typed JSON results and checks for input mutation. Before integration, replace the fixture for edition register with a recorded, authorized test double. Repeat the negative case at the actual selector boundary.

### Quick Start

Start at the repository root. Use Python 3.10 or later and a POSIX shell. The simulation runs offline.

```bash
cd patterns/ops-004-context-provenance-tracking
python3 main.py
sh verify.sh
```

Read the first printed result against the worked example. Edit a copy of cases.json for the counterexample. Keep the original expected file as an independent comparison.

## 7. Trade-offs & Consequences

Compare against the simpler approach in Section 3. The cost of ownership falls principally on the selector and knowledge owner.

### Advantages

The team can explain how the ordered references changed the outcome and reproduce that decision independently of model wording.

### Disadvantages

The edition register and dispatch manifest have separate lifecycles. A late update can make a replay disagree with the historical decision. Retaining both increases review and deletion work.

### Failure Modes and Mitigations

| Observed failure | First investigation | Containment |
| --- | --- | --- |
| Missing edition register | Source steward | Defer the decision |
| Contradictory ordered references | Selector | Freeze the affected revision |
| Missing dispatch manifest | Request adapter | Reconcile before repeating |
| Unresolved exception | Knowledge owner | Rebuild affected assembly |

### Cost and Performance Implications

Count matching dispatch manifests across all evidence-bearing calls. At 20 candidates and 80 bytes per decision, 10,000 calls add 16 MB before indexes. Track assembly time separately from retrieval.

### Security and Governance Implications

Limit access to the dispatch manifest by purpose. Test a request from a second tenant with the same local reference. The test must establish that the first tenant’s ordered references cannot be observed or reused.

### Production Readiness Checklist

- [ ] Confirm a source revision and the final request manifest with the service owner.
- [ ] Source steward can identify the authoritative edition register.
- [ ] Selector can reproduce the rejection case.
- [ ] Request adapter can reconcile the dispatch manifest after an interrupted run.
- [ ] Knowledge owner has rehearsed the response — rebuild affected assembly.

### Architectural Verdict

Adopt Context Provenance Tracking for ordered or transformed evidence once the team can demonstrate a source revision and the final request manifest. Revisit the choice if the knowledge owner cannot resolve the exception path.

## 8. Related Patterns

KNO-010 checks claim support. Use that distinction to assign separate acceptance checks.

### Complementary Patterns

CTX-004 · Context Selection (Chapter 037) and KNO-010 · Citation Verification (Chapter 069) provide adjacent mechanisms. Decide which owns the overlap before combining them.

### Alternative Patterns

Keep a single document revision with the response when a fixed template always uses one source.

### Conflicting Patterns

Combining this design with OPS-001 · Distributed Agent Tracing (Chapter 130) requires an explicit owner for the ordered references. Two components independently recomputing it against different snapshots can produce contradictory results.

### Pattern Variants

Per-block lineage is the form illustrated here. Consider snapshot lineage for fixed corpora when the operating boundary changes.

### Pattern Composition Example

For the workflow above, capture the edition register before applying OPS-004. Link the resulting dispatch manifest to the run evidence. Route an unresolved discrepancy to the knowledge owner before changing the workflow. Verify the outcome independently of the pattern’s local decision.

### Further Reading

- [Effective context engineering for AI agents  Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

These readings provide background. The thresholds, examples and implementation in this chapter are illustrative.

[Open the companion project](../../patterns/ops-004-context-provenance-tracking/README.md)

---

[← Previous](132-ops-003-tool-call-observability.md) · [Contents](../../README.md) · [Next →](134-ops-005-cost-attribution.md)
