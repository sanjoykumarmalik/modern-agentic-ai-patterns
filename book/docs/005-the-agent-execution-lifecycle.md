---
id: the-agent-execution-lifecycle
title: "The Agent Execution Lifecycle"
sidebar_label: "005 · The Agent Execution Lifecycle"
sidebar_position: 5
description: "Follow admission, observation, proposal, policy check, effect and reconciliation. Trace an ambiguous timeout to a terminal state."
---

# Chapter 005 · The Agent Execution Lifecycle

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

At 10:03 the customer closes the chat. At 10:04 the agent transfers the unresolved case to scheduling operations. At 10:06 the scheduler delivers a valid receipt for the original request.

What should the dashboard say?

The support team wants the conversation marked closed. The engineering team wants an accurate record of a run that ended in handoff. The customer wants to know whether the appointment exists. All three answers are available. A single field named `status` cannot express them without losing information.

Chapter 004 established which worker may advance a run. This chapter determines what it means for that run to advance, stop and leave work behind. We will follow one appointment from the original authorized submission through a lost reply and a late receipt.

## 1. Name the object whose lifecycle you are describing

Start a customer workshop by writing three identifiers on a board. Use real field names from sanitized logs if available.

| Identifier | Object | Question it answers |
|---|---|---|
| session S12 | Conversation or connection | Can this channel still deliver a reply? |
| run R8 | One execution of a delegated task | Does this controller still own work? |
| intent I42 | One business request for the selected slot | What happened to this request? |

A new session can ask about an existing intent. A second investigation can have a new run identifier while referring to the same intent. A timeout can end one communication attempt while the provider continues processing the original submission.

The lab uses one session, one run and one intent so that the state changes are easy to inspect. In production, preserve the relationships explicitly. Counting sessions as bookings will inflate the result whenever someone reconnects.

### Separate outcome from knowledge

When the application records `unknown`, it describes what the application can establish. The provider may already have committed the booking. A customer can have a real appointment while the application has an unresolved record.

For the worked case, the business evidence progresses through three states.

- **Unsubmitted.** The application has not crossed the dispatch boundary for this intent.
- **Unknown.** Dispatch may have occurred and no conclusive evidence is available.
- **Confirmed.** A trusted, matching receipt establishes the booking under the provider contract.

A real appointment service may also need rejected, cancelled, expired or superseded business states. An explicit rejection is useful only if the provider guarantees that it applies to the original operation and cannot be followed by a successful commit. A transport timeout does not supply that guarantee.

## 2. Walk through the execution lifecycle

The investigation in Chapters 001–003 had read-only authority. To see where uncertainty originates, this example begins one step earlier, in the component that accepts the customer's booking instruction. It has authority to submit the exact approved request. The subsequent investigation remains read-only.

```mermaid
flowchart TD
  A["Admit request"] --> B["Assemble scoped evidence"]
  B --> C["Propose exact operation"]
  C --> D{"Authorization current?"}
  D -->|No| E["Stop before dispatch"]
  D -->|Yes| F["Record intent and dispatch"]
  F --> G{"Conclusive receipt?"}
  G -->|Yes| H["Verify and record outcome"]
  G -->|No| I["Reconcile original intent"]
  I --> J{"Resolved within allowance?"}
  J -->|Yes| H
  J -->|No| K["Transfer unresolved case"]
```

The path after dispatch contains no edge back to the original booking command. That is a deliberate property of this design. Recovery can look up the intent, wait for a receipt or transfer responsibility. Any permitted resubmission would require its own explicit contract.

### Admission

Resolve the caller, tenant, selected slot and original intent. Check whether the request is new or whether a record already exists for the same business decision. Treat a repeated request with changed parameters as a conflict requiring resolution.

Rejecting a request at admission should leave enough evidence to explain why no action occurred. Avoid retaining the complete customer payload when a reason code and a protected reference are adequate.

### Observation and proposal

The harness assembles the smallest evidence set needed for the next decision. In this example it includes the selected slot, availability version and the customer's stated intent. A candidate booking operation is prepared for review.

If a model extracted the appointment details, show the resolved date, local time, time zone and provider before obtaining approval. A phrase such as “next Friday afternoon” has no stable meaning once the conversation is separated from its calendar context.

### Authorization

Bind the approval to the specific operation. If the slot, provider or other consequential parameter changes, return to the customer or another authorized decision maker. Confirm that the action remains allowed when it is about to be dispatched.

The lab represents this process with an `authorize` event. It assumes the policy service has already checked the evidence. A string supplied by an untrusted client cannot establish approval in a deployed system.

