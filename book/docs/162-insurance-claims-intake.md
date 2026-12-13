---
id: insurance-claims-intake
title: "Insurance Claims Intake"
sidebar_label: "162 · Insurance Claims Intake"
sidebar_position: 162
description: "Assemble evidence, flag omissions and send a case pack to an adjuster."
---

# Chapter 162 · Insurance Claims Intake

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**The case folder contains three documents. The adjuster opens it and discovers two copies of the same form and no inventory. Why did intake mark it complete?**

## Customer problem and operating objective

Intake staff currently count attachments and forward the folder to an adjuster. The new workflow checks the presence and readability of required evidence by category. It makes no coverage, liability or settlement determination.

The requested outcome is **Complete packs on first review**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Claims intake lead |
| Required behavior | Assemble evidence, flag omissions and send a case pack to an adjuster |
| Must verify | Case scope, readable evidence categories and manifest receipt |
| Illustrative release gate | At least 42 first-pass acceptances per 50 matured submissions and no cross-case attachment |

## Options and rejection rationale

A fixed checklist is adequate when categories are supplied reliably by an upstream system. Assist classification when uploads are unstructured. Retain a human decision for ambiguous evidence and all downstream claim judgments.

**Rejected shortcut.** An autonomous decision exceeds intake authority.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| KNO-009 · Query Decomposition (Chapter 068) | Break a compound question into separately retrievable evidence needs. |
| HUM-001 · Human-in-the-Loop (Chapter 088) | Require human input to complete a decision that lacks machine-readable evidence. |
| SEC-008 · Immutable Audit Trail (Chapter 120) | Retain protected action evidence under a defined retention policy. |

```mermaid
flowchart TD
  A["Intake coordinator"] --> B["Group case documents"]
  B --> C{"Required evidence readable?"}
  C -->|Yes| D["Record pack receipt"]
  C -->|No| E["Request missing items"]
  D --> F["Adjuster queue status"]
  E --> F
```

## End-to-end execution

1. Resolve the case token and the intake checklist revision. For this synthetic property case, split the checklist into form, incident description and inventory. Verify access before loading document references.
2. Classify each attachment by required category and associate it with the correct case. Deduplicate categories for completeness while retaining original references for the adjuster. Mark unreadable files as unresolved.
3. Produce an inventory of references, checklist revision and exceptions. Wait for the controlled audit record before assigning the case. The adjuster independently decides whether to accept the pack.

### Worked trace

A readable form, incident record and inventory for c1 satisfy the checklist. With the recorded receipt, intake can send the pack. A document from c2 never completes c1. An unreadable inventory remains missing regardless of the file name.

### Keep the pack usable after a correction

Create a manifest with a stable case token, checklist revision and a row for each evidence category. Each row carries a protected source reference, readability state and upload generation. If a new inventory arrives, retain the earlier manifest as superseded where permitted. The adjuster receives one active link and a short description of the change.

Distinguish three events when measuring rework. The customer supplied a genuinely missing document. Intake misclassified a document that was already present. The adjuster requested additional information outside the agreed checklist. Routing all three to the classifier owner would hide a process problem and encourage unnecessary collection.

## Failure injection and recovery

Delay the receipt after the pack is prepared. Keep the pack pending and query the audit service by version. A later upload changes the manifest and requires a new receipt. If a document appears under two cases, isolate the conflicting association for a staff member.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
List the required evidence categories and indicate which are missing or unreadable. Do not assess entitlement or recommend a settlement.
```

### First input and decision function

```json
{
  "case": "c1",
  "documents": [
    [
      "c1",
      "form",
      true
    ],
    [
      "c1",
      "incident",
      true
    ],
    [
      "c1",
      "inventory",
      true
    ]
  ],
  "granted": true,
  "receipt": true
}
```

```python
def decide(case, documents, granted, receipt):
    if not granted:
        return "hold access"
    present = {kind for owner, kind, readable in documents
               if case == owner and readable}
    missing = sorted({"form","incident","inventory"} - present)
    if missing:
        return missing
    return "assign adjuster" if receipt else "await audit receipt"
```

### Run from the repository root

```bash
cd field-scenarios/insurance-claims-intake
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"assign adjuster"` |
| 2 | documents = `[["c1","form",true],["c2","incident",true],["c1","inventory",false]]` | `["incident","inventory"]` |
| 3 | documents = `[]`, granted = `false`, receipt = `false` | `"hold access"` |
| 4 | receipt = `false` | `"await audit receipt"` |

### Field exercise

Supply two readable forms in place of the inventory. Then provide a complete pack without an audit receipt. Verify the distinct dispositions.

## Evaluation and operating economics

**Outcome definition.** A distinct submitted case accepted as complete at the first adjuster review.

**Illustrative scorecard.** 42 of 50 submitted cases were accepted immediately, five required another document and three awaited review.

**Acceptance decision.** At least 42 first-pass acceptances per 50 matured submissions and no cross-case attachment. A rate threshold alone cannot waive the separate controls in the envelope.

With three two-second document checks in parallel, the ideal check stage takes two seconds before queue and join overhead. At two cents per check, 50 three-document cases cost three dollars.

## Governance and controlled rollout

Pilot one case type under full adjuster review. Compare missing-category flags with actual rework. Stop transfer if a foreign document is included or the audit link cannot be recovered.

### Handover checklist

- [ ] Claims intake lead has accepted responsibility for exceptions.
- [ ] Verify the following against current records — case scope, readable evidence categories and manifest receipt.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Locking objects with Object Lock - Amazon Simple Storage Service](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Open the companion project](../../field-scenarios/insurance-claims-intake/README.md)

---

[← Previous](161-financial-document-processing.md) · [Contents](../../README.md) · [Next →](163-healthcare-administration.md)
