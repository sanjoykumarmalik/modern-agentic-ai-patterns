---
id: appendix-e-pattern-composition-matrix
title: "Appendix E · Pattern Composition Matrix"
sidebar_label: "E · Pattern Composition Matrix"
sidebar_position: 177
---

# Appendix E · Pattern Composition Matrix

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Design the handoff

A useful composition explains where responsibility moves. Draw a box around the operation with an external effect. Work backwards to find the evidence needed for that effect, then forwards to find the record that proves what happened. Use the matrix to rehearse the failure at the join.

The codes identify participating patterns. Their printed order does not imply runtime order. An enclosing control such as tenant isolation applies before, during and after a retrieval step. A reviewer can remain dormant throughout a successful routine case.

## Field compositions

| Exercise | Pattern set | How they interact | Handoff contract | Break the join |
| --- | --- | --- | --- | --- |
| [157 · Customer Service and Return Exceptions](157-customer-service-and-return-exceptions.md) | ARC-006, KNO-001, HUM-004 | Rules select a routine path. Retrieval supplies the edition for an explanation. | Order revision, effective rule and disputed event go to the supervisor. | Change the delivery date after lookup. Suppress the old offer. |
| [158 · Enterprise Knowledge Assistant](158-enterprise-knowledge-assistant.md) | SEC-006, KNO-001, KNO-010 | Tenant filter encloses search and citation resolution. | Passage ID, grant revision and quoted span travel with each claim. | Withdraw permission after drafting. Withhold the answer. |
| [159 · Software Engineering Agent](159-software-engineering-agent.md) | PLN-001, TOL-008, EVA-006 | Planner defines a patch and acceptance tests. Disposable execution produces evidence for review. | Base commit, candidate digest and test log must identify the same tree. | Change the base after tests. Require another run. |
| [160 · IT Incident Investigation and Remediation](160-it-incident-investigation-and-remediation.md) | REA-001, HUM-003, REL-002 | Observation drives the next diagnostic step. The deadline bounds every call, including approved action. | Runbook revision, target, expiry and recovery probe travel together. | Expire consent during the wait. Recheck before dispatch. |
| [161 · Financial Document Processing](161-financial-document-processing.md) | CTX-010, EVA-003, HUM-004 | Structured extraction precedes arithmetic. Failed checks leave the posting path. | Currency, minor units and line references reach the exception desk. | Change one tax line. Hold the invoice even if the shape passes. |
| [162 · Insurance Claims Intake](162-insurance-claims-intake.md) | KNO-009, HUM-001, SEC-008 | Independent questions collect evidence. An adjuster accepts the assembled pack. | Attach a manifest, missing items and review event to the audit record. | Remove one attachment. Preserve an incomplete status. |
| [163 · Healthcare Administration](163-healthcare-administration.md) | SEC-007, EVA-003, HUM-004 | Redact before model exposure. Authorized validation checks required fields against the protected record. | Use a case token and missing-field codes for staff routing. | Remove a mandatory field. Route without copying the raw referral. |
| [164 · Supply Chain Exceptions](164-supply-chain-exceptions.md) | EXE-003, PLN-003, EXE-007 | Inventory events invalidate plans. Compensation releases superseded holds. | Pair each reservation receipt with its plan generation. | Replay the old event. Keep the replacement reservation. |
| [165 · Procurement Approvals](165-procurement-approvals.md) | EXE-008, HUM-006, SEC-008 | Parallel collection closes on a declared supplier set. Independent review follows comparison. | Bid manifest, rubric version and distinct proposer and reviewer identities enter the record. | Let the proposer return as reviewer. Block release. |
| [166 · Regulatory Compliance Assistance](166-regulatory-compliance-assistance.md) | KNO-011, KNO-010, HUM-001 | Routing fixes jurisdiction and edition. Citation checks precede expert interpretation. | Bind the provision, effective date and unresolved question to the draft. | Supply a correct quote from a future edition. Reject it. |
| [167 · Enterprise Research Assistant](167-enterprise-research-assistant.md) | MAC-001, KNO-007, REL-007 | Coordinator partitions questions. Federated results rejoin under a shared allowance. | Return source authority, evidence gaps and remaining budget with each result. | Exhaust the allowance mid-search. Mark partial coverage. |
| [168 · Sales and Lead Qualification](168-sales-and-lead-qualification.md) | MEM-001, EVA-003, MAC-004 | Session evidence fills qualification fields. Ownership transfers after validation. | Named recipient acknowledges the validated lead revision. | Lose acknowledgement. Reconcile ownership before another transfer. |
| [169 · Appointment Scheduling](169-appointment-scheduling.md) | HUM-003, TOL-007, EXE-005 | Approval fixes intent. Durable execution reconciles the original key across recovery. | Carry slot, customer, approval digest and provider receipt across restarts. | Stop after commit. Recover one confirmed appointment. |
| [170 · Data Engineering and Analytics](170-data-engineering-and-analytics.md) | PLN-004, EXE-002, EVA-006 | Planner records prerequisites. Scheduler releases ready nodes and tests gate publication. | Input snapshot, query digest and result checks identify the report. | Invalidate a parent. Prevent publication by a stale child. |
| [171 · Enterprise Employee Onboarding](171-enterprise-employee-onboarding.md) | EXE-006, SEC-003, EXE-007 | Suspension preserves the request. Scoped grants follow a fresh decision and receipts support reversal. | Bind employee, start date and each grant receipt to the case. | Cancel after one grant. Reconcile revocation before closing. |
| [172 · Operating a Multi-Agent Enterprise Platform](172-operating-a-multi-agent-enterprise-platform.md) | PLT-002, PLT-007, SEC-006, OPS-008 | Registry pins a domain version. Tenant boundaries enclose each cohort decision. | Propagate tenant, domain, version and cohort with each run. | Change tenant during delegation. Deny and halt cohort expansion. |


