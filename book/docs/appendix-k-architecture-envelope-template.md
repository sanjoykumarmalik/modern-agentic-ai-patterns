---
id: appendix-k-architecture-envelope-template
title: "Appendix K · Architecture Envelope Template"
sidebar_label: "K · Architecture Envelope Template"
sidebar_position: 183
---

# Appendix K · Architecture Envelope Template

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Establish the boundary

An Architecture Envelope records the business, technical, operational, security, regulatory and economic constraints that a solution must satisfy in a particular setting. Copy the tables below into the engagement record. Replace every example limit with a figure agreed by its owner. The method and the per-run counterexample appear in [Chapter 009 · The Architecture Envelope for Agentic AI Systems](009-the-architecture-envelope-for-agentic-ai-systems.md).

| Record | Complete before review |
| --- | --- |
| Envelope ID, revision and effective interval | … |
| Customer, domain, environment and eligible cohort | … |
| Business owner and technical decision owner | … |
| Baseline, observation window and evidence location | … |
| Successful outcome, denominator and exclusions | … |
| Explicitly excluded actions and populations | … |
| Systems of record and precedence on disagreement | … |
| Known unknowns, owner and resolution date | … |

## Constraint register

Use H for a hard limit and P for a preference. An unknown H blocks the affected operation. Each row needs a unit, population, time window and measurement source. Where the limit concerns every operation, retain maximum values and a violation count alongside percentiles.

| ID | Dimension and property | H or P | Limit and scope | Test or observation | Owner and response |
| --- | --- | --- | --- | --- | --- |
| B1 | Business completion | … | … | … | … |
| T1 | Compatibility, load or timing | … | … | … | … |
| O1 | Recovery and intervention | … | … | … | … |
| S1 | Identity, data and action boundary | … | … | … | … |
| G1 | Applicable obligation and accountable interpretation | … | … | … | … |
| E1 | Spend and resource use | … | … | … | … |

For G1, record the approved source, effective edition, applicability decision and responsible reviewer. Avoid translating an informal assumption into a binding obligation. For E1, state whether costs include failed calls, shared capacity and staff intervention.

## Worked envelope for a booking pilot

The following limits illustrate a negotiation. They do not establish service guarantees.

| ID | Condition | Evidence and failure response |
| --- | --- | --- |
| B1 · H | At most one confirmed booking per approved intent | Drop the reply after commit and reconcile the provider ledger. Integration lead suspends writes on a duplicate |
| T1 · P | Acknowledge 95 percent of eligible requests within two seconds | Measure ingress to acknowledgement under the agreed peak load. Product lead reviews queueing separately from final completion |
| O1 · H | Assign unresolved writes to a named queue within five minutes | Disable receipt lookup and examine the queue acknowledgement. Duty lead takes over if delivery fails |
| S1 · H | Only the authorized tenant and approved slot may be used | Substitute a tenant or slot after approval. Adapter must refuse both |
| G1 · H | Pilot uses only the synthetic dataset approved for this environment | Data owner checks the manifest and blocks unlisted sources |
| E1 · H | At most four model calls and USD 0.05 reserved inference spend per run | Reserve before each call, including retries and resume. Runtime owner rejects any excess |

## Boundary exercise

After three calls the run has reserved USD 0.041. A fourth call requests USD 0.012. The count fits but the proposed total reaches USD 0.053. Refuse the call before dispatch. Repeat with two simultaneous workers each requesting USD 0.006. Both fit individually. Only one can reserve against the same remaining USD 0.009. Verify the ledger after a restart.

## Evidence and exception log

| Constraint | Tested revision and fixture | Observed result | Pass, fail or unknown | Owner, action and expiry |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

Record any proposed change as a new envelope revision with its rationale, authority, affected operations and rollback condition. Preserve the previous evidence. Re-run impacted tests and obtain a decision before extending scope. Rank preferences only among candidates that pass all applicable hard limits.

---

[← Previous](appendix-j-agent-risk-classification.md) · [Contents](../../README.md) · [Next →](appendix-l-pattern-selection-worksheet.md)
