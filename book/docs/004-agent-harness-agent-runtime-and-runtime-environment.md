---
id: agent-harness-agent-runtime-and-runtime-environment
title: "Agent Harness, Agent Runtime and Runtime Environment"
sidebar_label: "004 · Agent Harness, Agent Runtime and Runtime Environment"
sidebar_position: 4
description: "Separate the harness loop from runtime recovery and environment isolation. Assign ownership for cancellation, leases and credentials."
---

# Chapter 004 · Agent Harness, Agent Runtime and Runtime Environment

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

A worker reserves the last available provider lookup. Its network connection drops. A replacement worker opens the case and sees a pending operation. Then the first worker comes back.

Both workers have the same instructions. Both know the customer's intent. Both can reach the booking service. Only one should be able to advance the run.

Where would you put that rule? A line in the system prompt cannot revoke the first worker's database access. A container restart cannot establish whether the booking service answered. A durable queue can deliver the work again, but a second delivery says nothing about the first attempt's outcome.

This chapter separates three responsibilities in the **Agent Execution Layer**. The separation matters most when a run crosses a process boundary, exceeds its time allowance or outlives the credentials with which it began.

## 1. Assign three kinds of responsibility

The handbook uses the following working definitions. Frameworks and cloud products sometimes combine these functions under one name. When evaluating a product, map the behavior you can observe to the responsibilities below.

| Component | Question it answers | Typical responsibilities |
|---|---|---|
| Agent harness | What should this task do next? | Assemble context, interpret proposals, select tools, validate observations, decide whether to continue |
| Agent runtime | Which execution may advance this task now? | Admit work, schedule steps, reserve resources, persist progress, coordinate recovery and cancellation |
| Runtime environment | What is this execution physically able to access? | Supply processes, isolation, identities, storage, network routes and resource limits |

A harness can be a few functions in a Python application. A runtime can be a library backed by a database or a managed workflow service. An environment might consist of a process in a container with a workload identity and restricted connectivity. None of these definitions requires a separate deployment.

Consider a rejected lookup. The harness might reject it because the same source was already checked. The runtime might reject it because the worker lost its lease. The environment might prevent the request because the endpoint is unreachable from this workload. Returning the same generic failure for all three makes incident diagnosis unnecessarily expensive.

### Separate a decision from its enforcement

Suppose operations permits two provider reads per investigation. The harness uses the remaining count when choosing a useful inquiry. The runtime owns the authoritative debit. The environment restricts the worker to an approved adapter so that alternate network paths cannot bypass accounting.

The number two appears in a single policy. Three components participate in making the policy effective. Storing a separate mutable counter in each component would introduce three possible answers to “How many reads remain?”

## 2. Follow the path of one permitted operation

```mermaid
flowchart TD
  Q["Run request"] --> R["Runtime admits work"]
  R --> S["Run store"]
  R --> H["Harness chooses a step"]
  H --> G{"Runtime accepts reservation?"}
  G -->|No| X["Stop or reload state"]
  G -->|Yes| A["Scoped adapter"]
  G --> S
  A --> P["Provider"]
  P --> V["Harness validates evidence"]
  V --> F{"Runtime accepts completion?"}
  F -->|Yes| S
  F -->|No| X
  E["Environment policy"] -.-> A
  E -.-> H
```

The solid arrows show execution and state updates. Dotted arrows represent constraints imposed on the running code. The runtime checks ownership twice. The first check authorizes the reservation. The second prevents a late result from changing a run after ownership has moved.

The provider is outside the run store's transaction. A successful local reservation cannot prove that a request reached the provider. A rejected local completion cannot undo anything the provider already did.

That distinction is easy to miss when a framework makes a remote operation look like a local function call.

### Harness contract

For the appointment investigation, the harness receives the current phase, remaining allowance, permitted sources and observations. It proposes a lookup only when the operation is useful. It interprets a matching receipt as success and treats conflicting evidence as a reason to stop.

A practical unit test replaces the runtime with a fixed snapshot. Supply an unknown prior outcome and zero remaining reads. The harness should stop. If it proposes another lookup, the runtime must still reject the reservation. The first test protects decision quality. The second protects the resource ceiling.

### Runtime contract

Before admitting a step, the runtime verifies that the run is open, the caller owns the current execution, the authorization has not expired and sufficient allowance remains. It records the reservation and debit in one transaction.

