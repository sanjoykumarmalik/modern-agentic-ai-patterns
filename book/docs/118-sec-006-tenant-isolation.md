---
id: sec-006-tenant-isolation
title: "SEC-006 · Tenant Isolation"
sidebar_label: "118 · Tenant Isolation"
sidebar_position: 118
description: "Scope storage, retrieval and execution to an independently verified tenant."
---

# Chapter 118 · SEC-006 · Tenant Isolation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | SEC-006 |
| Name | Tenant Isolation |
| Alternative names | Multitenant partitioning, tenant-scoped access |
| Primary type | A · Adaptation of conventional engineering |
| Category | Security, Safety and Governance |
| Secondary classifications | Data partitioning, scoped execution and cache isolation |
| Technical lineage | Multitenant SaaS architecture and row access policy |
| Maturity | Practiced |
| Implementation complexity | High across independent stores and asynchronous workers |
| Architecture layer | Governance across runtime, memory, retrieval and tools |
| Supported autonomy | A0–A3 wherever a tenant owns resources, A0 lookup here |
| Typical latency impact | Conditional on membership checks and partition locality |
| Typical cost impact | Higher for dedicated capacity, conditional for pooled storage |

**Discovery test.** Give two customer accounts the same local reference. Ask the team to retrieve both through the same warm worker. Repeat after withdrawing the first membership. If the only test evidence comes from a fresh login, the most interesting part of the workflow has yet to run.

## 2. Intent (The "Why")

Confine every resource access and observable result to the tenant selected through a verified membership. Preserve that restriction when a request moves through caches, queues and background execution.

The next model call cannot undo a read that already crossed a customer boundary. A prompt naming the tenant also cannot constrain a database connection. Isolation makes the tenant part of the resource identity and the authority to use it. It still requires correct membership administration and independent permissions within that tenant.

## 3. Motivation & Use Cases (The "When")

A logistics provider offers a shared assistant for warehouse inquiries. Two customers each have a collection numbered 7. Both ask which dock to use.

### Real-World Scenario

The old portal opens a separate customer workspace and looks up the collection there. The new assistant queues inquiries behind a shared worker. To improve response time, the team caches the result of a dock lookup. With a cache indexed by collection number, the first answer can become the second customer's answer. A valid login and a correctly partitioned database cannot repair a cache hit that skips the database.

Use synthetic east and west accounts. East expects Dock A and west expects Dock B. Include an east-only collection 9. A west request for 9 must convey no information about its existence elsewhere. Measure correct scoped answers, withheld legitimate reads and any foreign results, including those supplied to inference but never displayed.

### When to Use

Use explicit tenant isolation when any index, connector, model session, memory store, retry queue or operational interface serves multiple customers. Treat support staff switching between workspaces as a first-class case. A single identity can hold several memberships.

### When Not to Use

Avoid implementing a pooled policy layer inside a dedicated deployment that already has one customer per independently secured stack and no shared data paths. Check shared backups, support and telemetry before accepting that premise. For intentional cross-organization reporting, design a separately governed export with defined recipients.

### Preconditions and Dependencies

Require an authoritative directory, authenticated queue producer, known tenant ownership for each record and resource-level enforcement. Obtain test accounts in separate partitions and a way to revoke membership while work is pending. Decide which service owns role changes and how a worker learns about them.

### Simpler Alternatives

Start with a dedicated read-only connector per customer and no cache. A conventional portal lookup solves the dock question without inference. Introduce shared workers when measured operating costs justify the additional tests and operational controls.

## 4. Structure & Participants (The "Who/What")

In a pooled service, place a membership check before any reuse and constrain the storage client independently. A cache is another data store.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Portal | Authenticate and select workspace | Session, choice | Bound job | Session record | Reject ambiguous choice |
| Directory | Confirm active scope | Session reference | Tenant and epoch | Membership generation | Pause sensitive reads |
| Worker | Validate job and form key | Job and binding | Scoped lookup | Attempt | Hold mismatch |
| Cache | Reuse tagged value | Composite key | Matching entry or miss | Expiring copies | Quarantine mismatch |
| Store | Enforce partition and role | Scoped client, local ID | Authorized row | Source record | Withhold on absence |
| Response broker | Check delivery context | Result and destination | Scoped response | Delivery receipt | Suppress stale response |

