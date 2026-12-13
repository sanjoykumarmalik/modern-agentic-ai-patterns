---
id: fin-001-model-routing
title: "FIN-001 · Model Routing"
sidebar_label: "122 · Model Routing"
sidebar_position: 122
description: "Select an eligible model before inference using task and service constraints."
---

# Chapter 122 · FIN-001 · Model Routing

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-001 |
| Name | Model Routing |
| Alternative names | Pre-inference model selection, learned routing |
| Primary type | E · Research-derived structure |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Constrained resource allocation and model selection |
| Technical lineage | Cost-sensitive classification and preference-based routing |
| Maturity | Emerging for learned selection, mature rule mechanisms |
| Implementation complexity | Medium with approved profiles and a gateway |
| Architecture layer | Model gateway before inference |
| Supported autonomy | A0–A3 within the authority of the calling operation |
| Typical latency impact | Conditional on router overhead and selected endpoint |
| Typical cost impact | Conditional on task mix, evaluation and hold rates |

**Five-minute decision.** Put two recent requests side by side. Would an engineer choose different models before seeing either answer? Write down the observable distinction. If no one can identify one, first benchmark a fixed endpoint.

## 2. Intent (The "Why")

Choose a permitted model before inference using request characteristics and evidence about each candidate. Spend less on work where a smaller model meets the service requirements while preserving access to stronger capabilities when needed.

A single prompt sent to a fixed endpoint cannot change where its payload has already gone. A router can enforce eligibility before transmission and rank the remaining options. Historical quality scores provide evidence about a cohort. They cannot guarantee that any particular answer is correct.

## 3. Motivation & Use Cases (The "When")

A procurement team uses the same large model to tag public supplier notices and compare internal contract amendments. Most notices contain a single obvious topic. A comparison may turn on a short exception clause.

### Real-World Scenario

The current gateway routes all work to a larger approved endpoint. Analysts want lower cost without losing differences between amendment versions. A smaller endpoint performs well enough on public tagging in an illustrative evaluation but lacks approval for internal text. Some public documents also exceed its context limit.

Run a paired pilot. Record which requests each policy can serve, what it spends and which outputs reviewers accept. Keep deferred cases in the report. Savings measured only on the easiest completed requests can conceal a growing review queue.

### When to Use

Use routing when tasks differ in known ways, models have distinct performance or permissions, and an approved signal is available before inference. A trusted workflow operation is often a better first feature than a second model asked to guess difficulty.

### When Not to Use

Avoid routing for a uniform workload already served well by one eligible model. Avoid a learned classifier when available preference labels reflect only one language, reviewer group or obsolete model revision. Keep a deterministic parser for notices with a reliable topic code.

### Preconditions and Dependencies

Obtain model and region approvals, context limits, representative evaluation data, current capacity estimates and a normalized cost unit. Assign the gateway responsibility for enforcing the decision. Separate the request's data classification from any classification proposed by its content.

### Simpler Alternatives

Use a fixed endpoint with admission checks. If that passes cost and quality targets, keep it. A static task-to-endpoint map is sufficient when each operation has exactly one approved destination.

## 4. Structure & Participants (The "Who/What")

The selection mechanism may be a rule table or a trained predictor. In either case, apply nonnegotiable restrictions before optimizing preferences.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Workflow | Identify operation | Authorized request | Task, scope and data class | Request record | Hold unknown operation |
| Profile registry | Publish evaluated options | Tests and deployment data | Versioned profiles | Registry revision | Stale quality estimate |
| Eligibility filter | Enforce constraints | Envelope and profiles | Candidate set | Policy revision | Empty set |
| Ranker | Choose feasible option | Candidates | Model and estimate | Selection rule | Unstable cost |
| Gateway | Reserve and invoke | Decision and payload | Answer or error | Usage receipt | Uncertain spend |
| Evaluator | Measure business result | Accepted outputs and reviews | Cohort findings | Evaluation history | Drift remains hidden |

