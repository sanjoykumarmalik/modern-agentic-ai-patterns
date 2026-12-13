---
id: tol-005-tool-execution-gateway
title: "TOL-005 · Tool Execution Gateway"
sidebar_label: "048 · Tool Execution Gateway"
sidebar_position: 48
description: "Route calls through a common enforcement and dispatch boundary."
---

# Chapter 048 · TOL-005 · Tool Execution Gateway

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | TOL-005 |
| Name | Tool Execution Gateway |
| Alternative names | Mediated tool execution, tool invocation gateway |
| Primary type | P · Documented agent engineering practice |
| Category | Tool Use and Enterprise Integration |
| Secondary classifications | Policy enforcement, admission control, dispatch mediation |
| Technical lineage | API gateways and controlled agent tool invocation |
| Maturity | Practiced |
| Implementation complexity | Medium for a single service, high for distributed writes |
| Architecture layer | Execution boundary between harness and business adapters |
| Supported autonomy | A1 proposed label, A2 change after matching approval |
| Typical latency | Policy, consent and reservation checks before the tool call |
| Typical cost | Shared policy infrastructure and audit writes per attempt |

**Five-minute assessment.** Ask the desk lead what happens if an operator approves “follow up” and the pending action changes to “resolved” before dispatch. Then ask which service can still apply the edit. A gateway earns its place when the business needs a single enforceable answer across several callers.

Chapter 047 translated a stable operation into provider-specific calls. The gateway decides whether any adapter may receive the proposed work at all.

## 2. Intent (The "Why")

Put a common enforcement boundary in front of tool execution so each attempted operation is checked against current identity, scope, approval and resource limits. Preserve the distinction between a denied request and an attempted operation with an unknown outcome.

A prompt can ask an assistant to seek approval. It cannot make every caller honor an expired decision or prevent a second worker from consuming the last available allowance. The gateway coordinates these checks with dispatch. It cannot guarantee that a remote write committed merely because the request left the process.

## 3. Motivation & Use Cases (The "When")

A support center lets assistants suggest internal ticket labels. The desk supervisor approves an individual change. Several channels can originate the suggestion, including a web console and an assistant embedded in a service workflow.

### Real-World Scenario

During a pilot, approval is recorded as a Boolean on a conversation. An operator approves follow_up for ticket T1. A later draft changes the label to resolved. The old approval remains visible. A second problem arises when a write times out and a worker tries again without checking whether the label changed.

The FDE introduces a single label-change gateway. It derives the actor from the session, binds the exact ticket and label, checks the policy revision and consumes an attempt before dispatch. A timeout becomes a reconciliation case. The caller gets no authority to use an alternative endpoint.

Measure mismatched changes blocked before dispatch, unknown outcomes resolved without duplicate action, time from approval to confirmed label and incorrect closures found by audit. A gateway that denies every request has perfect prevention and no useful service. Track authorized completion as well.

### When to Use

Use a shared boundary when several entry points reach the same business operation, when policy changes independently of model code or when the effects need consistent evidence and recovery. Prioritize actions whose incorrect execution creates visible operational harm.

### When Not to Use

Avoid a separate network hop for a single local pure calculation. A small service can enforce the same checks inside its own application boundary. A gateway cannot provide complete mediation while callers retain equivalent direct write credentials.

### Preconditions and Dependencies

Require authenticated actor and tenant context, a stable operation identity, protected approval records, a current policy version, an authoritative clock and a durable attempt ledger. The target must expose a way to reconcile ambiguous results. Assign ownership for policy outages and pending writes.

### Simpler Alternatives

Keep the assistant advisory and let a person change the label through an existing authorized interface. Alternatively add an enforcement function to the only service that owns ticket updates. Introduce a shared gateway when duplication across entry points becomes costly or inconsistent.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Proposer | Draft desired change | Customer case | Ticket and label | Draft version | Wrong intent |
| Identity service | Establish caller | Session | Tenant and actor | Session revision | Wrong authority |
| Policy service | Evaluate permission | Actor, operation, resource | Allow or deny | Policy revision | Unsafe or blocked call |
| Approval store | Bind exact consent | Reviewed action | Expiring decision | Decision history | Stale approval |
| Gateway | Reserve and dispatch | Proposal, checks | Attempt receipt | Intent and allowance | Duplicate attempt |
| Ticket adapter | Apply change | Scoped command | Confirmed result | Business record | Unknown effect |
| Reconciler | Resolve uncertainty | Intent and provider evidence | Final disposition | Recovery case | Repeat action |

