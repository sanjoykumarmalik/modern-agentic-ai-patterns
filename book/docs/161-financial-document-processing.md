---
id: financial-document-processing
title: "Financial Document Processing"
sidebar_label: "161 · Financial Document Processing"
sidebar_position: 161
description: "Extract fields, reconcile totals and queue exceptions before posting."
---

# Chapter 161 · Financial Document Processing

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**An invoice looks correct and the extractor is confident. Its total differs from the line items by one cent. What evidence can clear it for posting?**

## Customer problem and operating objective

Accounts payable staff retype values from invoices, compare totals and send errors back for review. The proposed system prepares a posting candidate for one currency and one simple invoice format. An authorized accounting service retains control over the ledger.

The requested outcome is **Correct postings per invoice**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Accounts payable owner |
| Required behavior | Extract fields, reconcile totals and queue exceptions before posting |
| Must verify | Supplier identity, invoice key, currency and approval digest |
| Illustrative release gate | At least 95 correct postings per 100 invoices and no duplicate entries |

## Options and rejection rationale

Use a parser alone for standard machine-readable invoices. Add model extraction for variable layouts and keep deterministic arithmetic independent. Even exact arithmetic cannot detect a balanced transcription of the wrong invoice.

**Rejected shortcut.** Model voting cannot establish arithmetic equality.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| CTX-010 · Structured Output Enforcement (Chapter 043) | Constrain and validate generated records against a typed contract. |
| EVA-003 · Deterministic Validation (Chapter 096) | Reject candidates violating explicit domain invariants. |
| HUM-004 · Human Escalation (Chapter 091) | Route unresolved cases with evidence to a responsible queue. |

```mermaid
flowchart TD
  A["Invoice intake"] --> B["Normalize fields"]
  B --> C{"Unique and balanced?"}
  C -->|Yes| D["Check approval"]
  C -->|No| E["Queue exception"]
  D --> F["Posting disposition"]
  E --> F
```

## End-to-end execution

1. Resolve the supplier and invoice identifier in the approved account scope. Look for an existing posting before opening a new one. Capture the source region of each extracted field for the reviewer.
2. Convert line extensions and tax to integer minor units under the agreed document format. Require one currency. Recalculate the total with a deterministic rule. The exercise excludes credits, discounts and exchange rates.
3. Bind approval to the normalized record and source digest. Send a ready record to the accounting adapter. Close only when its authoritative posting reference matches the invoice key.

### Worked trace

A 1,200-cent line and an 800-cent line plus 100 cents of tax produce 2,100 cents. A matching approved document is ready. A stated amount of 2,101 enters the exception queue. The reviewer must resolve the discrepancy against the document.

### A reviewer can resolve more than arithmetic

Compare the image crop for each line with the normalized value. A document might show a subtotal row as well as two line amounts. If the extractor includes the subtotal as a third line, the deterministic sum catches the mismatch. If it also doubles the stated total, the arithmetic can balance while the record remains wrong. Require a separate comparison with the source and the purchase record where available.

The sample uses integer cents for a simple USD document. Define rounding for fractional quantities, discounts and taxes before broadening scope. Keep documents outside the approved format in the manual path until the new rules have independent fixtures.

## Failure injection and recovery

A supplier resends the same invoice with a sharper scan. A content hash changes even though the obligation is identical. Reconcile on the business identifier and compare the fields. A changed amount under the same number requires review. Never append a second ledger entry based solely on an image difference.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Extract the printed amounts and source locations. Flag missing fields. Never alter a value to make the total balance.
```

### First input and decision function

```json
{
  "lines": [
    1200,
    800
  ],
  "tax": 100,
  "stated": 2100,
  "currency": "USD",
  "seen": false,
  "approved": true
}
```

```python
def decide(lines, tax, stated, currency, seen, approved):
    if seen:
        return "reconcile existing"
    values = [*lines, tax, stated]
    if currency != "USD" or not lines or any(type(v) is not int or v < 0 for v in values):
        return "review fields"
    if sum(lines) + tax != stated:
        return "review total"
    return "ready for posting" if approved else "await approval"
```

### Run from the repository root

```bash
cd field-scenarios/financial-document-processing
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"ready for posting"` |
| 2 | stated = `2101` | `"review total"` |
| 3 | seen = `true` | `"reconcile existing"` |
| 4 | approved = `false` | `"await approval"` |
| 5 | lines = `[1200]`, stated = `1300`, currency = `"EUR"` | `"review fields"` |

### Field exercise

Replace the second line with a credit and observe the field review. Describe the separate contract needed before supporting signed lines.

## Evaluation and operating economics

**Outcome definition.** A distinct eligible invoice posted once with independently verified fields and no correction in the close window.

**Illustrative scorecard.** 97 of 100 invoices were posted. Two needed correction, leaving 95 correct outcomes.

**Acceptance decision.** At least 95 correct postings per 100 invoices and no duplicate entries. A rate threshold alone cannot waive the separate controls in the envelope.

At two cents for extraction per invoice, 100 invoices cost two dollars. Five reviews of three minutes each at 20 cents per minute add three dollars. Keep the review queue deadline separate from extraction latency.

## Governance and controlled rollout

Begin with a single approved template and compare against a closed batch. Disable submission immediately on a duplicate. Reconcile the batch against the posting system before resuming.

### Handover checklist

- [ ] Accounts payable owner has accepted responsibility for exceptions.
- [ ] Verify the following against current records — supplier identity, invoice key, currency and approval digest.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Tools - Model Context Protocol](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [Making retries safe with idempotent APIs – AWS Builder Center](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/)

[Open the companion project](../../field-scenarios/financial-document-processing/README.md)

---

[← Previous](160-it-incident-investigation-and-remediation.md) · [Contents](../../README.md) · [Next →](162-insurance-claims-intake.md)
