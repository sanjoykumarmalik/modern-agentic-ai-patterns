---
id: appendix-r-security-and-governance-checklist
title: "Appendix R · Security and Governance Checklist"
sidebar_label: "R · Security and Governance Checklist"
sidebar_position: 190
---

# Appendix R · Security and Governance Checklist

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Establish the review boundary

Identify the release, tenant population, data classes, model routes, tools and operational owners. Record the customer’s applicable policies and the people authorized to interpret them. This engineering checklist supplies evidence for that review. It makes no determination of legal compliance.

For every item record pass, fail, unknown or justified exclusion. An unresolved mandatory control holds the affected capability. Use synthetic identities and records in an isolated test environment.

## Identity and scope

- [ ] Map the initiating principal, service identity and delegated permissions at every hop.
- [ ] Resolve tenant membership from an authoritative source and preserve it through queues, caches and callbacks.
- [ ] Restrict each role to the operations and resources it needs. Demonstrate expiry and revocation.
- [ ] Test the same reference under two synthetic tenants. Confirm the unauthorized caller receives neither content nor a cached answer.
- [ ] Verify current authority again when a paused run resumes and before a side effect.

See [Chapter 118 · Tenant Isolation](118-sec-006-tenant-isolation.md) for tenant isolation. For an AWS implementation, review the service identities against [AWS IAM security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html).

## Data and model boundaries

- [ ] Inventory source, classification, authorized audience, retention period and deletion owner for every persisted field.
- [ ] Limit the evidence delivered to each model, tool, reviewer and monitoring destination.
- [ ] Keep retrieved material separate from trusted instructions. Verify that quoted text cannot grant an operation.
- [ ] Apply the same data restrictions to fallback routes, evaluation exports and support snapshots.
- [ ] Trace a synthetic marker through responses, errors, logs and backups. Record where it is permitted and where it must be absent.
- [ ] Demonstrate removal or expiry in derived indexes and caches as required by the approved lifecycle.

## Effect and governance boundaries

- [ ] Inventory direct writes and indirect effects such as a saved draft triggering an external send.
- [ ] Bind decisions to the actor, tenant, exact effect, revision and expiry. Test a changed target and a reused decision.
- [ ] Verify independent identities where separation of duties applies.
- [ ] Record the policy revision, decision code, effect reference and accountable owner in a protected audit record.
- [ ] Restrict audit access and verify that observers cannot modify the record they are reviewing.
- [ ] Test suspension of queued work and reconcile effects already dispatched.
- [ ] Assign incident, exception and residual-risk owners. Specify the expiry and review event of any permitted exception.

## Evidence register

| Control | Positive fixture | Negative fixture | Evidence | Decision owner |
| --- | --- | --- | --- | --- |
| Tenant isolation | Assigned reader sees synthetic record | Other tenant repeats the query | Access decision and response comparison | Identity lead |
| Approval binding | Exact approved proposal executes once | Slot changes during suspension | Decision digest and provider ledger | Booking lead |
| Data minimization | Authorized reviewer receives required fields | Diagnostic export omits restricted marker | Protected capture reference | Data steward |
| … | … | … | … | … |

In a review, choose one successful transaction and reconstruct who requested it, what was permitted, what actually happened and who could intervene. Repeat with a denied transaction. If the team cannot explain both using approved evidence, record the missing fact and keep the relevant gate open.

---

[← Previous](appendix-q-agent-evaluation-checklist.md) · [Contents](../../README.md) · [Next →](appendix-s-production-readiness-checklist.md)