The runtime can accept a completed operation only if the worker still owns the run and the completion corresponds to an outstanding step. The teaching model permits one outstanding step. Parallel execution requires a separate operation identifier for each reservation and a conditional update keyed to that identifier.

### Environment contract

The environment determines the consequences of a defect in either of the other components. If the harness accidentally requests a write, a read-only identity gives the service an independent reason to deny it. If a connector receives an oversized document, a resource ceiling can contain the effect on neighboring work.

An in-process Python function that checks a string in a set is useful for testing application behavior. It cannot isolate arbitrary code running in the same interpreter. Verify the actual identity, resource and network boundaries in the intended deployment environment.

## 3. Give execution ownership an expiry and a generation

A **lease** grants a worker temporary ownership of a run. When ownership expires, another worker may acquire it. A **generation** is a monotonically increasing value assigned when ownership changes. In this example, the database compares the worker's generation with the current record on each transition.

Why use both? Expiry tells a replacement when it may take over. A generation check tells the store which worker owns the run now. A worker that paused during a network partition can regain connectivity while still holding an old value in memory.

The lab tracks a single job with four fields.

| Field | Meaning | Example after takeover |
|---|---|---|
| epoch | Current ownership generation | 2 |
| expiry | First logical tick outside the lease | 20 |
| remaining | Unreserved provider reads | 1 |
| phase | Current operation state | unknown |

The word *epoch* in the code means ownership generation. Time is a separate logical integer. A lease granted at tick 0 with expiry 10 permits transitions through tick 9. At tick 10 the former owner is already too late.

In a distributed implementation, a worker's self-reported clock is a poor basis for deciding whether it still owns a run. Use a consistent authority for the lease decision. The lab passes integer time explicitly so the boundary can be tested without sleeping.

```mermaid
sequenceDiagram
  participant A as Worker A
  participant S as Run store
  participant B as Worker B
  A->>S: Acquire generation 1
  A->>S: Reserve one of two reads
  Note over A: Worker stops responding
  B->>S: Acquire at tick 10
  S-->>B: Generation 2, one read left
  B->>S: Mark pending outcome unknown
  A->>S: Complete using generation 1
  S-->>A: Reject stale owner
  B->>S: Reserve remaining read
  B->>S: Complete using generation 2
```

The diagram intentionally omits the provider. It explains the guarantee at the run store. A resource is protected by a generation check only if it enforces that check. An external service that never sees the generation cannot reject an operation on that basis.

## 4. Decide what a pending reservation means

After a process loss, the surviving row says that one read was reserved. Several histories are consistent with that row.

| Interruption point | What might have happened | Safe local interpretation |
|---|---|---|
| Before reservation committed | No authorized dispatch occurred through this path | Reload the prior state |
| After commit and before dispatch | A read was charged but never issued | Keep the reservation charged under a strict ceiling |
| During the provider call | The provider may have completed the request | Mark the result unknown |
| After reply and before the result commit | A valid response may have been lost | Seek durable evidence or repeat only if permitted |
| After the result commit | Completion is already recorded | Return the stored result if still authorized |

The second row is uncomfortable. Charging for work that never happened looks wasteful. Refunding every uncertain reservation creates a different problem. Repeated crashes could allow an unlimited number of physical calls under what appears to be a two-read policy.

Choose the quantity you intend to constrain. A hard dispatch ceiling may justify conservative accounting. A billing measure should reflect reconciled provider charges. A product metric should count resolved intents. These are three ledgers with different denominators.

In the opening incident the worker had reserved the last read. Recovery therefore has no allowance for another automatic lookup. The appropriate outcome is a controlled stop and review. The main exercise below starts with two reads and loses the first, allowing you to observe a successful recovery as well.

### A write changes the recovery rule

The demo repeats a read. Replacing that read with a booking command would change the design. The original command could have committed even when the worker failed to store the response. Before another write, reconcile by the original intent and check the provider's idempotency contract.

If a second worker receives a new generation, it has acquired the right to continue the investigation. It has acquired no new customer consent. A release decision that equates worker replacement with fresh authorization is unsafe.

## 5. Run the restart experiment

Start at the repository root. The lab uses Python's standard SQLite interface and a temporary database.

```bash
cd reference-architectures/004-agent-harness-agent-runtime-and-runtime-environment
python src/restart.py
python -m unittest discover -s tests -v
```

The program creates a new connection for each transaction. It simulates worker loss by omitting a completion and advancing a logical clock. It does not kill a process, induce a network partition or run a distributed database.

