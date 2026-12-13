---
id: appendix-m-architecture-decision-record-template
title: "Appendix M · Architecture Decision Record Template"
sidebar_label: "M · Architecture Decision Record Template"
sidebar_position: 185
---

# Appendix M · Architecture Decision Record Template

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Copy this decision record

Give one consequential choice a permanent identifier. Keep the evidence available to authorized successors. When a later decision reverses an accepted one, link both records and preserve the original rationale. See [Chapter 154 · Comparing Quality, Latency and Cost](154-comparing-quality-latency-and-cost.md) for a comparison method.

| Metadata | Entry |
| --- | --- |
| ADR ID and decision title | … |
| Status, effective date and review trigger | Proposed, accepted, rejected or superseded |
| Owner, reviewers and decision authority | … |
| Scope, environment and envelope revision | … |
| Supersedes or is superseded by | … |
| Evidence manifest and access owner | … |

### Context and forces

Describe the failed customer outcome, current process, observation window and affected population. Separate measured facts from assumptions. State which hard constraints eliminate a design and which preferences decide between the survivors.

### Options considered

| Option including baseline | Evidence for and against | Operating burden | Reason retained or rejected |
| --- | --- | --- | --- |
| … | … | … | … |

### Decision and consequences

Write one sentence naming the action, boundary and owner. Identify where state lives, who authorizes effects, what happens after an ambiguous result and who pays for recovery. Record the strongest objection and the evidence that would change the choice.

### Execution and reversal

| Stage | Admission evidence | Stop signal | Owner and recovery step |
| --- | --- | --- | --- |
| Shadow | … | … | … |
| Limited release | … | … | … |
| Expansion | … | … | … |

Include suspended work, callbacks and irreversible effects in the reversal plan. A traffic switch affects new requests. Explain how existing work reaches a safe disposition.

## Worked record · ADR-017

**Proposed for a synthetic booking pilot.** The scheduling owner must choose how to handle a missing provider response after confirmation. The envelope permits one booking per intent. The integration team can query the provider by intent key, but a recent commit may appear late.

| Option | Disposition |
| --- | --- |
| Retry with a fresh key | Reject. A prior commit can survive the timeout |
| Refer every timeout to staff | Retain as fallback when provider evidence is unavailable |
| Persist the intent and reconcile with the same key | Pilot after key retention and lookup semantics are verified |

**Decision.** The integration owner will persist the approved intent before dispatch and use TOL-007 with EXE-005 to reconcile an interrupted submission. HUM-003 binds approval to the slot. Only a matching authoritative receipt permits confirmation. A conflict, uncertain lookup or expired key goes to staff.

**Cost and objection.** This choice adds storage, reconciliation reads and a pending state visible to customers. The desk argues that a manual queue would be simpler at low volume. Measure unresolved cases and staff minutes per confirmed appointment against that alternative.

**Admission.** Simulate a lost response, restart and duplicate callback. Require one provider booking and a matching case receipt. Confirm access checks still apply after resume. Obtain the provider’s retention terms before enabling a live route.

**Reversal.** On a duplicate or a mismatched slot, suspend new automated submissions. Keep the reconciliation reader available. Assign every unknown intent to the desk and check the provider before another attempt. Preserve evidence of any completed effects. Reopen this decision if the provider changes its lookup or deduplication contract.

**Decision log.** Record names, authority, date, unresolved objections and the next review event here. The illustrative proposal carries no customer approval.

---

[← Previous](appendix-l-pattern-selection-worksheet.md) · [Contents](../../README.md) · [Next →](appendix-n-agent-design-specification-template.md)
