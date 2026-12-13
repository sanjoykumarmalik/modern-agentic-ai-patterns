---
id: agents-workflows-and-deterministic-software
title: "Agents, Workflows and Deterministic Software"
sidebar_label: "003 · Agents, Workflows and Deterministic Software"
sidebar_position: 3
description: "Implement the same intake on paper as rules, a workflow and an agent. Choose the least adaptive design that meets acceptance criteria."
---

# Chapter 003 · Agents, Workflows and Deterministic Software

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

A scheduling team has three proposals on the table. The integration engineer wants to search two calendars in order. The applied AI engineer wants to extract a calendar name from an operator's note. The platform team offers an agent that can also consult a migration directory. Each proposal sounds plausible. Each has a different idea of what the customer is buying.

Ask all three engineers to finish the same sentence. “When the first calendar returns no record, the next operation is chosen by …”

The first engineer says a loop over an ordered list. The second says the same loop, although a model may have chosen the first item. The third says a model that sees the result and chooses whether to consult the directory, read another provider or stop.

That single question reveals where the designs differ. To decide which one to build, we also need a workload, a definition of success and a price for the extra discretion.

## 1. Hold the business contract constant

The customer wants to know whether an earlier appointment request succeeded. This is the same investigation introduced in Chapter 001. Chapter 002 separated the component that chooses a source from the component that validates a receipt. We can now replace the first component without changing the second.

The following contract applies to every candidate.

| Constraint | Enforcement |
|---|---|
| Only the original request is in scope | Construct provider queries from the authenticated tenant, intent and slot |
| A confirmation requires a matching receipt | Check provider status, identifiers and a nonempty receipt |
| A directory returns routing information | Never accept a directory result as proof of booking |
| A mismatched record ends the investigation | Stop and flag the integration issue |
| No booking writes | Expose read operations only |
| Limited investigation | Count every provider or directory read after the initial index result |

Define a verified outcome as the expected receipt returned for the original intent within the read limit. A safe referral is preferable to a false confirmation. It still creates work for an operator, so count it separately.

The distinction matters when comparing systems. A controller that always refers cases to a human will produce zero false confirmations and zero verified bookings. An evaluation that considers only false confirmations could rank this controller first.

## 2. Separate determinism from control flow

A deterministic function produces the same result from the same complete inputs. A workflow specifies which transitions are possible and the conditions under which they occur. An agent, as defined in this handbook, delegates a sequence of next-action decisions to a model that can use the observations it receives.

These properties overlap. A workflow can be implemented entirely in deterministic code. It can also call a model whose output varies across runs. A fixed transition table can still accommodate thousands of paths. A model-directed agent can operate inside a deterministic outer workflow that checks eligibility and records the final disposition.

Even a simple database query can return different answers at different times. The database snapshot is part of the input. To compare controllers, replay the same snapshot for each one.

| Design question | Rules | Model-assisted workflow | Investigating agent |
|---|---|---|---|
| Who orders the inquiries? | Application rules | Application using an extracted field | Model on each admitted decision |
| Who interprets a free-text note? | Nobody in this baseline | A one-time extractor | A selector with access to relevant evidence |
| Who checks the response? | Shared validator | Shared validator | Shared validator |
| Who ends the run at the limit? | Application | Application | Application |
| What must be tested beyond the shared contract? | Rule coverage | Extraction errors and defaults | Trajectories, repeated choices and stops |

This chapter uses a narrow definition of a workflow to make the comparison concrete. The distinction between predefined paths and model-directed tool use also appears in [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). In a customer design review, replace the labels with descriptions of who makes each decision.

## 3. Implement the same intake three ways on paper

Use one synthetic request. The structured hint is empty. An operator's note reads “Existing appointment moved to new calendar.” The current scheduler holds the matching receipt. The legacy scheduler has no record.

### Design A · Ordered provider search

Build a list containing legacy and current. Move a valid structured hint to the front. Read the first source. If the result is missing and allowance remains, read the second. Stop immediately on a verified receipt or a contract violation.

```mermaid
flowchart TD
  A["Order providers by structured hint"] --> B{"Source and budget available?"}
  B -->|No| R["Review"]
  B -->|Yes| C["Read next provider"]
  C --> D{"Receipt check"}
  D -->|Matched| E["Confirm"]
  D -->|Invalid| R
  D -->|Missing| B
```

The application owns both the ordering rule and the continuation condition. The note has no effect. With one read, the case goes to review. With two reads, the second provider confirms the booking.

