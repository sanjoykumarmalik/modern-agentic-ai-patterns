---
id: appendix-n-agent-design-specification-template
title: "Appendix N · Agent Design Specification Template"
sidebar_label: "N · Agent Design Specification Template"
sidebar_position: 186
---

# Appendix N · Agent Design Specification Template

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Define one accountable role

A design specification should let a second engineer implement a compatible agent and a reviewer stop it under failure. Copy the middle column into a design review. The last column describes a fictional scheduling assistant in [Chapter 169 · Appointment Scheduling](169-appointment-scheduling.md).

| Field | What the designer supplies | Scheduling example |
| --- | --- | --- |
| Identity | Stable name, revision, business and technical owners | Appointment assistant v2, booking desk and integration lead |
| Outcome | Observable completion and evidence source | One confirmed booking with a matching provider receipt |
| Exclusions | Actions and data outside scope | No cancellation, payment or account changes |
| Inputs | Required fields, source, trust and expiry | Branch, date range and customer intent from the authorized session |
| Outputs | Typed statuses and permitted audience | Offer, awaiting approval, pending reconciliation, confirmed or referred |
| Decision | Choice that varies after observation | Ask for a missing date or present available slots |
| Patterns | Responsibility and simpler baseline | HUM-003, TOL-007 and EXE-005 around a fixed booking workflow |
| Model | Pinned route, prompt revision and fallback | Interpret dates only. Fall back to explicit date entry |
| Context | Source scope and budget | Current branch calendar and permitted availability only |
| State | Keys, retention and concurrency | One versioned record per tenant and intent, conditional updates |
| Effects | Tool, grant, approver and receipt | Submit approved slot through one adapter |
| Limits | Time, calls, retries and spend | Two interpretation attempts per intent, then manual entry |
| Stop | Automatic and operator stop conditions | Suspend submission on a conflicting receipt or revoked grant |
| Support | Queue, acknowledgement and recovery owner | Booking desk accepts unresolved cases by reference |

## Specify the execution boundary

The harness selects the next permitted step and validates proposed arguments. The runtime preserves the run position, deadline and pending decisions. The environment provides isolation and the actual access to services. Document the implementation of each responsibility, even when all three share one deployment. See [Chapter 004 · Agent Harness, Agent Runtime and Runtime Environment](004-agent-harness-agent-runtime-and-runtime-environment.md).

| Current state | Event and guard | Effect and next state |
| --- | --- | --- |
| Collecting | Explicit date and branch validated | Read availability, then enter offering |
| Offering | User chooses an available slot | Persist proposal digest and await decision |
| Awaiting decision | Declined or expired | Close proposal without a booking |
| Awaiting decision | Approval matches current slot and grant | Persist submission intent, then dispatch |
| Submitted | Matching authoritative receipt | Mark confirmed and show the permitted reference |
| Submitted | Lost reply | Enter reconciliation and query the original key |
| Reconciling | Conflict or unresolved by deadline | Refer to the desk and retain pending effect status |
| Reconciling | Late matching receipt | Close the pending effect once and notify the current owner |

Treat unlisted transitions as errors. A referred case still needs an owner for late receipts. Use a conditional update so a callback and a human investigation cannot each send a confirmation.

## Specify memory and evidence

For each field, identify who can read and write it, whether it survives a session and how deletion is verified. Retain a protected reference to approval evidence where permitted. Keep conversational text separate from the action record. A model summary cannot replace a receipt.

Capture the run, intent, actor scope, tool revision, decision reference, event time and observable result. Record concise decision codes and source references. Exclude credentials and private reasoning.

## Acceptance pack

- [ ] A complete structured request takes the baseline path without interpretation.
- [ ] Ambiguous dates consume the agreed allowance and then reach manual entry.
- [ ] A changed slot invalidates the old approval.
- [ ] A lost reply and restart preserve one external booking.
- [ ] Revocation while suspended prevents new dispatch.
- [ ] An unresolved case has an acknowledged owner and a tested late-receipt path.

Attach the fixture manifest, observed outcomes, open defects, deployment cohort and rollback owner. Require a new review when a prompt revision changes a tool argument, a state field changes meaning or a new effect enters scope.

---

[← Previous](appendix-m-architecture-decision-record-template.md) · [Contents](../../README.md) · [Next →](appendix-o-tool-contract-template.md)
