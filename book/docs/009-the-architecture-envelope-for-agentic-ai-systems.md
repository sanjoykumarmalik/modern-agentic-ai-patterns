---
id: the-architecture-envelope-for-agentic-ai-systems
title: "The Architecture Envelope for Agentic AI Systems"
sidebar_label: "009 · The Architecture Envelope for Agentic AI Systems"
sidebar_position: 9
description: "Write measurable constraints, evidence and exception owners. Reject a design that satisfies the average but violates a hard limit."
---

# Chapter 009 · The Architecture Envelope for Agentic AI Systems

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

The pilot dashboard is green. Average model use is 3.1 calls per run against a limit of four. Average reserved inference spend is USD 0.041 against a ceiling of USD 0.05. The 95th percentile acknowledgement time is 1.9 seconds against a two-second target.

The runtime owner refuses release. One investigation made five calls and reserved six cents.

Both reports describe the same twenty runs. The disagreement comes from a missing phrase in the dashboard specification. The customer approved four model calls **per run**, including retries and resumptions. The chart reported the average across runs. The team measured the wrong property accurately.

An Architecture Envelope makes the property, its scope and the evidence required to establish it explicit before a design is accepted.

## 1. Define the envelope

The **Architecture Envelope** is the explicit set of business, technical, operational, security, regulatory and economic constraints within which an acceptable solution must operate.

This handbook uses the term as an author-defined architecture decision aid. The customer supplies the actual constraints. A diagram, a cloud service or a maturity score cannot determine them on the customer's behalf.

A useful envelope answers four questions about a particular solution in a particular environment.

1. Which actions may the system perform, for whom and under what circumstances?
2. Which limits must remain true during ordinary operation, failure and recovery?
3. What evidence establishes that the design stays inside those limits?
4. Who acts when evidence is missing, a condition changes or a limit is crossed?

A team can use this definition during discovery even when the implementation is undecided. “Only the assigned case team may view these records” is meaningful before selecting an identity provider. “Use the approved gateway” is a separate implementation constraint if the customer actually requires that gateway. Preserve the distinction so that changing a component does not accidentally remove the property it was meant to protect.

### Where the envelope ends

The envelope describes what must be true. A reference architecture proposes how responsibilities might be organized. An architecture decision record explains why a particular option was chosen. An acceptance test supplies evidence under stated conditions.

For example, the customer requires the original booking intent to survive a retry. The design uses a receiver that recognizes the intent. The decision record explains why a process-local cache cannot support recovery after worker loss. The test drops the first response and checks the provider's ledger for duplicate effects.

All four artifacts refer to the same business concern. Each answers a different question.

## 2. Convert a conversation into a testable constraint

During a workshop, a stakeholder says “The agent must never spend too much.” Resist the temptation to enter a token limit immediately. Ask what the stakeholder would consider a breach.

The finance lead might mean monthly spend by tenant. The product owner might mean cost per successfully resolved case. The runtime engineer might mean maximum exposure from one looping investigation. All three can be valid. They need different counters and different responses.

| Statement | Unit | Enforcement or review point | Response |
|---|---|---|---|
| Reserve at most USD 0.05 for inference | One run across all workers | Before each model dispatch | Reject a reservation that would cross the limit |
| Keep cost per verified outcome within target | A defined cohort of distinct intents | After outcomes and costs are joined | Reconsider routing and unresolved work |
| Stay within the tenant's spending allocation | Tenant and accounting period | Allocation service and financial reconciliation | Restrict optional work or seek an authorized change |

A monthly dashboard cannot stop the next model call in time. A local call limit cannot tell finance whether human review made the service uneconomic. Record each agreement independently.

### Use a sentence with a measurable subject

Try this format for an individual constraint.

> For **which operation**, within **which scope and time window**, **what property** must hold, **who enforces it**, **what evidence demonstrates it**, and **what happens if it fails**?

For the appointment example, the result might read as follows.

> Before each inference dispatch, the runtime must reserve the maximum permitted charge for that call against the original run. The total approved reservations for that run must remain at or below USD 0.05 across retries and worker changes. If sufficient allowance is unavailable, stop optional inference and preserve the unresolved case for review.

A cost reservation needs a credible upper bound. If the team cannot bound input, output, retries or the applicable price, it cannot claim to enforce a hard monetary ceiling using an average forecast. Limit the operation, use a provider control with the required semantics or leave the claim unresolved.

