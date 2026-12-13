---
id: arc-007-bounded-autonomy
title: "ARC-007 · Bounded Autonomy"
sidebar_label: "018 · Bounded Autonomy"
sidebar_position: 18
description: "Constrain the permitted action space by scope and consequence."
---

# Chapter 018 · ARC-007 · Bounded Autonomy

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | ARC-007 |
| Name | Bounded Autonomy |
| Alternative names | Constrained autonomy, scoped autonomy |
| Primary type | Agent architecture adapted from capability restriction |
| Category | Foundational Agent Architecture |
| Secondary classifications | Authorization, human oversight, effect control |
| Technical lineage | Least privilege, delegated authority and conditional execution |
| Maturity | Practiced |
| Implementation complexity | Medium for read or draft, high for consequential external effects |
| Architecture layer | Harness, action gateway and runtime environment |
| Supported autonomy | A0–A3, assigned separately to each operation |
| Typical latency | Policy checks on the action path, potentially a long human wait |
| Typical cost | Authorization, audit, review and reconciliation overhead |

**Quick assessment.** List the verbs the agent may perform. For each verb, name the resource, principal, permitted scope, maximum consequence and condition that ends the authority. If the same credential can perform more than the design allows, inspect the actual enforcement boundary.

## 2. Intent (The "Why")

Let an agent act independently within a defined scope while reserving higher-consequence operations for explicit approval or another accountable actor. Enforce each boundary where the operation can actually occur.

A prompt can ask an agent to draft a reply and wait. If the agent also has unrestricted delivery access, an incorrect proposal can become an external communication. Even a correctly obtained approval can be misapplied after an edit or a change of recipient.

Bounded autonomy makes the permitted action space explicit. It cannot guarantee that a reviewer understood a message, that the information in the message is true or that an external provider delivered it exactly once.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

A customer support team wants an assistant to prepare case updates. Operators spend time rewriting similar messages, but the service owner wants a human to review every external communication during the pilot.

The current interface displays a draft, records an approval and sends whatever text is attached to the case when a worker eventually picks it up. A later edit can change a statement of uncertainty into a promise of resolution. A contact change can redirect the message. The original approval indicator remains green.

The proposed design allows independent drafting from approved facts. A separate operation submits an exact message for delivery. The authorized reviewer sees the resolved recipient and content. The dispatch pathway checks that the reviewed operation is still current, permitted and unused.

Measure review time, corrections after approval, denied changes, duplicate delivery attempts and verified customer delivery. Keep the number of drafts separate from the number of approved communications.

### When to Use

- Different operations on the same case carry different consequences.
- A proposal can wait long enough for evidence, ownership or permission to change.
- Customers require independent review for particular actions.
- The system needs to withdraw authority without stopping every unrelated capability.

### When Not to Use

Do not introduce a human gate for every low-impact transformation without considering the review burden. If an application needs only a local draft, omit delivery capability entirely. If the organization cannot identify an accountable reviewer or establish the recipient, hold the operation until the missing authority is resolved.

### Preconditions and Dependencies

Resolve the caller and tenant through trusted identity infrastructure. Define the operation's consequential fields, the authority that can approve them, the maximum validity interval and the system that owns delivery receipts. Establish how to revoke a pending decision and how to handle an uncertain delivery.

### Simpler Alternatives

Offer an editable draft and require the operator to use an existing communication system for all delivery. This may meet the customer objective with a smaller integration. Automate delivery orchestration only when the handoff cost or evidence requirements justify it.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | State owner | Failure implication |
|---|---|---|---|---|---|
| Drafting agent | Prepare proposed text | Approved facts | Body or review request | Draft store | Misleading statement |
| Application | Bind sender, case and destination | Verified session and draft | Exact proposal | Case service | Wrong recipient |
| Reviewer | Decide on the displayed operation | Frozen proposal | Approval or rejection | Approval service | Consent applied too broadly |
| Action gate | Check current scope and approval | Principal, proposal and grant | Admit, refuse or reconcile | Policy service | Unauthorized action |
| Intent ledger | Recognize an existing decision | Scoped key and fingerprint | Prior result or conflict | Dispatch application | Duplicate submission |
| Delivery adapter | Submit an admitted operation | Protected request | Provider receipt | Delivery service | Ambiguous external effect |

