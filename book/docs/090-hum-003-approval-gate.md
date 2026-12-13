---
id: hum-003-approval-gate
title: "HUM-003 · Approval Gate"
sidebar_label: "090 · Approval Gate"
sidebar_position: 90
description: "Bind expiring consent to the exact proposed operation before commit."
---

# Chapter 090 · HUM-003 · Approval Gate

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | HUM-003 |
| Name | Approval Gate |
| Alternative names | Explicit authorization checkpoint, consent gate |
| Primary type | A · Adaptation |
| Category | Human-Agent Collaboration |
| Secondary classifications | Version binding, one-time authorization |
| Technical lineage | Workflow authorization and conditional execution |
| Maturity | Established |
| Implementation complexity | Medium within a single store, high across service boundaries |
| Architecture layer | Policy enforcement and commit boundary |
| Supported autonomy | A1 proposal with explicit human authority for the next action |
| Typical latency impact | Reviewer wait plus validation immediately before commitment |
| Typical cost impact | Review effort, immutable proposal storage and receipt verification |

**Five-minute assessment.** Have a reviewer approve a draft. Change one word, the target agreement or the destination tenant before execution. If the same decision still passes, the system has recorded approval of a general intention instead of a particular operation.

## 2. Intent (The "Why")

Require valid, current consent for the exact proposed operation before allowing it to proceed. A conversational expression of agreement can refer to an earlier draft or a different action.

Bind the reviewer decision to the operation, target, content and relevant version. Enforce the binding at the last point where commitment can still be prevented. A successful check cannot establish that the proposed terms are commercially wise or that the reviewer understood every consequence.

## 3. Motivation & Use Cases (The "When")

The desk has prepared revision 4 of agreement C7. The reviewer sees “Visit review required.” A later rewrite changes it to “Visit approved.” The existing system keeps an approved flag on C7. That flag survives the rewrite.

### Real-World Scenario

The FDE reconstructs the sequence with the agreement owner. The reviewer approved a requirement to inspect a visit. The revised sentence implies the visit has already been approved. A single word can change the meaning more than a long formatting edit.

The release workflow now freezes the content and shows the reviewer the operation, destination, revision and exact text. A changed proposal creates a new review. The team measures changed proposals stopped before release, repeated executions prevented and time lost to unnecessary reapproval.

### When to Use

Use a gate when a person must explicitly authorize a specific operation such as publishing a revision, releasing a customer communication or accepting a material exception. It is especially useful when another process may edit the proposal during review.

### When Not to Use

Do not use this pattern as a substitute for missing evidence. If the reviewer must determine which record is correct, first obtain that finding through HUM-001. Routine low-impact reads may need only ordinary permissions. A mandatory approval that reviewers cannot meaningfully evaluate encourages automatic acceptance.

### Preconditions and Dependencies

Define the complete set of material fields, the eligible reviewer policy, the lifetime of a decision and the point of irreversible commitment. Require immutable display content and a way to detect changed target state. Decide whether the proposer and reviewer must be different individuals.

### Simpler Alternatives

A fixed template with read-only fields can prevent unintended variation. A manual release queue with the reviewed document attached is a useful baseline. Introduce automatic gate evaluation where the receiving system can reliably enforce the bound version and one-time use.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Prepare exact operation] --> B[Freeze proposal and target revision]
  B --> C[Display authoritative preview]
  C --> D{Explicit consent?}
  D -->|No| H[Hold operation]
  D -->|Yes| E[Record decision and expiry]
  E --> F[Check current authority and content]
  F -->|Changed or expired| H
  F -->|Valid| G[Conditionally consume approval]
  G -->|Previously consumed| I[Resolve prior receipt]
  G -->|New| J[Commit bound intent]
  J --> K[Reconcile execution receipt]
