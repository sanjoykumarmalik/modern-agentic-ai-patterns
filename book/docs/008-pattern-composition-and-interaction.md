---
id: pattern-composition-and-interaction
title: "Pattern Composition and Interaction"
sidebar_label: "008 · Pattern Composition and Interaction"
sidebar_position: 8
description: "Compose along control, state and authority boundaries. Find duplicated retries, unbounded fan-out and conflicting owners."
---

# Chapter 008 · Pattern Composition and Interaction

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

The workflow dashboard shows three attempts. The integration team sees six calls to its adapter. The scheduler's access log contains eighteen requests, all for one investigation.

Each team can demonstrate that its retry limit worked.

The workflow ran the task at most three times. The adapter made at most two calls per invocation. The client library made at most three attempts for each call. Under persistent failure, the three limits multiplied. The customer had approved a maximum of four provider requests.

Composition is the work of making local decisions agree on a system-wide outcome. A catalogue tells you what each pattern contributes. The integration design must establish which component owns a shared decision and what happens when one pattern changes an assumption another pattern relies on.

## 1. Start with an invariant that crosses boundaries

An **invariant** is a property that must hold in every allowed execution. For the investigation, write it in the customer's unit of concern.

> Across all workers, retries, fallbacks and resumes for one investigation, at most four physical provider requests may be issued.

The unit is a physical request. A tool invocation can contain several requests. A model turn can propose several tools. An execution can resume on another worker. A separate counter at any one of those boundaries may fail to represent actual provider traffic.

Now name the point where a physical attempt becomes observable. If a client library retries internally without exposing an interception point, the caller cannot charge each attempt in real time. The options are to disable internal retries where supported, move enforcement below that library, or conservatively reserve its maximum possible consumption before calling it.

The conservative option has a cost. Reserving three attempts for an operation that usually succeeds on its first try can leave usable capacity stranded. Refund only when the system has trustworthy evidence of what actually occurred.

## 2. Draw three views of the same composition

A single architecture diagram often mixes three kinds of arrows. An instruction tells a component to do something. A state update records what happened. An authorization grants permission. Drawing the views separately reveals different defects.

### Control flow

```mermaid
flowchart TD
  W["Workflow attempt"] --> A["Adapter invocation"]
  A --> S["Client call"]
  S --> P["Provider request"]
  P -->|Transient failure| D{"Retry owner?"}
  D -->|Client| S
  D -->|Adapter| A
  D -->|Workflow| W
  D -->|None| E["Stop or escalate"]
```

The three return paths illustrate where a failure can be retried. In the problematic configuration each inner layer exhausts its allowance before returning failure to the next outer layer. An engineer looking only at the workflow trace will see the outer loop.

### State ownership

```mermaid
flowchart TD
  A["Worker A"] --> B["Reserve one physical attempt"]
  C["Worker B"] --> B
  B --> D{"Atomic debit succeeds?"}
  D -->|Yes| E["Dispatch request"]
  D -->|No| F["Stop this branch"]
  E --> G["Record observed result"]
```

All branches share a reservation authority. The state must survive the longest execution that shares the ceiling. A local lock is sufficient for the single-process exercise. A process restart or a second host requires an equivalent shared, durable mechanism.

### Authority

```mermaid
flowchart TD
  P["Proposed operation"] --> M{"Matches approved scope?"}
  M -->|No| X["Reject or seek new approval"]
  M -->|Yes| T{"Permission still valid?"}
  T -->|No| X
  T -->|Yes| R{"Allowance reserved?"}
  R -->|No| H["Hold unresolved case"]
  R -->|Yes| D["Dispatch through scoped adapter"]
```

Permission and capacity answer independent questions. A request can be fully authorized and still exceed the allowance. A budget can have ample room for an operation the customer never approved.

The diagram represents logical checks. In a real service, consider what can change between the checks and dispatch. Revalidate mutable authority at the enforcement point and define the behavior of an in-flight request when revocation arrives.

## 3. Describe how two patterns interact