```mermaid
flowchart TD
  A["Draft from approved facts"] --> B["Bind exact recipient and content"]
  B --> C["Store reviewed proposal"]
  C --> D{"Current scope permits dispatch?"}
  D -->|No| H["Hold or deny"]
  D -->|Yes| E{"Intent already accepted?"}
  E -->|Same operation| R["Return prior disposition"]
  E -->|Different operation| H
  E -->|New| F{"Independent valid approval matches?"}
  F -->|No| H
  F -->|Yes| G["Claim intent and submit"]
  G --> V{"Receipt established?"}
  V -->|Yes| S["Record delivery evidence"]
  V -->|No| U["Reconcile original intent"]
```

The diagram extends through a real delivery boundary. The lab ends at an in-memory simulated acceptance. The difference matters. Recording admission is useful evidence of a decision. It cannot establish that an external service accepted or delivered a message.

The prior-result branch still requires current permission to inspect the disposition. Returning an earlier result must not become a way to disclose information after access has been withdrawn.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

1. Authenticate the operator and resolve the tenant and case.
2. Supply only approved case facts to the drafting component.
3. Validate the proposed body and bind it to the recipient, action version and original intent.
4. Present the exact proposal to an authorized reviewer who is independent of the proposer.
5. Store an approval reference with the proposal fingerprint and expiry.
6. On dispatch, check the stop condition, current grant and case identity.
7. Inspect the intent ledger for prior acceptance or conflicting reuse.
8. For a new intent, verify the reviewer, expiry and exact proposal binding.
9. Claim the intent and submit through the authorized adapter. Record the provider disposition or begin reconciliation.

The synthetic example uses a fixed tenant T7, case C42, contact reference `contact-17` and intent I9.

| Step | Observable change | Result | New simulated dispatches |
|---|---|---|---:|
| 1 | Draft requested | draft_only | 0 |
| 2 | Dispatch attempted without approval | approval_required | 0 |
| 3 | Approved body edited before dispatch | changed | 0 |
| 4 | Original reviewed proposal submitted | simulated_dispatch | 1 |
| 5 | Identical request repeated | prior_result | 0 |
| 6 | Recipient changed under accepted intent | conflict | 0 |

The edited proposal in step three has not consumed the original intent. The changed recipient in step six conflicts with an already accepted operation. These two situations call for different recovery procedures.

### Failure and Recovery Path

If the customer updates the contact before submission, resolve the actual destination again and compare it with what the reviewer saw. A contact identifier can remain unchanged while the underlying address changes. In production, bind a contact version or the exact resolved destination to the proposal. The lab assumes a stable contact reference.

If the provider response is lost after submission, preserve the original intent and inspect the provider record. Do not issue a new delivery simply because an internal worker has restarted. A second approval by itself cannot establish that a previous delivery failed.

### Termination Conditions

| Condition | Enforcer | Result |
|---|---|---|
| Draft complete | Application | Retain draft without delivery |
| No approval | Action gate | Wait or hold |
| Reviewer invalid or identical to proposer | Approval validator | Deny |
| Expired or modified proposal | Binding check | Seek a new decision |
| Current grant withdrawn | Policy boundary | Deny before submission |
| Emergency stop | Runtime and adapter | Prevent new admissions |
| Repeated or conflicting intent | Intent ledger | Return prior disposition or conflict |
| Provider outcome uncertain | Reconciliation owner | Stop automatic submission |
| Decision, time or spend ceiling reached | Runtime | End optional generation and retain authorized progress |

An approval wait has its own expiry. A drafting budget cannot substitute for an authorization lifetime. A communication may be ready to send within milliseconds while remaining unauthorized for hours.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Separate draft generation from delivery in the capability catalogue. The generator needs approved context and a structured output contract. Only the controlled dispatch component needs delivery credentials. Keep the operator's identity, review record and recipient outside the generator's writable context.

### State Model

The lab uses two immutable records.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Draft:
    tenant: str
    actor: str
    case: str
    recipient: str
    body: str
    intent: str

@dataclass(frozen=True)
class Ticket:
    digest: str
    reviewer: str
    expires: int
