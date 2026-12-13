---
id: appendix-f-pattern-dependency-matrix
title: "Appendix F · Pattern Dependency Matrix"
sidebar_label: "F · Pattern Dependency Matrix"
sidebar_position: 178
---

# Appendix F · Pattern Dependency Matrix

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Separate a required capability from its implementation

A dependency is hard for an operation when its absence makes the promised result unsafe or unverifiable. It can be conditional on a branch. A customer who asks for an appointment preview needs a source of available slots. A customer who confirms a booking also needs a trustworthy record of the exact intent. An existing provider can supply that record without a new service.

Mark each requirement H for hard, C for conditional or O for optional. Record the condition in plain language. Treat missing evidence for a hard requirement as an unresolved release decision.

## Capability matrix

| Consumer | Kind and trigger | Required capability | Possible provider or substitute |
| --- | --- | --- | --- |
| REL-001 | C, replaying a write | Recognize prior completion or prove repetition is harmless | TOL-007 or a provider-enforced unique business key |
| EXE-005 | H, resuming a run | Recover the committed position and effect history | Durable workflow history or checkpoint plus reconciled journal |
| EXE-006 | H, accepting a callback | Bind the response to a live suspension and consume it once | Transactional case store with conditional update |
| HUM-006 | H, approving a proposal | Identify and distinguish maker and checker | Identity service and a role rule enforced at decision time |
| KNO-010 | H, releasing cited claims | Resolve the exact authorized evidence revision | Immutable snapshot or versioned source reader |
| FIN-003 | C, reusing scoped content | Revalidate audience, policy and freshness | Scoped cache with current permission lookup or bypass |
| MAC-001 | C, concurrent paid work | Bound aggregate exposure | REL-007 or fixed disjoint worker allowances |
| OPS-008 | H, increasing exposure | Attribute outcomes by cohort and restore a safe route | Versioned routing and cohort metrics |
| EVA-009 | H, scoring completion | Join decisions to observations after the agreed window | Business event ledger with stable case identity |
| FIN-008 | H, reporting unit cost | Match complete spend to the same outcome cohort | OPS-005 and EVA-009 or a reconciled offline extract |
| KNO-001 | O, ranking improvement | Reorder authorized evidence | Reranker or retain the tested baseline order |

## Dependency register for the field exercises

The middle columns name the provider and the operation to withhold. Read each row with the linked exercise. A failed prerequisite can close one branch while leaving another available.

