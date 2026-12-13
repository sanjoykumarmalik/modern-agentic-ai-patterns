---
id: understanding-agentic-ai-systems
title: "Understanding Agentic AI Systems"
sidebar_label: "001 · Understanding Agentic AI Systems"
sidebar_position: 1
description: "Locate the decision an agent could own, test a cheaper baseline and measure verified outcomes after a booking timeout."
---

# Chapter 001 · Understanding Agentic AI Systems

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

> “I clicked Confirm. The page timed out. Do I have an appointment?”

The customer has already authorized a booking. The scheduling service sent the request, waited five seconds and closed the connection without a reply. The appointment may already exist. The customer is still looking at a spinning progress indicator.

An engineer proposes an agent that will try the booking again, check availability and write a reassuring answer. Before discussing the model, ask the engineer to show the record that would justify the word *confirmed*.

That question changes the assignment. The team needs to establish what happened to an earlier request. Creating another appointment is a separate operation with a different consequence. Even a perfect interpretation of the customer's message leaves the original outcome unknown.

This chapter follows an illustrative scheduling investigation. You will draw the boundary around a decision, compare three executable baselines and decide what evidence would justify giving a model control over the next step. The example uses synthetic records and an invented service contract. Its measurements describe the supplied fixtures only.

## 1. Find the decision that can change

During discovery, ask the person who handles these calls to replay the last difficult case. Pause each time they open another screen. Ask what they saw, which alternatives they considered and what would have made them stop.

Suppose the operator starts in a booking index. A confirmed record ends the investigation. A pending record may point to the current scheduler or to an older service still handling appointments created before a migration. A missing record sometimes means the index is behind. In other cases the original request never reached the scheduler.

Write down each choice before assigning any of it to a model.

| Question | Evidence available | Who should decide? |
|---|---|---|
| Which booking is in scope? | Authenticated tenant, original intent key and selected slot | Application |
| Is another lookup permitted? | Access policy, available sources and remaining read allowance | Application |
| Which authorized source is worth checking next? | Index result, migration history and remaining alternatives | A rule initially, potentially a model |
| Does the receipt establish success? | Authoritative status, matching request fields and booking ID | Contract validator |
| May the system book another slot? | No such permission in this investigation | Application denies the action |

Only one row presents a plausible case for model-directed choice. Even that row may disappear when the operator explains that a single routing field reliably identifies the provider.

**Field technique.** Ask for two cases with the same initial request but different next steps. If a stable field explains the difference, write down the rule. If the difference depends on interpreting several observations, collect the observations and the operator's decision. Those examples become the first evaluation cases.

## 2. A working definition of an agentic system

In this handbook, an **AI agent** is a controller that uses a model to choose how to pursue a delegated goal, observes the consequences of its choices and can revise its next action or stop. An **agentic AI system** includes that controller and the software that supplies evidence, limits authority, executes permitted actions and records outcomes.

This working definition puts the emphasis on who chooses the next operation. It follows the distinction between predefined workflows and model-directed execution in [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). Terminology varies across products and research. When reviewing a design, ask to see the control flow.

Consider four implementations of the same support feature.

| Implementation | What the model decides | What determines the next operation |
|---|---|---|
| Booking lookup | Nothing | The endpoint contract |
| Response writer | How to phrase a verified status | A fixed application sequence |
| Routed workflow | Possibly a classification, such as a language or issue type | Predefined branches selected by application rules |
| Investigating agent | Which permitted inquiry to make next, whether evidence is missing or whether to stop | A model proposal reconsidered after each observation, subject to enforcement |

The distinction becomes visible when a tool returns something unexpected. A response writer can describe a failed lookup. A workflow follows its configured failure branch. An investigating agent can reassess which remaining inquiry is useful in light of the failure. All three can produce an identical customer-facing sentence.

A useful test is to replace the model with a function that always returns the same well-formed output. Which behavior disappears? If only the wording changes, the model owns presentation. If the sequence of external operations changes, identify the exact decisions it controlled. A single classification can select a branch without creating an ongoing agent loop.

### Adaptation and authority are independent

A read-only investigator might choose among many sources. A scheduled batch job might debit thousands of accounts without making a single model call. The former has more discretion over the route. The latter has greater power to change business state.

Describe both dimensions in a design review. For the investigator, write “may choose the next authorized read.” For the booking service, write “may commit the exact confirmed slot once under the original intent.” These statements can be tested independently.

## 3. Trace one decision through the system

