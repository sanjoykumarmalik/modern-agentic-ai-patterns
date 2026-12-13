---
id: comparing-quality-latency-and-cost
title: "Comparing Quality, Latency and Cost"
sidebar_label: "154 · Comparing Quality, Latency and Cost"
sidebar_position: 154
description: "Compare viable designs on the same workload with total spend, success rates and tail latency."
---

# Chapter 154 · Comparing Quality, Latency and Cost

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**The cheaper design spends 40 cents. The more expensive one spends 48. Which costs less per resolved case?**

## The customer decision

Four requests run through two designs. A succeeds three times. B succeeds four times. A finishes sooner on the slowest request. The customer cares about both turnaround and the number of completed outcomes. Selecting by total spend alone changes the answer.

**Workshop output — Architecture decision record.** Match case identities, outcome windows and cost boundaries before comparison. Include failures, retries and required review in spend. Use distinct verified outcomes in the denominator. Apply mandatory quality and latency limits before ranking the viable options.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| A spends 40 cents for three outcomes | 13.33 cents per success | Tail time 50 ms |
| B spends 48 cents for four outcomes | 12 cents per success | Tail time 90 ms |
| No successful outcomes | Undefined unit cost | Exclude and report spend separately |

## Design the decision path

```mermaid
flowchart TD
  A["Evaluation owner"] --> B["Align workload and spend"]
  B --> C{"Quality and p95 pass?"}
  C -->|Yes| D["Rank by unit cost"]
  C -->|No| E["Exclude failed design"]
  D --> F["Architecture decision"]
  E --> F
```

With a 75% floor and 100 ms ceiling both pass. Choose B at twelve cents per success. Reduce the ceiling to 80 ms. B becomes ineligible and A wins. This is a change to the envelope, not a change in the performance data.

### Find the break-even review cost

Hold the four observed outcomes fixed. Design A costs 40 divided by three cents per success. B breaks even at four times that amount, or 53 and one third cents for the batch. The original B spend of 48 leaves five and one third cents for additional review before A becomes cheaper. With whole-cent batch adjustments, five extra cents leave B slightly cheaper and six reverse the decision.

This is a sensitivity calculation, not a forecast. Review may also change successful outcomes and waiting time. Recompute all three dimensions if it does. For a workflow that spans several days, compare cohorts by admission date and wait for the same follow-up interval before labeling a resolution final.

### Fault injection

Remove one latency measurement. A procedure that silently drops the slowest case would reward missing telemetry. Reject incomplete evidence. The exercise assumes matching cases in the same order. In a real comparison, join by case identifier and detect duplicate rows before passing arrays to the function.

## Work the numbers

The runner uses nearest-rank p95. With four observations the fourth value determines the result. This tiny set demonstrates arithmetic only. Use representative repeated cohorts, examine segment tails and state uncertainty before making a release claim.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Summarize only eligible designs. Report total spend, verified outcomes, tail time and any missing observations.
```

```json
{
  "rows": [
    [
      "A",
      40,
      [
        1,
        1,
        1,
        0
      ],
      [
        20,
        30,
        40,
        50
      ]
    ],
    [
      "B",
      48,
      [
        1,
        1,
        1,
        1
      ],
      [
        20,
        30,
        40,
        90
      ]
    ]
  ],
  "floor": 75,
  "deadline": 100
}
```

```python
from fractions import Fraction
from math import ceil

def decide(rows, floor, deadline):
    options = []
    for name, spend, results, times in rows:
        if not times or len(results) != len(times):
            return "incomplete"
        p95 = sorted(times)[ceil(0.95 * len(times)) - 1]
        hits = sum(results)
        if hits and hits * 100 >= floor * len(times) and p95 <= deadline:
            options.append((Fraction(spend, hits), p95, name))
    return min(options)[2] if options else "hold"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"B"` |
| 2 | deadline = `80` | `"A"` |
| 3 | rows = `[["A",40,[0,0],[20,30]]]`, floor = `0`, deadline = `80` | `"hold"` |
| 4 | rows = `[["A",40,[1],[20,30]]]`, floor = `0`, deadline = `80` | `"incomplete"` |

### Run the exercise

```bash
cd compositions/comparing-quality-latency-and-cost
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Add eight cents of reviewer time to B. Its unit cost becomes fourteen cents. Keep the 100 ms limit and verify that A now wins. Explain why changing the accounting boundary must be disclosed.

## Architecture decision record

| Record | Agreed position |
| --- | --- |
| Decision | Adopt B under the 100 ms envelope. Retain A for a separately approved 80 ms class. Reopen if the customer changes the minimum success rate. |
| Accountability | Product and platform owners |
| Reopen when | A new workload segment reverses the result or the quality floor changes. |

### Review before adoption

- [ ] Match case identities, outcome windows and cost boundaries before comparison.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the product and platform owners confirm the decision and the conditions for reopening it.

## Pattern references

- **FIN-008 · Cost per Successful Outcome (Chapter 129)** — Compare policies using total attributable cost divided by verified successes.
- **EVA-009 · Outcome-Based Evaluation (Chapter 102)** — Join run records to confirmed business events before counting success.

### Further reading

- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

[Open the companion project](../../compositions/comparing-quality-latency-and-cost/README.md)

---

[← Previous](153-designing-for-partial-failure.md) · [Contents](../../README.md) · [Next →](155-hardening-a-pilot-for-production.md)