```mermaid
flowchart TD
  A["Label proposal"] --> B{"Valid and authorized?"}
  I["Verified identity and policy"] --> B
  B -->|No or unavailable| X["Stop before dispatch"]
  B -->|Yes| C{"Matching unexpired approval?"}
  R["Protected approval record"] --> C
  C -->|No| H["Return for review"]
  C -->|Yes| D{"Reserve attempt and intent?"}
  D -->|No| X
  D -->|Yes| E["Dispatch to ticket adapter"]
  E -->|Confirmed| F["Record business receipt"]
  E -->|Timeout| G["Reconcile original intent"]
  G -->|Confirmed| F
  G -->|Unresolved| J["Operator investigation"]
```

Only the gateway can reach the write adapter. A preflight failure has no attempted effect. A timeout follows a different path because the remote system may have acted. The diagram shows the intended production design. The local simulator substitutes inputs for services and counters for durable reservations.

## 5. Collaboration & Execution Flow (The "How")

The worked case authorizes desk7 in tenant north to change ticket T1. The policy permits two attempts during the example accounting window. Every write needs its own valid approval.

### Successful Execution

1. The proposer supplies T1 and follow_up. The gateway validates the exact key set and the allowed label vocabulary.
2. The authenticated binding identifies north and desk7. The policy permits this resource and operation under version 3.
3. The gateway checks the current usage counter. Zero of two attempts have been consumed.
4. The trusted approval contains the same tenant, actor, ticket, label and version. The clock reads 9 and the approval expires at 10. Equality with expiry would be too late.
5. The simulator increments the attempt counter and records a single dispatch. A real gateway would first commit an intent reservation and consume the approval atomically.
6. The simulated adapter confirms success. The output contains one call and one used attempt. The desk should display success only after receiving a verified business receipt.

### Failure and Recovery Path

Case 2 changes the proposed label to resolved while the approval still names follow_up. Return review without consuming an attempt. Show the revised change to the supervisor and bind a fresh decision to it.

Case 9 times out after one attempted call. The result is reconcile with one used attempt. Look up the original business intent in the target's audit record. A current label alone may have been set by a different actor. If the evidence cannot establish what happened, assign the case to an operator before any further change.

### Termination Conditions

The sample stops on malformed input, absent proposal, disabled operation, wrong scope, unavailable policy, exhausted quota, approval mismatch or expiry. It makes at most one simulated dispatch. Confirmation and reconciliation are distinct terminal outcomes for this invocation.

In production cap total attempts per intent and enforce a deadline across policy, approval, reservation and adapter work. A cancellation before dispatch prevents the write. A cancellation after dispatch requires reconciliation. Stop any repeated unchanged proposal after denial. Bound generation tokens and spend in the upstream harness independently of the gateway quota.

## 6. Implementation & Prompt Mechanics

Design the dispatch state machine around the moment when an external effect first becomes possible. An audit entry created only after success cannot explain a lost response.

### Implementation Strategy

Normalize the operation into a canonical action record. Include the authenticated actor, tenant, ticket revision, requested label, operation version and policy revision. Bind approval to this exact record and its expiry. Any edit invalidates the earlier decision.

Reserve quota and create the intent record conditionally. Associate the approval with that intent so another worker cannot consume it for a different write. Use an outbox or equivalent durable dispatch record. A separate sender should recheck expiration and revocation before the actual call if a queue introduces delay.

### State Model

```python
from typing import NamedTuple

class Attempt(NamedTuple):
    intent_key: str
    action_digest: str
    approval_id: str
    policy_revision: int
    dispatch_epoch: int
    state: str
```

Useful states include pending, reserved, dispatched, confirmed and uncertain. A rejected proposal can be recorded separately without consuming a business attempt. Preserve the provider correlation ID when available. Reconciliation must never erase the original timeout evidence.

### Input and Output Contracts

The offline envelope contains proposal, approval, now, used and fault. The proposal contains only ticket and label. Approval is a simulated trusted store record with tenant, actor, ticket, label, version and expires. The service clock now and quota counter used are nonnegative integers. Fault is null, policy or timeout. The caller controls only the proposed action.

Output contains status, calls and used. Calls is zero before dispatch and one after. Used increases on dispatch even if the outcome is uncertain. Status is invalid, denied, unavailable, limit, review, expired, reconcile or confirmed. Confirmation is a simulated receipt.

```json
{
  "proposal": {
    "ticket": "T1",
    "label": "follow_up"
  },
  "approval": {
    "ticket": "T1",
    "label": "follow_up",
    "tenant": "north",
    "actor": "desk7",
    "version": 3,
    "expires": 10
  },
  "now": 9,
  "used": 0,
  "fault": null
}
```

The expected result follows.

```json
{
  "status": "confirmed",
  "calls": 1,
  "used": 1
}
```

The combined envelope is a replay fixture. Only proposal corresponds to generated content. A production service reads the other values from authenticated systems. A client-supplied approved flag has no place in the proposal schema.

