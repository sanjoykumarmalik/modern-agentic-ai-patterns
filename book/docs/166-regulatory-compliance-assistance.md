---
id: regulatory-compliance-assistance
title: "Regulatory Compliance Assistance"
sidebar_label: "166 · Regulatory Compliance Assistance"
sidebar_position: 166
description: "Select the applicable policy version, link evidence and request expert review."
---

# Chapter 166 · Regulatory Compliance Assistance

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**An internal control changed on day ten. A reviewer is assessing an event from day nine. Which edition belongs in the evidence pack?**

## Customer problem and operating objective

Analysts often search the latest policy and paste its summary into a review. That approach can silently apply a later requirement to an earlier event. This example uses invented internal rules and an expert-owned interpretation process.

The requested outcome is **Evidence packs accepted by reviewers**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Policy review lead |
| Required behavior | Select the applicable policy version, link evidence and request expert review |
| Must verify | Event date, source interval and expert receipt |
| Illustrative release gate | At least 90% first-pass acceptance and no automatic resolution of overlapping editions |

## Options and rejection rationale

Use an effective-dated table when the decision is a simple range lookup. Add retrieval when evidence spans several sources. A generated summary is a navigation aid and cannot resolve unclear applicability.

**Rejected shortcut.** Unverified summaries lose effective dates.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| KNO-011 · Knowledge Source Routing (Chapter 070) | Choose an authoritative collection by question type and scope. |
| KNO-010 · Citation Verification (Chapter 069) | Check each claim against the passage it cites and flag unsupported text. |
| HUM-001 · Human-in-the-Loop (Chapter 088) | Require human input to complete a decision that lacks machine-readable evidence. |

```mermaid
flowchart TD
  A["Policy analyst"] --> B["Resolve event scope"]
  B --> C{"Exactly one edition applies?"}
  C -->|Yes| D["Link evidence and review"]
  C -->|No| E["Resolve applicability"]
  D --> F["Evidence pack record"]
  E --> F
```

## End-to-end execution

1. Capture the event time, authoritative policy region, purpose and policy family. Normalize time under the source calendar. Use the effective interval defined by the policy owner, including its boundary convention.
2. Resolve the applicable rule and retrieve supporting evidence with source identifiers. Distinguish the date the rule took effect from the date it entered the repository. Preserve the edition used at review time.
3. Give the designated expert a pack containing the rule, evidence links, gaps and source revisions. Accept a review receipt only for the matching pack. Leave all substantive conclusions with the expert.

### Worked trace

For region N, old applies from day zero up to day ten exclusive. New applies from day ten up to day twenty exclusive. An event on day ten uses new. Evidence for old alone cannot complete the new pack.

### Preserve two clocks

Suppose an edition effective on day ten reaches the repository on day twelve. A reviewer on day eleven used the old register. A second reviewer on day thirteen sees the new one. Ask two questions separately. Which edition does the current register assign to the event? Which information was available to the first reviewer?

Keep the historical evidence package intact under its retention policy. Create an amendment containing the corrected applicability decision, source revision and expert disposition. The toy function models effective time only. A production reconstruction also needs repository observation time or an equivalent version history. The distinction lets a team correct an outcome without rewriting what the first reviewer saw.

## Failure injection and recovery

Extend old through day twelve. Two rules now match day ten. Stop automatic selection and ask the policy owner to establish precedence or correct the register. A retrospective correction requires a new pack linked to the prior review.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Identify the applicable internal edition and evidence gaps. Do not issue a legal determination. Request expert review for uncertainty.
```

### First input and decision function

```json
{
  "region": "N",
  "day": 10,
  "rules": [
    [
      "N",
      0,
      10,
      "old"
    ],
    [
      "N",
      10,
      20,
      "new"
    ]
  ],
  "evidence": [
    "new"
  ],
  "reviewer": "new"
}
```

```python
def decide(region, day, rules, evidence, reviewer):
    active = [ref for area, start, end, ref in rules
              if area == region and start <= day < end]
    if len(active) != 1:
        return "resolve applicability"
    if active[0] not in evidence:
        return "request evidence"
    return "reviewed pack" if reviewer == active[0] else "expert review"
```

### Run from the repository root

```bash
cd field-scenarios/regulatory-compliance-assistance
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"reviewed pack"` |
| 2 | rules = `[["N",0,12,"old"],["N",10,20,"new"]]` | `"resolve applicability"` |
| 3 | rules = `[["N",10,20,"new"]]`, evidence = `["old"]` | `"request evidence"` |
| 4 | rules = `[["N",10,20,"new"]]`, reviewer = `"old"` | `"expert review"` |

### Field exercise

Move the event from day ten to day nine and update the evidence. Then introduce a gap at day ten and compare it with an overlap.

## Evaluation and operating economics

**Outcome definition.** A submitted evidence pack accepted by the designated expert without missing or inapplicable references.

**Illustrative scorecard.** 27 of 30 packs were accepted on first review. Two used the wrong edition and one lacked support.

**Acceptance decision.** At least 90% first-pass acceptance and no automatic resolution of overlapping editions. A rate threshold alone cannot waive the separate controls in the envelope.

Three evidence links per pack across thirty packs require ninety link checks. At 50 ms each that is 4.5 seconds of aggregate work. Budget expert review and historical retrieval separately.

## Governance and controlled rollout

Pilot one internal policy family with an independently curated boundary-date set. Disable automatic routing if a known overlap results in a definitive edition. Return unresolved packs to experts.

### Handover checklist

- [ ] Policy review lead has accepted responsibility for exceptions.
- [ ] Verify the following against current records — event date, source interval and expert receipt.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Enabling Large Language Models to Generate Text with Citations](https://arxiv.org/abs/2305.14627)
- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)

[Open the companion project](../../field-scenarios/regulatory-compliance-assistance/README.md)

---

[← Previous](165-procurement-approvals.md) · [Contents](../../README.md) · [Next →](167-enterprise-research-assistant.md)
