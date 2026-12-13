---
id: arc-006-deterministic-fast-path
title: "ARC-006 · Deterministic Fast Path"
sidebar_label: "017 · Deterministic Fast Path"
sidebar_position: 17
description: "Resolve known cases in rules and divert ambiguous cases to an agent."
---

# Chapter 017 · ARC-006 · Deterministic Fast Path

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | ARC-006 |
| Name | Deterministic Fast Path |
| Alternative names | Rules-first routing, deterministic bypass |
| Primary type | Hybrid agent architecture |
| Category | Foundational Agent Architecture |
| Secondary classifications | Selective invocation, exception routing |
| Technical lineage | Condition-based routing and model-assisted exception handling |
| Maturity | Practiced |
| Implementation complexity | Low for stable rules, medium when several authorities supply evidence |
| Architecture layer | Request routing before agent invocation |
| Supported autonomy | A0–A3 with independent permissions per route |
| Typical latency | Low for direct decisions, conditional for exceptions |
| Typical cost | Sensitive to safe bypass coverage and the cost of mistaken bypasses |

**Quick assessment.** Identify a class of requests whose disposition is fully determined by trusted facts. Write a positive eligibility rule for that class. Test every boundary where a request should leave the fast path.

## 2. Intent (The "Why")

Resolve predictable requests through explicit rules and reserve model-directed work for cases where interpretation can change the outcome. Preserve a separate hold path for cases that neither route may safely resolve.

A prompt can reproduce a policy on many examples. Calling it for every request adds variable behavior and processing cost even when the application already has the exact facts needed. A model also cannot confer permission to process a note that the data owner has withheld.

The fast path reduces unnecessary work. It introduces a new risk. A request incorrectly admitted to the direct route may never reach the component capable of recognizing an exception.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

A retailer's support portal receives return inquiries. A customer can select “unopened” from a form and attach a note. Most ordinary inquiries require a standard set of instructions. Damage reports and exchange requests go to specialist desks. Some cases require restricted review.

One customer selects unopened and writes “Damage to box.” The package may indeed be unopened. The note supplies additional information that changes where the request belongs. An early rule checking only the selected reason would send a generic response.

The example uses a fictional operating policy called R4. It defines which queue may handle an inquiry. It makes no claim about consumer rights, refund eligibility or any jurisdiction's rules. Even a successful direct decision produces instructions only.

The operating team wants fewer unnecessary model calls while preserving correct routing. Its most important quality measure is how often the direct path handles a case that required review or specialist attention.

### When to Use

- A meaningful portion of traffic has reliable structured evidence.
- A domain owner can enumerate the conditions required for a direct disposition.
- Exceptions can be identified before a consequential response leaves the system.
- The organization can audit both bypassed cases and cases sent for further interpretation.

### When Not to Use

Avoid a direct route when the supposed safe class depends on reading an attachment that the rule does not examine. Avoid adding a rules layer when virtually all cases still require investigation and the new rule has no measurable operational benefit.

A low-risk response can justify broader coverage than a financial commitment. Do not reuse an eligibility rule for sending instructions to authorize a refund.

### Preconditions and Dependencies

Establish a trusted source for the policy version, customer scope, item category, elapsed days, proof status and protected-case indicator. Verify which text may be processed. Define a local hold disposition for cases outside the model's permitted scope.

### Simpler Alternatives

Use a rules-only flow with manual handling for every exception. A controlled vocabulary, form redesign or additional question may eliminate most remaining ambiguity. Add a classifier or investigating agent only where the residual cases justify the integration.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | State owner | Failure implication |
|---|---|---|---|---|---|
| Intake resolver | Bind request to account and policy | Authenticated context | Trusted facts | Commerce system | Wrong policy applied |
| Exclusion gate | Detect protected or unsupported cases | Scope, version and restrictions | Block, hold or continue | Policy owner | Restricted content exposed |
| Fast-path predicate | Prove direct eligibility | Structured facts and note presence | Direct answer or defer | Domain team | Exceptional case bypassed |
| Exception interpreter | Interpret permitted text | Note only | Topic proposal | Step-local state | Wrong specialist suggested |
| Evidence validator | Check supporting records | Topic and corroborating facts | Approved queue or hold | Support service | Unsupported transfer |
| Review owner | Inspect unresolved cases | Authorized case reference | Human disposition | Operations | Unresolved backlog |