```

The preview and commit use the same proposal. Revalidation occurs after the wait. A repeated request resolves the prior receipt instead of consuming permission twice. The lab stops at authorization and simulates the one-time check in memory.

| Participant | Responsibility | Input | Output | Owns | Failure implication |
|---|---|---|---|---|---|
| Proposer | Define operation | Draft and target | Candidate | Requested action | Ambiguous scope |
| Snapshot service | Freeze material fields | Candidate | Immutable proposal | Content identity | Undetected edit |
| Reviewer | Decide explicitly | Exact preview | Consent or refusal | Human decision | Unintended release |
| Policy service | Verify current eligibility | Actor, target | Decision | Authority | Revoked grant accepted |
| Gate | Compare and consume | Receipt and candidate | Authorized intent | Single use | Duplicate commitment |
| Effect adapter | Apply exact operation | Bound intent | Execution receipt | Final effect | Changed target |

## 5. Collaboration & Execution Flow (The "How")

Keep the authorization receipt separate from the execution receipt. A reviewer may have consented even though the receiving service has not yet accepted the operation.

### Successful Execution

1. Freeze tenant north, agreement C7, revision 4, operation publish and the complete proposed text.
2. Display those fields to the lead. Record the explicit decision against the immutable proposal with expiry at tick ten.
3. At server tick three check current reviewer eligibility. Require a positive boolean decision.
4. Compare the candidate with the stored proposal and its stable digest. The text and target still match.
5. Consume the approval in the simulated set and return authorized. A second identical invocation reports duplicate.
6. In a deployed system the authorized intent proceeds to an adapter that also checks the target revision before applying the operation.

### Failure and Recovery Path

Change the text after review. The gate holds both attempts. The old decision must never be attached to the revised text. Return the changed proposal to the reviewer and display the difference.

An unchanged proposal arriving at tick ten is expired. A reviewer who lost authority after giving consent also fails the current policy check. Do not extend expiry or substitute a new reviewer identity programmatically.

If an operation times out after approval has been consumed, inspect the committed intent and execution receipt. A duplicate gate response does not establish whether the external operation succeeded. Recover the original delivery under the same identity using EXE-005.

### Termination Conditions

The lab evaluates one candidate twice to demonstrate repeated use. A failed check stops before consumption. A valid decision can authorize once per exercise. Production must close the proposal on rejection, cancellation, supersession or expiry. Bound notification retries and the review period. Never retry a denied operation until it passes by coincidence.

## 6. Implementation & Prompt Mechanics

Represent the proposed operation as data. Do not reconstruct it from a conversational summary after review. Any step capable of changing material fields belongs before the gate.

### Implementation Strategy

Create a deterministic representation of the approved payload. The fixture uses a small JSON object with strings and an integer. It sorts keys, uses compact separators, encodes the text and calculates SHA-256. This makes field order irrelevant while preserving text differences. The code also compares the complete proposal directly.

The digest is a comparison aid. Anyone with the content can compute it. A trusted approval record must separately establish who consented, when and under which authority. Never accept an unsigned caller-supplied digest as proof of consent. For multiple implementation languages agree on a canonical encoding and test equivalent and nonequivalent payloads.

### State Model

```python
from typing import TypedDict

class Proposal(TypedDict):
    tenant: str
    contract: str
    revision: int
    operation: str
    text: str
```

A durable approval record should add a unique proposal ID, purpose, digest, reviewer identity, policy revision, issued time, expiry, decision and consumption receipt. Scope use to the specific operation ID. The lab uses one proposal per scenario, so a digest alone identifies that one candidate. Separate legitimate operations with identical text need distinct IDs.

### Input and Output Contracts

The replay input contains a patch applied after review, a server tick, the reviewer label and an explicit consent flag.

```json
[{"text":"Visit approved"},3,"lead",true]
```

```json
["hold","hold"]
```

An empty patch leaves the proposal unchanged. The two output positions represent successive calls sharing the same consumption set. Tick must be a nonnegative integer strictly before expiry. Numeric one does not qualify as boolean consent. In production derive time and actor from the service boundary and retrieve consent from the trusted record.

### Prompt Design

A model may help explain a difference. The user must still see the actual content and action outside generated prose.

```text
System: Explain material differences for an agreement reviewer.
Compare the supplied prior and proposed records. Identify changed
targets, operations, revisions and wording. Quote changed terms exactly.
If the effect is uncertain state that review is required. Never infer
consent, alter the proposal, issue a token or initiate publication.
Prior record: {{prior_version}}
Proposed record: {{frozen_candidate}}
```

A deterministic comparison should identify every changed field even when the summary misses one. The approval button must point to the frozen snapshot, not to a mutable draft URL. A generated description cannot grant authority.

### Control Logic

```pseudocode
load trusted consent and the frozen operation
check server time and current reviewer eligibility
compare all material fields and the proposal digest
reject changed or superseded proposals
consume the approval and record one intent atomically
resolve repeated requests from the stored receipt
```

### Reference Implementation

The function below demonstrates comparison and single use within a single process. The companion supplies `digest` and constructs a fresh set for each independent scenario.

```python
def gate(candidate, tick, actor, consent, cfg, used):
    if type(tick) is not int or not 0 <= tick < cfg["expires"]:
        return "hold"
    if consent is not True or actor != cfg["reviewer"]:
        return "hold"
    expected = digest(cfg["proposal"])
    if candidate != cfg["proposal"] or digest(candidate)!=expected:
        return "hold"
    if expected in used:
        return "duplicate"
    used.add(expected)
    return "authorized"