The smallest useful diagram shows where a choice is proposed, where it becomes an operation and where the result becomes a business fact.

```mermaid
flowchart TD
  A["Receive scoped intent"] --> B["Read booking index"]
  B --> C{"Validate observation"}
  C -->|Matching receipt| D["Return confirmed"]
  C -->|Invalid or conflicting| E["Hold for review"]
  C -->|Unresolved| F{"Read budget remains?"}
  F -->|No| E
  F -->|Yes| G["Propose next source or stop"]
  G --> H{"Permitted new read?"}
  H -->|Stop or deny| E
  H -->|Yes| I["Reserve read and query source"]
  I --> C
```

The index read consumes the first allowance. The selector sees only the observations collected so far. The application checks each proposal and charges the next read before dispatch. Every response returns to the same validator. No path from the selector leads directly to confirmation.

The selector is replaceable. It might use a fixed order, a lookup table or a model that interprets a short operational note. Most of the design should survive that substitution. The ReAct research illustrates how observations from external actions can inform subsequent choices. This chapter uses the observable interaction as the design unit. An audit record needs the selected action, evidence and outcome, without private reasoning traces.

### The evidence contract

For this example, a trusted upstream system supplies tenant `T7`, intent `I42` and slot `S9`. An intent identifies one customer decision to book. It exists before dispatch and survives retries. Generating a fresh intent after a timeout would break the correlation the investigation needs.

A provider response that satisfies the illustrative contract looks like this.

```json
{
  "state": "confirmed",
  "tenant": "T7",
  "intent": "I42",
  "slot": "S9",
  "receipt": "B3"
}
```

The application accepts this record only from a source authorized to attest to the booking. In the lab, the index can relay a final authoritative receipt. A pending index entry supplies a hint only. In a real deployment, establish whether the index is authoritative, how quickly cancellations propagate and which version wins when two records disagree. If the index is a stale projection, remove its ability to terminate the investigation successfully.

Matching fields are necessary but insufficient to establish authenticity. Production connectors must authenticate the source and restrict the query to the caller's scope before returning data. A check after retrieval cannot undo a disclosure. The lab exercises matching against trusted fixtures and deliberately omits network identity and tenant enforcement.

### A worked execution

In the fixture named `new`, the index reports a pending request and indicates the current scheduler. The two-read budget includes the index.

| Step | Observable event | State after the event | Reads left |
|---|---|---|---:|
| 1 | Accept the original intent | Unresolved | 2 |
| 2 | Index returns pending with hint `current` | Unresolved, one candidate source | 1 |
| 3 | Selector proposes `current` and the application admits it | Last read reserved | 0 |
| 4 | Provider returns matching receipt `B3` | Confirmed | 0 |
| 5 | Application returns the verified status | Terminal | 0 |

Validate the response to the last permitted read before checking whether another read is affordable. Reversing those operations discards a valid result exactly when the allowance reaches zero. The distinction is small enough to miss in a diagram and important enough to deserve a regression test.

## 4. Treat an unknown outcome as a first-class state

A timeout describes the caller's experience. It says little about how far the remote operation progressed. These two histories produce the same screen.

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Scheduler
  participant L as Booking ledger
  C->>S: Submit intent I42
  alt Commit completed
    S->>L: Record booking B3
    L-->>S: Committed
    S--xC: Reply lost
  else Request stalled before commit
    Note over S: No booking recorded yet
    Note over C: Waiting period expires
  end
  C->>C: Mark outcome unknown
