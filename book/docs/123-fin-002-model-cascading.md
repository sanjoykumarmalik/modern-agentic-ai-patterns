---
id: fin-002-model-cascading
title: "FIN-002 · Model Cascading"
sidebar_label: "123 · Model Cascading"
sidebar_position: 123
description: "Escalate a failed quality check to a more capable eligible model."
---

# Chapter 123 · FIN-002 · Model Cascading

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-002 |
| Name | Model Cascading |
| Alternative names | Inference cascade, staged model escalation |
| Primary type | E · Research-derived structure |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Selective computation and quality gating |
| Technical lineage | Cost-sensitive model cascades and FrugalGPT |
| Maturity | Emerging |
| Implementation complexity | Medium for two models with a deterministic acceptance test |
| Architecture layer | Model gateway and evaluation boundary |
| Supported autonomy | A0 extraction or A1 proposal here, downstream effects separately authorized |
| Typical latency impact | Lower on early exits, higher on escalations versus one strong call |
| Typical cost impact | Conditional on escalation rate and validation expense |

**Start with the misses.** Select ten outputs a reviewer rejected from the cheaper model. Which of those errors could the application have recognized before the reviewer saw them? The answer is as important as the price gap between models.

## 2. Intent (The "Why")

Run a lower-cost model first, inspect its answer and spend more only on an eligible request that fails the acceptance test. Stop after a bounded sequence and withhold any answer that still fails.

The first answer reveals information unavailable to a pre-inference router. A proposed payment term can be compared with the actual clause. A plausible but unsupported term is a reason to try again. A supported but incomplete interpretation can still pass a weak test.

## 3. Motivation & Use Cases (The "When")

A procurement operations team extracts payment terms from supplier amendments. The first model sometimes reports the default term from the cover sheet even when the amendment replaces it.

### Real-World Scenario

Analysts highlight a controlling clause and enter a proposal into a review form. The pilot receives this authorized excerpt and asks for one supported term. The existing large model handles every request. The team wants cheaper drafts without giving up evidence checks.

Suppose the operative excerpt says `net 30`. A small model proposes `net 60`. An evidence check can detect the mismatch before presentation. On a different document the excerpt contains two alternatives. Literal matching can accept one while ignoring the condition that determines which applies. Keep that case in the release suite even if most documents contain a single term.

### When to Use

Use a cascade when first-stage failures are observable, a second model demonstrably repairs enough of those failures and the remaining deadline permits a serial call. Ensure staff can handle cases that neither model resolves.

### When Not to Use

Avoid cascading when errors are hard to detect, the second model repeats the first model's mistakes or a strict latency objective cannot accommodate a second generation. A second model must never receive material outside its approved scope.

### Preconditions and Dependencies

Collect labeled excerpts with conflicting, missing and conditional terms. Establish a quality test independent of the proposing model. Obtain model eligibility per data class, estimated charges, token limits and a review path. Retain the original source so the second stage can work without the first answer.

### Simpler Alternatives

For the companion's tiny vocabulary and normalized inputs, a deterministic parser is the best production choice. The fixture isolates escalation mechanics. Compare a parser, one small call and one larger call on real authorized excerpts before adopting a cascade for varied language.

## 4. Structure & Participants (The "Who/What")

The gateway controls conditional execution. The verifier controls acceptance. A stronger model receives the original evidence only when the second call is justified.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Intake | Bind allowed excerpt | Source and class | Frozen request | Source revision | Hold incomplete case |
| First model | Propose a term | Approved excerpt | Candidate | Attempt receipt | Quality failure or outage |
| Verifier | Check support | Candidate and excerpt | Pass or reason | Rule version | False acceptance |
| Budget gate | Authorize next attempt | Remaining resources | Permit or hold | Reservation | Unnecessary spend |
| Second model | Re-extract independently | Original excerpt | Replacement | Attempt receipt | Review if unsupported |
| Analyst | Resolve ambiguity | Evidence and outcome | Adjudication | Final decision | Queue backlog |

