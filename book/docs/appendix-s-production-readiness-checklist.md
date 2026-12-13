---
id: appendix-s-production-readiness-checklist
title: "Appendix S · Production Readiness Checklist"
sidebar_label: "S · Production Readiness Checklist"
sidebar_position: 191
---

# Appendix S · Production Readiness Checklist

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Decide what is ready to receive traffic

Use this checklist for a named release and cohort. A pass applies only to the configuration and population tested. Record the decision owner, observation interval, previous safe version and conditions for stopping. Read [Chapter 155 · Hardening a Pilot for Production](155-hardening-a-pilot-for-production.md) before the review and [Chapter 156 · Migrating a Live Agent Architecture](156-migrating-a-live-agent-architecture.md) when an existing run may outlive a release.

## Before the first live request

- [ ] Pin model route, prompt, tools, policy, retrieval snapshot, code and state schema in a single release manifest.
- [ ] Verify that every hard constraint has evidence and an owner. Keep unverified capabilities disabled.
- [ ] Demonstrate peak handling, admission limits, queue ageing and a safe response when capacity is exhausted.
- [ ] Reserve retry, model and spend allowances across restarts and concurrent workers.
- [ ] Verify the customer-facing status when a dependency is unavailable or a write is ambiguous.
- [ ] Confirm that telemetry distinguishes proposed, attempted, accepted and reconciled effects.
- [ ] Verify the escalation queue with an actual acknowledgement from the receiving team.
- [ ] Rehearse operator access, suspension, recovery and communications on the intended shift pattern.

## Rehearse failure

| Injection in a controlled environment | Required result | Evidence |
| --- | --- | --- |
| Worker stops after provider commit | One effect after resume | Provider ledger and replay history |
| Decision expires in queue | No new dispatch | Refusal code and enqueue time |
| New reader cannot parse suspended state | Old approved reader retained or case held | Version inventory and recovery fixture |
| Primary dependency unavailable | Approved fallback or restricted service | Route, authorization and status |
| Missing cohort telemetry | Promotion paused | Controller decision and operator alert |
| Customer withdraws authority | New submissions stop and pending effects are reviewed | Grant revision and reconciliation list |

## Stage the release

- [ ] Compare a shadow candidate without live effects. Inspect sensitive cohorts and disagreement cases.
- [ ] Define the first live population, exposure ceiling, control group, minimum observations and maturation period.
- [ ] Compare quality, tail latency, spend and unresolved work against the same eligible population.
- [ ] Stop on a hard violation without waiting for the end of the observation window.
- [ ] Confirm who can expand traffic and who can halt it without waiting for a meeting.

In an illustrative rollout, 200 cases have entered the candidate route. Only 120 have reached the seven-day outcome window. If expansion requires 150 matured cases, wait for at least 30 more eligible outcomes. A duplicate effect discovered today still stops the route immediately. For background see [Google’s SRE Workbook on canary releases](https://sre.google/workbook/canarying-releases/).

## Rehearse withdrawal

Route new work to the previously approved version if it remains valid. Stop admission when neither version is safe. Inventory outstanding approvals, queued requests, callbacks and unknown commits by version. Retain the readers needed to reconcile them. Verify the customer’s final state independently of the deployment dashboard.

| Decision record | Required entry |
| --- | --- |
| Release, cohort and exposure | … |
| Evidence and unresolved exceptions | … |
| Outcome | Hold, restricted release, expansion or withdrawal |
| Operator and escalation contact | … |
| Time of next review and delayed outcomes due | … |
| Recovery proof and residual work owner | … |

Close the handover only after another operator can locate a pending case, explain its state, suspend new effects and demonstrate the recovery path using the runbook.

---

[← Previous](appendix-r-security-and-governance-checklist.md) · [Contents](../../README.md) · [Next →](appendix-t-cost-estimation-worksheet.md)