```mermaid
flowchart TD
  A["Authenticated portal"] --> B["Bound queue job"]
  B --> C{"Worker checks current binding"}
  D["Membership directory"] --> C
  C -->|Stale or missing| H["Hold without data"]
  C -->|Valid| E{"Scoped cache"}
  E -->|Wrong tag| H
  E -->|Miss| F["Partition enforced read"]
  F -->|Absent or denied| H
  F -->|Row| G["Store tagged copy"]
  G --> I{"Delivery scope still valid?"}
  E -->|Valid hit| I
  I -->|No| H
  I -->|Yes| J["Selected workspace"]
  H -->|New authorized request| A
```

The return arrow represents a new user request after resolution. There is no search across other partitions. Delivery is a second decision because the portal can switch workspace while a job runs. A privileged support exception requires separate approval outside the depicted lookup.

## 5. Collaboration & Execution Flow (The "How")

Replay the first three jobs in sequence without resetting the cache. Their ordering is part of the test.

### Successful Execution

1. The portal authenticates session `s1` and selects east.
2. The producer checks its read role and accepts collection `7` as a string.
3. The directory returns east at membership epoch 4.
4. The producer binds the job to that reference and epoch.
5. A worker verifies the job origin and refreshes membership.
6. It probes the tuple `(east, s1, 4, 7)` and misses.
7. A scoped read returns Dock A. The worker stores the tagged value.
8. The broker verifies the destination and returns Dock A to east.
9. Session `s2` requests west collection 7 at epoch 2. A distinct key yields Dock B.
10. The first session repeats its request. A matching tag allows a hit.
11. Any unresolved destination would end in a hold without a body.
12. The console displays only the selected workspace's value and closes the attempt.

### Failure and Recovery Path

Withdraw session `s1` after filling the cache. A delayed job still names east and epoch 4. The directory has no binding, so the worker returns `hold` before looking at the cached answer. Do not silently change an old job to the user's newly selected tenant. Discard it and request a fresh operation.

If a tag mismatch occurs, isolate the affected cache namespace, suspend reuse and identify impacted deliveries using protected correlation records. Resume from verified source reads after validating the partition policy. A cache flush alone leaves the faulty key construction in place.

### Termination Conditions

One job admits one directory check at the worker, one cache probe and at most one source read. The production broker repeats authorization before disclosure. A missing membership, changed epoch, cancellation, expired deadline or exhausted read quota terminates the attempt. A queue supervisor limits redelivery and quarantines repeated failures. No model tokens, planning loop or approval override are required for this lookup.

## 6. Implementation & Prompt Mechanics

Build a small fixture where a correct value for one caller is a failure for another. Treat the request sequence and cache lifetime as test inputs.

### Implementation Strategy

Begin with a server-side session bound to one selected membership. Increment an epoch whenever that binding or its permissions change. Prevent generation reuse when recreating a membership. Resolve each queued reference against the current directory. Verify job integrity before trusting even the session reference.

Create a storage client constrained to the resulting partition. With a pooled relational database, pair a composite key with row security and a restricted runtime role. Exercise the real application role, since privileged roles can bypass row policies. Scope connection settings to the transaction and reset them on return. Include the tenant in foreign keys so an order cannot link to another tenant's dock.

### State Model

The following types describe the boundary between admission and the worker. An epoch represents authorization freshness. Data freshness needs its own revision or expiry.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Binding:
    tenant: str
    session_ref: str
    epoch: int

@dataclass(frozen=True)
class DockJob:
    binding: Binding
    local_id: str
