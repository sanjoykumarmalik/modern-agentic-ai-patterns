---
id: it-incident-investigation-and-remediation
title: "IT Incident Investigation and Remediation"
sidebar_label: "160 · IT Incident Investigation and Remediation"
sidebar_position: 160
description: "Correlate signals, propose a runbook and check recovery after approved execution."
---

# Chapter 160 · IT Incident Investigation and Remediation

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**A recovery command returned success. Customers still cannot complete their requests. When should the incident clock stop?**

## Customer problem and operating objective

Operators correlate service errors and queue delays, choose a runbook and watch a dashboard. During the exercise a worker backlog appears after a release. The team permits an assistant to gather evidence and prepare one approved response. The incident commander controls execution.

The requested outcome is **Time to verified restoration**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Incident commander |
| Required behavior | Correlate signals, propose a runbook and check recovery after approved execution |
| Must verify | Target service, approved runbook generation and remaining time |
| Illustrative release gate | Recovery within ten minutes in the drill and zero duplicate operations |

## Options and rejection rationale

Keep deterministic alert routing for known single-signal failures. Use adaptive investigation when a new observation changes the next read. Keep the set of permissible responses within approved runbooks.

**Rejected shortcut.** Open-ended retries can amplify an outage.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| REA-001 · ReAct (Chapter 019) | Alternate a proposed action with external evidence to update the next choice. |
| HUM-003 · Approval Gate (Chapter 090) | Bind expiring consent to the exact proposed operation before commit. |
| REL-002 · Deadline Propagation (Chapter 104) | Pass remaining time to downstream calls and cancel stale work. |

```mermaid
flowchart TD
  A["Incident commander"] --> B["Correlate current signals"]
  B --> C{"Runbook still applicable?"}
  C -->|Yes| D["Check approval and receipt"]
  C -->|No| E["Escalate investigation"]
  D --> F["Recovery timeline"]
  E --> F
```

## End-to-end execution

1. Align the incident window, affected service and last deployment. Check a customer-facing probe alongside the internal queue signal. Compare the observations with the entry conditions of a reviewed runbook.
2. Request approval bound to the runbook revision, target and deadline. The execution adapter submits at most one authorized operation under the incident key. Persist the dispatch state before waiting.
3. Read the operation receipt and three independent successive probe intervals. Confirm the service-level recovery condition and retain the incident commander’s closure decision.

### Worked trace

The operation is committed. A failed probe followed by three healthy intervals meets the sample restoration rule. If the receipt is unknown, verify the action record first. A proposed dispatch still requires the real gateway to consume the approval atomically.

### Distinguish a working probe from a recovered service

Ask the incident team to choose a probe that crosses the failing boundary. If users cannot finish an order because a queue consumer is stalled, a healthy web endpoint proves very little. A synthetic request should reach an isolated completion marker. Check the marker’s generation so a stale result cannot masquerade as recovery.

For the exercise, the three probe intervals must be consecutive. An absent interval interrupts the sequence. Feed missing observations into the verifier as non-passing entries or hold for explicit coverage evidence. The final closure record should include the runbook receipt, probe timestamps and the operating owner’s disposition. Leave a separate follow-up task for root-cause analysis.

## Failure injection and recovery

Drop the execution reply while the service begins to recover. A second action could disrupt recovery. Query the operation owner and hand unresolved ambiguity to the commander at the deadline. If three healthy probes never arrive, retain the incident and escalate even when the command returned success.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Summarize the observed symptoms and applicable runbook. Report operation status separately from service recovery. Escalate unresolved effects.
```

### First input and decision function

```json
{
  "remaining": 40,
  "matching": true,
  "approval": true,
  "receipt": "committed",
  "probes": [
    false,
    true,
    true,
    true
  ]
}
```

```python
def decide(remaining, matching, approval, receipt, probes):
    if receipt == "unknown":
        return "reconcile action"
    if receipt == "committed":
        if len(probes) >= 3 and all(probes[-3:]):
            return "verified"
        return "escalate" if remaining <= 0 else "observe"
    if remaining <= 0 or not matching:
        return "escalate"
    return "request review" if not approval else "propose single dispatch"
```

### Run from the repository root

```bash
cd field-scenarios/it-incident-investigation-and-remediation
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"verified"` |
| 2 | receipt = `"unknown"`, probes = `[]` | `"reconcile action"` |
| 3 | remaining = `0`, probes = `[true,false]` | `"escalate"` |
| 4 | approval = `false`, receipt = `"absent"`, probes = `[]` | `"request review"` |
| 5 | receipt = `"absent"`, probes = `[]` | `"propose single dispatch"` |

### Field exercise

Change the final healthy probe to a failure with no remaining time. Verify the escalation. Then lose the receipt and explain why probe success alone cannot settle the effect history.

## Evaluation and operating economics

**Outcome definition.** Elapsed time from the first qualifying service failure to the last required healthy probe.

**Illustrative scorecard.** Failure at minute zero, accepted action at minute six and healthy probes at minutes seven, eight and nine yield nine minutes.

**Acceptance decision.** Recovery within ten minutes in the drill and zero duplicate operations. A rate threshold alone cannot waive the separate controls in the envelope.

Reserve three one-minute probe intervals before spending the investigation deadline. Six diagnostic reads costing one cent each add six cents per drill. Track operator time and impact duration separately.

## Governance and controlled rollout

Run in historical replay, then observe without execution. Rehearse the approved path in a controlled environment. Suspend automatic proposals after any duplicate dispatch and retain the operator runbook.

### Handover checklist

- [ ] Incident commander has accepted responsibility for exceptions.
- [ ] Verify the following against current records — target service, approved runbook generation and remaining time.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Timeouts, retries, and backoff with jitter – AWS Builder Center](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

[Open the companion project](../../field-scenarios/it-incident-investigation-and-remediation/README.md)

---

[← Previous](159-software-engineering-agent.md) · [Contents](../../README.md) · [Next →](161-financial-document-processing.md)
