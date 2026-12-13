---
id: appendix-h-agentic-ai-anti-pattern-catalogue
title: "Appendix H · Agentic AI Anti-Pattern Catalogue"
sidebar_label: "H · Agentic AI Anti-Pattern Catalogue"
sidebar_position: 180
---

# Appendix H · Agentic AI Anti-Pattern Catalogue

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Diagnose the recurring choice

An anti-pattern is a recurring design choice with a plausible local benefit and a predictable cost elsewhere. A single failed call is a symptom. Repeating every failed call without learning whether it committed is a design choice. Use the identifiers below in incident reviews. They refer to this appendix and carry no maturity claim.

## Control and coordination

| ID and tempting choice | Observable consequence | Repair | Regression exercise |
| --- | --- | --- | --- |
| AP-01 · Agent for every step | Routine cases pay for repeated interpretation | Preserve ARC-006 for verified inputs | A complete request finishes with zero model calls |
| AP-02 · Planner approves its own work | A plausible plan becomes its own authority | Apply PLN-006 and enforce SEC-001 at dispatch | Revoke permission after planning and expect denial |
| AP-03 · More agents for every slow task | Coordination time exceeds the useful work | Measure ARC-001 first, then split independent work | Serialize the same fixture and compare tail time and quality |
| AP-04 · Shared ownership | Two desks take action after a transfer | Require an acknowledged MAC-004 transition | Drop the acknowledgement and recover exactly one owner |
| AP-05 · Unlimited improvement | Revisions consume the customer deadline | Stop on a repeated failure and enforce REL-007 | Return identical feedback twice and preserve the best valid artifact |
| AP-06 · Same evidence, more votes | A correlated error wins unanimously | Check against an independent record with EVA-003 | Give every voter the same incorrect conversion |

## Evidence and memory

| ID and tempting choice | Observable consequence | Repair | Regression exercise |
| --- | --- | --- | --- |
| AP-07 · Everything in context | The relevant exception disappears under truncation | Reserve space and select evidence with CTX-009 and CTX-004 | Add a long irrelevant attachment and preserve the exception |
| AP-08 · Citation by proximity | A real passage sits beside an unsupported claim | Apply KNO-010 to each claim and revision | Change one quantity while keeping the citation |
| AP-09 · Remember every answer | A withdrawn rule returns through memory | Track authority and expiry with MEM-007 | Withdraw the rule between sessions and confirm suppression |
| AP-10 · Search until something agrees | Repeated queries manufacture apparent support | Bound repair and retain contradictory evidence | Return two authoritative conflicting editions and require resolution |
| AP-11 · Shared semantic cache | Similar questions expose restricted answers | Enforce SEC-006 and revalidate every hit | Repeat the question under a different authorized audience |
| AP-12 · Valid JSON means valid transaction | A well-formed invoice fails arithmetic | Follow CTX-010 with EVA-003 | Alter tax by one minor unit and hold the posting |

## Effects and recovery

| ID and tempting choice | Observable consequence | Repair | Regression exercise |
| --- | --- | --- | --- |
| AP-13 · Retry every timeout | One intent creates two reservations | Reconcile with TOL-007 before REL-001 | Lose the reply after commit |
| AP-14 · Checkpoint equals receipt | Local progress claims an unverified remote result | Journal effects under EXE-005 | Stop between provider commit and checkpoint |
| AP-15 · Consent follows the conversation | A new amount inherits an earlier approval | Bind HUM-003 to material fields and expiry | Change the amount after approval |
| AP-16 · Compensation always succeeds | A failed reversal disappears from the case | Keep EXE-007 open until reversal is confirmed | Reject the reversal and verify an operator receives the residual state |
| AP-17 · Timeout resets at every hop | A late child continues beyond the caller’s limit | Propagate REL-002 with a response reserve | Delay the queue beyond the remaining allowance |
| AP-18 · Backup at any cost | A fallback crosses an unapproved boundary | Admit REL-005 only under equivalent constraints | Remove the approved route and verify safe degradation |

## Evaluation and operations

| ID and tempting choice | Observable consequence | Repair | Regression exercise |
| --- | --- | --- | --- |
| AP-19 · A green trace means success | A completed run leaves the customer waiting | Join EVA-009 to the system of record | Supply a successful response and no corresponding booking |
| AP-20 · Spend per call as the target | Cheap calls hide retries and rework | Count all attempts under FIN-008 | Halve unit price and triple attempts with identical outcomes |
| AP-21 · Production shadow with live tools | A comparison sends a second message | Give OPS-007 a recording sink | Check both the mock ledger and the real outbox |
| AP-22 · Fleet average as release gate | A small tenant loses service unnoticed | Gate OPS-008 by exposed cohort | Degrade one small tenant while improving the overall rate |
| AP-23 · Logs as unrestricted memory | Operators see unnecessary customer detail | Redact at collection with SEC-007 and restrict access | Trace a synthetic marker through exports and error paths |
| AP-24 · Stop button at intake only | Queued writes continue after suspension | Apply SEC-009 again at the effect boundary | Pause after enqueue and verify no new dispatch |

## Run a repair review

A service team sees duplicate labels after a worker restart. AP-13 and AP-14 both fit. Inspect the provider receipt and the attempt journal for the same intent. If two independent layers retried, count the effective maximum. Three attempts at the caller and two per caller attempt at the adapter can reach six downstream calls. A shared allowance of two limits traffic but still permits a duplicate effect. Reproduce the lost reply and require one label across both attempts.

Record the symptom, design incentive, affected effect, reproduction, owner and smallest repair. Attach evidence of the final external state. Keep the reproducer as a release test and review the neighboring failure mode. Use [Chapter 155 · Hardening a Pilot for Production](155-hardening-a-pilot-for-production.md) for rollout and rollback planning.

---

[← Previous](appendix-g-pattern-selection-decision-trees.md) · [Contents](../../README.md) · [Next →](appendix-i-agent-autonomy-classification.md)