### Dispatch

Persist the original intent and sufficient information to reconcile it before an external effect can escape the application. If a reliable outbox is used, record the business intent and pending dispatch in the same local transaction. The dispatcher still needs to cope with a crash after contacting the provider.

The exercise collapses this boundary into one event. It immediately marks the outcome unknown. This conservative treatment avoids claiming that no request was sent when the worker may have failed between the network call and the next local write.

### Verification

Validate the response against the original scope and provider contract. Confirm that the receipt describes the same tenant, intent, slot and operation. A well-formed receipt from another case is a failed verification.

An asynchronous HTTP response can acknowledge that processing has been accepted. [RFC 9110, section 15.3.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) defines the semantics of HTTP 202. Use the provider's completion mechanism to establish the final result before returning a confirmation.

### Reconciliation and handoff

If a reply is lost, use a bounded lookup or verified callback. Keep a named owner for unresolved work. When the automated allowance expires, transfer the case to an operational process that can continue the investigation.

A handoff has occurred only when the destination has accepted responsibility under the agreed contract. A log message saying “escalating” is evidence of an attempt. If the case queue is unavailable, retain ownership and surface the delivery failure.

## 3. Track independent state changes

The following diagram shows the run and the business evidence as separate state machines. The conversation can close independently of either.

```mermaid
stateDiagram-v2
  state "Agent run" as Run {
    [*] --> Active
    Active --> Awaiting
    Awaiting --> Stopped: Denied
    Awaiting --> Authorized: Approved
    Authorized --> Waiting: Dispatch
    Waiting --> Done: Verified
    Waiting --> Reconciling: Timeout
    Reconciling --> Done: Verified
    Reconciling --> HandedOff: Accepted transfer
  }
  state "Business evidence" as Evidence {
    [*] --> Unsubmitted
    Unsubmitted --> Unknown: Dispatch boundary
    Unknown --> Confirmed: Verified receipt
  }
```

The diagram focuses on the normal and timeout paths. Cancellation is examined separately below. A dispatch advances both machines. A receipt after handoff changes the evidence while preserving the original run's terminal disposition.

The distinction affects reporting. If a late receipt overwrites `handed_off` with `done`, the automation dashboard claims credit for an outcome that required an operational transfer. If the receipt is discarded because the run is terminal, the customer record remains wrong.

### Reconstruct the original incident

All times below are illustrative and refer to a single local clock.

| Time | Event | Session | Run | Evidence | Owner of unresolved work |
|---|---|---|---|---|---|
| 10:00 | Request admitted | Open | Active | Unsubmitted | Runtime |
| 10:01 | Exact operation approved | Open | Authorized | Unsubmitted | Runtime |
| 10:02 | Request dispatched | Open | Waiting | Unknown | Runtime |
| 10:02:05 | Response timed out | Open | Reconciling | Unknown | Runtime |
| 10:03 | Customer disconnects | Closed | Reconciling | Unknown | Runtime |
| 10:04 | Operations accepts case | Closed | Handed off | Unknown | Operations |
| 10:06 | Receipt B3 verified | Closed | Handed off | Confirmed | None |

The final row means there is no remaining work to establish the booking outcome. Customer notification may still be pending. Add a separate delivery record if the service promises notification. A closed session cannot receive a message merely because a receipt arrived.

## 4. Handle cancellation at the correct boundary

A customer presses Stop. The request could mean stop generating an answer, stop an investigation, withdraw an operation before submission or cancel an existing booking. The interface must distinguish these choices.

| When Stop arrives | What the application can do | What still requires evidence |
|---|---|---|
| Before dispatch | Withdraw pending execution and prevent new dispatch | Verify no dispatcher already obtained the operation |
| After possible dispatch | Stop the agent and transfer unresolved work | Establish whether the original operation committed |
| After confirmed booking | Offer the business cancellation process | Obtain authorization and a provider cancellation result |
| After operational handoff | Preserve the completed transfer and contact the current owner | Confirm the disposition of the external case |

The lab's `cancel` event always means cancel the agent run. A subsequent receipt can produce the apparently surprising combination `run=cancelled` and `effect=confirmed`. Both values are correct.

In a concurrent system, serialize the local transition that grants dispatch against cancellation. If cancellation wins, the dispatcher should fail its conditional update. If dispatch wins, record uncertainty and reconcile. No local lock can withdraw a request already accepted by an external system.

## 5. Run the lifecycle replay

Start at the repository root. The exercise uses Python 3.10 or later with no external dependencies.

