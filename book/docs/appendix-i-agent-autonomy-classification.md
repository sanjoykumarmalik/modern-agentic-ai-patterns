---
id: appendix-i-agent-autonomy-classification
title: "Appendix I · Agent Autonomy Classification"
sidebar_label: "I · Agent Autonomy Classification"
sidebar_position: 181
---

# Appendix I · Agent Autonomy Classification

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Classify the operation

Use this handbook’s A0–A3 scale to describe who controls a particular effect. A conversation may contain all four levels. A model that drafts a message and a worker that sends it perform different operations even if the user sees one button. Apply the distinction in [Chapter 150 · Autonomy by Risk Class](150-autonomy-by-risk-class.md) to every tool, scheduled continuation and queue consumer.

| Level | Authority | Example | Proof before release |
| --- | --- | --- | --- |
| A0 · Inform | Read permitted evidence and report observations | Display current appointment status | Denied record stays hidden and no business change occurs |
| A1 · Propose | Prepare a candidate that someone else can choose to execute | Draft a replacement appointment | Draft cannot invoke a booking adapter or trigger a downstream write |
| A2 · Act after approval | Perform only the effect bound to the current decision | Move the appointment to the confirmed slot | Verify actor, tenant, target, payload, expiry and unused decision |
| A3 · Act within a revocable scope | Execute a defined class of operations without individual confirmations | Apply a reversible internal queue tag | Enforce action allowlist, volume ceiling, live revocation and recovery |

These labels are an editorial convention. A3 carries no general authority. A0 can still involve sensitive reads and requires current access checks.

## Boundary questions

1. Follow the output to its last consumer. Does a saved draft trigger a mail rule? If so, classify the send separately and remove the automatic trigger until authorized.
2. Identify who makes the final choice. If the operator copies the draft into an independent system, the assistant proposes. If the operator approves and the assistant executes, the execution is A2.
3. Inspect the scope of advance authority. A standing grant for internal tags does not include customer communications. A grant without a working revocation mechanism fails the A3 design check.
4. Reassess after a retry, delegation or resume. Any change in tenant, action, target or material terms requires a fresh authority decision.

## Authority schedule

| Operation | Level | Scope and owner | Intervention | Required evidence |
| --- | --- | --- | --- | --- |
| Read availability | A0 | Current branch, service desk | Deny unauthorized calendar | Source and observation time |
| Recommend a slot | A1 | Requested date range, scheduler | Discard proposal | Proposed slot and assumptions |
| Confirm booking | A2 | One exact customer intent, authorized customer | Expire or decline before dispatch | Bound decision and matching receipt |
| Tag the case | A3 | Named queues only, operations lead | Disable grant and restore prior tag | Previous state, grant revision and change receipt |
| Your operation | … | … | … | … |

For each row also record the risk class, maximum volume, grant lifetime, incident owner and behavior during an authority-service outage. A missing row grants nothing.

## Exercise a promotion

A desk wants to move routine tagging from A2 to A3. Start in proposal mode and compare recommendations with accepted tags. As an illustrative pilot, require at least 98 correct tags in 100 independently reviewed eligible cases, zero writes outside scope and demonstrated reversal. A result of 99 correct tags with one unauthorized queue change fails the scope condition.

Limit the first grant to one team and a named tag set. Pause the worker after it dequeues an item. Revoke the grant, resume the worker and check that the adapter refuses the write. Restore service in proposal mode. Reconcile items already in flight individually before granting more authority.

## Record the decision

Capture the operation, previous and proposed levels, approving owner, evidence window, unresolved failures, expiry and fallback. Use HUM-005 for evidence-based changes, HUM-003 for an exact approval and SEC-001 for enforcement. Review the schedule when tool behavior changes, especially when a former draft operation acquires a side effect.

---

[← Previous](appendix-h-agentic-ai-anti-pattern-catalogue.md) · [Contents](../../README.md) · [Next →](appendix-j-agent-risk-classification.md)