```mermaid
flowchart TD
  A["Approved clause"] --> B{"First call feasible?"}
  B -->|No| H["Hold for review"]
  B -->|Yes| C["Compact model"]
  C -->|Unavailable| U["Dependency handling"]
  C -->|Candidate| D{"Evidence test"}
  D -->|Pass| P["Draft for analyst"]
  D -->|Fail| E{"Eligible and within budget?"}
  E -->|No| H
  E -->|Yes| F["Wide model with original clause"]
  F --> G{"Repeat evidence test"}
  G -->|Pass| P
  G -->|Fail or absent| H
  P --> I["Adjudicated sample"]
  I -->|Reviewed test revision| D
```

Both evidence checks use the same rule revision within a request. The feedback arrow applies to later releases of the verifier. The outage branch is separate because a failed transport delivers no candidate to evaluate.

## 5. Collaboration & Execution Flow (The "How")

Replay the second record with a ten-unit allowance and 1,100 ms of available model time. The offline exercise substitutes recorded responses for endpoint calls.

### Successful Execution

1. A buyer selects a permitted amendment excerpt.
2. The harness verifies the source revision and first-stage access.
3. It freezes the controlling text `net 30`.
4. It reserves two units and 300 ms for the compact model.
5. The first proposal is `net 60`.
6. The verifier finds no matching term in the excerpt.
7. The gateway records the failed check and the two spent units.
8. It verifies permission for the second model and checks the remaining eight units and 800 ms.
9. The second model receives the original text and proposes `net 30`.
10. The same validator accepts the replacement without relying on model reputation.
11. The harness closes the sequence after two calls.
12. The form shows the proposed term for analyst confirmation. No supplier record changes.

### Failure and Recovery Path

In the third fixture, the second candidate is `net 90`. It also fails. Both calls count toward spend and the output contains no term. In the fourth, the second destination is forbidden. Even a simulated correct answer has no influence because the gate declines that call.

A missing first response returns `unavailable`. Route dependency failures through a separately budgeted recovery policy. Repeatedly classifying outages as quality failures distorts the measured escalation rate and can overload the larger endpoint.

### Termination Conditions

At most two calls, with one evidence check per returned candidate. Early acceptance, failed authorization, absent evidence, cancellation, exhausted tokens, insufficient time or insufficient funds terminate the run. A second rejection is terminal. The supervisor owns wall-clock cancellation and a queue deadline for unresolved reviews. No answer can request another stage.

## 6. Implementation & Prompt Mechanics

Implement the cascade as a short state machine whose decision is reproducible from the input revision, candidate results, validator revision and remaining budget.

### Implementation Strategy

First measure conditional repair. Of the cases rejected by the first validator, how many does the second model actually solve according to independent review? Evaluate both stages on the same frozen evidence. A high overall score for the second model may conceal poor performance on this particular subset.

Separate structural support from business sufficiency. In the exercise, the clause is a list of normalized alternatives separated by ` or `. Membership is easy to test. The business rule requires referral for unresolved alternatives. Deliberately retaining that mismatch makes false acceptance observable. A deployable validator must divert ambiguous clauses before accepting a term.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Attempt:
    stage: int
    source_revision: str
    model_revision: str
    check_revision: str
    verdict: str
    charged_units: int
    elapsed_ms: int
