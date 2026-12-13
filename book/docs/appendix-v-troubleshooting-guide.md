---
id: appendix-v-troubleshooting-guide
title: "Appendix V · Troubleshooting Guide"
sidebar_label: "V · Troubleshooting Guide"
sidebar_position: 194
---

# Appendix V · Troubleshooting Guide

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Establish the state before acting

First identify the customer-visible effect that might still occur. If a duplicate, disclosure or unauthorized write is possible, involve the designated incident owner and suspend the affected route under the approved runbook. Preserve the restricted evidence needed to reconcile outstanding work. Avoid replaying a live request merely to obtain a clearer trace.

Collect the case reference, tenant scope, intent key, run and attempt identifiers, release manifest, last verified state, business deadline and current owner. Compare a failing case with a successful case from the same cohort. Use [Chapter 160 · IT Incident Investigation and Remediation](160-it-incident-investigation-and-remediation.md) for an incident rehearsal.

## Symptom guide

| Symptom | Inspect first | Safe next step | Recovery evidence |
| --- | --- | --- | --- |
| Customer sees pending after success | Provider receipt versus local case revision | Reconcile the original key | One matching effect and current status |
| Duplicate reservation | Intent mapping across caller, worker and provider | Stop new submissions and assign both receipts | Owner resolves the extra effect and verifies the customer record |
| Correct answer, wrong citation | Passage ID, revision and quoted span | Withhold unsupported claim | Claim verified against current authorized source |
| Stale policy after refresh | Index revision, memory and cache separately | Bypass stale copies under current permissions | Withdrawn edition absent on repeat query |
| Empty search for one group | Current entitlement and source routing | Ask the steward to verify access | Authorized fixture passes and denied fixture stays denied |
| Repeated tool calls | Argument digest, observations and remaining allowance | Stop repeated actions and retain last good state | Bounded run exits on unchanged evidence |
| Resume never occurs | Suspension ID, decision expiry and queue acknowledgement | Reconcile the stored callback before reissuing | One accepted transition |
| Slow tail with normal model time | Queue delay and downstream spans | Limit admission or isolate a saturated dependency | Oldest work age and tail delay recover |
| Cost spike with steady demand | Attempts per outcome, context size and model mix | Narrow the affected route within the envelope | Reconciled spend per successful case |
| One tenant degrades | Capacity partition and per-tenant release version | Halt cohort expansion | Affected tenant returns to target |
| Approvals fail after deployment | Payload canonicalization and pinned schema | Retain approved old reader or request a fresh decision | Original meaning preserved or new consent recorded |
| Evaluation score rises while customers complain | Cohort definition, exclusions and reopenings | Audit paired cases with the service owner | Corrected denominator and verified outcomes |

## Worked diagnosis · The queue says done

At 10:00 the desk approves slot S2. At 10:01 the provider receives intent B7. The worker times out and at 10:02 a queue dashboard reports that the message has been consumed. At 10:03 the customer still sees pending. All times are illustrative and on the same clock.

1. Inspect the queue receipt. It proves delivery to the consumer only to the extent defined by that queue’s contract.
2. Ask the authorized reconciliation reader for B7. A matching slot and receipt establish the business result. A different slot calls for review. An inconclusive response keeps the case pending.
3. Compare the case version with the last recorded transition. If the provider confirms S2 and the local projection is stale, update the projection conditionally. Check whether notification has already occurred.
4. Verify the customer-facing view and the provider record together. Preserve the original lost-reply case for regression testing under TOL-007 and EXE-005.

## Return to service

Record the affected interval, cases reconciled, remaining unknown effects, owner of each unknown, containment change and exact restoration probe. Resume a limited cohort only after the designated owner accepts the evidence. Continue monitoring delayed callbacks through the agreed horizon. In the incident review, distinguish the initial fault, the amplification mechanism and the missing observation that delayed diagnosis.

---

[← Previous](appendix-u-customer-discovery-questionnaire.md) · [Contents](../../README.md) · [Next →](appendix-w-glossary.md)