```

The demonstration assumes static dock assignments, one read role and a trusted in-process cache. In production, include projection, role policy revision and source version where they change the returned fields. Never put raw bearer credentials into a cache key.

### Input and Output Contracts

The compact wire fixture supplies an authenticated session reference, requested tenant, integer epoch and local identifier in that order.

```json
["s2","west",2,"7"]
```

```json
{"route":"read","value":"Dock B"}
```

Require four fields and nonempty strings for identifiers. Preserve leading zeros. A successful result contains a string value and an internal route of `read` or `hit`. A hold contains only the route. Hide the internal cache disposition in the public response and standardize absence and denial messages. A production API should impose identifier length limits before queuing.

### Prompt Design

An optional presentation model can phrase an already authorized result. The deterministic lookup requires no prompt.

```text
System: Write one short collection instruction from the single supplied dock.
Copy the dock label exactly. Do not offer alternatives or infer a location.
If the label is absent, return NO_RESULT.
Task: State the assigned dock for this collection.
Authorized dock label: {{dock_label}}
```

Exact copying makes output comparison possible. Suppress model invocation on a hold, validate the label against the stored answer and use a fixed sentence on disagreement. Keep conversation history separate per active workspace.

### Control Logic

```pseudocode
authenticate queue envelope and resolve current membership
reject stale tenant selection or epoch
derive cache identity from verified scope and local record
on hit require matching provenance
on miss read only through scoped credentials and tag the result
recheck destination before returning any data
```

The final step belongs to the delivery service. If the customer demands immediate revocation, agree on an enforcement point that serializes revocation and release. Two independent reads alone leave a timing gap.

### Reference Implementation

This runnable worker simulates a trusted directory and partitioned store using dictionaries. It exercises the middle of the protocol. Authentication, storage policies and the final delivery check are deployment responsibilities.

```python
def lookup(job, cfg, cache):
    def hold():
        return {"route":"hold"}
    if type(job) is not list or len(job)!=4:
        return hold()
    session, claimed, epoch, key = job
    if any(type(x) is not str or not x for x in (session,claimed,key)):
        return hold()
    if type(epoch) is not int:
        return hold()
    binding = cfg["members"].get(session)
    if binding != [claimed,epoch]:
        return hold()
    tenant = binding[0]
    scope = (tenant,session,epoch,key)
    if scope in cache:
        tag, value = cache[scope]
        if tag != scope:
            return hold()
        return {"route":"hit","value":value}
    value = cfg["records"].get(tenant,{}).get(key)
    if value is None:
        return hold()
    cache[scope] = (scope,value)
    return {"route":"read","value":value}
