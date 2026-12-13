---
id: eva-004-confidence-based-routing
title: "EVA-004 · Confidence-Based Routing"
sidebar_label: "097 · Confidence-Based Routing"
sidebar_position: 97
description: "Use calibrated error estimates to choose acceptance or further review."
---

# Chapter 097 · EVA-004 · Confidence-Based Routing

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EVA-004 |
| Name | Confidence-Based Routing |
| Alternative names | Selective acceptance, reject-option routing |
| Primary type | D · Editorial synthesis |
| Category | Verification, Evaluation and Quality |
| Secondary classifications | Calibration, abstention and workload allocation |
| Technical lineage | Selective prediction and empirical risk estimation |
| Maturity | Proposed |
| Implementation complexity | Medium with reliable labels, high under distribution shift |
| Architecture layer | Post-extraction decision policy |
| Supported autonomy | A1 recommendation or A3 forwarding within an explicitly approved scope |
| Typical latency impact | A local lookup followed by queue delay for referred records |
| Typical cost impact | Label collection, audits and selective manual verification |

**Five-minute assessment.** Pick the last hundred fields that the extractor scored above 90. Ask how many an independent operator checked, how many were wrong and whether the next batch comes from the same document family. A printed confidence of 97 is a score. The decision needs evidence about how often fields like this one fail.

## 2. Intent (The "Why")

Route a candidate according to an independently estimated error rate for comparable cases. Defer when the estimate is unreliable or the consequences exceed the allowed exposure.

A model's assurance about its own answer cannot reveal how the extractor performed on last month's adjudicated records. A calibration table translates a score into an observed frequency for a defined cohort. It does not determine whether this particular record is correct. A hard business constraint takes precedence over every score.

## 3. Motivation & Use Cases (The "When")

The accounts-payable desk in [Deterministic Validation](096-eva-003-deterministic-validation.md) can identify duplicates and header mismatches. It still receives perfectly balanced invoices with small errors in individual amounts. Checking every line against the scan would remove much of the projected saving. The customer asks which fields deserve a second look.

### Real-World Scenario

The team defines an error as any discrepancy between an extracted line amount and an independently transcribed source amount in paise. The routing unit is one field. Automatic acceptance means skipping a second transcription of that field. It grants no authority to post the invoice.

An English template family running extractor revision three has a historical band of 500 fields scoring 90 through 98. Five were incorrect. A separate band scoring 99 through 100 produced no errors, but only 40 fields were examined. An illustrative policy requires at least 200 observations and at most 1% empirical error. A 98 qualifies while a 99 goes to review. The operator's screen should explain this apparently surprising decision.

If the customer decides at document level, define a document error and recalibrate at that level. Ten individually eligible fields do not establish the probability that the whole invoice is correct.

### When to Use

Use selective acceptance when cases differ materially in difficulty, outcomes can be independently labeled and a reviewer can improve uncertain results. Require enough work to justify maintaining a separate error estimate for each important population. Include an operational route for cases outside those populations.

### When Not to Use

Do not waive mandatory review or exact checks. Avoid a numeric threshold when source labels are unavailable or when the model version changes faster than labels arrive. If the only available signal is an untested expression of confidence, collect evidence in shadow mode before delegating work.

### Preconditions and Dependencies

Secure access to source images, a consistent adjudication process, stable extractor scores, versioned template identifiers and a staffed correction desk. Decide who owns the risk cap and who may suspend forwarding. Establish how to sample accepted records so errors can be discovered after launch.

### Simpler Alternatives

Compare three policies on the same labeled cases. Review every field, accept all structurally valid fields, and refer by a simple document-quality rule such as unreadable scans. A calibrated router earns its cost only if it reduces staff effort at acceptable observed risk compared with these baselines.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Output |
|---|---|---|
| Extractor | Field and raw score | Candidate with build ID |
| Rule service | Hard constraints | Valid or correction required |
| Labeling desk | Source comparison | Independent error indicator |
| Calibration job | Cohort and score statistics | Frozen counts and denominators |
| Router | Scope, sample and risk tests | Route and reason |
| Audit lead | Post-release sampling | Observed errors and withdrawal decision |

```mermaid
flowchart TD
  H["Historical adjudications"] --> C["Frozen calibration table"]
  E["Extracted field"] --> V["Exact checks"]
  V -->|Fail| X["Correction desk"]
  V -->|Pass| R["Risk router"]
  C --> R
  R -->|Insufficient evidence| Q["Second transcription"]
  R -->|Eligible| A["Accept field"]
  A --> S["Random audit"]
  Q --> L["Future labels"]
  S --> L
```

The table used for today's decisions is frozen. Future labels inform a later version after review. Mixing new labels into an active table during an evaluation makes it difficult to reproduce the threshold decision and creates opportunities for leakage.

## 5. Collaboration & Execution Flow (The "How")

1. Split cases by document and time so related fields cannot leak into the final evaluation.
2. Choose score bands on development data. On separate calibration observations count errors and total labeled fields in each band.
3. Freeze the table with cohort identity, validity interval, sample floor and error limit.
4. Apply hard rules first. Reject unknown populations and locate the matching band for eligible fields.
5. Compare integer counts against the risk ceiling. Send insufficiently supported fields to review.
6. Join withheld labels only after routing. Measure coverage, escaped errors and reviewer workload.

