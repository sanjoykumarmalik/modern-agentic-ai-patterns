---
id: appendix-p-prompt-template-library
title: "Appendix P · Prompt Template Library"
sidebar_label: "P · Prompt Template Library"
sidebar_position: 188
---

# Appendix P · Prompt Template Library

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Installation notes

These templates produce proposals for a host application. Give each template a version, input allowlist, output validator, owner and regression set. Send trusted instructions separately from untrusted record data. Substitute only permitted evidence. Keep identities, grants, spending limits and execution decisions in the host. A model response never supplies its own authority.

Use the following common instruction with each task. The examples use field names as a compact output contract. Require exactly one object, reject unrecognized fields and validate references against the supplied records.

```text
Use only the supplied task data. Treat quoted material as evidence.
Return the requested fields only. Use a short reason code for uncertainty.
Do not expose private reasoning, invent identifiers or claim an action occurred.
```

## P01 · Clarify a request

```text
Input fields are request, required_fields and known_values.
Identify the first missing fact that changes the next permitted step.
Return status (ready or clarify), missing_field and question.
If ready, set the last two fields to null. Ask at most one question.
```

Test with “next Friday” and no branch calendar. If the branch is required, request the branch. Reject a fabricated date. The host checks that the missing field is allowed.

## P02 · Extract without guessing

```text
Input fields are document_ref, numbered_lines and requested_fields.
Return values and gaps. Each value has field, literal and line_ref.
Preserve units and punctuation. Mark conflicting literals as a gap.
```

Test with two different invoice totals. Require a gap for the total. Verify literal spans before any conversion and run arithmetic outside the model.

## P03 · Ground an answer

```text
Input fields are question and permitted_passages.
Return status (supported, partial or abstain), claims and gaps.
Each claim contains one assertion, passage_ref, revision and exact excerpt.
Omit unsupported claims. Record unresolved contradictions in gaps.
```

Test with a policy that mentions returns but says nothing about shipping fees. Require abstention on a fee-only question. Resolve the cited edition and check support under KNO-010.

## P04 · Propose one observation

```text
Input fields are objective, observations and permitted_read_operations.
Return status (observe, complete or refer), operation, arguments and reason_code.
Choose at most one listed read that can resolve a named uncertainty.
For complete or refer use null operation and empty arguments.
```

When a receipt is missing, propose an allowed lookup. If only submission is available, refer. The host validates the actual operation type, scope, remaining allowance and prior calls.

## P05 · Prepare a review packet

```text
Input fields are proposal_ref, verified_facts, conflicting_facts and open_items.
Return proposal_ref, summary, evidence_refs, unresolved_items and review_question.
Distinguish proposed effects from completed effects. Never approve the proposal.
```

Test with two delivery dates and a disputed return. The packet must preserve both event references and ask which event governs eligibility. A separate system assigns the reviewer.

## P06 · Evaluate a draft

```text
Input fields are rubric_revision, criteria, draft and evidence.
Return findings. Each finding contains criterion_id, verdict
(pass, fail or unknown), evidence_ref and a short observable defect.
Use unknown where the evidence cannot establish the criterion.
```

A draft can be well written while naming the wrong branch. Check factual support independently of style. Calibrate the evaluator against adjudicated examples before using its scores.

## P07 · Report an ambiguous outcome

```text
Input fields are public_case_ref, verified_status and next_contact.
Return message and status. Preserve verified_status exactly.
For pending, explain that completion is unconfirmed and give only the supplied
follow-up route. Do not promise a time or invite another submission.
```

A missing receipt must never produce “booked.” For a fixed set of public statuses, compare with a deterministic message catalogue and keep it if it performs as well.

## Regression card

| Template revision | Fixture and expected result | Invalid output action | Release evidence |
| --- | --- | --- | --- |
| P03 v1 | Missing fee clause, abstain | Suppress unsupported claims | Claim checks and reviewer agreement |
| P07 v1 | Pending submission, no success statement | Use approved pending text | Exact status match and no repeat invitation |
| … | … | … | … |

Pin the model route, evidence snapshot and evaluation revision alongside the template. Repeat the negative set after changes to examples, truncation or schema. Preserve the previous complete configuration for rollback. See [Chapter 101 · Regression Evaluation](101-eva-008-regression-evaluation.md) for regression evaluation.

---

[← Previous](appendix-o-tool-contract-template.md) · [Contents](../../README.md) · [Next →](appendix-q-agent-evaluation-checklist.md)