### Prompt Design

```text
System
Propose one internal ticket label change. Return only a JSON object
with ticket and label. Copy the ticket identifier exactly. Choose only
follow_up or resolved from the explicit request. Return null for ambiguous
requests. Never claim approval, send a message or choose an endpoint.
Task
Request: {{request_json}}
```

The prompt asks for intent only. A null result is an explicit path to clarification. The gateway independently validates the fields and enforces approval. The model cannot choose where the command is sent or claim that a write succeeded.

### Control Logic

```text
validate operation and bind authenticated principal
deny disabled or out-of-scope actions
require current policy and available allowance
check exact approval binding and expiry
reserve intent, approval and allowance atomically
dispatch once through the approved adapter
record confirmation or suspend for reconciliation
```

The simulator's early quota check is advisory in a distributed service. Repeat that check inside the reservation transaction. Otherwise two workers can both see one remaining slot and proceed.

### Reference Implementation

This deterministic Python function models a single attempt. The final counter increment and injected outcome stand in for an adapter. There is no persistent state across calls. It cannot demonstrate concurrent quota enforcement or single-use consent.

```python
import json
from pathlib import Path

def natural(v):
    return type(v) is int and v >= 0

def run(x, cfg):
    if (not natural(cfg["ceiling"]) or not natural(cfg["version"])
            or type(cfg["enabled"]) is not bool):
        raise ValueError("bad policy")
    calls, used = 0, None

    def stop(reason):
        return dict(status=reason, calls=calls, used=used)

    if (type(x) is not dict or set(x)!={"proposal","approval","now","used","fault"}
            or not natural(x["now"]) or not natural(x["used"])
            or x["fault"] not in (None,"policy","timeout")):
        return stop("invalid")
    used = x["used"]
    p = x["proposal"]
    if p is None:
        return stop("review")
    if (type(p) is not dict or set(p)!={"ticket","label"}
            or type(p["ticket"]) is not str or p["label"] not in ("follow_up","resolved")):
        return stop("invalid")
    if not cfg["enabled"] or (cfg["tenant"],cfg["actor"],p["ticket"]) != ("north","desk7","T1"):
        return stop("denied")
    if x["fault"] == "policy":
        return stop("unavailable")
    if used >= cfg["ceiling"]:
        return stop("limit")

    a = x["approval"]
    expected = dict(p,tenant=cfg["tenant"],actor=cfg["actor"],version=cfg["version"])
    if (type(a) is not dict or set(a)!=set(expected)|{"expires"}
            or not natural(a["expires"]) or not natural(a["version"])
            or any(a[k]!=v for k,v in expected.items())):
        return stop("review")
    if x["now"] >= a["expires"]:
        return stop("expired")
    used += 1
    calls += 1
    if x["fault"] == "timeout":
        return stop("reconcile")
    return stop("confirmed")
```

### Tool and Integration Contracts

Publish `change_label(session, proposal, intent_key) -> Receipt`. Resolve the session and decision records internally. The target adapter accepts a bound ticket revision and a stable intent key. Require a response identifying the ticket, accepted label and resulting revision. Treat missing confirmation as uncertain.

On AWS, Amazon Bedrock AgentCore Gateway is one possible integration entry point. Map the application's approval store, quota reservation and reconciliation workflow explicitly. The local example makes no claim that deploying a managed gateway alone supplies those business guarantees.

### Production Controls

For a sample two-second dispatch envelope reserve 200 ms for policy, 200 ms for approval and reservation, 1,200 ms for the target and 400 ms for overhead. Recompute remaining time after each dependency. Do not start a write when the approval will expire before the final dispatch check.

Use separate credentials for proposal and execution. Restrict target write access to the enforcement path. Log the reason category, attempt ID, operation version and business receipt reference without exposing customer text. Monitor uncertain outcomes and age of pending investigations. During an incident disable new writes while retaining reconciliation access.

### Testing and Evaluation

The evaluator varies enabled state, consent presence, clock position, quota usage and provider condition. Across 72 combinations four permit a dispatch. Two of those four simulate a timeout. Both retain their charge. Unit tests also cover actor mismatch, edited labels, malformed quota and policy version changes.

**Thirty-minute engineering assessment.** Replay the edited action, expired approval and final quota slot. Compare counters before and after a timeout. Then submit the successful fixture twice to the pure function. Both calls can succeed because the simulation has no durable ledger. Use that observation to specify a concurrency test with two real workers sharing one approval and one remaining slot.

