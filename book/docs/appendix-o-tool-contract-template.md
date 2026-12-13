---
id: appendix-o-tool-contract-template
title: "Appendix O · Tool Contract Template"
sidebar_label: "O · Tool Contract Template"
sidebar_position: 187
---

# Appendix O · Tool Contract Template

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Specify the operation before exposing it

Copy one contract for each operation revision. Give read and write operations different names, grants and failure semantics. Review [Chapter 044 · Typed Tool Invocation](044-tol-001-typed-tool-invocation.md) for typed calls and [Chapter 050 · Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) for repeated effects.

| Contract field | Required decision |
| --- | --- |
| Identity | Stable operation name, revision, owner, support route and retirement date |
| Intent | One permitted business effect, explicit exclusions and authoritative record |
| Caller | Authenticated principal, tenant derivation and delegated scope |
| Arguments | Types, units, formats, bounds, required fields and unknown-field policy |
| Preconditions | Current resource version, decision reference, expiry and permitted target |
| Result | Discriminated status, receipt, evidence source and allowed audience |
| Error semantics | What can be inferred about commit for each response |
| Replay | Key authority, uniqueness scope, payload binding and retention horizon |
| Time | Admission deadline, provider timeout, reconciliation and late events |
| Capacity | Per-tenant rate, concurrency and charge limits |
| Data | Classification, redaction, storage, expiry and audit requirements |
| Change | Compatibility tests, migration period, rollback reader and owner |

## Worked contract · booking.submit v2

The model may propose a slot. The harness builds the submission from a protected proposal. Reject extra arguments. Treat identifiers as opaque bounded strings. The adapter resolves the authenticated tenant and actor from the current session and checks that each reference belongs to them. The following synthetic values illustrate the wire format.

```json
{
  "intent_ref": "i-72",
  "slot_ref": "s-14",
  "proposal_revision": 3,
  "approval_ref": "a-39"
}
```

Require all four fields. The revision is a positive integer. The three references must be nonempty strings of at most 64 characters. Resolve the canonical customer, branch, slot, time zone and terms from the stored proposal. Require a matching unexpired approval. An opaque reference by itself conveys no permission.

Reserve the key under tenant, operation and intent before the provider call. Bind it to a canonical digest of material terms. A duplicate in progress joins reconciliation. A changed digest conflicts. An identical completed request returns its permitted receipt after a current access check. Retain the mapping through the agreed replay horizon and stop automatic retries once the provider guarantee expires.

```json
{
  "status": "confirmed",
  "intent_ref": "i-72",
  "slot_ref": "s-14",
  "receipt_ref": "r-91"
}
```

## Result and recovery contract

| Status | What the caller knows | Permitted next step |
| --- | --- | --- |
| confirmed | Matching committed receipt exists | Present the authorized reference |
| rejected | Adapter proved this attempt never reached dispatch | Correct the failed prerequisite and reassess |
| conflict | Same intent has different material terms | Hold for reconciliation without another write |
| pending | Dispatch may have committed | Query by original intent and retain the owner |
| unavailable | No trustworthy outcome information | Treat a possible prior dispatch as pending |

A timeout is an observation about waiting. Its business interpretation depends on whether dispatch was possible. Preserve a distinct status for a new request denied while an older one remains unresolved.

## Consumer tests

1. Supply a missing slot, a fractional revision and an extra tenant field in separate requests. Expect rejection before provider access.
2. Submit two identical requests concurrently. Inspect the provider ledger for one effect and the same final receipt.
3. Reuse the key with a changed slot. Expect conflict even if the new slot is available.
4. Lose the response after provider commit. Recover the receipt without another booking.
5. Revoke read access before replay. Confirm no cached receipt is disclosed.
6. Resume after the retention horizon. Require reconciliation through the responsible desk.

Record observed results against both producer and consumer versions. Keep a reader for unresolved older intents until the migration owner proves that all have drained.

---

[← Previous](appendix-n-agent-design-specification-template.md) · [Contents](../../README.md) · [Next →](appendix-p-prompt-template-library.md)