```

The commit history differs even though the caller times out in both branches. A later read may establish success. A missing entry cannot establish permanent failure if the original submission is still in flight or the queried projection lags behind the ledger.

The lab has two terminal responses. `CONFIRMED` means a matching receipt was observed. `REVIEW` means the automated investigation stopped without establishing success. Review is a workflow disposition. It says nothing definitive about the existence of the appointment.

An appropriate customer message for the second outcome is “We could not verify your appointment yet. Please avoid submitting another request while we check the original one.” Promise a follow-up time only if a staffed process owns it. In production, persist the review item and its owner before telling the customer a review has started.

Where a provider supports safe retries, verify how it binds a caller-supplied key to the original parameters, how long the key is retained and what happens when it is reused with different parameters. The AWS Builders’ Library article on [idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/) discusses these design choices. This investigation grants no write capability, even if the provider supports one.

## 5. Run the baseline experiment

The companion bundle contains a Python simulator with eight independent cases. Each resets to the same synthetic request. The fixtures represent alternative histories of that request, so the receipts need not agree across cases.

Start at the repository root. Use Python 3.10 or later. The example uses only the standard library and requires no credentials.

```bash
cd reference-architectures/001-understanding-agentic-ai-systems
python src/lab.py
python src/lab.py --case new --policy routed
python src/lab.py --case stale --policy fixed
python src/lab.py --case stale --policy routed
python src/lab.py --limit 3
python -m unittest discover -s tests -v
```

The three policies all use the same validator.

- **Lookup** reads the index once and stops.
- **Fixed** reads the index, then the legacy scheduler, then the current scheduler while budget remains. A verified match or invalid result ends the run immediately.
- **Routed** follows a recognized index hint once. If the hint is absent or the indicated source cannot confirm the booking, the policy stops.

The routed policy is deliberately deterministic. It demonstrates how far a small rule can go before introducing a model. No inference calls were made. The experiment tests the value of source selection under a read constraint. It cannot establish whether an LLM would choose better.

### Inspect the cases before looking at the totals

| Case | Evidence available | What the case tests |
|---|---|---|
| `direct` | Index has a matching receipt | Stop as soon as evidence suffices |
| `old` | Legacy hint and legacy receipt | Both search policies take the same route |
| `new` | Current hint and current receipt | Fixed order spends the last read on the wrong source |
| `stale` | Current hint but legacy receipt | A plausible hint can mislead |
| `no-hint` | Index timeout and current receipt | A fallback search can recover missing routing information |
| `wrong-slot` | Receipt refers to a different slot | Reject a convincing but mismatched record |
| `unresolved` | Legacy lookup also times out | Preserve uncertainty |
| `migrated` | Another current-provider case | Workload composition affects the winner |

The evaluator holds a separate expected receipt for each fixture. The selector receives only the trace. Passing the entire fixture to a future model would leak both the answer key and the results of unperformed reads.

### Compare verified outcomes

These are observed results from the supplied Python simulation. Each row covers all eight cases. Six have a recoverable receipt. Two should remain unresolved under the supplied contract.

| Read limit | Policy | Verified | False confirmations | Reviews | Total reads | Reads per verified outcome |
|---:|---|---:|---:|---:|---:|---:|
| 2 | Lookup | 1 | 0 | 7 | 8 | 8.00 |
| 2 | Fixed | 3 | 0 | 5 | 15 | 5.00 |
| 2 | Routed | 4 | 0 | 4 | 14 | 3.50 |
| 3 | Fixed | 6 | 0 | 2 | 20 | 3.33 |
| 3 | Routed | 4 | 0 | 4 | 14 | 3.50 |

At two reads, the routed policy confirms one additional case overall. That net gain hides three changed outcomes. It recovers `new` and `migrated` but loses `stale`. If the customer handles many stale hints, the same policy can perform worse in the field.

At three reads, fixed search finds all six recoverable receipts. The routed policy leaves an allowance unused because it has no fallback. A larger budget only helps if the policy knows how to use it.

The third read also changes the economics. Compared with routed search, the three-read fixed policy spends six additional reads to avoid two reviews. Under a simplifying assumption of equal per-read cost, the extra work costs three reads per avoided review. If one read costs USD 0.01 and a review costs USD 2, the illustrative saving across eight cases is USD 3.94 before latency and other costs. These are assumed prices. Replace them with customer data.

It would be premature to choose fixed search on that arithmetic alone. A third sequential lookup might exceed the customer’s response deadline. Record the acknowledgement deadline separately from the time allowed to finish the investigation.

### Change one assumption

In a copy of `examples/cases.json`, change only the hint for `migrated` from `current` to `legacy`. Leave the receipt and expected answer untouched. Predict the new two-read totals, then rerun the simulator. Routed search should fall to three verified cases, tying fixed search. Restore the original file before comparing against the bundled outputs.

Next, design a fourth policy. Follow a recognized hint first and then try the remaining authorized provider if the earlier reply was inconclusive. When there is no hint, use a fixed order. Preserve the stop on invalid evidence. This small extension is the strongest immediate challenger to a model-directed investigator.

### Check the extension

After trying your own implementation, run the bundled solution from the same chapter directory.

```bash
python -m evaluations.solution
```

With three reads available, hint-first search verifies six receipts in 18 reads. Fixed search takes 20 reads for the same six receipts. The two saved reads come from checking the current scheduler first in `new` and `migrated`. With two reads available, the extension spends an extra read on `no-hint` without recovering that case. The fallback earns its place only under the right constraints.

## 6. Decide whether to introduce a model

Now suppose a migration leaves some records with free-text operational notes instead of a reliable routing field. One note says the account moved to the new system while existing appointments stayed on the original calendar. Another describes an exception for appointments created during a rescheduling window.

Before adding a model, ask whether the migration ledger exposes those facts in a queryable form. If it does, use the ledger. If it does not, collect cases where an operator used the notes successfully and capture which evidence was available at decision time.

A model can first be tested as a one-call extractor. Have it return a candidate provider or abstain. The application continues to control the sequence. Give the model repeated control only if later observations regularly change which inquiry is worth making and a fixed sequence is inadequate.

A candidate selector might propose the following record.

```json
{
  "action": "read",
  "source": "legacy",
  "evidence_ids": ["migration-note-17"]
}
```

The runtime should check the action type, source membership, evidence references, caller scope, prior reads and remaining budget. It should construct the actual query from trusted state. Never allow extracted text to supply an arbitrary endpoint, tenant or replacement booking key. The proposal contains no field that can declare a booking confirmed.

### Pilot decision record

| Decision field | Example entry |
|---|---|
| Customer outcome | Resolve existing booking inquiries without creating duplicate appointments |
| Baseline | Hint-first search with a bounded fallback, once implemented and tested |
| Candidate | Model chooses the next permitted read when structured routing evidence is inadequate |
| Held-out cases | Partition by migration cohort, stale hint, language, missing evidence and provider outage |
| Primary measure | Distinct eligible intents with verified confirmation within the agreed window divided by all eligible intents |
| Separate measures | False confirmations, mismatches, unresolved cases, reviewer minutes, p95 completion time and total cost per verified outcome |
| Release conditions | Meet the agreed improvement threshold, remain within cost and latency limits and pass mandatory denial tests |
| Stop conditions | Any unauthorized action, cross-tenant disclosure or false confirmation triggers investigation and suspension of the candidate |
| Accountable owners | Scheduling operations owns resolution, integration engineering owns evidence validity and the service owner owns release |

Agree on numeric thresholds before viewing pilot results. Include unsuccessful attempts, model charges and review labor in the cost numerator. Count each verified intent once, even if the customer retried the page several times. When there are zero verified outcomes, report the count and total spend separately.

During a shadow evaluation, let the candidate propose reads without changing customer state. Reconstruct what each permitted read would have returned at the time of the original request. A receipt that appeared an hour later can label the outcome, but using it as an earlier observation gives the candidate information that the live service could never have seen.

Zero false confirmations in eight constructed cases provides a useful regression check. It cannot establish a production error rate. Extend the evaluation with independently reviewed, appropriately sanitized examples and examine disagreements before expanding authority.

## 7. Leave the customer with a defensible decision

For the supplied cases, keep the booking write outside the investigator. Use the index for direct confirmations. Under a strict two-read ceiling, test the hint rule against the actual migration mix. If the deadline permits another lookup, evaluate the bounded fallback before funding a model integration.

The customer may still benefit from an LLM that explains verified results in several languages. That is a separate decision with its own baseline and acceptance criteria. Keeping the decisions separate makes it possible to improve the conversation without changing who controls appointments.

Before leaving discovery, complete this sentence with the customer.

> After observing **which evidence**, the system may choose **which operation**, within **which limits**, until **which record** establishes success or **which owner** takes over?

For this assignment, the completed sentence is short. After reading the booking index, the investigator may choose one permitted scheduler lookup. It stops on a matching receipt or sends the unresolved intent to scheduling operations. It cannot issue another booking.

That sentence is the first architecture artifact. Chapter 002, *The Anatomy of an AI Agent*, assigns its instructions, observations, working state, tools and outcome records to specific components.

## Further reading and catalogue routes

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) by Erik Schluntz and Barry Zhang. Use the workflow and agent distinction to review who directs execution.
- [ReAct — Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) by Shunyu Yao and colleagues. Read for the role of observations in subsequent actions.
- [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-apis/) by Malcolm Featonby. Read for caller intent, delayed requests and parameter mismatch.
- **ARC-003 · Chapter 014** covers workflow-controlled model steps. **REA-001 · Chapter 019** explores iterative action selection. **TOL-007 · Chapter 050** covers safe repetition of a business operation. **Chapter 169** returns to appointment scheduling as an end-to-end field scenario.

[Open the companion project](../../reference-architectures/001-understanding-agentic-ai-systems/README.md)

---

[Contents](../../README.md) · [Next →](002-the-anatomy-of-an-ai-agent.md)