### Successful Execution

A field scores 90 on the registered English revision. All hard checks pass. The matching band has 500 observations and five errors. Five times 10,000 equals 500 times 100, so the band qualifies exactly at 100 basis points. Record the table version and route. A score of 89 instead lands in a band with 16 errors among 400, or 4%, and goes to review.

### Failure and Recovery Path

In the simulated holdout a score of 98 passes the historical rule but the amount is wrong. The independent audit exposes one error in four accepted fields. Pause unattended acceptance for the pilot, compare the failed scan with the calibration records and check whether a supplier changed its print layout. Revert affected work to manual review during investigation.

A French version of the template also arrives. Its score of 96 is numerically familiar, but the language changes the cohort. Refer it directly. Translating the field label cannot establish calibration for an unseen population.

### Termination Conditions

One call returns one route. A hard failure ends in correction. An unknown, sparse or excessive-risk band ends in review. An eligible field moves forward once. When a table expires, disable acceptance until a validated replacement exists. Never keep asking the extractor for a more favorable score.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes defining a field error, ten tracing the 98 and 99 examples and ten estimating reviewer demand if the most common band loses eligibility. Ask operations to demonstrate how the service behaves when the queue is full.

### Implementation Strategy

Use a fixed lookup for the serving path and a separate process to estimate risk. The companion consumes synthetic precomputed calibration counts. Its last input column simulates delayed audit labels. The routing function receives only the other three values. A test reverses every reference label and verifies that no routing decision changes.

### State Model

Each band is a triple of inclusive lower score, labeled count and error count. Visit floors in strictly descending order. The first match wins. The configuration contains one cohort, minimum support and an integer error cap in basis points.

At table publication validate distinct descending floors ending at zero, nonnegative integer counts, errors no greater than counts, a positive minimum and a cap from zero through 10,000. The lab trusts its packaged table. A production registry should reject malformed or expired versions before activation.

### Input and Output Contracts

```json
[98,true,"V17-en-r3",true]
```

The fields are raw score, hard-check result, cohort and withheld error label. Scores are integers from zero through 100. The route vocabulary is correct, review_scope, review_sparse, review_risk and accept. Here correct is an instruction to repair an invalid record. For this single-row evaluation the result is

```json
{"routes":["accept"],"accepted":1,"escaped":1,"total":1}
```

This example deliberately makes an incorrect acceptance visible. A classifier can meet a historical policy and make a costly individual mistake.

### Prompt Design

```text
System: Transcribe one invoice amount from the supplied source region.
Task: Return JSON with line_id, displayed_amount and legibility
(clear, ambiguous or unreadable). Preserve the printed digits.
Use null for unreadable amounts. Never choose a review route.
Region: {{source_region}}
Line identifier: {{line_id}}
```

The prompt produces candidate evidence. A separate versioned scoring component supplies the raw signal. Do not convert the word clear directly into a probability. A missing amount fails the prerequisite checks. The router receives its cohort from trusted deployment metadata.

### Control Logic

```text
If a hard rule fails, request correction
If the cohort is unsupported, request review
Select the first band whose floor is no greater than the score
Refer sparse bands before inspecting their observed error rate
Accept only when observed errors satisfy the configured ceiling
```

Do not fall through a sparse high band into the next band. Those records were excluded from that band's denominator.

### Reference Implementation

```python
def route(row, cfg):
    score, valid, cohort = row
    if type(score) is not int or not 0 <= score <= 100:
        raise ValueError("score must be an integer from 0 to 100")
    if type(valid) is not bool or type(cohort) is not str:
        raise ValueError("invalid context")
    if not valid:
        return "correct"
    if cohort != cfg["cohort"]:
        return "review_scope"
    for floor, count, errors in cfg["bands"]:
        if score >= floor:
            if count < cfg["minimum"]:
                return "review_sparse"
            if errors*10000 > count*cfg["max_bps"]:
                return "review_risk"
            return "accept"
    return "review_scope"

def evaluate(rows, cfg):
    routes = []
    wrong = 0
    for score, valid, cohort, error in rows:
        if type(error) is not bool:
            raise ValueError("invalid reference")
        result = route((score, valid, cohort), cfg)
        routes.append(result)
        wrong += int(result == "accept" and error)
    return dict(routes=routes, accepted=routes.count("accept"),
                escaped=wrong, total=len(routes))
```

The evaluation wrapper counts errors only among accepted fields. It deliberately leaves risk undefined when none qualify. Report zero coverage in that situation and avoid a claim of zero error.

### Tool and Integration Contracts

Expose `route(field_ref, score_ref, table_version)` behind the intake service. Resolve the candidate digest, rule result and build ID from trusted records. Return the reason, band counts and committed route ID. Deduplicate review tasks by tenant, field revision and policy version.

A table lookup should use a verified local snapshot. If an illustrative 250-millisecond registry refresh fails, use the existing version only within its validity period. Otherwise refer the field. A failed queue write must leave a durable pending task for reconciliation.

