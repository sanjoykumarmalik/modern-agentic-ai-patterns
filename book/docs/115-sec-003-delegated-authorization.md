---
id: sec-003-delegated-authorization
title: "SEC-003 · Delegated Authorization"
sidebar_label: "115 · Delegated Authorization"
sidebar_position: 115
description: "Issue narrowly scoped authority to act for a principal."
---

# Chapter 115 · SEC-003 · Delegated Authorization

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | SEC-003 |
| Name | Delegated Authorization |
| Alternative names | Constrained delegation, on-behalf-of authority |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Security, Safety and Governance |
| Secondary classifications | Least privilege, audience restriction |
| Technical lineage | OAuth delegation and resource-specific authorization |
| Maturity | Established |
| Implementation complexity | High across independent identity and resource domains |
| Architecture layer | Authorization service and resource enforcement point |
| Supported autonomy | A1 evidence gathering or A2 and A3 actions under separately defined grants |
| Typical latency impact | Issuance, validation and current authority checks |
| Typical cost impact | Credential service calls, revocation infrastructure and decision records |

**Five-minute assessment.** A buyer can read and assign a case. A worker can read and summarize. Which operation may the worker perform for the buyer? Ask the team to show where the answer is computed and how it changes after the buyer withdraws permission.

## 2. Intent (The "Why")

Give a verified actor limited authority to perform a defined task for a principal. Constrain that authority by the principal's rights, the actor's permitted duties, the actual mandate, the target resource and time.

[Identity Propagation](114-sec-002-identity-propagation.md) establishes who is involved. Knowing both identities does not settle what one may do for the other. A planner that can name an operation must still obtain authorization from a trusted service before execution.

## 3. Motivation & Use Cases (The "When")

A buyer asks a procurement assistant to check the status of amendment V17. The assistant sends the task to a workflow worker. The buyer has authority to move the case between desks, but the request is for a status read. The worker should be able to complete the lookup without acquiring the buyer's reassignment powers.

### Real-World Scenario

The fictional procurement service limits the task to tenant north, buyer7, actor worker, resource V17 and audience cases. The buyer's current rights include read and assign. The worker's approved functions include read and summarize. The explicit request is read. Only read satisfies all three constraints.

At minute 55 the worker requests 20 minutes of access. Local policy allows at most ten minutes and the parent mandate ends at minute 60. The resulting interval is five minutes. A read at 59 can proceed to the resource policy check. A read at 60 needs a new valid basis. The worker cannot renew authority merely by moving the task to another queue.

Measure unnecessary privilege in issued grants, rejected out-of-scope attempts, successful authorized reads and the customer effort needed to recover expired work.

### When to Use

Use delegation when an authenticated actor must perform a task for another principal across a service boundary. Common examples include a temporary document lookup, a calendar availability query or a constrained update after approval. Prefer a short interval and a narrow operation for a bounded task.

### When Not to Use

Avoid delegating a user's entire session when a service needs one field. A maintenance task performed under an independent service mandate should use its own identity. When the user must personally approve the exact final operation, delegation alone cannot satisfy that requirement.

### Preconditions and Dependencies

Define a trusted issuer, authenticated subject and workload, resource-specific operation names, authorized audience and parent mandate. Establish whether onward delegation is allowed. Identify how the resource service checks expiration, withdrawal and current tenant membership. Document what happens when the worker resumes after the parent mandate ends.

### Simpler Alternatives

For a single request inside one service, apply the user's current rights directly at the resource boundary. A narrow backend endpoint that returns an approved status can avoid issuing a portable credential. Use a separate delegation service where the workload and resource require independently verifiable authority.

## 4. Structure & Participants (The "Who/What")

| Participant | Responsibility | Evidence |
|---|---|---|
| Principal | Express the intended task | Authenticated mandate |
| Workload | Request minimum authority | Verified actor identity |
| Issuer | Intersect applicable constraints | Scoped grant or refusal |
| Credential adapter | Protect and present evidence | Audience-bound credential |
| Resource service | Verify use and enforce current policy | Decision and receipt |
| Revocation owner | Withdraw authority | Mandate state and effective time |

```mermaid
flowchart TD
  P["Principal mandate"] --> I["Authorization service"]
  W["Authenticated worker"] --> I
  R["Resource and actor policy"] --> I
  I -->|No valid scope| D["Refuse"]
  I -->|Narrow grant| C["Protected credential adapter"]
  C --> A["Case API"]
  V["Current mandate state"] --> A
  A -->|Matches| E["Resource policy check"]
  A -->|Invalid| H["Hold task"]
```

The issuer makes a decision about granting authority. The resource service makes a later decision about using it. The model proposes the task without handling the credential. Withdrawal between these two decisions is a normal condition that needs an explicit response.

## 5. Collaboration & Execution Flow (The "How")