For each pair, state which assumption one participant supplies to the other. A checkbox labelled “compatible” provides too little information for implementation.

| Pair | Relationship | Condition to preserve | Failure to inject |
|---|---|---|---|
| Bounded Retry and Idempotent Tool Execution | One limits repetition, the other protects repeated effects | Preserve the original intent and payload across attempts | Lose a reply after commit |
| Interrupt and Resume and Approval Gate | A pause preserves continuity while consent governs dispatch | Bind approval to the same proposal and verify expiry on resume | Change a slot while suspended |
| Fan-Out and Fan-In and Execution Budget | Concurrent branches share a finite allowance | Reserve from one pool before each dispatch | Release workers simultaneously with one unit left |
| Context Compression and Citation Verification | A summary can discard information required by a verifier | Keep exact source references outside the summary | Remove a qualification from the compressed text |
| Semantic Caching and Tenant Isolation | Reuse must preserve scope and permissions | Recheck authorization and source freshness on a hit | Withdraw access after caching |
| Model Cascading and Dependency Fallback | Both can invoke a second model for different reasons | Distinguish low quality from service failure and share the limit | Return a poor answer followed by a timeout |

The rightmost column turns a design review into an experiment. Give the failure to a second engineer and ask which observable event would prove the condition held.

### Distinguish a dependency from a preference

A system that pauses for several days and must survive worker replacement needs recoverable state. A particular checkpoint library is an implementation preference. A system that performs a consequential operation twice after a lost reply needs a way to prevent or reconcile duplicate effects. An in-memory cache might reduce repetition during normal operation, but it cannot establish that guarantee across a restart.

Record the required behavior first. Then choose the mechanism that meets it within the customer's operating constraints.

## 4. Calculate the worst case before measuring the average

In the opening incident, each configuration value includes the initial attempt. If a product describes its limit as retries after the initial attempt, add one before multiplying.

```text
Workflow attempts                 3
Adapter attempts per workflow     2
Client attempts per adapter       3
Maximum provider requests         3 × 2 × 3 = 18
```

This bound assumes each failure is eligible for retry at every layer and no earlier deadline stops execution. Permanent denials should terminate earlier. If four independent branches each have this same configuration, the unconstrained upper bound rises to 72 physical requests.

A shared ceiling of four reduces the maximum to four only if every physical attempt must reserve from the same authority. The ceiling alone does not provide fairness. A fast branch can consume all four before another branch starts. If the second branch supplies mandatory evidence, reserve minimum capacity for it or change the scheduling order.

A limit on count also leaves elapsed time unresolved. Four serial attempts that each wait two seconds can exceed an interactive deadline even before backoff. Pass the remaining deadline to each operation. If there is insufficient time for another useful attempt, return a pending disposition or escalate according to the service contract.

The AWS Builders' Library article on [timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) examines how retry behavior contributes to load. The counts above come from the chapter's own fixture.

## 5. Reproduce the interaction

Start at the repository root.10 or later.

```bash
cd reference-architectures/008-pattern-composition-and-interaction
python src/compose.py
python -m unittest discover -s tests -v
```

The simulator uses nested loops to represent the three attempt limits. It records each physical attempt as a tuple containing the workflow, adapter and client attempt numbers. It sends no network requests and introduces no real waiting.

The three configurations differ in where they allow repetition.

- **Nested** permits three workflow attempts, two adapter attempts and three client attempts, with enough total allowance for all eighteen.
- **Guarded** retains those local limits and adds a shared ceiling of four.
- **Single** gives one layer four attempts while the other two each invoke it once.

| Configuration | Persistent failure | Success on attempt 4 | Success would occur on attempt 5 |
|---|---|---|---|
| Nested | 18 calls, exhausted | 4 calls, matched | 5 calls, matched |
| Guarded | 4 calls, budget stop | 4 calls, matched | 4 calls, budget stop |
| Single | 4 calls, exhausted | 4 calls, matched | 4 calls, exhausted |

