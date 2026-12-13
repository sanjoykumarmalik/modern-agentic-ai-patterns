---
id: sales-and-lead-qualification
title: "Sales and Lead Qualification"
sidebar_label: "168 · Sales and Lead Qualification"
sidebar_position: 168
description: "Resolve account context, validate qualification fields and transfer ownership."
---

# Chapter 168 · Sales and Lead Qualification

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**The assistant says a lead has been transferred. Sales has no record of accepting it. Who should answer the next customer message?**

## Customer problem and operating objective

A business development desk collects contact details in a conversation and forwards a free-text summary. Duplicate accounts and delayed acknowledgements create silent gaps. The proposed workflow keeps a structured, short-lived qualification record with an explicit owner.

The requested outcome is **Qualified leads accepted by sales**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Business development manager |
| Required behavior | Resolve account context, validate qualification fields and transfer ownership |
| Must verify | Account identity, permitted channel and transfer generation |
| Illustrative release gate | At least 80% timely acceptance and no duplicate current owners or unauthorized outreach |

## Options and rejection rationale

Use a structured intake form when the required fields are stable and customers can enter them directly. Session memory helps when the fields arrive across turns. Keep the durable owner record in the case system.

**Rejected shortcut.** Free-form delegation leaves case ownership unclear.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| MEM-001 · Session Memory (Chapter 052) | Retain conversational facts only within a scoped session. |
| EVA-003 · Deterministic Validation (Chapter 096) | Reject candidates violating explicit domain invariants. |
| MAC-004 · Agent Handoff (Chapter 074) | Transfer active ownership with a bounded case record. |

```mermaid
flowchart TD
  A["Lead desk"] --> B["Resolve account and permission"]
  B --> C{"Qualification fields complete?"}
  C -->|Yes| D["Await matching acknowledgement"]
  C -->|No| E["Clarify or withhold contact"]
  D --> F["Ownership record"]
  E --> F
```

## End-to-end execution

1. Check outreach permission for the proposed channel and purpose. Resolve the account against the trusted directory. If two accounts match, ask for a permitted discriminator and avoid revealing either candidate’s information.
2. Collect need, preferred channel and contact window. Confirm the values with the customer and apply the agreed qualification rubric. Record the case generation and keep optional notes outside the required transfer payload.
3. Send a bounded offer to the sales queue. Change ownership only when the authorized receiver accepts the exact generation. Recheck permission before any outbound action, even after handoff.

### Worked trace

The customer requests a demo by mail in the morning. The directory resolves one account. Sales accepts generation four. The case register can move to sales. An acknowledgement for generation three leaves the desk responsible.

### Separate conversational continuity from ownership

The session store holds provisional answers and the last clarification asked. The account directory resolves identity. The durable case record contains the confirmed qualification payload and current owner. A salesperson opening the case should be able to perform the next agreed step without receiving the entire conversation.

Simulate a browser closing between offer and acknowledgement. The desk should still recover the pending offer from the case record. Simulate another agent opening a new session with the same lead. It should read the existing transfer state before proposing a second offer. Use one contact workflow per approved purpose and track communication results separately from the ownership change.

## Failure injection and recovery

Withdraw outreach permission while the offer is pending. Cancel outbound work and notify the internal owner through the approved route. If the customer changes the contact window, create a new generation. A late acceptance for the old generation cannot authorize the updated contact.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Ask for the one missing qualification field. Confirm the requested contact window. State that sales has accepted only when the current acknowledgement exists.
```

### First input and decision function

```json
{
  "accounts": [
    "A"
  ],
  "fields": {
    "need": "demo",
    "channel": "mail",
    "window": "am"
  },
  "consent": true,
  "generation": 4,
  "ack": 4
}
```

```python
def decide(accounts, fields, consent, generation, ack):
    if not consent:
        return "no outreach"
    if len(set(accounts)) != 1:
        return "resolve account"
    if any(not fields.get(k) for k in ("need","channel","window")):
        return "clarify"
    return "sales owns" if ack == generation else "desk owns"
```

### Run from the repository root

```bash
cd field-scenarios/sales-and-lead-qualification
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"sales owns"` |
| 2 | accounts = `["A","B"]`, fields = `{}` | `"resolve account"` |
| 3 | fields = `{"need":"demo"}` | `"clarify"` |
| 4 | ack = `3` | `"desk owns"` |
| 5 | fields = `{}`, consent = `false` | `"no outreach"` |

### Field exercise

Replay an old acknowledgement after a window change. Then remove consent and show why a current acknowledgement still cannot permit contact.

## Evaluation and operating economics

**Outcome definition.** A distinct qualified lead accepted by sales under the current generation within the agreed service window.

**Illustrative scorecard.** 32 of 40 qualified offers were accepted within a day. Five remained pending and three were declined.

**Acceptance decision.** At least 80% timely acceptance and no duplicate current owners or unauthorized outreach. A rate threshold alone cannot waive the separate controls in the envelope.

At three minutes per unresolved offer, eight exceptions consume 24 staff minutes. Monitor time to acknowledgement separately from the chat response time. One fast message cannot settle a pending transfer.

## Governance and controlled rollout

Start with one sales queue and review mismatched acknowledgements daily. Stop outbound automation on any consent mismatch. Keep the desk responsible for unresolved offers.

### Handover checklist

- [ ] Business development manager has accepted responsibility for exceptions.
- [ ] Verify the following against current records — account identity, permitted channel and transfer generation.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [Control agent session context - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html)

[Open the companion project](../../field-scenarios/sales-and-lead-qualification/README.md)

---

[← Previous](167-enterprise-research-assistant.md) · [Contents](../../README.md) · [Next →](169-appointment-scheduling.md)