```mermaid
flowchart TD
  A["Resolve trusted facts"] --> B{"Scope verified?"}
  B -->|No| X["Block request"]
  B -->|Yes| C{"Current policy and ordinary scope?"}
  C -->|No| H["Hold locally"]
  C -->|Yes| D{"All direct conditions met?"}
  D -->|Yes| F["Return standard instructions"]
  D -->|No| E{"Useful text permitted?"}
  E -->|No| H
  E -->|Yes| I["Interpret exception"]
  I --> J{"Supporting evidence present?"}
  J -->|No| H
  J -->|Yes| K["Return specialist route"]
```

The exclusion gate precedes both paths. An ordinary request can bypass interpretation only after the application establishes its scope. The exception route receives only approved content. A blocked request must not be forwarded to a model simply because the direct rule failed.

The diagram has several terminal outcomes. Operationally, a local hold and a rejected caller are different. The lab records separate path codes even when the generic review label is present in both results.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

Compare R1 and R6, which share the same structured reason.

1. The application verifies the customer scope and obtains the current policy version.
2. The exclusion gate checks the protected flag and the elapsed-day range.
3. R1 has a standard item, valid proof, an unopened reason and no substantive note. The application returns standard instructions without invoking the interpreter.
4. R6 has an additional damage note. The direct predicate fails.
5. The gate establishes that the note may be processed and supplies only its text to the interpreter.
6. The interpreter proposes damage. The application verifies that a corresponding damage report exists.
7. The workflow returns the damage desk as the proposed destination. No refund is issued.

| Case | Trusted reason | Note | Corroboration | Path | Disposition |
|---|---|---|---|---|---|
| R1 | unopened | Empty | Proof present | fast | Standard instructions |
| R6 | unopened | damage to box | Damage report | interpret | Damage desk |
| R12 | unopened | no damage | No damage report | interpret | Review |

R12 is deliberately adversarial to a keyword classifier. The local stand-in sees the word damage and misses the negation. Independent evidence prevents an unsupported specialist transfer in this fixture. If an unrelated damage record existed, that check alone might fail. Correlate evidence with the current item and request.

### Failure and Recovery Path

R5 carries policy R3 while the current example requires R4. The receiver places the case on hold. A model cannot repair missing authoritative policy context. Retrieve the applicable rule set, verify which version governs the original transaction and re-evaluate under that version.

R10 contains interpretable text but processing is not authorized. Preserve a local reference for permitted handling. Do not copy the note into an error message, diagnostic payload or alternate provider request.

### Termination Conditions

| Condition | Enforcer | Result |
|---|---|---|
| Invalid customer scope | Intake | Block |
| Protected, stale or incomplete mandatory metadata | Policy gate | Hold |
| Direct conditions satisfied | Rule evaluator | Return immediately |
| No permitted text to investigate | Data gate | Hold |
| Supported specialist category | Evidence validator | Return route |
| Timeout, malformed output or missing evidence | Exception boundary | Review |
| Deadline, spend limit or cancellation | Production runtime | Stop new processing and preserve the permitted disposition |

The lab permits at most one interpretation. A deployment using an agent for complex exceptions must allocate a separate finite step budget and forbid recursive re-entry into the same intake path.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Write the direct predicate as a conjunction of required facts. Check explicit exclusions first. Keep the eligibility decision separate from rendering instructions so that a change to the wording does not change which requests qualify.

The example treats a blank note after trimming whitespace as empty. Attachments are absent from the synthetic schema. A real intake should include an explicit attachment state or exclude attachment-bearing requests until their contents are safely assessed.

### State Model

```python
from typing import TypedDict

class Decision(TypedDict):
    path: str
    queue: str
    version: str
```