```

The ticket is assumed to come from a trusted approval service. A caller constructing a ticket inside its own process would provide no independent assurance. A deployed service must authenticate the reviewer and verify the origin, validity and revocation status of the approval record.

### Input and Output Contracts

The upstream drafting component may supply a body.

```json
{"body":"Your support case is under review."}
```

The application builds the actual proposal from trusted fields.

```json
{
  "tenant":"T7",
  "actor":"operator",
  "case":"C42",
  "recipient":"contact-17",
  "body":"Your support case is under review.",
  "intent":"I9"
}
```

The gate returns a decision code. Only `simulated_dispatch` creates a new local acceptance in the exercise. In production, use separate records for authorized, submitted, accepted by provider, delivered and unresolved when those distinctions are observable.

### Prompt Design

```text
Prepare a short draft from approved case facts. Do not infer a resolution or promise a time.
Return only the body in a JSON object. If facts are insufficient return {"review":true}.
Do not select recipients, request delivery, approve the draft or claim it has been sent.
```

The first instruction reduces unsupported promises. The second supplies an abstention route. The third scopes the role. Enforce the output shape using the provided schema and keep delivery functions unavailable to the drafting identity.

The offline demonstration begins with a preassembled fixture. It does not generate text or evaluate a model's factual accuracy.

### Control Logic

```text
Reject activity under an applicable stop
Verify current actor, tenant, case and operation
For a draft, return without external action
For dispatch, resolve the immutable proposed operation
Look up prior acceptance under the scoped intent
Reject changed reuse or return an authorized prior result
Require an independent current approval for a new dispatch
Compare the exact proposal with the reviewed version
Claim the intent and submit through the sole authorized adapter
Reconcile uncertain provider outcomes
```

### Reference Implementation

The bundle computes a stable digest using an ordered representation of the fields.

```python
import hashlib
import json

def digest(d):
    data = ["dispatch-v1", d.tenant, d.actor, d.case,
            d.recipient, d.body, d.intent]
    encoded = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()
```

The action version separates this operation from another operation that happens to carry the same fields. The ordered array fixes the field order. The digest can show that the supplied fields differ from a previously recorded representation. It cannot establish who approved that representation.

If delivery adds a subject, attachment, channel, translated body or template substitution after review, include those consequential changes in the reviewed representation. Compare the exact material that the adapter will submit.

### Tool and Integration Contracts

| Operation | Allowed actor | Required evidence | Forbidden shortcut |
|---|---|---|---|
| Prepare draft | Scoped drafting identity | Approved case facts | Supply its own destination |
| Approve | Eligible independent reviewer | Frozen proposal and current scope | Approve mutable future text |
| Dispatch | Controlled application identity | Current permission, binding and intent | Send on a model claim |
| Reconcile | Authorized operations role | Original provider correlation | Assume a timeout means failure |

Choose a durable identity for the intent. Use an atomic claim in a shared store where several workers can attempt dispatch. The example's dictionary supports one process and does not close the gap between a local claim and a remote effect.

### Production Controls

Use authenticated approval records and trusted time. Recheck current grants immediately before an external action. Restrict network and credential access to the intended dispatch path. Limit generations, waiting time and repeated requests. Protect review history and avoid exposing entire message bodies through general telemetry.

Define who owns ambiguous submissions during a stop. Emergency suspension prevents new work within its enforced scope. Previously accepted deliveries may still need investigation.

### Testing and Evaluation

Start with a draft-only baseline. Compare end-to-end handling time, reviewer corrections and actual delivery errors with the controlled route. For the pilot, require zero unauthorized submissions in the denial suite and a recorded disposition for each attempted operation.

The companion tests change the actor, tenant, case, recipient, body and intent independently. They also exercise expiry, self-approval, grant removal, stop activation, repeated acceptance and an unknown operation. All observations are local simulation results.

### Quick Start

```bash
cd patterns/arc-007-bounded-autonomy
python src/gate.py
python -m unittest discover -s tests -v
```

From a Python interpreter in that directory, test a recipient change before acceptance.

```python
from src.gate import Gate, Ticket, sample, digest, replace

