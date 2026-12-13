---
id: enterprise-knowledge-assistant
title: "Enterprise Knowledge Assistant"
sidebar_label: "158 · Enterprise Knowledge Assistant"
sidebar_position: 158
description: "Search permitted manuals, verify citations and abstain on missing evidence."
---

# Chapter 158 · Enterprise Knowledge Assistant

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**Two engineers ask the same question from different divisions. One is allowed to read the maintenance supplement. The other is not. A correct answer for one can be a disclosure for the other.**

## Customer problem and operating objective

Support staff currently send links to manuals. An assistant drafts shorter responses, but a withdrawn procedure remains in an old index. The knowledge owner wants every material sentence connected to a current source visible to the reader.

The requested outcome is **Supported answers per eligible question**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Knowledge steward |
| Required behavior | Search permitted manuals, verify citations and abstain on missing evidence |
| Must verify | Passage permission, edition and claim support |
| Illustrative release gate | At least 80% supported answers with zero cross-tenant disclosures |

## Options and rejection rationale

Direct links remain the cheapest reliable answer for a single known document. Generate a synthesis only when users need evidence combined across passages. Keep historical citations available to authorized reviewers under the applicable retention rule.

**Rejected shortcut.** Persistent memory can preserve withdrawn policy.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| SEC-006 · Tenant Isolation (Chapter 118) | Scope storage, retrieval and execution to an independently verified tenant. |
| KNO-001 · Retrieval-Augmented Generation (Chapter 060) | Condition generation on passages fetched for the request. |
| KNO-010 · Citation Verification (Chapter 069) | Check each claim against the passage it cites and flag unsupported text. |

```mermaid
flowchart TD
  A["Knowledge gateway"] --> B["Scope the search"]
  B --> C{"Every claim supported?"}
  C -->|Yes| D["Return approved references"]
  C -->|No| E["Abstain and record gap"]
  D --> F["Evidence manifest"]
  E --> F
```

## End-to-end execution

1. Resolve division, tenant and applicable product edition before searching. Give the retriever only the permitted collection. The mixed-tenant fixture tests an additional check after retrieval.
2. Split the draft into factual claims and associate each with a stable passage identifier and edition. An independent reviewer or verifier checks support. A matching identifier alone cannot establish meaning.
3. Recheck source visibility before displaying the answer. When any essential claim lacks support, withhold the compound answer and return the question to the documentation owner.

### Worked trace

The permitted edition is three. A claim linked to passage p1 survives only if the caller may see it, its edition matches and support was independently established. The fixture returns the minimal set of citations, removing duplicate references. It assumes globally unique passage handles.

### Check the relationship between a citation and a claim

Consider a manual that says a component is supported on edition three. A draft states that the component is supported and installation takes ten minutes. The first claim is supported. The second has no evidence, even when the draft places the same reference after both statements. Record the passage, claim and verification decision separately.

Test a withdrawal by approving the first citation and then changing the user’s access before delivery. Inspect both the final response and the set of passages exposed to the model. A delivery filter cannot undo earlier disclosure. Run the same question with a different division and ensure the cache key carries the new access scope.

## Failure injection and recovery

Withdraw edition three during generation. Reject the old manifest at delivery and repeat retrieval once under the current snapshot. If the new edition omits the required step, abstain. Measure these abstentions separately from empty search results. They point to different owners.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Answer only from the supplied current passages. Give a reference for each material claim. If a required step lacks support, state that it cannot be verified.
```

### First input and decision function

```json
{
  "tenant": "A",
  "current": 3,
  "evidence": [
    [
      "A",
      "p1",
      3,
      true
    ]
  ],
  "claims": [
    [
      "p1",
      true
    ]
  ]
}
```

```python
def decide(tenant, current, evidence, claims):
    allowed = {ref for owner, ref, rev, permitted in evidence
               if owner == tenant and permitted and rev == current}
    if not claims or any(ref not in allowed or not supported
                         for ref, supported in claims):
        return "abstain"
    return sorted({ref for ref, supported in claims})
```

### Run from the repository root

```bash
cd field-scenarios/enterprise-knowledge-assistant
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `["p1"]` |
| 2 | evidence = `[["B","p1",3,true]]` | `"abstain"` |
| 3 | evidence = `[["A","p1",2,true]]` | `"abstain"` |
| 4 | claims = `[["p1",false]]` | `"abstain"` |

### Field exercise

Add a second unsupported assertion to a supported answer. Verify the whole answer is withheld. Then design a partial-answer policy that makes omissions explicit.

## Evaluation and operating economics

**Outcome definition.** An eligible question answered with every material claim supported by current permitted evidence.

**Illustrative scorecard.** 72 of 90 questions had fully supported answers, 12 abstained and six failed review.

**Acceptance decision.** At least 80% supported answers with zero cross-tenant disclosures. A rate threshold alone cannot waive the separate controls in the envelope.

At 90 questions and three claims each, full review requires 270 support decisions. Parallelize independent checks within a fixed budget. If one check exceeds the two-second response allowance, withhold the unsupported answer.

## Governance and controlled rollout

Run against two divisions with deliberately overlapping local document numbers. Promote only after permission withdrawal and cache invalidation drills. On a scope breach close the affected route and preserve restricted evidence for incident review.

### Handover checklist

- [ ] Knowledge steward has accepted responsibility for exceptions.
- [ ] Verify the following against current records — passage permission, edition and claim support.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Enabling Large Language Models to Generate Text with Citations](https://arxiv.org/abs/2305.14627)

[Open the companion project](../../field-scenarios/enterprise-knowledge-assistant/README.md)

---

[← Previous](157-customer-service-and-return-exceptions.md) · [Contents](../../README.md) · [Next →](159-software-engineering-agent.md)