```

A matching tag catches an accidentally moved entry. It cannot prove the authenticity of a value written by an untrusted cache writer. Restrict writes and authenticate stored envelopes when crossing trust boundaries.

### Tool and Integration Contracts

Expose `read_dock(local_id)` to the assistant. Inject the scoped client from the runtime. Reject tool arguments that try to choose a tenant. A directory outage returns an unavailable result internally and a generic hold externally. Set the lookup timeout below the remaining request deadline and cancel pending reads when the caller disconnects.

For an AWS pilot, use separate customer-scoped read roles or dedicated data resources and verify the effective permissions with synthetic records. Limit the worker's ability to select roles to server-maintained mappings. Repeat the same tests for exported files, vector retrieval and checkpoint restore.

### Production Controls

Partition queues logically and authenticate their producers. Carry the binding through retries and use a tenant-qualified operation key for side effects. Limit concurrent jobs per customer. Scope diagnostic dashboards and deletion workflows as carefully as the primary query.

Record counts of stale bindings, wrong tags and cross-scope test failures. Keep raw customer values out of shared metrics. On a suspected disclosure, disable pooled reuse, preserve protected evidence and follow the customer's incident process.

### Testing and Evaluation

Run uncached scoped reads as the oracle. Alternate accounts on the same worker, revoke membership after a warm hit, move a tagged entry and try an absent local ID. The companion checks 54 combinations of sessions, tenants, epochs and keys against explicit expected values.

Require zero foreign values at storage, model and delivery boundaries in the release suite. Require every permitted fixture to match its uncached value. Measure stale-job holds and latency separately. Add real connection-pool and asynchronous destination-switch tests before production. A passing dictionary simulation establishes only the local decision rules.

### Quick Start

Start at the repository root.

```bash
cd patterns/sec-006-tenant-isolation
python3 main.py
sh verify.sh
```

Expect Dock A, Dock B, a Dock A hit, four holds and a fresh Dock A read for another session. Reverse the first two requests and confirm each label stays with its own account. Restore the order before comparing against the saved output.

## 7. Trade-offs & Consequences

The main trade-off is how much capacity to share while retaining an independently testable ownership boundary.

### Advantages

A uniform binding makes delayed work and cache reuse inspectable. Scoped clients reduce the number of places where application authors must remember a filter. An uncached route provides a practical rollback.

### Disadvantages

Narrow keys reduce reuse. Directory availability affects throughput. Dedicated deployments multiply upgrades and monitoring. Multi-membership users need an explicit workspace switch and predictable behavior for pending jobs.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong dock | Local-only cache key | Answer depends on order | Misrouted collection | Alternating fixture | Composite key and tag | Disable reuse and reconcile |
| Revoked read | Stale queued binding | Read after withdrawal | Unauthorized disclosure | Revocation replay | Check epoch | Quarantine pending jobs |
| Foreign rows | Connection retains scope | Results change by worker | Customer exposure | Pool reuse test | Transaction scope | Drain pool and audit reads |
| Wrong workspace | Late response | Old tab updates new view | Disclosure to another account | Switch during read | Bind destination | Suppress pending responses and investigate |

### Cost and Performance Implications

Assume a 4 ms membership lookup, 1 ms cache probe, 15 ms store read and 4 ms delivery check. At a 60 percent hit rate, expected serial service time is 15 ms compared with 23 ms for an uncached scoped read. At a 5 percent hit rate the cache costs 0.25 ms extra on average. These assumptions omit queuing and network variance.

For 10,000 requests at 60 percent hits, 4,000 store reads remain. If a read costs an illustrative $0.0002 and the cache costs $0.90 over that interval, the scoped data path costs $1.70 versus $2 uncached. Divide by successful authorized answers and add directory and operating costs before choosing a topology.

### Security and Governance Implications

Classify foreign access as outside permitted authority even for a read-only assistant. A support engineer needs a separate, time-limited mandate for a customer workspace. Require independent evidence for privileged access and test isolation of backups, analytics and review tools. Treat cache timing and existence signals as separate risks during design review.

### Production Readiness Checklist

- [ ] Demonstrate colliding local identifiers through a warm worker.
- [ ] Revoke a membership while a queued job waits.
- [ ] Inspect effective storage privileges with the runtime identity.
- [ ] Switch workspaces before delivery and verify suppression.
- [ ] Rehearse a return to dedicated uncached reads.

### Architectural Verdict

Start with independently scoped reads. Share infrastructure only where the same ownership rule remains enforceable on hits, misses, retries and delivery.

## 8. Related Patterns

Isolation spans both the request path and every retained copy of its results.

### Complementary Patterns

SEC-002 in Chapter 114 carries verified identity. SEC-003 in Chapter 115 narrows authority for the worker. REL-009 in Chapter 111 limits capacity contention between customers.

### Alternative Patterns

A dedicated stack and a pooled store with enforced row policies implement the same requirement at different layers. For a small pilot, a dedicated connector can remove most shared state.

### Conflicting Patterns

CTX-007 in Chapter 040 separates working contexts but cannot rescue a shared cache that returns the wrong record. Federated retrieval under KNO-007 in Chapter 066 requires each source to honor the same membership boundary.

### Pattern Variants

A silo dedicates resources to one customer. A pool separates customers inside shared resources. A mixed design can dedicate the customer index while sharing stateless workers. Document who verifies ownership at each transition.

### Pattern Composition Example

For warehouse support, resolve the membership, open a scoped connector, look up the collection and render the label directly. Apply SEC-005 in Chapter 117 if the channel adds free-form commentary. Remove sensitive values before sharing operational traces under SEC-007 in Chapter 119.

### Further Reading

- [AWS, Tenant isolation in SaaS Architecture Fundamentals](https://docs.aws.amazon.com/whitepapers/latest/saas-architecture-fundamentals/tenant-isolation.html) distinguishes authenticated use from isolation of customer resources.
- [PostgreSQL, Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) describes policy evaluation, default denial with row security enabled and exceptions for privileged roles. The cache and epoch protocol is an illustrative design.

[Open the companion project](../../patterns/sec-006-tenant-isolation/README.md)

---

[← Previous](117-sec-005-input-and-output-guardrails.md) · [Contents](../../README.md) · [Next →](119-sec-007-sensitive-data-redaction.md)
