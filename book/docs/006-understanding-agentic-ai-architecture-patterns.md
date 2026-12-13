---
id: understanding-agentic-ai-architecture-patterns
title: "Understanding Agentic AI Architecture Patterns"
sidebar_label: "006 · Understanding Agentic AI Architecture Patterns"
sidebar_position: 6
description: "Distinguish reusable structures from algorithms, styles and mechanisms. Compare deliberation strategies and decentralized swarms against the admission test."
---

# Chapter 006 · Understanding Agentic AI Architecture Patterns

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

One team reports duplicate appointments after a lost reply. A second reports that customers receive the same welcome email twice. A third says its knowledge assistant cites an outdated policy even after the index has been refreshed.

All three teams ask for a memory pattern.

The first team needs a way to recognize a repeated business operation. The second needs to establish where a notification can be delivered twice and whether the delivery service recognizes a repeated request. The third needs to identify which version of the policy reached the answer. Any of these systems might use a database. The database alone tells us little about the solution.

A useful architecture pattern gives an engineer enough information to recognize the recurring decision, implement a solution and predict what will get harder. This chapter explains how entries earn their place in the catalogue and how to challenge a pattern recommendation during discovery.

## 1. Recover the decision behind the name

A pattern describes a recurring problem in a specific context, the pressures that make the problem difficult, a reusable arrangement of participants and the consequences of adopting that arrangement.

The pressures are sometimes called *forces*. They explain why an apparently obvious fix creates another problem. In the appointment example, the customer needs an answer quickly. The scheduler can complete a request after the caller times out. Retrying immediately can duplicate the effect. Waiting indefinitely leaves the customer unable to proceed. A useful design must say which uncertainty remains and who owns it.

Try the following exercise with a recent incident. Remove the name of the model, cloud service, programming language and framework. Leave the event sequence intact.

> A caller submits a request that changes business state. The receiver may commit the change before the caller receives the reply. The caller needs to recover without applying the same intent twice.

The problem survives a move from scheduling to order fulfillment. It also survives the replacement of an LLM with a conventional service. That tells us where to look for a solution. The [Idempotent Receiver](https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html) in *Enterprise Integration Patterns* addresses repeated delivery. The agent-specific question is how to keep a regenerated proposal tied to the original business intent.

A pattern can have a long history in distributed systems and still deserve a place in an agent engineering handbook. The entry earns that place by explaining what changes when a model can independently propose another action.

## 2. Distinguish the things engineers call patterns

A single design review may include a product, a protocol, a reasoning algorithm and an architectural style. Give each item the right kind of explanation.

| Kind of concept | What it specifies | Example | Question still open |
|---|---|---|---|
| Architectural style | Broad organization and interaction constraints | Event-driven architecture | Which event can advance this run? |
| Reusable pattern | Participants and interactions that address a recurring problem | Approval Gate | What exact operation does consent cover? |
| Algorithm | A procedure for producing a result | Majority voting over normalized answers | Which outputs are eligible to vote? |
| Protocol | How parties exchange structured information | Model Context Protocol | Which caller may execute the advertised tool? |
| Platform capability | A service available to multiple consumers | Managed session storage | Which fields should survive the session? |
| Implementation mechanism | A concrete technique used within a design | Conditional database update | Which state transition needs protection? |
| Configuration choice | A value that tunes a mechanism | Three attempts | What makes a retry safe? |

The categories overlap. A pattern may use several mechanisms. A managed service may implement most of a pattern. A protocol can constrain the available structures. Keep these relationships visible so that adopting a technology does not silently settle a business decision.

### The replacement test

Replace the proposed technology with another implementation. If the roles, invariants and failure behavior remain understandable, you probably have a portable pattern description.

For example, a human approval can arrive through a service desk, a mobile application or an internal portal. In each case the system must bind the decision to the proposed operation, authenticate the reviewer, handle expiry and recheck the proposal before dispatch. Switching channels changes the integration. The approval structure survives.

Now replace a database update with an unconditional write. Two workers may both claim the same operation. This replacement breaks an invariant. The specific database is optional, but an equivalent way to coordinate ownership is essential.

## 3. Apply a pattern admission test

The following six questions are editorial criteria for this catalogue. Use them to decide whether a proposed addition deserves its own chapter, belongs inside a related entry or needs more evidence.