```

Persist aggregate usage across stages. Keep the candidate text restricted to the review workflow. When resuming after a process interruption, consult the attempt receipt before issuing another billable call.

### Input and Output Contracts

The offline row contains the normalized clause, first candidate, second candidate, second-stage permission, total cost allowance and available model time. The last four fields are simulation inputs supplied by the harness, never user assertions.

```json
["net 30","net 60","net 30",true,10,1100]
```

```json
{"route":"second","calls":2,"units":10,"answer":"net 30"}
```

Only the three configured term strings can pass. Reject missing or blank source text before spending. Integer budgets cannot be negative. The second-stage permission requires a literal Boolean true. Treat an absent second candidate after escalation as an unresolved review. The fixed fixture reader assumes six positions per row.

### Prompt Design

Use the same evidence scope for both models. Keep the first proposal out of the second prompt to reduce anchoring.

```text
System: Extract one payment term from the supplied controlling clause.
Use only these labels: net 30, net 60, net 90, REVIEW.
Return REVIEW for missing, conditional, conflicting or multiple terms.
Never supply a default from another agreement. Return the label alone.
Task: Read this excerpt and select the supported label.
Controlling clause: {{approved_excerpt}}
```

The closed vocabulary supports deterministic parsing. The review instruction makes uncertainty expressible. The runnable lab uses frozen candidates, including an example where the instruction would have been ignored. In a live workflow map an explicit ambiguity signal directly to review when no model can resolve the missing condition.

### Control Logic

```pseudocode
reserve first call and collect candidate
if unavailable then end with dependency status
if supported and business-complete then return proposal
if ambiguity requires human facts then hold
if second call forbidden or unaffordable then hold
invoke second model on original source
apply the same acceptance rules
return verified proposal or withhold
```

This production sequence includes a business-completeness check beyond the literal teaching implementation. Log which check stopped the run.

### Reference Implementation

The reference intentionally demonstrates the weaker support test. Compare its last result with the buyer's rule before adapting it.

```python
def cascade(row,cfg):
    clause,first,second,allowed,units,ms=row
    def result(route,calls,answer=None):
        cost=sum([cfg["first"],cfg["second"]][:calls])
        return dict(route=route,calls=calls,units=cost,answer=answer)
    if type(clause) is not str or not clause.strip():
        return result("review",0)
    if any(type(v) is not int or v<0 for v in [ms,units]):
        return result("invalid",0)
    if units<cfg["first"] or ms<cfg["first_ms"]:
        return result("budget",0)
    def valid(x):
        return x in ("net 30","net 60","net 90") and x in clause.split(" or ")
    if first is None:
        return result("unavailable",1)
    if valid(first):
        return result("first",1,first)
    if allowed is not True:
        return result("restricted",1)
    if units-cfg["first"]<cfg["second"] or ms-cfg["first_ms"]<cfg["second_ms"]:
        return result("budget",1)
    if valid(second):
        return result("second",2,second)
    return result("review",2)
```

To harden the normalized exercise, insert a check for more than one alternative before the first call and return review with zero calls. Update the last expected result and the aggregate test. Real clauses require a source-specific ambiguity detector or human interpretation.

### Tool and Integration Contracts

Provide `generate(stage, source_ref, allowance)` and `verify(candidate, source_ref, revision)` as separate interfaces. The gateway resolves endpoint credentials and verifies data eligibility again before each transmission. Apply stage-specific deadlines within one parent deadline. Use an attempt identifier made from run ID and stage for reconciliation. Confirm actual provider billing behavior before treating a replay as free.

The lab uses constant durations. In service, deduct elapsed wall time, validation time and reserved delivery time before admitting the second stage. Enforce output caps and settle measured tokens after completion.

### Production Controls

Freeze the validator revision for the entire run. Alert on rising escalations, false early exits, second-stage saturation and drifting task mix. Sample accepted first answers for independent review. A queue containing only rejected answers cannot reveal false passes.

On degradation, restore the qualified single-model route where permitted. If the verifier itself fails, hold affected proposals. Bound concurrent second calls to preserve capacity for work that requires the stronger model from the outset.

### Testing and Evaluation

The replay includes an exact budget boundary, a one-millisecond shortfall, a prohibited destination, a missing first response and a clause with two possible terms. The 128-case grid exercises permission, quality and both budgets. Verify that every rejected final result withholds the answer.

For the nine cases, the weak validator accepts three proposals. The final one requires review under the stated buyer rule. Report two correct proposals and one false acceptance, despite passing software tests. The example intentionally fails a production requirement of zero accepted ambiguous cases. Compare repaired policies on a held-out set using correct coverage, false passes, marginal repairs and total spend.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-002-model-cascading
python3 main.py
sh verify.sh
```

The nine rows consume ten simulated calls and 32 units. Inspect the last `first` result. The companion also implements the corrected normalized rule in `strict`. Run `python3 -m unittest test_main.Checks.test_repaired` to verify nine calls and 30 units. Keep the original fixtures as evidence of the earlier failure.

## 7. Trade-offs & Consequences

The verifier controls both the quality of early exits and the cost of escalation. Evaluate its mistakes separately from generator mistakes.