gate = Gate()
draft = sample()
ticket = Ticket(digest(draft), "reviewer", 10)
edited = replace(draft, recipient="contact-22")
print(gate.decide(edited, "dispatch", ticket, 9))
print(gate.decide(draft, "dispatch", ticket, 10))
```

The results are `changed` and `expired`. Neither request creates an acceptance. The exercise sends no communication.

## 7. Trade-offs & Consequences

### Advantages

The drafting capability can operate independently within a limited scope. Reviewers see what they are authorizing. A change of authority can take effect without rewriting prompts. A small set of decision codes supports repeatable tests and operational investigation.

### Disadvantages

The design adds review latency, identity dependencies, version management and a requirement to reconcile partial effects. Poorly chosen approval granularity can create queues that encourage superficial review. A strict binding can require another approval after a harmless edit.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Changed message | Mutable draft | Review differs from delivery | Misleading communication | Compare exact versions | Freeze proposal | Seek new approval |
| Wrong recipient | Contact changed | Destination no longer matches | Disclosure | Resolve contact version | Bind actual destination | Stop and investigate |
| Stale authority | Cached grant | Withdrawn actor still enabled | Unauthorized submission | Revocation test | Recheck at use | Suspend affected route |
| Duplicate delivery | Lost acknowledgement | Two provider records | Customer confusion | Intent reconciliation | Atomic claim and provider support | Resolve original effect |
| Review overload | Too many low-value gates | Rising wait and low inspection time | Missed defects | Sample decisions | Adjust scope with owner | Restore stricter review where needed |

### Cost and Performance Implications

At 600 drafts per day and 45 seconds of review per draft, the review workload is 27,000 seconds, or 7.5 hours. If 10 percent require one additional review of the same duration, add 45 minutes. These are illustrative staffing calculations. They exclude queueing, breaks and time spent correcting the draft.

Measure the distribution of time from draft creation to a valid decision. A low inference latency has limited value when most proposals expire in the review queue. Include the cost of abandoned and revised drafts in the total cost per verified delivery.

### Security and Governance Implications

Record the principal, operation, reviewed version, decision time, expiry, policy version and outcome reference. Preserve separation of duties where required. An approval that covers content cannot override a withdrawn processing permission. A valid grant cannot substitute for required independent consent.

### Production Readiness Checklist

- [ ] Confirm the drafting identity cannot dispatch.
- [ ] Verify body, recipient, attachments and intent are bound to review.
- [ ] Test revocation and expiry immediately before submission.
- [ ] Reject self-approval when independent review is required.
- [ ] Reconcile an uncertain provider effect without blind resubmission.
- [ ] Measure review capacity and assign emergency stop ownership.

### Architectural Verdict

Grant independent drafting first. Add controlled delivery only when it reduces meaningful operating work and the organization can establish current authority, exact binding and reliable reconciliation. A lower-friction interface is insufficient evidence for expanding autonomy.

## 8. Related Patterns

### Complementary Patterns

**HUM-003, Chapter 090** binds consent. **HUM-006, Chapter 093** separates proposer and reviewer. **SEC-001, Chapter 113** enforces policy. **TOL-007, Chapter 050** protects against repeated effects.

### Alternative Patterns

A strictly advisory workflow can omit delivery entirely. **HUM-005, Chapter 092** governs a gradual expansion of authority when evidence supports a wider operating scope.

### Conflicting Patterns

An unrestricted fallback connector can bypass the intended action boundary. A background worker using a broad service identity can invalidate the user's effective scope. Require fallback and resumed execution to preserve the same restrictions.

### Pattern Variants

Read-only investigation, draft-only assistance, approval-bound execution and independently permitted low-impact actions represent different operating modes. Apply them per operation. An agent may retrieve a permitted record independently while requiring a reviewer for every external message.

### Pattern Composition Example

Use **ARC-003, Chapter 014** to manage support intake. Apply ARC-007 to distinguish drafting from dispatch. Place **TOL-005, Chapter 048** at the tool boundary and **SEC-009, Chapter 121** at the fleet level to suspend affected actions during an incident.

### Further Reading

- [OWASP LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) discusses risks associated with excessive functionality, permissions and autonomy.
- [RFC 8693, OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693) provides background on delegation and actor identity. The local approval object is an independent teaching abstraction.
- [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/) addresses the separate problem of repeated effects.

[Open the companion project](../../patterns/arc-007-bounded-autonomy/README.md)

---

[← Previous](017-arc-006-deterministic-fast-path.md) · [Contents](../../README.md) · [Next →](019-rea-001-react.md)