```mermaid
flowchart TD
  A["Procurement workflow"] --> B["Trusted task and limits"]
  B --> C{"Eligible models?"}
  P["Approved profile registry"] --> C
  C -->|None| H["Hold for analyst"]
  C -->|Available| D["Rank by charge then time"]
  D --> E{"Reserve and recheck scope"}
  E -->|No| H
  E -->|Yes| F["One selected endpoint"]
  F --> G{"Validate response"}
  G -->|Rejected| H
  G -->|Accepted| I["Analyst workspace"]
  I --> J["Cohort evaluation"]
  H --> J
  J -->|Reviewed revision| P
```

Only the chosen endpoint receives the document. The feedback path changes future decisions after review. A failed answer terminates this route. Generating another answer under a quality escalation policy belongs to Chapter 123.

## 5. Collaboration & Execution Flow (The "How")

Consider the first two replay rows. Both documents have the same reserved context size. Only the operation changes.

### Successful Execution

1. The workflow admits a public notice for tagging.
2. It validates the source label and sets a quality floor of 90 points.
3. The adapter reserves 800 context tokens including the output allowance.
4. The request has 900 ms available for inference and ten cost units.
5. The registry supplies compact and wide profiles.
6. Both qualify for tagging with scores of 96 and 97.
7. The ranker selects compact at two units and an estimated 300 ms.
8. The gateway rechecks permission, reserves capacity and invokes only compact.
9. The validator checks that the returned label belongs to the approved taxonomy.
10. On rejection, the analyst receives a review task.
11. On success, the ledger settles actual usage and closes the routing decision.
12. For an otherwise identical comparison, compact scores 78. Wide scores 94 and wins at eight units.

### Failure and Recovery Path

Reduce the comparison allowance to 600 ms. Compact misses the quality floor and wide exceeds the service allowance. Return `hold` without sending the document. Report the constraint conflict to the workflow. The analyst may start a separate asynchronous request with a revised deadline if policy permits.

When the selected endpoint disappears after reservation, release unused capacity and reconcile billed usage. Do not silently send internal text to a public-only endpoint. Availability fallback requires a fresh eligibility check.

### Termination Conditions

One candidate scan and at most one generation per routing decision. Reject malformed requests before ranking. Stop on stale policy, empty candidate set, failed reservation, cancellation, expired deadline or invalid response. The gateway enforces output and spend caps. A model instruction cannot enlarge them.

## 6. Implementation & Prompt Mechanics

Build a transparent baseline before training a preference model. A deterministic router makes it possible to separate inadequate profiles from selection bugs.

### Implementation Strategy

Define the candidate set as the intersection of approved destinations, required capabilities, sufficient context, qualified task scores and available service budgets. Sort survivors by estimated charge, predicted duration and stable endpoint name. Ranking a forbidden destination with a penalty is unsafe because it might still win when every alternative receives a worse penalty.

For learned routing, gather paired answers under the same evidence, randomize presentation and collect reviewer preferences. Split evaluation by customer and time. Estimate the benefit of the stronger model using only features available before generation. Calibrate a threshold against the permitted spend and hold rate. Retain the same eligibility layer around the predictor.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class RoutingRequest:
    task: str
    tier: str
    total_tokens: int
    score_floor: int
    remaining_ms: int
    max_units: int