| Exercise | Pattern set | Provider and evidence | When evidence is absent | Recovery probe |
| --- | --- | --- | --- | --- |
| [157 · Customer Service and Return Exceptions](157-customer-service-and-return-exceptions.md) | ARC-006, KNO-001, HUM-004 | Order service and policy steward supply a verified event and applicable edition. | Missing date blocks an offer. Send the unresolved event to staff. | Restore the order revision and replay both boundary dates. |
| [158 · Enterprise Knowledge Assistant](158-enterprise-knowledge-assistant.md) | SEC-006, KNO-001, KNO-010 | Identity service and corpus steward supply grants and immutable passage revisions. | Unavailable grants block search. Missing passage support blocks the affected claim. | Revoke a grant and show the old cache entry is unusable. |
| [159 · Software Engineering Agent](159-software-engineering-agent.md) | PLN-001, TOL-008, EVA-006 | Repository owner pins the source tree and independent tests. Runner supplies isolation. | Missing worker isolation blocks execution. Preserve the proposed diff for review. | Run a harmless fixture and prove the workspace is discarded. |
| [160 · IT Incident Investigation and Remediation](160-it-incident-investigation-and-remediation.md) | REA-001, HUM-003, REL-002 | Incident lead supplies target inventory, authorized runbook and remaining time. | Missing authority blocks changes. Continue only permitted observation. | Demonstrate the postcondition on the target named in the approval. |
| [161 · Financial Document Processing](161-financial-document-processing.md) | CTX-010, EVA-003, HUM-004 | Finance owner supplies currency precision and reconciliation rules. | Unknown precision blocks posting. Preserve the original strings. | Match a known invoice to its exact minor-unit total. |
| [162 · Insurance Claims Intake](162-insurance-claims-intake.md) | KNO-009, HUM-001, SEC-008 | Claims owner supplies the required evidence list and an accountable adjuster. | Unavailable review queue prevents a completed transfer. Retain the intake receipt. | Recover the queue and confirm exactly one assigned pack. |
| [163 · Healthcare Administration](163-healthcare-administration.md) | SEC-007, EVA-003, HUM-004 | Referral desk owns the required fields and protected case lookup. | Missing redaction service stops model use. Use approved staff intake. | Run a synthetic identifier through all permitted outputs and inspect logs. |
| [164 · Supply Chain Exceptions](164-supply-chain-exceptions.md) | EXE-003, PLN-003, EXE-007 | Inventory service supplies event generations and reversible hold identifiers. | Unknown hold state blocks release. Request reconciliation. | Match each obsolete hold to one confirmed release. |
| [165 · Procurement Approvals](165-procurement-approvals.md) | EXE-008, HUM-006, SEC-008 | Purchasing owner supplies the eligible bidder set and independent identities. | Missing role evidence blocks acceptance. Keep the comparison as a draft. | Use a distinct authorized reviewer and replay a self-review denial. |
| [166 · Regulatory Compliance Assistance](166-regulatory-compliance-assistance.md) | KNO-011, KNO-010, HUM-001 | Policy owner supplies jurisdiction, validity interval and provision history. | A gap in effective dates blocks a definitive answer. | Test one day on each side of the edition boundary. |
| [167 · Enterprise Research Assistant](167-enterprise-research-assistant.md) | MAC-001, KNO-007, REL-007 | Research lead supplies source permissions and a shared spending counter. | Loss of the counter blocks new paid work. Preserve prior findings. | Reconcile outstanding reservations before admitting another worker. |
| [168 · Sales and Lead Qualification](168-sales-and-lead-qualification.md) | MEM-001, EVA-003, MAC-004 | Sales operations supplies qualification rules and an ownership registry. | Unknown recipient blocks transfer. Keep the original owner accountable. | Resolve the transfer ID to a single current owner. |
| [169 · Appointment Scheduling](169-appointment-scheduling.md) | HUM-003, TOL-007, EXE-005 | Booking provider supplies stable intent lookup and matching receipt data. | Unknown commit state blocks a new booking attempt. | Recover a lost response and verify the confirmed slot. |
| [170 · Data Engineering and Analytics](170-data-engineering-and-analytics.md) | PLN-004, EXE-002, EVA-006 | Data owner supplies snapshot identifiers and a controlled fixture suite. | Missing input lineage blocks publication. Retain the last approved report with its date. | Rebuild from the pinned inputs and compare the result digest. |
| [171 · Enterprise Employee Onboarding](171-enterprise-employee-onboarding.md) | EXE-006, SEC-003, EXE-007 | Identity team supplies revocable grant receipts and a suspension store. | Missing revocation evidence keeps cancellation open. | Check actual entitlements after compensation and record residual access. |
| [172 · Operating a Multi-Agent Enterprise Platform](172-operating-a-multi-agent-enterprise-platform.md) | PLT-002, PLT-007, SEC-006, OPS-008 | Platform team supplies domain identities, a version registry and tenant-specific observations. | Missing cohort evidence stops promotion. Hold the previous approved route where safe. | Test a denied delegation and compare each tenant’s success rate. |


## Find cycles before deployment

A reviewer portal asks the paused agent to reconstruct the proposal. The agent waits for the portal to approve it. Both services can appear healthy while the case makes no progress. Persist a read-only proposal before suspension. Let the portal read the approved version of that schema independently and post a decision against its digest. Resume only after a conditional transition succeeds.

Test the repair with the worker stopped. The reviewer must still be able to inspect and decline the request. Restart the worker and deliver the callback twice. Expect one transition, no external action and a recorded duplicate.

## Handover worksheet

| Consumer and effect | Kind and trigger | Provider and version | Maximum age | Failure disposition | Proof and owner |
| --- | --- | --- | --- | --- | --- |
| Booking confirmation | H on submit | Intent reader v2 | Current on dispatch | Pending reconciliation | Lost-response replay, integration lead |
| … | … | … | … | … | … |

For every hard row, remove the provider in a controlled test. Confirm that the protected effect stops, the incident is observable and the named owner can restore service. If a fallback is proposed, repeat the same test against its permissions and evidence guarantees.

---

[← Previous](appendix-e-pattern-composition-matrix.md) · [Contents](../../README.md) · [Next →](appendix-g-pattern-selection-decision-trees.md)