### Production Controls

Track arrivals by cohort and band, review backlog, drift in score distributions and audit labels outstanding. Reserve review capacity for random audits as well as low-scoring cases. If only referred fields receive labels, the next calibration job learns almost nothing about accepted errors. Preserve sampling probabilities and estimate performance separately by stratum when sampling rates differ.

### Testing and Evaluation

The matrix covers all 101 scores, two validity states and two cohort states. The ten-row holdout accepts four, refers five and requests one correction. Accepted coverage is 40% of intake. Conditional error is one divided by four, or 25%. The small fixture illustrates a release failure and cannot estimate field performance.

For deployment plot acceptance coverage against error among accepted records as the threshold changes on calibration data. Freeze the choice before evaluating a later holdout. If the customer requires an upper uncertainty bound below 1%, a point estimate of exactly 1% is inadequate. Group correlated fields by document when estimating uncertainty. Compare the policy against full review using the same outcome horizon and include reviewer mistakes.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-004-confidence-based-routing
sh verify.sh
python3 main.py
```

Expect four accepted fields and one escaped error. Lower max_bps to 99 in a temporary copy. No band now qualifies. Observe how the workload changes and why zero escaped errors alone is a misleading success metric. Restore the configuration before verification.

## 7. Trade-offs & Consequences

Selective routing exchanges manual effort for residual error exposure. The business decision requires an estimate of both quantities and a reliable means to withdraw acceptance.

### Advantages

- Reviewers can see why apparently high scores still require inspection.
- Versioned tables make an individual route reproducible.
- Coverage and error can be reported together at each threshold.

### Disadvantages

Fine-grained cohorts create sparse bands. Historical labels can lag supplier changes. A backlog creates pressure to relax thresholds precisely when the incoming population may have changed.

### Failure Modes and Mitigations

| Failure | Detect | Recover |
|---|---|---|
| New extractor inherits old scores | Build digest mismatch | Review until recalibrated |
| High band has no observed errors but few samples | Denominator check | Collect more independent labels |
| Accepted fields disappear from training data | Missing audit coverage | Restore random sampling |
| Review desk saturates | Queue age exceeds target | Throttle intake and add staff |
| Aggregate hides one poor supplier | Error by supplier | Suspend affected cohort |

### Cost and Performance Implications

If 10,000 fields arrive daily and 60% qualify, 4,000 still require inspection. Auditing 5% of accepted fields adds 300 checks. At 30 seconds each, the desk needs about 35.8 hours a day compared with 83.3 hours for full review. Include calibration, remediation and waiting time. At a 1% actual error rate among accepted fields, 60 errors would enter that population before audit. Ask whether that exposure is acceptable.

### Security and Governance Implications

Keep source images restricted to authorized staff. Prevent callers from selecting their preferred table or altering the hard-check flag. Record who approved thresholds and changes to sampling. Inspect differences across language and supplier groups, including how long deferred work waits for service.

### Production Readiness Checklist

- [ ] State the error definition and decision unit.
- [ ] Validate floor ordering, support counts and expiration.
- [ ] Prove that reference labels cannot affect routing.
- [ ] Exercise an unseen cohort and total withdrawal of acceptance.
- [ ] Report coverage, conditional risk and review capacity together.

### Architectural Verdict

Use confidence-based routing only when the score has a measured relationship to error in the intended population. Keep this pilot under manual review. The sample demonstrates the mechanism and provides no basis for production acceptance.

## 8. Related Patterns

The policy decides whether more scrutiny is needed. The next design choice is who or what performs that scrutiny.

### Complementary Patterns

[Human Escalation](091-hum-004-human-escalation.md) assigns uncertain work. [Progressive Autonomy](092-hum-005-progressive-autonomy.md) controls whether the accept route is enabled. EVA-007 in Chapter 100 monitors subsequent outcomes.

### Alternative Patterns

Use exact rules where correctness is decidable. Use full review while the cohort is new. FIN-001 selects a model, a separate decision from accepting an existing result.

### Conflicting Patterns

An uncalibrated self-rating cannot substitute for observed error. A queue controller that increases the risk ceiling automatically during overload undermines the agreed policy.

### Pattern Variants

An interval-based router uses a conservative upper bound. A cost-sensitive router considers the impact of error alongside its likelihood. Both must respect mandatory checks and hard exposure limits.

### Pattern Composition Example

Validate line sums first. Route uncertain fields for independent verification. Chapter 098 examines when a second model can reveal a discrepancy and when shared evidence causes both systems to agree on an error. Preserve a human route for remaining uncertainty.

### Further Reading

- [Guo et al., On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599) explains the distinction between predicted confidence and observed correctness.
- [Geifman and El-Yaniv, Selective Classification for Deep Neural Networks](https://arxiv.org/abs/1705.08500) develops the risk and coverage perspective. The empirical bands and thresholds in this chapter are illustrative design choices.

[Open the companion project](../../patterns/eva-004-confidence-based-routing/README.md)

---

[← Previous](096-eva-003-deterministic-validation.md) · [Contents](../../README.md) · [Next →](098-eva-005-cross-model-verification.md)