The fifth-attempt case is the one to discuss with the customer. The unrestricted design succeeds where both bounded designs stop. That benefit comes from exceeding the stated ceiling. If the additional recovery is valuable, the correct decision is to revisit the allowance with the business owner. Do not quietly add another retry inside the connector.

### Inspect the fourth call

From the chapter directory, open a Python interpreter.

```python
from src.compose import Budget, investigate

reason, events = investigate((3, 2, 3), Budget(4))
print(reason)
print(events)
```

The first three attempts occur inside the first adapter invocation. The fourth tuple is `(1, 2, 1)`. The workflow still appears to be on its first attempt when the global allowance is consumed. A dashboard that counts workflow retries alone cannot explain the stop.

### Race for the final reservation

The concurrency test submits 100 reservation requests to a process-local counter initialized at four. The test asserts exactly four successful reservations without depending on which thread wins.

The lock protects the check and decrement together. Separating them permits two workers to observe the same remaining balance before either updates it. Reproduce that failure in a controlled test environment before validating the equivalent conditional operation in a shared database.

The lab does not establish distributed fairness, recovery after process loss or a guarantee about a third-party library's internal retry behavior. Those require separate integration tests.

## 6. Test an interaction that involves authority

A user approves a booking for slot S9. The workflow pauses. On resume, availability has changed and a planner proposes S8. Both slots have the same provider and duration. The proposed change still requires a new decision.

```python
from src.compose import Approval, allowed

ticket = Approval("I42", "S9", expires=10)
print(allowed(ticket, "I42", "S9", 9))
print(allowed(ticket, "I42", "S8", 9))
print(allowed(ticket, "I42", "S9", 10))
```

The results are true, false and false. The second proposal changes a consequential parameter. The third arrives at the expiry boundary. A successful resume establishes that the workflow can continue. It does not renew permission.

This local example assumes the ticket came from a trusted issuer and that the principal, action and tenant are fixed. An operational implementation also needs to validate those fields, prevent unintended reuse and check revocation.

### Choose the right place to stop

If authorization fails, spending additional attempts on the same request is pointless. If the action is still permitted but the provider has a transient outage, a bounded retry may be appropriate. If the provider may already have committed the action, reconcile the original intent first.

These cases often appear as the same generic error in an orchestration interface. Preserve enough failure classification to let the designated owner choose among stop, retry, reconcile and request fresh consent.

## 7. Produce a composition contract

Before the implementation review, write one row for every decision that more than one component could make.

| Decision | Accountable component | Evidence retained | Response to conflict |
|---|---|---|---|
| Repeat a transient provider call | Designated retry controller | Attempt number and failure class | Suppress competing retries |
| Spend a physical request | Shared allowance owner | Reservation ID and remaining balance | Deny when depleted |
| Change a proposed slot | Booking application | Original and proposed slot references | Seek fresh approval |
| Resume a suspended operation | Runtime | Run generation and pinned version | Reject a stale owner |
| Confirm a booking | Evidence validator | Trusted receipt reference | Hold mismatched evidence |
| Accept an unresolved case | Operations queue | Durable acceptance record | Keep ownership until acknowledged |

Test one failure across two boundaries before testing more individual components. For example, let a worker resume just after approval expiry while only one attempt remains. The correct outcome is denial without consuming a provider request. That test exercises resume, approval and budgeting together.

Chapter 009 gathers these decisions into an Architecture Envelope. It makes the operating limits, evidence owners and conditions for an exception visible before implementation begins.

## Further reading and catalogue routes

- [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) discusses retry placement and load amplification.
- [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/) examines the relationship between repeated requests and caller intent.
- Compare **REL-001**, **REL-002** and **REL-007** for repetition, time and total expenditure. Pair **EXE-006** with **HUM-003** when a paused operation depends on expiring authority.

[Open the companion project](../../reference-architectures/008-pattern-composition-and-interaction/README.md)

---

[← Previous](007-pattern-selection-and-architectural-decision-making.md) · [Contents](../../README.md) · [Next →](009-the-architecture-envelope-for-agentic-ai-systems.md)