```

The set membership check and insertion are separate operations. They are adequate for this serial test. They are insufficient for concurrent production requests. Use a unique consumption key and a conditional transaction. The script does not publish a contract or authenticate a real reviewer.

### Tool and Integration Contracts

Use `prepare(operation, expected_version)`, `decide(proposal_id, displayed_digest, decision)` and `commit(proposal_id, request_id)`. Bind authenticated identities at every boundary. The commit service retrieves the immutable proposal and checks the current target generation. Reject additional fields or a request to substitute another destination.

An example policy may allow fifteen minutes for review and two seconds for the commit API. If a client times out, read the request receipt. The authorization lifetime and delivery timeout address different risks. A delayed queue consumer must check whether execution is still permitted under the declared expiry policy.

### Production Controls

Restrict proposal creation, approval and execution independently. Apply separation of duties where required. Record which fields were shown, the policy revision, rejection reason and final execution outcome. Keep raw agreement contents out of general logs. Invalidate pending approvals on material edits and revoke stale intents before delivery.

### Testing and Evaluation

The suite varies five material fields independently across 32 change masks, two times, two actors and two consent values. This yields 256 combinations, each exercised twice. Additional tests cover reordered keys, unexpected fields, boolean type confusion, revocation and failed attempts leaving the approval unused.

For a thirty-minute assessment replay an old approval against a new revision, a destination change and a modified sentence. Compare the current case-level flag with the bound gate. Require zero modified proposals authorized. In staging race two requests against a real transaction and interrupt delivery after intent creation. The offline simulation cannot verify concurrent consumption.

### Quick Start

Start at the repository root.

```sh
cd patterns/hum-003-approval-gate
python3 main.py
sh verify.sh
```

The first case returns authorized followed by duplicate. Every remaining scenario holds. Change the third patch to the original wording and observe the first call become eligible. Restore the changed wording before checking the expected file.

## 7. Trade-offs & Consequences

An exact approval gate increases review work whenever meaningful fields change. That friction is valuable only when the reviewer can inspect what the system will actually do.

### Advantages

A recorded binding makes stale consent detectable. Single-use handling prevents casual replay. Separate proposal and execution receipts help operators investigate uncertain outcomes without asking a reviewer to approve the same action repeatedly.

### Disadvantages

Frequent edits can cause review fatigue. Canonical representation differences can trigger unnecessary holds. Distributed execution introduces a race between checking the target and applying the operation. A malicious or mistaken authorized reviewer remains a risk.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Changed wording | Consent stored on case | New text passes | Unreviewed revision | Mutation test | Bind full payload | Request new review |
| Wrong destination | Target omitted | Another tenant receives change | Disclosure | Compare destination | Include tenant and record | Stop and investigate |
| Double use | Concurrent commits | Two execution intents | Duplicate publication | Unique receipt | Atomic consume | Reconcile delivery |
| Stale authority | Grant revoked | Prior actor still accepted | Unauthorized change | Current policy lookup | Recheck grant | Hold proposal |

### Cost and Performance Implications

Assume 500 proposals per day and two minutes per review. The base demand is 1,000 reviewer minutes. If 8% change materially and require another complete review, add 80 minutes. Compare the rework cost with publishing drafts only after edits have stabilized.

If snapshot retrieval, policy evaluation and conditional commit take 35, 45 and 20 ms respectively, the serial validation overhead is 100 ms before external delivery. Review time and backend execution time should appear separately in operational reports.

### Security and Governance Implications

Keep consent in a trusted service and restrict who can change the approval policy. A hash does not authenticate a human. Bind identity through an approved session, protect decision records against unauthorized modification and limit access to sensitive previews. Do not allow a model to construct its own approval evidence.

### Production Readiness Checklist

- [ ] Alter each material field after review and expect a hold.
- [ ] Reject expired consent and revoked reviewers.
- [ ] Race duplicate submissions against the production store.
- [ ] Show the exact operation and destination to the reviewer.
- [ ] Reconcile a consumed approval with an uncertain effect.

### Architectural Verdict

Use this gate where a particular operation requires explicit permission. Bind all material fields, consume consent once and preserve the distinction between permission and completed execution.

## 8. Related Patterns

An approval gate defines what a decision authorizes. Related human patterns address missing information, independence and unresolved work.

### Complementary Patterns

EXE-006 preserves the wait. EXE-005 supports recovery after uncertain delivery. HUM-006 adds an independent checker where the proposer cannot authorize the operation.

### Alternative Patterns

HUM-001 supplies a missing fact. HUM-002 allows reversible work to proceed under observation. An ordinary access check may be enough for low-impact reads.

### Conflicting Patterns

A rewrite after approval breaks the binding. A fallback that substitutes a different operation or destination must return to review. Automatic acceptance after timeout defeats an explicit consent requirement.

### Pattern Variants

A single-reviewer gate binds one decision. A multi-reviewer gate collects several decisions on the same digest. A conditional gate triggers only when a controlled risk rule identifies the need for approval.

### Pattern Composition Example

A reviewer may decline to decide because the underlying agreement is disputed. The next step is to assign the unresolved case to someone with the right authority and evidence. Chapter 091 covers Human Escalation.

### Further Reading

- LangChain, [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), describes waiting for external decisions. Payload binding and consumption are additional application responsibilities.
- OWASP, [Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), discusses limiting agent capabilities and requiring human oversight for consequential operations.

[Open the companion project](../../patterns/hum-003-approval-gate/README.md)

---

[← Previous](089-hum-002-human-on-the-loop.md) · [Contents](../../README.md) · [Next →](091-hum-004-human-escalation.md)
