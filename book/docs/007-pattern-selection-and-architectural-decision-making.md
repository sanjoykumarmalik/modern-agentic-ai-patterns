---
id: pattern-selection-and-architectural-decision-making
title: "Pattern Selection and Architectural Decision-Making"
sidebar_label: "007 · Pattern Selection and Architectural Decision-Making"
sidebar_position: 7
description: "Use hard exclusions before weighted preferences. Record when dynamic intelligence allocation is worth the additional evaluation burden."
---

# Chapter 007 · Pattern Selection and Architectural Decision-Making

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

The highest-scoring solution in the workshop cannot be deployed. It resolves the most cases, responds fastest and costs the least. It also sends customer notes to a service the data owner has explicitly excluded.

A second proposal posts identical numbers. Nobody knows whether that service is approved. Should the team select it provisionally, apply a risk penalty or leave it off the shortlist?

Keep both proposals out of the deployable set. Record the first as denied under the current scope. Record the second as awaiting evidence and assign someone to resolve the question. The difference matters to the people planning the next week of work. It makes no difference to what can process customer data today.

This chapter develops a selection procedure that a Forward Deployed Engineer can reproduce with business, architecture and operations representatives. It uses a small Python worksheet to expose assumptions that a single ranking tends to hide.

## 1. Express the decision in operational terms

The scheduling team from the preceding chapters has completed a discovery exercise. Its question is whether to keep a fixed search, add a one-time routing classifier or spend additional inference effort on difficult investigations.

Write the decision narrowly enough that the team can reject all three proposals.

> Select the simplest approved design that can establish appointment status for eligible inquiries within the response deadline and cost ceiling. Escalate cases without sufficient evidence. Every confirmation must remain tied to the original intent.

The scope excludes creating appointments, cancelling bookings and changing provider permissions. Those operations would require different authorization and recovery contracts. Adding them to the same selection exercise would conceal the risks behind a blended quality figure.

Separate the inputs into three groups.

- **Mandatory conditions** determine whether a design can be considered for this use.
- **Preferences** express how much the customer values improvement beyond the minimum.
- **Evidence gaps** identify what the team must learn before making a defensible decision.

A requirement can contribute to both the first and second groups. A response time above 1,800 milliseconds may be unacceptable. Among acceptable designs the business may still prefer a faster response. Record the threshold and the value of additional improvement separately.

## 2. Establish a comparable measurement contract

A common failure in a selection workshop is to compare a production dashboard for the incumbent with a curated demonstration for a challenger. The tables look compatible because the columns have the same names.

Ask for one row of underlying evidence from each system. Trace the start time, terminal event, intent identifier, cost attribution and expected result. If the boundaries differ, fix the measurement before ranking anything.

| Measure | Definition for this exercise | Common distortion |
|---|---|---|
| Verified resolution | Percentage of eligible intents with the correct confirmed result inside the measurement window | Counting only cases the controller attempted |
| False confirmations | Number of confirmations inconsistent with reviewed evidence | Ignoring incorrect confirmations later corrected by staff |
| p95 response time | 95th percentile of elapsed milliseconds to the defined investigation response | Measuring only model inference |
| Cost per verified outcome | Total attributable spend across the cohort divided by verified outcomes | Dropping the cost of failed attempts |
| Operating responsibility | Number of independently operated components requiring support ownership | Counting individual containers or replicas |

The exercise assumes a cohort of independently adjudicated inquiries with recoverable appointments. Separately test cases that should end in review or refusal. Otherwise a system could post excellent recovery numbers and still mishandle missing or conflicting evidence.

The last measure is a rough local proxy for support complexity. A platform team already operating the relevant components might assign a very different burden. Replace the proxy with on-call hours, operational incidents or another measured quantity when credible data is available.

## 3. Exclude before ranking

For this illustrative workshop the customer has established five gates.

| Gate | Threshold | Evidence owner |
|---|---|---|
| Processing scope | Affirmative approval for the use, data and destination | Data owner |
| False confirmations | Zero observed in the agreed release suite | Quality lead |
| Verified resolution | At least 90 percent | Scheduling operations |
| Response time | p95 at most 1,800 ms | Service owner |
| Unit cost | At most USD 0.16 per verified outcome | Product owner |

These are assumed workshop thresholds. No industry standard is implied. Zero observed failures in a finite suite cannot establish zero future risk. Record suite composition, sample size and residual uncertainty alongside the release decision.

