---
id: exe-007-saga-and-compensation
title: "EXE-007 · Saga and Compensation"
sidebar_label: "085 · Saga and Compensation"
sidebar_position: 85
description: "Coordinate local commits and define recovery for completed steps."
---

# Chapter 085 · EXE-007 · Saga and Compensation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EXE-007 |
| Name | Saga and Compensation |
| Alternative names | Saga orchestration, compensating transactions |
| Primary type | A · Adaptation |
| Category | Workflow and Execution Control |
| Secondary classifications | Distributed recovery, semantic reversal |
| Technical lineage | Distributed sagas and local transaction coordination |
| Maturity | Established |
| Implementation complexity | High across independent systems of record |
| Architecture layer | Business workflow and effect coordination |
| Supported autonomy | A0 recovery rules around approved actions |
| Typical latency impact | Forward transaction chain plus recovery on failure |
| Typical cost impact | Local commits, durable receipts, compensation and exception handling |

**Five-minute assessment.** Draw three columns on a whiteboard for the intended action, the evidence it committed and the recovery the business will accept. Leave a cell blank when the owner cannot name the recovery. That blank is a release risk worth resolving before any agent can invoke the action.

## 2. Intent (The "Why")

Coordinate a sequence of local commits and define how to counteract completed work when a later step fails. Independent services cannot generally restore a shared past simply because the originating agent changes its recommendation.

A saga records what each service actually committed and requests business-approved compensating actions where appropriate. It can restore an acceptable business condition. It cannot erase elapsed time, an already delivered notification or every observation other users made during the partial operation.

## 3. Motivation & Use Cases (The "When")

The service desk reserves a visit slot for I42, allocates a replacement kit and requests final confirmation. The scheduling system and inventory service commit independently. The reviewer from Chapter 084 rejects the proposed visit before final confirmation. Both earlier reservations now need attention.

### Real-World Scenario

The FDE asks the inventory lead to explain a failed cancellation. A replacement kit remains linked to the visit slot. Releasing the slot first removes the reference the inventory clerk normally uses to return the kit. The recovery order matters.

The pilot therefore returns the kit before releasing the slot. Final confirmation is the end of this particular saga. A later customer cancellation is a separate business operation with its own approval and terms. Track outstanding reservations after failed confirmations, time to recover and compensations requiring staff intervention.

### When to Use

Use a saga for a bounded transaction spanning services that commit locally, where each visible intermediate state is understood and the business can define a recovery for earlier steps. It works well for temporary reservations and allocations with stable identifiers.

### When Not to Use

Prefer a single transaction when one system owns all changes. Avoid starting a sequence when a later rejection would leave an unacceptable irreversible effect. Reorder steps so expensive commitments happen after approval. If uncertain outcomes cannot be queried or reconciled, design a manual exception path before automating the operation.

### Preconditions and Dependencies

Define local owners, action identifiers, idempotency semantics, confirmation receipts and compensations. Document dependency order. Distinguish definitive rejection from an unknown outcome. Name an operator with authority to investigate a partially compensated case and agree on an acceptable recovery deadline.

### Simpler Alternatives

A short-lived hold that expires automatically may eliminate an explicit cancellation call for that resource. A single reservation service can simplify coordination if it truly owns all resources. A manual checklist is a useful baseline when failed visits are infrequent and recovery rules change often.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Reserve visit slot] -->|Committed| B[Allocate kit]
  B -->|Committed| C[Confirm visit]
  C -->|Committed| D[Confirmed]
  B -->|Rejected| E[Release owned slot]
  C -->|Rejected| F[Return allocated kit]
  F -->|Succeeded| E
  E -->|Succeeded| G[Compensated]
  F -->|Failed| H[Repair queue]
  E -->|Failed| H
  C -->|Unknown| I[Probe confirmation receipt]
  I -->|Committed| D
  I -->|Definitely absent| F
