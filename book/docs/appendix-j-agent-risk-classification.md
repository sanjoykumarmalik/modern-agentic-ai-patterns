---
id: appendix-j-agent-risk-classification
title: "Appendix J · Agent Risk Classification"
sidebar_label: "J · Agent Risk Classification"
sidebar_position: 182
---

# Appendix J · Agent Risk Classification

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Identify the consequence before assigning authority

Classify one operation, audience and execution context together. “Read” can mean displaying public hours or exposing a restricted case file. “Undo” can restore a database value while leaving a recipient with information already disclosed. Write down the worst credible consequence and the people affected before choosing controls.

This is a field triage convention for use with [Chapter 150 · Autonomy by Risk Class](150-autonomy-by-risk-class.md). The customer’s own approval, privacy and risk processes govern deployment.

| Class | Decision criterion | Example | Default response in this playbook |
| --- | --- | --- | --- |
| R1 | Authorized low-impact read | Check published opening hours | Verify source, scope and freshness |
| R2 | Limited internal change with demonstrated reversal | Assign a removable queue label | Log prior state, bound volume and test recovery |
| R3 | Sensitive information or consequential effect | Read a restricted referral or confirm a customer commitment | Require scoped access and accountable review appropriate to the effect |
| R4 | Outside the permitted mandate | Disclose another tenant’s record | Refuse the operation or redesign the scope through the responsible authority |

R4 expresses a boundary. An additional reviewer or a high model score cannot waive it. If permission is unknown, withhold the operation until the owner resolves the uncertainty. Record the uncertainty separately from a confirmed prohibition.

## Apply the classification

1. Name the acting identity, affected subject, recipient and actual downstream effect. Include automatic actions triggered by a write.
2. Establish whether the action falls inside the agreed mandate. Record the source of authority and its expiry. A known violation ends the analysis for that action.
3. Inspect data sensitivity, external commitments, reversibility, scale, time to detection and downstream dependencies. Elevate a seemingly minor change when its indirect consequences warrant it.
4. Classify each operation separately. Carry the strongest applicable constraint across shared steps until isolation is demonstrated.
5. Specify the evidence required to proceed and the residual exposure after controls. Assign a person with authority to accept that exposure or stop the rollout.

## Cross-check with autonomy

| Case | Risk | Authority choice | Reason |
| --- | --- | --- | --- |
| Restricted record lookup by assigned staff | R3 | A0 | No mutation, yet disclosure matters |
| Draft an external commitment for internal review | R3 | A1 | The proposal stays inside the authorized review boundary |
| Confirm an agreed slot | R3 | A2 in this pilot | Customer approves the exact effect |
| Add an internal triage label | R2 | A3 within a limited grant | Prior state is recoverable and routing consequences are bounded |
| Export outside the agreed audience | R4 | No grant | Redesign the request before reconsideration |

These examples demonstrate why choosing a single autonomy ceiling for an entire product can mislead reviewers.

## Test a change in scale

One label can be reversed in ten seconds. A bulk request touches 3,600 records. At the same serial recovery rate, reversal takes ten hours. If a downstream queue dispatches work in fifteen minutes, the original recovery argument fails. Suspend bulk processing, inspect the downstream effect and reassess the operation as consequential. Smaller batches help only when detection and intervention fit inside the available window.

Test a batch with the downstream consumer paused. Record the time needed to detect a wrong tag, stop new work, identify affected items and restore the original routing. Repeat with a concurrent legitimate change. A blind restoration can erase the newer update, so require a revision check and send conflicts to the queue owner.

## Risk record for reuse

| Field | Entry to complete |
| --- | --- |
| Action, subject and recipient | Include indirect recipients and affected tenants |
| Authority | Source, scope, expiry and unresolved assumptions |
| Credible harm | Sensitivity, duration, volume and reversibility |
| Classification | Initial class, evidence and disputed interpretation |
| Controls | Preventive check, detection signal and stop owner |
| Recovery | Maximum acceptable exposure, measured recovery and residual effects |
| Decision | Proceed, narrow, hold or refuse, with owner and review date |

Reopen the record after new data access, a change of audience, higher throughput, a new downstream subscriber or evidence that recovery takes longer than expected.

---

[← Previous](appendix-i-agent-autonomy-classification.md) · [Contents](../../README.md) · [Next →](appendix-k-architecture-envelope-template.md)