1. Verify the originating subject, acting workload and task relationship.
2. Resolve the allowed tenant, target case and audience from trusted records.
3. Require the requested operation to satisfy every applicable permission set and the user mandate.
4. Compute expiry from the shortest valid interval. Refuse an already expired parent.
5. Deliver the grant through a protected adapter to the intended service.
6. At use, validate current evidence, actor binding, exact operation and time. Then evaluate resource policy.

### Successful Execution

The worker requests read for V17 at minute 55. Both permission sets contain read. The issuer limits the end to minute 60. At minute 59 the case API verifies the original buyer, tenant, actual worker, resource, operation and recipient. The grant is active. The service may now evaluate whether the case remains available to this buyer.

### Failure and Recovery Path

An assignment request fails issuance because the worker lacks that duty. A summarize request fails because the buyer lacks that right in this profile. A read grant presented for V18 fails use even though the action name matches.

Suppose the buyer withdraws the mandate at minute 57. The resource adapter obtains inactive status at minute 59 and refuses use before the ordinary expiration time. Investigate work already completed separately. Revocation cannot undo information already returned or a previously committed change.

### Termination Conditions

End issuance on any missing constraint. Stop use when validity, audience, actor, scope or active status cannot be established. Do not create a new grant from an expired parent. A fresh request requires a current mandate and a new policy decision. A refused action must not trigger retries with progressively broader permissions.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes mapping the principal and worker rights, ten testing the shortest expiry and ten withdrawing the mandate after issuance. Ask the resource team to show which operation would still be possible if the identity service became unavailable.

### Implementation Strategy

Separate a pure scope calculation from credential handling. The companion models the result of an authorization decision with an internal list. It neither issues nor verifies a real access token. In production use an approved issuer, a supported validation library and an authenticated service channel.

The fixture fixes the resource and makes read the only overlapping right. In a larger system represent the explicit task mandate as an additional independent constraint. Never infer user intent solely from the overlap of broad role permissions.

### State Model

An issuance request contains actor, case, action, audience, issue minute and requested lifetime. The trusted configuration provides subject, tenant, allowed actors and resources, rights and parent expiry. The internal grant records six identity and operation fields followed by start and exclusive end.

A use record contains those same six fields from a verified context, current time and active mandate status. Production must also distinguish grant identity, issuer, token type, authorized resource namespace and any required proof of possession.

### Input and Output Contracts

```json
[["worker","V17","read","cases",55,20],["buyer7","north","worker","V17","read","cases"],59,true]
```

```json
"eligible"
```

Return refused for an issuance failure, withdrawn for inactive or unknown status, expired for an invalid use time, mismatch for a different use context and eligible for a matching grant. The final result is a prerequisite for execution. Reject zero or negative requested lifetimes.

### Prompt Design

```text
System: Propose the minimum case operation needed for this request.
Task: Select one case reference and one requested operation from the
authorized display options. Return JSON with case_ref and operation.
If the task exceeds the stated request, return REVIEW. Never request
credentials, infer additional rights or choose a downstream identity.
User task: {{task}}
Display options: {{choices}}
```

The prompt discourages unnecessary requests. The service resolves actual rights and enforces the mandate. A returned operation name is untrusted input. No credential value appears in model context.

### Control Logic

```text
Bind the verified principal and current actor to the task
Reject any target or operation outside the permitted intersection
Set expiry to the earliest parent, requested or local end
At presentation require an active mandate and valid interval
Compare every protected use field with the grant
Pass matching context to current resource policy
```

The resource service should verify identity and context itself. A model-supplied boolean claiming that the grant is active cannot support this decision.

### Reference Implementation

```python
def issue(request, cfg):
    actor, case, action, audience, now, ttl = request
    if type(now) is not int or now < 0 or type(ttl) is not int or ttl <= 0:
        raise ValueError("invalid time")
    if actor != cfg["actor"] or audience != cfg["audience"] or case != cfg["case"]:
        return None
    if action not in cfg["subject_rights"] or action not in cfg["worker_rights"]:
        return None
    end = min(cfg["parent_end"], now+ttl, now+cfg["max_ttl"])
    if now >= end:
        return None
    return [cfg["subject"],cfg["tenant"],actor,case,action,audience,now,end]

def evaluate(row, cfg):
    request, use, minute, active = row
    grant = issue(request,cfg)
    if grant is None:
        return "refused"
    if active is not True:
        return "withdrawn"
    if type(minute) is not int or not grant[-2] <= minute < grant[-1]:
        return "expired"
    if use != grant[:6]:
        return "mismatch"
    return "eligible"
```

The internal list is transparent to make the comparison inspectable. It is unsuitable as a bearer credential. In the lab, all evidence comes from controlled fixtures. A live deployment must verify authenticity before passing attributes into equivalent policy logic.

### Tool and Integration Contracts

Define `request_authority(task_ref, resource, action, audience, requested_ttl)` under the authenticated worker identity. Derive the subject and mandate from the protected task record. Return a protected handle or a refusal. On use, the resource adapter validates the intended recipient, subject, presenting actor and permitted operation.