```

The diagram shows a representative uncertainty at confirmation. An unknown slot or kit operation also requires reconciliation. A definitive rejection of the first step leaves no prior commitment to reverse. Failed recovery leaves an explicit outstanding obligation.

| Participant | Responsibility | Input | Output | Owns | Failure implication |
|---|---|---|---|---|---|
| Coordinator | Track committed prefix | Approved proposal | Step commands | Recovery order | Wrong reversal |
| Scheduler | Reserve and release slot | Visit identity | Reservation receipt | Slot | Occupied capacity |
| Inventory | Allocate and return kit | Slot and kit | Allocation receipt | Stock | Stranded kit |
| Confirmation service | Finalize visit | Valid reservations | Business outcome | Commitment | Ambiguous visit |
| History store | Preserve receipts | Local results | Outstanding work | Recovery point | Duplicate compensation |
| Repair desk | Reconcile exceptions | Receipts and conflicts | Verified resolution | Manual correction | Persistent mismatch |

## 5. Collaboration & Execution Flow (The "How")

A failed request and a failed business operation are different observations. Recovery must follow the latter. A transport timeout alone cannot establish that the visit was rejected.

### Successful Execution

1. Create an operation identity for the proposed visit. Verify that the customer has authorized the preparation steps.
2. Reserve the slot. Persist the reservation identifier and its version before requesting inventory.
3. Allocate the kit against the slot. Record the allocation identifier and the action required to return it.
4. Confirm the visit. If confirmation succeeds, keep both reservations in force and record confirmed.
5. Expose the confirmed result to the case owner. No compensation runs on the success path.
6. Treat any later cancellation as a new operation against the confirmed business record.

### Failure and Recovery Path

Inject a definite rejection at confirmation. The committed prefix contains slot and kit. Return the kit first. Only after that succeeds release the slot. Both accepted compensations leave the outstanding list empty.

Now make the kit return fail. The coordinator enters repair with both commitments still open. Releasing the slot would remove a dependency the repair desk needs. If the kit return succeeds and the slot release fails, retain only the slot obligation. A repair attempt should not return the kit twice.

Finally inject an unknown confirmation outcome. The coordinator returns a probe instruction without compensating. Query the confirmation service using the original key. If it committed, preserve the reservations. If absence is definitive, begin recovery. If uncertainty remains, escalate with the records intact.

### Termination Conditions

The lab attempts at most three forward steps and two compensations. It stops on confirmation, complete recovery, an unknown outcome or the first failed compensation. It performs no recursive retry. Production separates the customer response deadline from the recovery deadline. Cancellation stops new forward actions but does not erase outstanding recovery duties. Bound each retry and route exhausted obligations to a named operator.

## 6. Implementation & Prompt Mechanics

The most important implementation choice is what counts as evidence of a commit. An assistant's assertion that a reservation probably succeeded is never an adequate substitute for the resource owner's receipt.

### Implementation Strategy

Use a durable log of accepted operations. Append a compensation obligation after each confirmed reversible step. For a linear chain, unwind from the most recent dependent resource. For a more complex graph, model actual recovery dependencies. Independent compensations can sometimes run together. Reverse chronological order is appropriate here because the kit depends on the slot.

The companion uses a local list and simulated outcomes. It models recovery decisions without connecting to real scheduling or inventory systems. A deployed coordinator must persist intended operations before dispatch and reconcile uncertain commits even if it crashes before appending the receipt.

### State Model

```python
from typing import TypedDict, Literal

class Obligation(TypedDict):
    resource: str
    receipt_id: str
    expected_version: int
    action: str
    status: Literal["open","recovered","uncertain"]