## Combinations that need a single owner

| Combination | Failure caused by independent control | Arbitration rule |
| --- | --- | --- |
| REL-001 with EXE-005 | Runtime replay starts a second retry allowance | One operation ledger owns the total attempts across restarts |
| MAC-001 with REL-007 | Every worker believes it owns the full budget | Reserve from a shared balance before dispatch and settle actual use |
| FIN-003 with SEC-006 | A similar question reuses another tenant’s answer | Partition by authority and evidence revision, then recheck access on a hit |
| HUM-003 with PLN-003 | Replanning changes the target after approval | Treat changed effects as new proposals and invalidate old consent |
| OPS-007 with TOL-005 | A shadow reaches a live write adapter | Give the shadow a separate simulated sink with no production write capability |

## Rehearse a booking recovery

1. The operator approves intent B7 for slot S2. Persist the canonical proposal and its approval reference before calling the provider.
2. The provider commits B7 and the network drops the reply. Record an unknown outcome. The recovery worker reads B7 from durable state.
3. Query by B7. A matching receipt closes the case. A different slot under B7 is a conflict requiring review. An inconclusive query leaves the case open.
4. Submit S3 under the same key in the test environment. Expect rejection even if the original approval has time left. A new slot needs a new proposal and a decision about the existing booking.

The test passes when one external booking remains, its slot matches the approved request and the case history explains every attempted call. A single successful HTTP response is insufficient evidence.

## Workshop record

Copy one row into the engagement record. Add the producer, recipient, schema revision, authority boundary, expiry, duplicate policy and person who resolves ambiguity. Remove each proposed pattern in turn. If the same external state and evidence survive the failure exercise without it, document the simpler composition.

---

[← Previous](appendix-d-pattern-comparison-matrix.md) · [Contents](../../README.md) · [Next →](appendix-f-pattern-dependency-matrix.md)