## 3. Build the scheduling envelope

The following entries are illustrative agreements for a pilot. They are deliberately specific enough to challenge with a counterexample.

| ID | Constraint | Owner | Evidence |
|---|---|---|---|
| B1 | At most one committed booking per original intent | Integration lead | Reconcile provider records after a lost reply |
| A1 | An approval cannot authorize a different slot | Product owner | Change the proposed slot during a pause |
| S1 | A request may retrieve only permitted tenant records | Platform owner | Attempt a scoped lookup with a mismatched tenant |
| D1 | Trace exports contain only approved fields | Data steward | Compare exported records with the field inventory |
| L1 | At least 95 percent of acknowledgements meet the two-second objective under the agreed test definition | Operations owner | Inspect the declared latency cohort |
| C1 | A run may dispatch at most four model calls | Runtime owner | Count physical attempts across workers |
| C2 | Reserved inference may not exceed USD 0.05 per run | Runtime owner | Reconcile the reservation history |

The downloadable worksheet adds enforcement locations, failure responses and review triggers. A customer engagement should also identify the actual accountable role holder, evidence location, decision date and applicable environment.

### Make the scope visible

An approval for a sandbox containing synthetic records says little about production access. A regional deployment may have different processing destinations, customer contracts or support arrangements. Give each envelope a version and a scope that specifies the workload, environment, data classes, tenant group and permitted operations.

Avoid copying an entire policy manual into the envelope. Record the applicable decision, the authoritative policy reference and the person responsible for interpreting it. If a requirement depends on a customer-specific regulatory or contractual interpretation, have the appropriate customer authority establish that interpretation. An engineer should record uncertainty instead of inventing a universal retention period.

### Distinguish hard limits from service objectives

C1 applies to every run. One five-call run violates it. L1 applies to a distribution. A single slow acknowledgement need not violate the declared percentile objective. It can still warrant investigation, particularly if the same customer group experiences most of the slow responses.

An operational objective also needs a response to sustained breach. A team may delay rollout, reduce concurrency or change the acknowledgement path. The correct response differs from rejecting an individual action that lacks permission.

## 4. Trace a constraint through the architecture

```mermaid
flowchart TD
  B["Business owner states limit"] --> E["Versioned constraint"]
  E --> D["Design assigns enforcement"]
  D --> T["Test normal and failure paths"]
  T --> V{"Evidence sufficient?"}
  V -->|No| H["Hold affected capability"]
  V -->|Yes| R["Release within scope"]
  R --> M["Monitor actual behavior"]
  M --> C{"Assumption changed?"}
  C -->|Yes| E
  C -->|No| M
```

The loop matters because a valid design can become invalid without a code change. A provider changes prices, a service account gains additional permissions or a team adds retries through configuration. The evidence supporting an earlier decision may no longer describe the running service.

For C1, start at the physical invocation. Identify every path from the harness to the model provider. Include fallbacks, background evaluation, repair prompts and speculative branches. Decide which calls belong to this run and which belong to a separately governed evaluation workload. Record that allocation rule before counting.

For C2, identify when a reservation is charged, whether unused amounts may be released and how an ambiguous timeout is handled. A team may use a cumulative reserved ceiling or a settled-plus-outstanding ceiling. They behave differently when actual usage is lower than the reservation. The chapter's fixture uses cumulative reservations and gives no credit for unused amounts.

## 5. Test the dashboard claim

Start at the repository root. Open `examples/envelope.csv` for a reusable workshop worksheet and `examples/runs.csv` for the synthetic cohort.

```bash
cd reference-architectures/009-the-architecture-envelope-for-agentic-ai-systems
python src/check.py
python -m unittest discover -s tests -v
```

The checker implements fixed tests for the example. Editing a sentence in the workshop CSV does not reconfigure the program. An engineer must translate an approved change into a corresponding test and verify the mapping.

### Reproduce the arithmetic

Nineteen runs make three calls each and reserve four cents each. The twentieth makes five calls and reserves six cents.

| Measurement | Calculation | Interpretation |
|---|---|---|
| Average calls | 62 divided by 20 equals 3.1 | Useful for planning capacity |
| Maximum calls | 5 | Violates the per-run limit of 4 |
| Average reserved spend | USD 0.82 divided by 20 equals USD 0.041 | Useful for forecasting this illustrative mix |
| Maximum reserved spend | USD 0.06 | Violates the per-run limit of USD 0.05 |