### Advantages

Easy cases can exit quickly. Expensive calls concentrate on observed failures. A clear acceptance contract gives teams a direct way to study which cases the second model repairs.

### Disadvantages

Sequential generation increases tail latency. The first model consumes budget even on requests destined to escalate. A weak validator permits correlated failures, while a strict one may reject useful answers and inflate review effort.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| False early exit | Literal match ignores condition | Wrong term passes | Incorrect proposal | Adjudicate accepted sample | Require unique applicable term | Review affected drafts |
| Excess escalation | Parser rejects formatting | Larger model traffic rises | Higher charge | Reason-code distribution | Normalize approved forms | Restore tested rule |
| Repeated error | Second sees first answer | Same unsupported term | Wasted spend | Paired error review | Use original evidence | Refer to analyst |
| Budget overrun | Stage timers reset | Late replies | Missed target | Parent deadline trace | Reserve remaining time | Hold second stage |

### Cost and Performance Implications

Let the first call cost two units and the second eight. With escalation fraction `p` among admitted first calls and negligible verification expense, average generation spend is `2 + 8p`. It beats eight units for a fixed wide call only below 75 percent escalation. With one unit of extra validation overhead per admitted case, the threshold falls to 62.5 percent.

At 25 percent escalation, assumed mean generation time is 300 plus one quarter of 800, or 500 ms. Escalated requests still take 1,100 ms. Measure percentiles separately. In the fixture, 32 units divided by two correct proposals gives 16 units each before review. This deliberately difficult sample cannot predict customer savings.

### Security and Governance Implications

Approval of a first model never implies approval of a second destination. Apply the same data restrictions to graders and stored examples. Keep commercial terms out of general telemetry. The accepted term remains a proposal until the buyer confirms it under the relevant business workflow.

### Production Readiness Checklist

- [ ] Measure errors among early exits and conditional repair among escalations.
- [ ] Enforce the ambiguity rule before deployment.
- [ ] Test denied destinations and exact budget boundaries.
- [ ] Account for both attempts and all review time.
- [ ] Rehearse a verified single-stage fallback.

### Architectural Verdict

Adopt a cascade when the first answer supplies a reliable signal and a second model repairs enough detected failures to justify serial work. Keep this example's literal verifier in the lab until the ambiguity defect is addressed.

## 8. Related Patterns

Cascading changes the generator after observing an answer. Related patterns change other parts of the decision.

### Complementary Patterns

EVA-003 in Chapter 096 enforces deterministic checks. EVA-004 in Chapter 097 can route based on calibrated residual error. REL-007 in Chapter 109 bounds the combined execution.

### Alternative Patterns

FIN-001 in Chapter 122 chooses before inference. EVA-005 in Chapter 098 independently checks a candidate without necessarily producing a replacement. Choose based on whether selection, verification or repair is needed.

### Conflicting Patterns

Nested retries under REL-001 in Chapter 103 can multiply the apparent two-call limit. Charge every physical invocation to the same parent budget. Never let an optimizer restart the cascade after terminal review.

### Pattern Variants

A fixed cascade uses a predetermined sequence. A conditional cascade chooses the next eligible specialist by failure type. A confidence cascade escalates below a calibrated threshold and needs periodic review of early exits.

### Pattern Composition Example

For procurement intake, filter unsupported data destinations, extract a term, check uniqueness and escalate only repairable mismatches. Send conditional clauses to the buyer. Join accepted proposals to later corrections under EVA-009 in Chapter 102 to estimate the true cost of missed conditions.

### Further Reading

- [Chen, Zaharia and Zou, FrugalGPT](https://arxiv.org/abs/2305.05176) explores reducing language-model costs through strategies including model cascades.
- [Ong et al., RouteLLM](https://arxiv.org/abs/2406.18665) provides a useful comparison with selection before generation. The fixture prices and acceptance rule are illustrative.

[Open the companion project](../../patterns/fin-002-model-cascading/README.md)

---

[← Previous](122-fin-001-model-routing.md) · [Contents](../../README.md) · [Next →](124-fin-003-semantic-caching.md)