| Test | Evidence to seek | Warning sign |
|---|---|---|
| Recurrence | Two situations with the same underlying decision | A single vendor feature announcement |
| Context | Conditions under which the problem occurs | Claims that the pattern applies everywhere |
| Competing pressures | A benefit that creates a cost, risk or constraint | Benefits without a downside |
| Structure | Named owners, observable interactions and state transitions | Advice consisting only of a prompt phrase |
| Consequences | A measurable outcome and a recognizable new failure | A promise that cannot be tested |
| Distinctiveness | A decision that changes compared with the nearest entry | A new label for the same control flow |

The first row is a practical discovery heuristic. Two examples help reveal a common structure. They do not establish statistical maturity or industry consensus.

```mermaid
flowchart TD
  A["Candidate concept"] --> B{"Recurring decision with clear context?"}
  B -->|No| C["Keep as an example or open question"]
  B -->|Yes| D{"Reusable roles and interactions?"}
  D -->|No| E["Document the mechanism or capability"]
  D -->|Yes| F{"Distinct decision and consequences?"}
  F -->|No| G["Add a variant to the nearest entry"]
  F -->|Yes| H{"Can the trade-off be tested?"}
  H -->|No| I["Refine the claim and evidence"]
  H -->|Yes| J["Create a catalogue entry"]
```

This decision tree determines editorial placement. A technique that stays inside another chapter may still be indispensable to a production implementation. The location tells a reader where to find the decision.

## 4. Work the test against a duplicate appointment

Start with a proposed entry named *Use a Request ID*. The title names a field. To turn it into an architectural decision, ask what the receiving system must do with that field.

### Identify what is being repeated

A network retry usually preserves the original request body. An agent may regenerate its proposal, change the order of fields, rephrase a note or invent a new identifier. Two requests can look different while expressing the same intent. Conversely, a customer may deliberately request the same service twice.

A hash of the complete payload can therefore split one business decision into two keys or collapse two legitimate decisions into one. Establish identity at the point where the customer authorizes a specific action. Preserve that identity across retries and regenerated proposals.

### Define what the receiver remembers

The receiver needs a scoped key, a comparison of consequential parameters, an operation state and a reference to the result. A previously accepted key with different consequential parameters is a conflict. A previously accepted key with the same parameters might refer to work in progress, a committed result or an unresolved effect.

```mermaid
flowchart TD
  A["Receive scoped intent and parameters"] --> B{"Existing operation?"}
  B -->|No| C["Claim intent atomically"]
  C --> D["Perform or reconcile effect"]
  B -->|Yes| E{"Same consequential parameters?"}
  E -->|No| F["Reject conflict"]
  E -->|Yes| G{"Result established?"}
  G -->|Yes| H["Return authorized prior result"]
  G -->|No| I["Wait or reconcile existing operation"]
```

The diagram omits the concurrent loser for readability. If two callers both see no existing operation, only one may win the atomic claim. The loser reloads the winning record and follows the existing-operation branch. A read followed by an unconditional insert provides no such guarantee.

### Find the boundary of the guarantee

If the receiving service owns the effect and its record in one transaction, it can coordinate them locally. If it delegates to an external scheduler, a crash can occur after the provider commits and before the local result is saved. The local record then expresses uncertainty. Safe recovery depends on the provider's intent handling or an authoritative lookup.

The AWS Builders’ Library discussion of [idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/) examines caller-provided identity and the problem of requests that arrive late. Apply those concerns to the maximum lifetime of a suspended agent run. A workflow that resumes after the provider has forgotten an old key cannot assume that the original protection still applies.

The stronger catalogue entry is **TOL-007 · Idempotent Tool Execution**. It owns the repeated-effect decision. The request identifier appears inside its contract. **REL-001 · Bounded Retry** remains separate because it determines whether and when to try again. A safe operation can still overload a provider if retries have no limit.

## 5. Evaluate reasoning techniques and swarms

Some candidates present the opposite problem. They have a widely recognized name, but the name can refer to several structures.

### Deliberation as a family

“Think more carefully” specifies neither the intermediate artifacts nor the stopping condition. Ask what the engineer intends to implement.

| Design | What the controller retains | Decision that distinguishes it |
|---|---|---|
| Self-Consistency | Multiple candidate answers and a normalization rule | How should disagreement among samples be resolved? |
| Tree of Thoughts | Partial candidates arranged as branches | Which partial paths deserve further exploration? |
| Graph of Thoughts | Intermediate candidates with relationships | Which partial results can be merged or transformed? |
| Generate and Verify | A candidate and an independent check | What evidence permits acceptance? |