The recorded output is shown below. Each tuple lists generation, expiry, remaining reads and phase.

```text
worker A lost (1, 10, 1, 'pending')
worker B resumed (2, 20, 1, 'unknown')
late completion rejected
final (2, 20, 0, 'done')
```

Read the second line carefully. Recovery changed the phase and owner while preserving the debit. If the third value were two, the restart would have silently restored the entire budget.

### Inspect the transaction boundary

Open `src/restart.py` and find `transition`. The check of the current generation, expiry and phase occurs inside the same SQLite write transaction as the update. Moving the initial read outside the transaction would create a gap in which another worker could take ownership.

The following excerpt captures the decision made after loading the row under the transaction.

```python
if current != epoch or now >= expiry or phase in ("done", "cancelled"):
    raise PermissionError("stale or closed")
if action == "reserve" and phase in ("ready", "unknown") and left:
    db.execute("UPDATE job SET remaining=remaining-1, phase='pending'")
```

The table contains exactly one job. A production table must identify the run and tenant, constrain the specific row and verify how many rows were updated. The single-row SQL is intentionally local to the demonstration.

### Exercise A · Lose the last reservation

Change the initial allowance in the insert statement from two to one. Run the demo again. The recovered state should have zero reads left. The harness returns stop. The final stored phase remains unknown because the example has no review queue.

That final state is an engineering finding. Stopping a loop and handing a case to an accountable operator are separate operations. Add a review record with a unique run key before promising the customer that follow-up is underway.

### Exercise B · Cancel after dispatch

Restore the original allowance. Insert a call to `cancel(path)` immediately before the final completion. The late completion should raise a permission error. Cancellation increments the generation and closes the run to further updates.

The provider result may still exist. Decide where an operator can inspect late evidence without silently reopening the cancelled run. For a consequential action, a separate reconciliation process may need to continue even after the interactive session ends.

### Exercise C · Remove a capability

Replace the capability set supplied to `lookup` with an empty set. The example raises a permission error after the reservation. The code illustrates a failure at the adapter boundary. To validate the equivalent property in a deployment, run an authorized negative test using the actual workload identity against a controlled test resource.

## 6. Map the responsibilities to an AWS deployment

An initial design can use a Python harness, a durable workflow for coordination, a run store for conditional transitions and a scoped worker environment. Amazon Bedrock AgentCore Runtime is one possible hosting option for an agent or tool. Its product name alone does not tell you which component owns a particular application-level invariant.

| Decision | Evidence to request before deployment |
|---|---|
| Who owns retries? | A failure trace showing the actual call count across SDK, workflow and harness |
| What survives worker loss? | A recovered reservation with its original intent and remaining allowance |
| When does a lease expire? | A boundary test at the exact expiry instant |
| Can a replaced worker still write? | A rejected stale update at every protected resource |
| What can the worker reach? | Effective workload permissions and a controlled access test |
| What does cancellation guarantee? | Separate results for admission, in-flight calls and reconciliation |

Assign one component to own each retry decision. If the workflow retries a task three times while the adapter makes three attempts per invocation, a single logical operation may generate nine calls. The run-level ceiling must account for physical attempts when physical attempts are what the customer pays for.

## 7. Carry the ownership model forward

In a customer workshop, give the team a pending operation, a lost worker and an expired lease. Ask the harness owner what action is useful, the runtime owner whether that action may proceed and the environment owner whether the worker can perform it. Then ask the business owner what the customer can safely be told.

If the four answers are consistent, the team has a foundation for a reliable execution lifecycle. Chapter 005 follows the run from admission through termination, including cases where the session ends before the business operation reaches a known outcome.

## Further reading and catalogue routes

- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) examines how harness design supports continuity across working sessions.
- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) provides a framework example of execution checkpoints and state recovery.
- [Host agents or tools with Amazon Bedrock AgentCore Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agents-tools-runtime.html) describes an AWS hosting option.
- **MEM-008** covers checkpointing. **EXE-005** covers durable execution. **REL-007** covers resource ceilings. **TOL-007** addresses repeatable business operations.

[Open the companion project](../../reference-architectures/004-agent-harness-agent-runtime-and-runtime-environment/README.md)

---

[← Previous](003-agents-workflows-and-deterministic-software.md) · [Contents](../../README.md) · [Next →](005-the-agent-execution-lifecycle.md)