```

Keep the request ID, selected model revision, profile snapshot, decision timestamp and reason codes in a separate protected receipt. Profiles must expire after material changes to the prompt, model or task distribution. Recompute size using each candidate's own tokenizer in a live gateway.

### Input and Output Contracts

Rows use the six fields above in order. The lab assumes shared token counts, synthetic score points and constant per-request charges. Only the application may supply trusted limits.

```json
["compare","public",800,90,900,10]
```

```json
{"route":"wide","units":8,"ms":800}
```

Require positive context size, nonnegative integer allowances and a score floor from zero through 100. Unknown tiers or missing task measurements yield no eligible model. Reserve `hold` and `invalid` as control values outside the endpoint namespace. The successful result is an estimate, not a billing receipt.

### Prompt Design

The router needs no generation prompt. Use the same task instructions when comparing candidates to isolate the effect of model choice.

```text
System: Compare two approved procurement excerpts.
Report only changes supported by both supplied versions.
For each change give the old clause ID, new clause ID and changed term.
Return an empty changes list if no difference is supported.
If either version is incomplete, set review_required to true.
Task: Return a JSON object with changes and review_required.
Earlier excerpt: {{old_excerpt}}
Later excerpt: {{new_excerpt}}
```

Clause IDs allow source checks. The incomplete-input flag gives the analyst a route for uncertainty. Validate references and changed terms independently. The prompt never selects a destination or assigns a sensitivity class.

### Control Logic

```pseudocode
read trusted operation, data class and remaining envelope
load one approved profile snapshot
exclude unavailable, forbidden and unsupported endpoints
exclude candidates outside quality, capacity, time or spend limits
if empty then hold
select the minimum charge with deterministic tie breaks
reserve, revalidate and dispatch once
record actual usage and validated outcome
```

Use remaining time after context preparation. A latency estimate is a planning input. Enforce the real deadline separately.

### Reference Implementation

The executable selector uses integer units to avoid currency rounding at a threshold. It returns the route without making a model call.

```python
def route(row, profiles):
    if type(row) is not list or len(row)!=6:
        return {"route":"invalid"}
    task,tier,size,floor,ms,units=row
    if (any(type(x) is not str or not x for x in row[:2])
        or any(type(x) is not int or x<0 for x in row[2:])
        or not size or floor>100):
        return {"route":"invalid"}
    feasible=[]
    for name,p in profiles.items():
        score=p["scores"].get(task)
        if (tier in p["tiers"] and score is not None and score>=floor
            and size<=p["limit"] and p["ms"]<=ms and p["units"]<=units):
            feasible.append((p["units"],p["ms"],name))
    if not feasible:
        return {"route":"hold"}
    charge,delay,name=min(feasible)
    return {"route":name,"units":charge,"ms":delay}
```

The smallest tuple wins lexicographically. Missing scores never qualify even with a zero floor. In a large registry, pre-index approved candidates by operation and region, then apply request-specific limits to the smaller set.

### Tool and Integration Contracts

Expose `select(request, profile_revision)` to the gateway and `invoke(decision_ref, payload_ref)` only to the authorized executor. Bind the decision to the actual payload and expiration. Reject a changed classification, longer document or newly disabled endpoint. Prevent duplicate dispatch with a request-level reservation.

AWS teams can evaluate Amazon Bedrock intelligent prompt routing for supported choices within a model family. Verify all possible destinations against local requirements before delegating selection. The illustrative compact and wide profiles have no correspondence to vendor model names or current prices.

### Production Controls

Validate profile schemas on publication. Include supported tools, output modes, residency and data-handling restrictions. Hold when evidence expires. Route a small approved cohort through a candidate policy and compare outcome quality before increasing exposure. Roll back to a known qualified fixed route while preserving ordinary admission checks.

Monitor routing share, held requests, prediction errors, actual charge and outcome acceptance by task, language and document length. Do not include contract text in general metrics. Record whether a poor decision came from bad task classification, profile drift or endpoint failure.

### Testing and Evaluation

Use the companion's wide-only policy as a baseline. It admits four of eight requests at 32 units. Routing admits five at 28 units. Both include the same admission constraints. These are calculations over synthetic profiles, not measured response quality. The 64-case grid checks boundaries and combined constraints against an independently stated eligibility rule.

For a live pilot, compare on matched eligible requests and report additional coverage separately. Have reviewers mark missed changes, invented differences and correct tags. Require zero forbidden dispatches in the test suite and an agreed maximum loss in per-task acceptance. Measure confidence intervals before moving a small cohort into broad use.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-001-model-routing
python3 main.py
sh verify.sh
```

Expect compact, three wide selections, three holds and compact. Increase the last row's size by one token. The compact limit now fails and wide exceeds the budget. Restore the fixture after examining the changed result.