Require zero attempted writes for denied cases, one reserved intent under simultaneous duplicate submissions and a reconciliation record for every ambiguous response. Compare with the existing manual desk process on approved completion time and incorrect label changes.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/tol-005-tool-execution-gateway
python3 -m src.demo
sh scripts/check.sh
```

Case 1 confirms one simulated attempt. Case 2 returns review with zero calls. Case 9 returns reconcile. The grid reports four attempts across 72 combinations. No external ticket or AWS resource is created.

## 7. Trade-offs & Consequences

A common dispatch boundary concentrates operational responsibility. Its availability and correctness affect every workflow that depends on it.

### Advantages

Policy changes apply consistently across callers. Reviewers can reconstruct the approved action and attempted effect. A shared recovery record helps operators investigate uncertain writes. Disabling one operation becomes a controlled platform action.

### Disadvantages

A network gateway adds latency and can become a shared bottleneck. Policy, approval and target services can fail independently. A broad gateway credential can increase exposure. Coordinating reservations and provider acknowledgments requires more than a local function.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Approval reused | Boolean consent | Edited label accepted | Incorrect closure | Payload comparison | Exact binding | Suspend and review |
| Quota exceeded | Concurrent reads | Two last-slot calls | Excess writes | Reservation audit | Conditional transaction | Reconcile both intents |
| Lost response | Timeout after commit | No confirmation | Duplicate risk | Provider intent lookup | Stable key | Resolve before retry |
| Inconsistent policy | Stale gateway instance | Withdrawn action accepted | Unauthorized change | Version monitoring | Fresh dispatch check | Fence outdated instances |

### Cost and Performance Implications

Assume 1,000 proposals with 150 preflight holds. The gateway forwards 850. If ten calls time out, the initial tally is 840 confirmed and ten uncertain under the assumption that every other call succeeds. Counting all 850 as successful inflates the outcome metric.

At an illustrative 30 ms policy check and 40 ms approval lookup, sequential checks add 70 ms before reservation. Parallel reads can reduce the waiting time when both are independently permitted, but the final atomic admission still matters. Divide policy, storage, adapter and investigation costs by reconciled correct changes.

### Security and Governance Implications

Use a trusted approval service with separation of duties appropriate to the customer. The example binds the acting user but does not simulate an independent approver identity. A production record must include who approved the action and whether that person had authority. Retain only the necessary audit evidence under the customer's access rules.

### Production Readiness Checklist

- [ ] Confirm that alternative callers cannot write around the gateway.
- [ ] Bind approval to the precise operation, resource and revision.
- [ ] Race two workers against one remaining allowance.
- [ ] Test revocation and expiry immediately before dispatch.
- [ ] Reconcile a timeout against the original intent.
- [ ] Disable new writes while preserving recovery access.

### Architectural Verdict

Use a shared gateway for repeated consequential actions across multiple entry points. For a single application prefer an equally enforceable local boundary if it meets the same controls. Keep writes advisory until duplicate handling and reconciliation have been proven against the actual target.

## 8. Related Patterns

The gateway coordinates controls whose detailed semantics belong to separate patterns.

### Complementary Patterns

[HUM-003 · Chapter 090](./090-hum-003-approval-gate.md) binds the review decision. [TOL-007 · Chapter 050](./050-tol-007-idempotent-tool-execution.md) prevents duplicated intent. [TOL-006 · Chapter 049](./049-tol-006-tool-result-validation.md) checks that the provider's result actually corresponds to the requested operation.

### Alternative Patterns

[TOL-001 · Chapter 044](./044-tol-001-typed-tool-invocation.md) provides argument binding without requiring a separate shared service. [SEC-001 · Chapter 113](./113-sec-001-policy-enforced-execution.md) describes the policy decision at the enforcement point regardless of deployment topology.

### Conflicting Patterns

A transparent [REL-001 · Chapter 103](./103-rel-001-bounded-retry.md) retry after an uncertain write can duplicate an effect. Require reconciliation and target-side idempotency before enabling retries for that operation.

### Pattern Variants

An in-process gateway centralizes checks within a service. A network gateway mediates multiple clients. A durable command gateway records reservations before asynchronous dispatch and requires explicit recovery of interrupted work.

### Pattern Composition Example

A desk assistant proposes follow_up. The supervisor approves the exact change. The gateway reserves the attempt and invokes the ticket adapter. An ambiguous result enters reconciliation. A verified receipt updates the desk view.

### Further Reading

- AWS, [Amazon Bedrock AgentCore Gateway](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html), documents a managed gateway for agent traffic and tool integration.
- OWASP GenAI Security Project, [Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), discusses limiting functionality, permissions and autonomy. The specific approval and counter protocol is an illustrative application design.

[Open the companion project](../../patterns/tol-005-tool-execution-gateway/README.md)

---

[← Previous](047-tol-004-tool-adapter.md) · [Contents](../../README.md) · [Next →](049-tol-006-tool-result-validation.md)