```

Retain the saga ID, operation key, forward receipt, compensation key and most recent error. The exercise abbreviates each resource to a step label. A production release must identify the exact reservation created by the saga. Never release whatever happens to occupy the slot at recovery time.

### Input and Output Contracts

Each fixture supplies a forward failure point and an optional blocked recovery action. Empty strings mean no injected failure. A question mark prefix denotes uncertain completion.

```json
["confirm","release_slot"]
```

```json
{"state":"repair","open":["slot"],"actions":["return_kit"],"retry":"release_slot"}
```

Open means committed steps still in force. In a confirmed result they are intended commitments. In a repair result they are outstanding recovery obligations. The actions list includes successful compensations only. Unknown outcomes identify the step to probe separately because its commit status is unresolved.

### Prompt Design

A model may summarize a repair case. The allowed recovery actions must come from a reviewed registry.

```text
System: Prepare a repair-desk summary from confirmed receipts.
List committed steps, successful compensations, open obligations and
unknown outcomes separately. Preserve all supplied resource identifiers.
Do not assume a timeout means rejection. Do not choose new recovery
actions, issue commands or claim completion without a receipt.
Approved record: {{scoped_saga_record}}
```

The summary highlights uncertainty for a human. Use structured controls to select recovery commands. Validate the operator's authority and the current resource version before dispatching any manual repair.

### Control Logic

```pseudocode
execute one authorized local operation at a time
on confirmed success retain the receipt
on uncertainty stop and reconcile that operation
on definitive failure visit prior obligations in dependency order
remove an obligation only after confirmed recovery
stop at the first failed dependency and preserve outstanding work
```

### Reference Implementation

The runnable control function takes the configured steps and their inverse operations. The fixture treats confirmation as final and defines inverses only for slot and kit.

```python
def saga(failure, blocked, cfg):
    steps, undo = cfg["steps"], cfg["undo"]
    if failure not in [""]+steps+["?"+x for x in steps]:
        raise ValueError("failure point")
    committed, actions = [], []
    for step in steps:
        if failure == "?"+step:
            return {"state":"unknown","open":committed,"probe":step}
        if failure == step:
            while committed:
                action = undo[committed[-1]]
                if action == blocked:
                    return {"state":"repair","open":committed,
                            "actions":actions,"retry":action}
                actions.append(action)
                committed.pop()
            return {"state":"compensated","open":[],"actions":actions}
        committed.append(step)
    return {"state":"confirmed","open":committed,"actions":[]}