These approaches can have different failure modes even when they use the same model. A voting system can repeat a shared error. A search can prune the only successful branch. A merge can discard the conditions that made a partial result valid. A verifier can accept an answer because the check is incomplete.

The catalogue gives these structures individual treatment where they change the engineering decision. *Deliberative reasoning* remains a family description. A paper demonstrating a technique on a benchmark does not establish that it improves a customer's operational outcome.

### Decentralized swarms

A proposal for a swarm should trigger a request for the first three interactions. Who advertises the task? Who claims it? How does the system prevent two workers from taking the same consequential action?

Suppose independent specialists inspect a shared case board and contribute evidence when they recognize a gap. The important structure is **MAC-006 · Blackboard**. If one specialist instead transfers exclusive control to another, examine **MAC-004 · Agent Handoff**. If a coordinator chooses the assignments and reconciles responses, examine **MAC-001 · Orchestrator-Worker**.

A decentralized system might require additional mechanisms for membership, convergence or conflict resolution. Describe those explicitly. A swarm label alone cannot tell the operator when the work is finished or who is responsible for an irreversible action.

## 6. Describe a pattern in terms an FDE can test

Use the following worksheet before adopting a catalogue entry. The filled example concerns an appointment change that requires renewed consent.

| Field | Worked answer |
|---|---|
| Trigger | Provider offers a different slot after the customer approved the original |
| Current failure | An earlier approval is reused for a changed request |
| Invariant | An action may proceed only when the approved parameters still match |
| Proposed structure | Store the reviewed proposal and verify its identity on resume |
| Simpler baseline | Discard the old request and restart confirmation |
| New cost | The customer may need to return after a delay |
| Failure injection | Change the slot while leaving the approval reference untouched |
| Expected result | Dispatch is denied and fresh approval is requested |
| Related decisions | Who may approve, how long to wait and how to handle a lost response |
| Catalogue destination | HUM-003 · Approval Gate |

The simpler baseline deserves serious attention. If the customer is present and reconfirmation takes one click, restarting confirmation may be appropriate. A durable approval mechanism becomes more valuable when a reviewer returns later, when the action is consequential or when the organization must reconstruct the decision.

### Exercise · Decide what deserves a chapter

A customer team proposes four new entries. Classify them before reading the suggested treatment.

1. A thirty-second timeout for one connector.
2. A reviewer who must be different from the person proposing a vendor change.
3. A specialized prompt that asks the model to cite a paragraph.
4. A process that checks whether each material claim is supported by the cited passage.

The timeout value belongs inside a deadline and recovery design. The distinct reviewer introduces an identity relationship and warrants **HUM-006 · Maker-Checker**. The prompt is an instruction template. The verification process changes what the system accepts and belongs in **KNO-010 · Citation Verification**.

Try reversing the last two cases. A correctly formatted citation can point to a passage that contradicts the claim. Asking for a citation and checking its support require different evidence and different tests.

## 7. Read the catalogue as a set of decisions

Every pattern chapter follows the same eight sections. Use the first three to identify a plausible match. In sections four and five, trace the participant that owns the decision and the event that ends the run. In section six, execute the example and introduce a failure. In section seven, compare the result with the simpler baseline. Section eight identifies neighboring patterns and explains where their responsibilities overlap.

Do not select an entry because its diagram resembles a customer's current stack. Select it because the customer has a recurring problem, the proposed structure protects a required property and the consequences are acceptable.

Chapter 007 turns that judgment into a selection process. It separates mandatory constraints from preferences and shows how a design that scores well overall can still be unacceptable.

## Further reading and catalogue routes

- [Idempotent Receiver](https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html) provides the messaging lineage for handling repeated delivery.
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171), [Tree of Thoughts](https://arxiv.org/abs/2305.10601) and [Graph of Thoughts](https://arxiv.org/abs/2308.09687) describe different approaches to sampling, searching and combining intermediate candidates.
- Compare **REA-003**, **REA-005**, **REA-006** and **REA-008** when choosing a deliberation strategy. Compare **MAC-004**, **MAC-005** and **MAC-006** when the unresolved question is who owns the work.

---

[← Previous](005-the-agent-execution-lifecycle.md) · [Contents](../../README.md) · [Next →](007-pattern-selection-and-architectural-decision-making.md)