## 7. Trade-offs & Consequences

Selection adds a policy decision before generation. Its value depends on how often that decision changes a useful outcome.

### Advantages

Explicit constraints prevent price from overriding eligibility. A small task table is easy to audit. A calibrated predictor can exploit differences within a task once enough labeled data exists.

### Disadvantages

Profile maintenance can outweigh inference savings. Routing errors concentrate poor outcomes in particular cohorts. Evaluating only the selected model hides what the other model might have done. Additional inference for classification consumes scarce latency.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong tier | Untrusted label | Restricted text routed broadly | Disclosure | Destination audit | Server classification | Disable route and investigate |
| Outdated score | Model revision changed | More missed clauses | Analyst rework | Paired review | Expire profiles | Restore qualified version |
| Apparent savings | Hard cases held | Spend falls with coverage | Longer queues | Count all arrivals | Coverage floor | Adjust capacity |
| Deadline miss | Static delay estimate | More timeouts at peak | Missed service target | Compare predicted and actual times | Live headroom | Shift eligible work to review |

### Cost and Performance Implications

For the eight fixtures, routed charge per admitted request is 28 divided by five, or 5.6 units. Wide-only costs eight per admitted request. Across all arrivals, a routing overhead of half a unit per request consumes the entire four-unit gross saving. An existing rules table might cost much less. A separate classifier call could cost more.

If only three routed answers pass review and all four baseline answers pass, the routed generation cost per accepted result becomes 9.33 units versus eight. This hypothetical reversal is why outcome labels matter. For token billing, multiply actual input and output counts by the applicable rates and add router, retry and review costs.

### Security and Governance Implications

A routing classifier may itself receive confidential material. Prefer approved metadata features. Treat profile updates as changes to data destinations, require review and retain a record of the exact revision used. A qualified endpoint still has no authority to approve a procurement action.

### Production Readiness Checklist

- [ ] List all possible endpoints and their approved data classes.
- [ ] Replay boundary cases and a missing profile.
- [ ] Compare quality and coverage against a fixed eligible endpoint.
- [ ] Reconcile estimated and actual charges.
- [ ] Exercise rollback without relaxing permissions.

### Architectural Verdict

Use pre-inference routing when observable differences justify distinct model choices. Keep the simplest selector that meets measured quality, coverage, latency and cost requirements. Invest in learned selection only when it improves that baseline.

## 8. Related Patterns

The architectural distinction is when evidence becomes available for a decision.

### Complementary Patterns

CTX-002 in Chapter 035 selects instructions. FIN-001 selects a model. EVA-007 in Chapter 100 supplies ongoing quality evidence for revising profiles.

### Alternative Patterns

FIN-002 in Chapter 123 uses evidence from an actual answer to decide whether another attempt is worthwhile. Prefer it when difficulty is poorly predicted in advance and enough budget remains for escalation.

### Conflicting Patterns

REL-005 in Chapter 107 can undermine routing constraints if its backup destination bypasses eligibility. Independent routers at two layers also obscure which model actually received the request.

### Pattern Variants

Rule-based routing maps trusted attributes to feasible endpoints. Learned routing predicts comparative utility. A hybrid uses a hard eligibility filter and a learned ranker within the permitted set.

### Pattern Composition Example

Classify a supplier notice at intake, select a permitted model, validate its topic under EVA-003 in Chapter 096 and record business acceptance. Compare cost per successful outcome under FIN-008 in Chapter 129 before expanding the routing policy.

### Further Reading

- [Ong et al., RouteLLM](https://arxiv.org/abs/2406.18665) develops preference-based model routing. The rule-based exercise provides a separate baseline.
- [Amazon Bedrock, Intelligent prompt routing](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-routing.html) describes managed selection, supported choices and limitations.

[Open the companion project](../../patterns/fin-001-model-routing/README.md)

---

[← Previous](121-sec-009-emergency-stop.md) · [Contents](../../README.md) · [Next →](123-fin-002-model-cascading.md)