```

The loop reads the final outstanding step before attempting its compensation. It removes that step only after simulated success. A failure of the first forward step yields compensated with an empty action list. This denotes a clean failure with no prior effect. A production interface may label that case separately.

### Tool and Integration Contracts

Define `reserve(operation_id, resource, expiry)`, `lookup(operation_id)` and `release(compensation_id, receipt_id, expected_version)`. The owner must distinguish already released by this request, changed ownership, missing receipt and temporary unavailability. A repeated release of the original receipt should return the original result. A different current owner must trigger review.

For an illustrative service allow two seconds per forward call and a separate ten-minute recovery objective. A two-second timeout starts reconciliation. It never directly triggers a reverse operation. Expiry of the recovery objective triggers escalation while preserving outstanding obligations.

### Production Controls

Keep separate permissions for reservation and recovery. Restrict compensations to approved resources and prior receipts. Alert on the oldest open repair, repeated unknown outcomes and the difference between reserved and recovered units. Test stale versions and resource reassignment. On AWS a workflow coordinator can drive service calls and recovery branches while each service retains its own idempotency and reconciliation logic.

### Testing and Evaluation

The suite combines four forward outcomes with three recovery fault settings. It checks that outstanding steps plus reversed successful compensations reconstruct the committed prefix. Other tests exercise both recovery failures, success, unknown outcomes at all three boundaries, invalid input and compensation order.

For a thirty-minute exercise walk the scheduling and inventory owners through each interruption. Ask them to identify the exact receipt needed to reverse the last action. Compare with a workflow that abandons partial work. Require no untracked commitments and no release against another visit. A real integration test must interrupt the coordinator between service commitment and local recording.

### Quick Start

Start at the repository root.

```sh
cd patterns/exe-007-saga-and-compensation
python3 main.py
sh verify.sh
```

The fourth replay returns the kit and releases the slot. The fifth leaves both open. The sixth leaves only the slot. The seventh identifies an unknown confirmation and requests a probe. Compare the latter with a definite rejection before changing any recovery rule.

## 7. Trade-offs & Consequences

A saga makes partial commitment manageable. It still exposes intermediate state and can leave obligations requiring human action.

### Advantages

Each service retains control of its own data. A recorded recovery plan tells operators what remains outstanding. Successful work need not be repeated when the final compensating step fails.

### Disadvantages

Recovery adds commands, persistent records and manual exception handling. Temporary reservations may deny capacity to others. Some effects have no acceptable inverse. A later compensating action can itself fail or become unsafe after a resource changes ownership.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Premature reversal | Timeout treated as rejection | Confirmed visit loses kit | Service disruption | Probe receipt | Separate unknown outcome | Reconcile visit |
| Lost dependency | Slot released first | Kit lacks return link | Stranded stock | Check recovery order | Model dependency | Manual inventory repair |
| Wrong resource | Reused slot identifier | Another visit cancelled | Customer harm | Verify version | Receipt-bound release | Restore affected booking |
| Hidden debt | Failed inverse ignored | Clean status with open hold | Capacity loss | Compare owner records | Explicit repair state | Resume outstanding action |

### Cost and Performance Implications

For 1,000 visits assume 900 succeed and 100 fail at confirmation after both earlier commits. The forward path uses 3,000 calls. Full compensation adds 200 calls, before retries and probes. At an illustrative $0.005 per call that adds $1. If five exceptions each take 20 minutes of staff time, the repair burden is 100 minutes.

At 300 ms per sequential service call a successful path takes 900 ms. A failed confirmation followed by both reversals takes 1,500 ms before queueing. Separate customer-visible status from final recovery completion.

### Security and Governance Implications

A compensation can be as consequential as the original action. Require a receipt proving the resource belongs to this operation. Keep recovery privileges narrow and audit manual overrides. Never let generated text expand an approved inverse into a wider cancellation.

### Production Readiness Checklist

- [ ] Name the recovery owner for every reversible step.
- [ ] Distinguish rejection, timeout and confirmed success.
- [ ] Test recovery failure at each dependency.
- [ ] Refuse release of a reassigned resource.
- [ ] Reconcile outstanding obligations after restart.

### Architectural Verdict

Use a saga where independent commits are unavoidable and the business can define safe recovery. Move irreversible steps behind the strongest available checks. Stop and investigate uncertainty before compensating.

## 8. Related Patterns

A saga governs related business effects. Parallel execution concerns which work can proceed together without violating those dependencies.

### Complementary Patterns

EXE-005 retains receipts across crashes. EXE-006 waits for a required decision. EXE-001 makes repair and uncertain outcomes explicit lifecycle states.

### Alternative Patterns

Use a local transaction for one database. Automatic hold expiry can replace some compensations. Manual review remains appropriate for rare, non-reversible commitments.

### Conflicting Patterns

A generic retry policy that changes operation identity can duplicate reservations. Parallel reversal of dependent resources can destroy the very evidence required for recovery.

### Pattern Variants

An orchestrated saga uses one coordinator. A choreographed saga uses events from participating services. A forward recovery strategy completes remaining work when reversing prior commitments would be less acceptable.

### Pattern Composition Example

Before reserving anything, the desk can independently check technician availability, kit stock and agreement eligibility. Chapter 086 joins those read-only results under an explicit completeness rule.

### Further Reading

- Garcia-Molina and Salem, [Sagas](https://doi.org/10.1145/38713.38742), introduces the underlying transaction and compensation model.
- AWS, [Saga orchestration pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html), describes coordinated local transactions and recovery across services.

[Open the companion project](../../patterns/exe-007-saga-and-compensation/README.md)

---

[← Previous](084-exe-006-interrupt-and-resume.md) · [Contents](../../README.md) · [Next →](086-exe-008-fan-out-and-fan-in.md)