```bash
cd reference-architectures/005-the-agent-execution-lifecycle
python src/lifecycle.py
python -m unittest discover -s tests -v
```

Each fixture is an ordered list of events. The transition function takes an immutable state and one event, returning a new state or rejecting the event. The replay retains intermediate states so that an engineer can inspect where the error first appears.

The following sample represents a case that outlives its session.

```json
[
  "admit",
  "propose",
  "authorize",
  "dispatch",
  "timeout",
  "close",
  "handoff",
  "receipt:I42:B3"
]
```

The receipt event is shorthand for an upstream validated record. Only the intent and receipt identifier are checked again in this lab. The example does not authenticate callbacks or store data durably.

| Fixture | Final run | Final evidence | Unresolved owner |
|---|---|---|---|
| straight | done | confirmed | none |
| denied | stopped | unsubmitted | none |
| pending | handed_off | unknown | operations |
| late | handed_off | confirmed | none |
| cancel_before | cancelled | unsubmitted | none |
| cancel_after | cancelled | confirmed | none |

### Exercise A · Replay the same receipt

Append a second `receipt:I42:B3` to the late trace. The business outcome should remain unchanged. Now replace the second receipt with `receipt:I42:B4`. The replay rejects the conflict.

A production service should preserve the discrepancy for investigation. Blindly retaining the newest receipt could conceal a duplicate booking. Returning a generic error without recording the competing evidence would make the problem hard to resolve.

### Exercise B · Move cancellation one step

Start with the cancel-before fixture. Insert dispatch immediately before cancellation. Inspect the final owner. The run is still cancelled, but operations now owns an unresolved effect. Add the matching receipt and watch the unresolved owner clear.

The decisive difference is one event. This makes the trace a useful acceptance test for a customer who expects the Stop button to guarantee that no external action occurred.

### Exercise C · Remove the handoff

Remove the last event from the pending fixture. The run remains reconciling, the session is closed and the runtime still owns the outcome. The model contains no timer that forces the transfer. In production, a watchdog must detect cases that exceed their allowed age.

Ask the operations team for the threshold and escalation path. The answer should name a queue, a response expectation and a person or role with authority to settle the case.

## 6. Turn the lifecycle into release criteria

The most useful release tests apply to every trace, including traces the team has not written yet.

- A dispatch requires a valid authorization for the same operation.
- Every unknown external effect has an accountable owner.
- Closing the conversation cannot establish a business outcome.
- A late receipt cannot restart a terminal agent run.
- An identical receipt is safe to process again.
- Conflicting receipts remain visible for investigation.
- A cancelled execution cannot dispatch new work.

The supplied tests cover these rules within the simplified event model. They do not establish ordering guarantees in a live queue or atomicity across service boundaries. Repeat the important cases with actual callback delivery, retries and process loss before release.

### Measure three different clocks

For the incident above, the session lasted three minutes. The run reached handoff after four minutes. The outcome became known after six minutes. Which one belongs on a service-level dashboard depends on what was promised.

An operations dashboard should show unresolved count and age by owner alongside automated completion and handoff rates. A product dashboard should count distinct business intents with verified outcomes. A customer communications dashboard should record whether the promised update reached an authorized channel.

A system can improve its apparent run duration by handing cases to operations earlier. If the age of unresolved cases rises at the same time, the change moved work downstream. Follow the intent through resolution before declaring an improvement.

## 7. The handover artifact

Leave the customer with one annotated trace for a direct success, one for a denial and one for a late outcome. For each event record the producer, expected prior state, permitted transition, evidence, next owner and action on duplicate delivery. Ask the service owner to approve the behavior of the disputed branches.

This artifact has a second use. It reveals which parts of the design recur across customers. A durable wait, a bounded retry, a human approval and an idempotent receiver solve different problems even when they appear in the same trace. Chapter 006 uses those distinctions to decide what deserves a reusable pattern entry.

## Further reading and catalogue routes

- [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) defines acceptance for asynchronous processing.
- [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/) discusses repeated requests, caller intent and delayed arrivals.
- **EXE-001** defines legal transitions. **EXE-006** addresses interrupt and resume. **HUM-003** binds approval to an action. **HUM-004** governs escalation. **EVA-009** connects execution records to business outcomes.

[Open the companion project](../../reference-architectures/005-the-agent-execution-lifecycle/README.md)

---

[← Previous](004-agent-harness-agent-runtime-and-runtime-environment.md) · [Contents](../../README.md) · [Next →](006-understanding-agentic-ai-architecture-patterns.md)