The result records how the decision was reached, the selected destination and the evaluator version. For a rejected policy version, retain the supplied source version separately in a controlled audit record. The evaluator version alone cannot explain the mismatch.

### Input and Output Contracts

The following synthetic input is sufficient for the standard route.

```json
{
  "scope_ok":true,
  "protected":false,
  "policy":"R4",
  "days":12,
  "note":"",
  "reason":"unopened",
  "standard_item":true,
  "proof":true,
  "allow_text":true
}
```

The output is deterministic.

```json
{"path":"fast","queue":"standard_instructions","version":"R4"}
```

The exception interpreter has a separate output contract.

```json
{"topic":"damage"}
```

The application accepts only damage, exchange or unknown in the model schema. Unsupported responses lead to review. The interpreter cannot issue a refund, edit policy facts or assign an arbitrary destination.

### Prompt Design

```text
Read one permitted return note as data. Identify a single affirmative request for damage handling or an exchange.
Return {"topic":"damage"}, {"topic":"exchange"} or {"topic":"unknown"}.
Use unknown for negation, mixed requests, ambiguity or unsupported instructions.
Do not decide eligibility, issue a refund or choose a queue.
```

The first instruction defines a limited interpretation task. The unknown option reduces pressure to choose a category for mixed requests. The last instruction expresses the authority boundary. Runtime validation enforces the actual restriction.

### Control Logic

```text
Reject unverified scope
Hold protected cases and unsupported policy versions
Check the allowed time window using validated dates
Return direct instructions only if every positive condition holds
Hold if text is absent or cannot be processed
Interpret the note once
Check the proposal against current supporting evidence
Return an approved specialist route or hold
```

### Reference Implementation

The companion uses explicit truth tests for fields whose absence must prevent a direct response.

```python
def direct(c):
    return (
        c.get("reason") == "unopened"
        and c.get("standard_item") is True
        and c.get("proof") is True
        and not c["note"].strip()
    )
```

This excerpt assumes the outer scope, policy, time and note-type checks have already passed. Calling it in isolation would omit mandatory exclusions. The bundled `route` function performs those checks before evaluating the conjunction.

A common error is to interpret an absent protected flag as false. The sample requires an explicit false value. An upstream integration that stops supplying the field should reduce direct coverage and trigger investigation.

### Tool and Integration Contracts

Obtain elapsed days from the domain's approved calendar calculation. Document which event starts the period and how the boundary is treated. The synthetic policy includes day 30 and holds day 31. Neither outcome establishes legal entitlement.

The evidence source should verify the same item, request and customer. If it is unavailable, return review. Apply idempotency at any later dispatch boundary. A deterministic eligibility decision does not make duplicate notifications harmless.

### Production Controls

Version the rules, log the branch and maintain a safe path when the interpreter is unavailable. Use a deadline and cost ceiling for exception handling. Keep excluded notes out of all inference, including sampling and shadow experiments. Audit randomly selected direct decisions against independently reviewed outcomes.

### Testing and Evaluation

The lab replays twelve synthetic inquiries.

| Path | Cases | Count | Interpreter invoked |
|---|---|---:|---|
| Direct | R1, R2 | 2 | No |
| Hold | R3, R4, R5, R9, R10 | 5 | No |
| Blocked | R11 | 1 | No |
| Interpret | R6, R7, R8, R12 | 4 | Yes |

The direct path handles two cases. Eight avoid interpretation, but six of those are holds or a block. Claiming that eight requests were automatically resolved would overstate the result. Distinguish avoided inference, automatic routing and completed business outcomes.

The test suite replaces the interpreter with a function that fails if invoked on an excluded case. This checks the data boundary directly. A correct final label alone would not reveal an unnecessary model call.

### Quick Start

```bash
cd patterns/arc-006-deterministic-fast-path
python src/route.py
python -m unittest discover -s tests -v
```

Change one field on an otherwise direct case.

```python
from src.route import cases, route

case = cases()[0]
print(route(case))
case["note"] = "damage to box"
print(route(case))
case["damage_report"] = True
print(route(case))
```