Bound status checks by the caller's remaining deadline. If active status is required and the service fails to respond, hold the operation. Deduplicate issuance retries by request identity and preserve the original upper expiry. Handle mutation idempotency independently of credential reuse.

### Production Controls

Disable onward delegation by default in this profile. Record grant ID, subject reference, actor, scope, reason and expiry without storing the raw credential in ordinary logs. Monitor scope refusals, issuance latency, expired queue entries and time from withdrawal to enforcement. Exercise revocation during an active workflow and document any delay introduced by caching.

### Testing and Evaluation

The seven fixtures cover successful use, exact expiry, withdrawal, changed resource, two asymmetric permission failures and a short requested lifetime. The matrix evaluates 216 issuance combinations across actor, resource, action, audience, start time and duration. A separate test changes each protected use field in turn.

In staging verify real issuer and recipient behavior, including changed membership after issuance and a revocation-service outage. Require no downstream operation for a mismatched grant and no issued expiry beyond its parent. Compare with the earlier broad service-account design using the number of unnecessary operations available to the worker and the success rate of legitimate requests.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/sec-003-delegated-authorization
sh verify.sh
python3 main.py
```

Expect eligible, expired, withdrawn, mismatch, refused, refused and expired. Reduce parent_end to 59 in a temporary copy. The first use now falls exactly on the exclusive boundary and fails. Restore the configuration before verification.

## 7. Trade-offs & Consequences

Narrow authority limits what an actor can do during a task. It also creates more opportunities for a legitimate long-running job to need renewed evidence.

### Advantages

- Subject and workload rights are checked independently.
- A case-specific grant prevents using the same authority for another case.
- Short validity limits the duration of exposure after an unexpected delay.

### Disadvantages

Issuance and current-state checks can add dependencies. A broad permission vocabulary can defeat otherwise careful scoping. Users may face repeated authorization prompts if the task duration is poorly understood.

### Failure Modes and Mitigations

| Failure | Signal | Response |
|---|---|---|
| Grant outlives parent | Child end exceeds parent end | Refuse issuance and inspect issuer |
| Actor changes during recovery | Presenter differs from bound actor | Reestablish authority |
| Resource changed after approval | Case mismatch | Request a new mandate |
| Withdrawal not visible | Use succeeds after required cutoff | Suspend route and inspect cache |
| Credential appears in diagnostics | Sensitive log finding | Restrict records and follow revocation procedure |

### Cost and Performance Implications

A worker issuing one grant per task and checking it on three resource calls makes four identity-related operations if each check is remote. At 20 tasks per second that is 80 operations per second. Measure the availability cost of those checks against the required withdrawal speed. A local validation strategy needs an explicit approach to residual validity after revocation.

### Security and Governance Implications

Use audience restriction, least privilege and short validity appropriate to the task. Protect credentials in transit and storage. Recheck user membership and current resource policy. Keep human approval separate when a specific effect requires consent. The local profile is an engineering example, not a complete OAuth implementation.

### Production Readiness Checklist

- [ ] Bind the user mandate to a named actor, audience and resource.
- [ ] Test rights present on only one side of the delegation.
- [ ] Enforce the shortest permitted expiry.
- [ ] Withdraw the grant between issuance and presentation.
- [ ] Confirm that no credential enters model prompts or ordinary traces.

### Architectural Verdict

Use delegated authorization when a workload acts for another principal and needs limited, verifiable rights. Prefer a narrow server operation where a transferable credential adds no useful separation.

## 8. Related Patterns

The next boundary concerns the content an authorized actor reads. Permission to read an attachment does not give that attachment authority to change the task.

### Complementary Patterns

[Identity Propagation](114-sec-002-identity-propagation.md) supplies principal context. [Policy-Enforced Execution](113-sec-001-policy-enforced-execution.md) checks actual use. [Approval Gate](090-hum-003-approval-gate.md) binds consequential changes to consent.

### Alternative Patterns

A workload can act under its own narrow authority for an independently assigned duty. An authenticated user can perform the operation directly when no intermediary is needed.

### Conflicting Patterns

Forwarding a broad session credential to every tool undermines scope restriction. Deriving the issuer, subject or permitted action from retrieved text confuses data with authority.

### Pattern Variants

A recipient-specific grant restricts the receiving service. A transaction-bound grant also identifies a single intended effect. A revocable reference grant supports online checks at the cost of another dependency.

### Pattern Composition Example

Authorize a worker to read V17 for buyer7. The returned case includes a supplier attachment. Chapter 116 isolates that external content so it can contribute evidence without changing the grant or selecting a new operation.

### Further Reading

- [RFC 8693, OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693.html) distinguishes delegation and impersonation and defines exchange concepts.
- [RFC 9700, Section 2.3, Access Token Privilege Restriction](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.3) discusses restricting privileges and intended recipients. The minute-based grant profile is illustrative.

[Open the companion project](../../patterns/sec-003-delegated-authorization/README.md)

---

[← Previous](114-sec-002-identity-propagation.md) · [Contents](../../README.md) · [Next →](116-sec-004-untrusted-content-isolation.md)