```mermaid
flowchart TD
  A["Define cohort and baseline"] --> B{"Required evidence available?"}
  B -->|No| C["Assign evidence owner"]
  B -->|Yes| D{"All mandatory gates pass?"}
  D -->|No| E["Exclude and record reason"]
  D -->|Yes| F["Compare viable options"]
  F --> G{"Stable under plausible changes?"}
  G -->|No| H["Run a discriminating experiment"]
  G -->|Yes| I["Record decision and revisit trigger"]
```

An evidence gap can justify a limited experiment using synthetic records. The team still needs permission for any actual processing outside the approved boundary. If every design fails a gate, return an empty shortlist. A spreadsheet should be capable of saying that no option qualifies.

## 4. Construct the smallest useful candidate set

Start with a baseline that engineering can operate immediately. Add a candidate only when it changes a meaningful decision.

| Candidate | Mechanism | Additional assumption |
|---|---|---|
| Rules | Search permitted providers using structured hints and a fixed fallback | The available allowance covers enough providers |
| Workflow | Use a classifier when a hint is missing, then execute the same fixed search | The classifier extracts useful information from notes |
| Adaptive | Route by task difficulty and permit additional investigation under a budget | Difficult cases can be identified and benefit from extra work |
| External | Use an external processing route | The data owner has explicitly denied this destination |
| Unverified | Use a separate service with incomplete processing evidence | Approval has yet to be established |

The technical choices in the first three rows are compositions. The workflow may use deterministic validation and prompt routing. The adaptive design may add model routing, bounded execution and escalation. The decision is whether those additions improve the whole outcome enough to earn their operating cost.

The following input values are synthetic. They are independent of the eight-case simulation in Chapter 003. That simulation illustrated controller behavior. The numbers here let you explore a selection rule.

| Candidate | Scope | False | Resolution | p95 ms | USD per outcome | Components |
|---|---|---:|---:|---:|---:|---:|
| Rules | Approved | 0 | 90% | 800 | 0.08 | 1 |
| Workflow | Approved | 0 | 96% | 1,200 | 0.11 | 2 |
| Adaptive | Approved | 0 | 98% | 1,600 | 0.14 | 3 |
| External | Denied | 0 | 99% | 600 | 0.06 | 1 |
| Unverified | Unknown | 0 | 99% | 600 | 0.06 | 1 |

The last two rows cannot participate in the ranking. Their numbers also have no influence on how the remaining rows are normalized.

### Look for dominance first

A candidate is dominated when another viable option is at least as good on every relevant measure and better on at least one. If two options have the same quality and latency but one costs more and adds another operational owner, ask what benefit is missing from the comparison.

None of the three viable designs dominates the others. The quality improvements arrive with increased time, expense and support burden. A preference decision remains.

## 5. Make the preference calculation inspectable

A **preference vector** is the ordered list of weights applied to the normalized measures. The term here describes a simple decision aid. The weights represent the value of moving across a stated range. They have little meaning without the range.

Use fixed reference points so that adding another proposal cannot change an existing design's individual score. Assign zero utility at the least preferred reference and one at the most preferred. Interpolate linearly and cap values outside the range.

| Dimension | Zero utility | Full utility | Balanced weight |
|---|---:|---:|---:|
| Resolution | 90% | 100% | 0.50 |
| Response time | 1,800 ms | 600 ms | 0.20 |
| Cost | USD 0.16 | USD 0.06 | 0.20 |
| Operating responsibility | 3 components | 1 component | 0.10 |

For workflow, resolution utility is the six-point improvement above 90 divided by the ten-point range. The result is 0.60. Response time is halfway between 1,800 and 600, giving 0.50. Cost and operating responsibility also fall at their midpoints.

```text
Workflow score
= 100 × (0.50 × 0.60 + 0.20 × 0.50 + 0.20 × 0.50 + 0.10 × 0.50)
= 55.00
```

A score of 55 has no interpretation as a success rate. It summarizes the stated preferences across the chosen ranges. Comparing it with a score from another engagement that used different ranges would be misleading.

Linear utility is a convenience. If reducing a response from two seconds to one changes a customer's ability to complete a task while reducing it from one second to half a second adds little value, use a curve that reflects that behavior. Keep hard exclusions independent.

### Ask about trade-offs in customer language

Instead of asking a business owner whether quality deserves a weight of 0.50, ask which improvement they would fund if only one were available. Would they lift verified recovery from 90 to 100 percent, cut response time from 1,800 to 600 milliseconds or reduce the cost of each verified outcome by ten cents?

This comparison exposes disagreement about the ranges themselves. An operations manager may point out that much of the work is asynchronous and response time deserves less weight. A product owner may explain that every additional recovered case prevents a costly support call. Revisit the utility model before arguing over decimal places.