The input stores cost as integer thousandths of a US cent. One dollar equals 100,000 of these units. The ceiling is 5,000 units. Integer comparison makes the boundary explicit and avoids relying on a rounded display value.

For latency, eighteen acknowledgements take 1,000 milliseconds, one takes 1,900 and one takes 3,100. The fixture uses the nearest-rank convention. Multiply 20 by 0.95, round up and select the nineteenth value in ascending order. The result is 1,900 milliseconds. Agree on the percentile method before comparing dashboards that use different estimators.

The expected output is a failed gate.

```text
FAIL
R20: calls=5
R20: reserved=6000
```

A failed fixture is the intended result. A checker that passed this cohort would miss both per-run breaches.

### Exercise A · Repair the limits

In a copy of the run file, change R20 to four calls and 5,000 reserved units. Keep its slow acknowledgement. The checked conditions now pass. The twentieth customer still waited 3.1 seconds. Decide whether the business also requires an absolute maximum or a separate objective for a particular customer group.

### Exercise B · Remove evidence

After repairing R20, clear a reservation value in another row. The result becomes unknown. An empty field does not establish zero spend. If you restore the original failing R20 while leaving the missing value, the checker reports failure and retains the evidence gap.

The checker cannot infer that a whole run is missing from an otherwise valid CSV. Reconcile the export against an independent admission count and expected run identifiers. A complete set of fields on an incomplete population can produce an attractive but invalid report.

### Exercise C · Move the tail

Restore the original input and change the nineteenth acknowledgement to 2,001 milliseconds. The latency test now fails as well. The small sample makes the boundary easy to see. A real release test needs a representative workload, agreed concurrency, duration and coverage of slow dependencies.

The script trusts the supplied counters. Zero recorded cross-tenant incidents does not prove that the data source enforces isolation. Test the actual source policy. The script also cannot verify D1 because the run file contains no trace payloads. Keep that item open until the required export inspection is complete.

## 6. Handle exceptions without losing the original decision

A pilot sponsor asks to raise the inference allowance for a difficult migration cohort. The request may be reasonable. A durable exception should say precisely what changes.

| Field | Illustrative entry |
|---|---|
| Constraint | C2, cumulative reserved inference |
| Scope | Synthetic migration replay only |
| Current and proposed values | USD 0.05 to USD 0.08 per run |
| Purpose | Determine whether a second interpretation improves verified recovery |
| Unchanged conditions | Four calls, approved destinations and all data controls |
| Evidence | Paired results on the same cases, including total review cost |
| Expiry | End of the specified replay batch |
| Authority | Named budget owner and release owner |
| Reversion | Restore the prior limit and rerun the original boundary checks |

This is a proposal for a controlled experiment. It grants no production change. Where an external obligation cannot be waived by the project team, a sponsor's preference cannot override it.

If the team changes a limit because the first test failed, preserve the original result. Otherwise later readers cannot tell whether the implementation improved or the requirement changed.

## 7. Leave an envelope the next team can operate

At handover, select three constraints and ask the receiving team to locate the live enforcement point, reproduce a failure, identify the alert recipient and explain the recovery path. Choose at least one constraint that crosses organizational boundaries.

For the scheduling pilot, a productive combination is the duplicate-effect rule, the provider scope rule and the inference reservation ceiling. The first depends on an external contract, the second on identity and source enforcement, and the third on accurate accounting across workers.

The exercise will often reveal a difference between the documented owner and the team that can actually intervene. Resolve that difference while both teams are present.

Chapter 010 places these responsibilities in the Enterprise Agent Fleet Platform. The central architectural question becomes which constraints can be enforced once for many agents and which require knowledge of the local business operation.

## Further reading and catalogue routes

The Architecture Envelope and the identifiers in this chapter are editorial conventions for this handbook. Related implementation concerns appear in **ARC-007** for bounded autonomy, **SEC-001** for policy enforcement, **REL-007** for execution budgets and **FIN-008** for economic evaluation. Chapter 007 explains how to rank options that survive these mandatory checks.

[Open the companion project](../../reference-architectures/009-the-architecture-envelope-for-agentic-ai-systems/README.md)

---

[← Previous](008-pattern-composition-and-interaction.md) · [Contents](../../README.md) · [Next →](010-enterprise-agent-fleet-platform-reference-architecture.md)