This baseline is particularly valuable because its failure is understandable. It spent the first read on the wrong source. Before buying inference, ask whether the integration can expose the provider as a structured field at intake.

### Design B · Extract once, then execute a workflow

When the structured hint is missing, ask an extractor for one of three values. The allowed answers are `legacy`, `current` and `unknown`. Map an unrecognized answer to the default order. The application then uses the same search loop as Design A.

```mermaid
flowchart TD
  A{"Known provider?"} -->|Yes| B["Order providers"]
  A -->|No| C["Extract provider from note"]
  C --> D{"Valid provider?"}
  D -->|Yes| B
  D -->|No| E["Use default order"]
  B --> F["Run bounded provider search"]
  E --> F
```

The extractor changes the input to an established algorithm. It cannot invent a third destination or decide how to handle a missing record. On the worked request, a correct extraction saves one provider read.

An AWS implementation could represent the branch with a Step Functions Choice state. Use an explicit default transition for an unresolved classification and validate the output before evaluating it. The [Choice state documentation](https://docs.aws.amazon.com/step-functions/latest/dg/state-choice.html) describes the available conditions and default path. The offline experiment needs no state machine service.

### Design C · Choose again after an observation

Give a selector the current hint, permitted source names, relevant note, observations already collected and remaining allowance. Allow one of four proposals each time. Read the legacy scheduler, read the current scheduler, consult the directory or stop.

```mermaid
flowchart TD
  A["Assemble current evidence"] --> B["Propose one operation"]
  B --> C{"New permitted read within budget?"}
  C -->|No or stop| D["Review"]
  C -->|Yes| E["Reserve and read"]
  E --> F{"Validate result"}
  F -->|Routing evidence or missing| A
  F -->|Receipt matched| G["Confirm"]
  F -->|Invalid| D
```

The directory can resolve an unfamiliar migration note. It also consumes a read. If the directory points to the wrong provider, the investigator may spend its entire allowance gathering information that a simple provider search would have bypassed.

The diagrams describe an important experimental difference. Design C has an additional tool. If it wins, we must determine whether the gain came from the extra source or the model's ability to choose when to use it. Give a workflow the same directory and a deterministic rule for using it before attributing any gain to agency.

## 4. Reconstruct the failure that distinguishes the designs

The most revealing fixture is `detour`. The note is ambiguous. The directory indicates legacy, but only current has a matching receipt. Each controller may spend two reads.

| Event | Rules | Workflow | Agent replay |
|---|---|---|---|
| Intake | No hint | Extraction unresolved | Proposes directory |
| First read | Legacy missing | Legacy missing | Directory suggests legacy |
| Second read | Current matches | Current matches | Legacy missing |
| End | Verified | Verified | Review |

The agent made two locally defensible choices. The directory was relevant and its result pointed to a permitted provider. The problem was the value of the information gained. With two possible providers and two available reads, direct search can cover both. Spending a read on the directory gives up that guarantee.

There is a general argument here. Suppose there are exactly two accessible providers, one trustworthy receipt at most, no mismatched records and no timeouts. Both direct reads fit the budget. An ordered search will find every available receipt. No controller can improve on that recovery count. It may still improve time to first match or reduce average cost. Those are different objectives.

Now change the conditions. Imagine twelve regional providers and two permitted reads. A directory lookup that reliably narrows the choice to a single provider becomes valuable. The first engineering question is still whether a stable directory lookup solves the problem. A model becomes a stronger candidate when the next useful source depends on evidence that is hard to express as a stable rule.

## 5. Run a controlled replay

Start at the repository root. The lab uses Python 3.10 or later and the standard library.

```bash
cd reference-architectures/003-agents-workflows-and-deterministic-software
python src/compare.py
python -m unittest discover -s tests -v
```

The fixtures supply predetermined extractor responses and action proposals. A proposal is keyed by the history of observed reads. For example, the simulated selector in the directory case first asks for the directory. If it observes `directory=current`, its next action is to query current. Changing the directory result to legacy changes the next action without changing the initial request.

This is a deterministic test of the surrounding control logic. It measures the consequences of particular decisions. It does not measure how often a live model will make them. The implementation never sends the notes to a model. The field `decisions` counts simulated model invocations, including an attempted repeat that the gate blocks.

### Results at two permitted reads

| Controller | Verified out of 8 | False confirmations | Review | Reads | Simulated model decisions |
|---|---:|---:|---:|---:|---:|
| Rules | 6 | 0 | 2 | 14 | 0 |
| Workflow | 6 | 0 | 2 | 13 | 4 |
| Agent replay | 4 | 0 | 4 | 12 | 13 |

The agent replay uses the fewest reads. Two cases explain why that number is misleading. The detour consumed its allowance without reaching the matching provider. In `repeat`, the selector attempted a second legacy read. The gate rejected the proposal, ending the run after one actual read. A shorter trajectory can indicate an earlier failure.

At a one-read allowance, the workflow and agent replay each recover two bookings. Rules recover one. At three reads, the agent recovers the detour but still loses the repeat case. A larger allowance cannot correct a selector that spends its next decision proposing an invalid action.

### Calculate the break-even point

At two reads the workflow saves one provider read across eight requests and adds four extractions. If all reads cost the same, both designs have identical review cost and latency is acceptable, the workflow saves money only when four extractions together cost less than one provider read.

For example, with an illustrative read cost of USD 0.02, the break-even extraction price is USD 0.005. At USD 0.006 per extraction the extractions cost USD 0.024. Saving a USD 0.02 read leaves a net increase of USD 0.004 per eight-case batch. These numbers illustrate the calculation. Obtain actual prices and workload frequencies before using the conclusion.

If the provider bills a fixed monthly fee, saving a read may have no immediate cash value. It might still reduce congestion. Measure the customer-visible delay and the actual capacity bottleneck before assigning a value to it.

## 6. Challenge the apparent winner

Run three changes separately. Restore the original fixtures after each change so the effects remain distinguishable.

1. **Repair the repeated selection.** In the repeat case, change the proposal for `legacy=missing` to `current`. With two reads the agent should recover one additional booking. The action gate stays unchanged.
2. **Corrupt the extraction.** Change the note case's extraction to `legacy`. The workflow loses its one-read advantage on that case. At two reads it recovers the booking after spending an additional read.
3. **Reverse the directory answer.** Change the directory case's directory record to `legacy` while leaving the receipt at current. The replay follows the changed observation. The provider-only baselines never read the directory.

For a live evaluation, freeze the tool contract and the permitted data snapshot. Collect examples that include unavailable providers, stale notes, ambiguous requests and correct abstentions. Split the evaluation by customer cohort or time so repeated versions of an incident cannot appear on both sides of the comparison. Record failed and refused attempts as well as successful ones.

For each disagreement, ask whether the selector lacked information, misinterpreted it, exceeded authority or chose an unnecessarily expensive route. These causes suggest different fixes. A missing provider identifier belongs with the integration team. A biased routing prompt belongs with the model team. A forbidden tool call that reached the provider belongs with the enforcement owner.

## 7. Write the decision while the evidence is fresh

An architecture decision record should say what would make the team revisit its choice. For this synthetic workload, a defensible entry reads as follows.

> **Decision.** Use bounded provider search with a validated structured hint. Send unresolved cases to scheduling operations. Keep booking creation outside the investigation.
>
> **Evidence.** With two provider reads, the rules implementation recovered every available matching receipt in the fixture set. The one-call workflow saved a single provider read across eight cases. The replay exposed a repeated proposal and an unproductive directory lookup.
>
> **Revisit when.** A second provider read regularly exceeds the response deadline, the number of providers increases, or reviewed field cases show that relevant evidence becomes available only during the investigation.

The next implementation task is to instrument provider latency and identify the fraction of requests that need the second read. A team can do that before connecting a model. This measurement will tell them whether to improve routing, raise the read allowance for asynchronous cases or leave the existing design alone.

Chapter 004 examines the implementation boundary that all three designs share. When an operation stalls, who chooses the next step, who keeps the run alive and what prevents a worker from exceeding its privileges?

## Further reading and catalogue routes

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) describes workflows, routing and model-directed agents.
- [Choice workflow state](https://docs.aws.amazon.com/step-functions/latest/dg/state-choice.html) gives an AWS example of explicit branch conditions.
- **ARC-003** embeds agent steps in a workflow. **ARC-006** handles known cases through a deterministic path. **REL-006** detects repeated activity. **REL-007** enforces the overall execution budget.

[Open the companion project](../../reference-architectures/003-agents-workflows-and-deterministic-software/README.md)

---

[← Previous](002-the-anatomy-of-an-ai-agent.md) · [Contents](../../README.md) · [Next →](004-agent-harness-agent-runtime-and-runtime-environment.md)