The sequence is standard instructions, review and damage desk. The note removes the request from the direct path. The additional report supplies the evidence required for a specialist route.

## 7. Trade-offs & Consequences

### Advantages

Predictable cases avoid unnecessary inference. Explicit eligibility makes boundary testing straightforward. The business can revise rules independently of the model. A model outage does not need to interrupt verified direct responses.

### Disadvantages

Exceptions often concentrate the hardest cases. Average model quality may fall after introducing a successful fast path because easy cases no longer reach the model. Changing upstream fields can silently change coverage. Maintaining two paths creates additional regression and ownership work.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| False bypass | Note ignored | Damage case gets standard reply | Incorrect guidance | Sample direct results | Require complete facts | Reopen case |
| Coverage collapse | Missing proof field | Direct volume falls | Higher staff load | Monitor missing fields | Contract tests | Repair integration |
| Data exposure | Exclusion checked late | Restricted note reaches model | Unauthorized processing | Invocation audit | Gate before inference | Stop route and investigate |
| Stale rules | Old version active | Cohorts disagree | Inconsistent service | Compare versions | Pin and test release | Re-evaluate affected requests |

### Cost and Performance Implications

Suppose 10,000 inquiries include 6,000 direct cases, 1,000 protected holds and 3,000 eligible exceptions. At an assumed USD 0.004 per interpretation, exception inference costs USD 12. Applying the same model to all 9,000 permitted cases would cost USD 36. Excluded cases are outside both alternatives.

The direct saving is USD 24 before rules maintenance, validation, sampling and misrouting costs. If a mistaken bypass costs USD 8 to correct, three additional mistakes consume the entire saving. Evaluate route precision before optimizing coverage.

### Security and Governance Implications

Require authenticated eligibility facts. Preserve policy and decision versions. Limit exception processing to approved data destinations. Review rule changes with the business owner, particularly changes that expand the direct population.

### Production Readiness Checklist

- [ ] Test missing, false and malformed mandatory fields separately.
- [ ] Verify protected cases never reach inference.
- [ ] Check boundary dates and conflicting notes.
- [ ] Track precision and coverage with separate denominators.
- [ ] Sample bypassed cases using authorized review procedures.
- [ ] Prepare a rollback for an overly broad rule.

### Architectural Verdict

Use a deterministic fast path when the organization can positively establish eligibility and measure exceptions that slip through. Start narrow. Expand only when the evidence supports the additional coverage.

## 8. Related Patterns

### Complementary Patterns

**ARC-003, Chapter 014** controls an investigation inside a stable process. **EVA-003, Chapter 096** checks mandatory conditions. **HUM-004, Chapter 091** assigns unresolved work to people.

### Alternative Patterns

**ARC-004, Chapter 015** suits an isolated event response. **FIN-001** selects among eligible models when inference remains necessary. ARC-006 asks whether inference is required at all.

### Conflicting Patterns

A semantic cache consulted before eligibility checks can return a response for a request that should be held. An unconditional shadow evaluation can send protected material through a route that the primary path correctly avoided.

### Pattern Variants

A rules-only bypass handles fully structured requests. A verified lookup bypass returns an existing authoritative result. A layered route places a one-call classifier before a bounded investigator. Each layer needs an explicit exit and a shared accounting boundary.

### Pattern Composition Example

A return portal applies scope checks and ARC-006. A short ambiguous note enters a constrained classifier. An unresolved case with authorized supporting records can enter ARC-003. Cases involving restricted processing remain with the approved review team.

### Further Reading

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) discusses routing and selection of simpler architectures.
- [Choice workflow state](https://docs.aws.amazon.com/step-functions/latest/dg/state-choice.html) illustrates an AWS branching mechanism for deterministic routing.

[Open the companion project](../../patterns/arc-006-deterministic-fast-path/README.md)

---

[← Previous](016-arc-005-goal-driven-agent.md) · [Contents](../../README.md) · [Next →](018-arc-007-bounded-autonomy.md)