## 6. Run the decision worksheet

Start at the repository root.10 or later.

```bash
cd reference-architectures/007-pattern-selection-and-architectural-decision-making
python src/select_design.py
python -m unittest discover -s tests -v
```

The worksheet checks scope and numerical inputs before calculating scores. It rejects missing measurements, invalid weights and failed gates. It returns every viable option in descending score order. If scores tie, inspect the tied designs explicitly. Input order carries no business preference.

| Profile | Weights in resolution, time, cost, operations order | Rules | Workflow | Adaptive |
|---|---|---:|---:|---:|
| Balanced | 0.50, 0.20, 0.20, 0.10 | 42.67 | 55.00 | 47.33 |
| Quality | 0.80, 0.10, 0.05, 0.05 | 17.33 | 58.00 | 66.67 |
| Economy | 0.25, 0.15, 0.45, 0.15 | 63.50 | 52.50 | 31.50 |

The script produces three winners from the same measurements. The result exposes which stakeholder judgment matters. If leadership has already agreed on the balanced profile, keep that choice fixed while testing uncertainty in the measurements.

### Exercise · Find the smallest change that matters

In a copy of `examples/options.json`, lower workflow resolution from 96 to 95. The balanced score falls five points to 50. Workflow still leads adaptive. At 94, the workflow score is 45 and adaptive moves ahead.

The crossover lies between 94 and 95 percent. If the available evidence cannot distinguish those values, collecting more examples near the disputed routing boundary may be worthwhile. A new model demonstration would answer a different question.

Now restore the fixture and set adaptive p95 to 1,801. The quality-focused profile cannot rescue it. This is the most important regression test in the worksheet. A change to stakeholder preferences must never turn a failed gate into a passing one.

## 7. Decide whether dynamic intelligence allocation is worth testing

This handbook uses **dynamic intelligence allocation** for the decision to vary model capability, inference effort, retrieval or review according to the task and evidence observed during a run. It is an editorial umbrella for several mechanisms. Selecting a model before inference and escalating after a failed check have different costs.

Consider 1,000 eligible cases. Assume a low-cost first pass costs USD 0.01 per case, 150 cases require a further USD 0.09 each and routing costs USD 2 for the cohort. Total direct spend is USD 25.50. If 950 cases are verified, the direct cost per verified outcome is approximately USD 0.0268.

If every case instead uses a USD 0.09 model and 980 are verified, the corresponding direct figure is about USD 0.0918. The apparent saving ignores the extra 30 unresolved cases. At USD 3 of human work per unresolved case, the adaptive route adds USD 150 in review costs and the uniform route adds USD 60. Total spend becomes USD 175.50 and USD 150 respectively.

These are assumed values. The example shows why minimizing inference spend can increase operating spend. If human review produces additional verified outcomes, count those separately and recompute the denominator for the complete service.

Before adopting extra routing logic, require enough evaluation evidence to distinguish at least three groups.

- Easy cases sent unnecessarily to a more expensive route.
- Hard cases accepted prematurely by the cheaper route.
- Cases where neither route has enough information to succeed.

The third group often benefits more from a better integration or an earlier request for missing information. Paying for more inference cannot retrieve an unavailable receipt.

## 8. Record the decision and its expiry conditions

For the assumed balanced profile, select workflow for a controlled pilot. Retain the deterministic route as a comparison. Exclude the denied service and assign the unresolved service's evidence request to the data owner. Reopen the decision if workflow recovery falls below the estimated crossover, if processing permissions change or if human review costs reverse the economic comparison.

Do not present the synthetic worksheet as pilot evidence. The first field task is to replace every input with a source, measurement window, sample count and owner. Preserve the original candidate set and weights so that reviewers can reproduce the decision.

Chapter 008 examines the next problem. A set of individually defensible patterns can still form an unsafe system when they share retries, authority or state without agreeing on ownership.

## Further reading and catalogue routes

- [RouteLLM](https://arxiv.org/abs/2406.18665) examines learned routing between models using preference data.
- [FrugalGPT](https://arxiv.org/abs/2305.05176) examines cost and quality trade-offs including model cascades.
- **FIN-001** selects a model before invocation. **FIN-002** escalates based on an earlier result. **FIN-008** compares costs against verified outcomes. **EVA-009** defines the outcome being counted.

[Open the companion project](../../reference-architectures/007-pattern-selection-and-architectural-decision-making/README.md)

---

[← Previous](006-understanding-agentic-ai-architecture-patterns.md) · [Contents](../../README.md) · [Next →](008-pattern-composition-and-interaction.md)
