---
id: appendix-l-pattern-selection-worksheet
title: "Appendix L · Pattern Selection Worksheet"
sidebar_label: "L · Pattern Selection Worksheet"
sidebar_position: 184
---

# Appendix L · Pattern Selection Worksheet

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Write the decision in the customer’s language

Use one sheet per decision. Agree on the outcome and exclusions before assigning scores. Follow [Chapter 145 · From Customer Symptoms to Pattern Candidates](145-from-customer-symptoms-to-pattern-candidates.md) to isolate the failing step and [Chapter 146 · When to Avoid an Agent](146-when-to-avoid-an-agent.md) to test whether a deterministic implementation can satisfy it.

| Question | Your answer |
| --- | --- |
| What happened, and what record demonstrates it? | … |
| Which observation changes the next permitted action? | … |
| Which effect must remain under customer control? | … |
| What does the incumbent do, including manual work? | … |
| Which eligible cases form the comparison cohort? | … |
| Which envelope revision, gates and owners apply? | … |
| What outcome would make the proposed pattern unnecessary? | … |

## Screen the candidates

| Candidate | Mechanism and owner | Hard gates and evidence references | Failure introduced | Disposition |
| --- | --- | --- | --- | --- |
| Current process | … | … | … | … |
| Smallest rules change | … | … | … | … |
| One pattern | … | … | … | … |
| Composition | … | … | … | … |

For each hard gate enter pass, fail or unknown. Keep failed candidates out of the ranking. Identify the one experiment needed to resolve each unknown. A composition earns a place when the extra component closes a demonstrated gap.

## Worked comparison

A returns desk tests 100 matured cases. A disputed delivery event must always reach a human. At least 85 cases must reach a documented disposition without reopening inside seven days. The current desk resolves 81. A rules-only candidate resolves 84. A fully autonomous candidate resolves 93 but decides two disputed cases. All three miss at least one gate.

Two candidates remain. Both use ARC-006 with HUM-004. The second adds KNO-001 for edition-specific explanations. The cost figures include review and failed attempts. These are synthetic observations.

| Candidate | Stable resolutions | Dispute bypasses | Total cost | Cost per stable resolution | p95 acknowledgement |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Rules and staff | 86 | 0 | 43.00 | 0.50 | 0.7 s |
| B · Add retrieval | 90 | 0 | 54.00 | 0.60 | 1.2 s |

The additional 11 units of spend buy four additional stable resolutions in this sample. The incremental cost is 2.75 per additional resolution. It differs from the average cost of 0.60. Ask the service owner whether the four additional outcomes justify the extra spend and delay. Review the paired losses before assuming that every improvement came from retrieval.

## Record the preference rule

| Criterion | Direction | Scale or target | Priority or weight | Evidence owner |
| --- | --- | --- | --- | --- |
| Stable outcomes | Higher | … | … | … |
| Total cost | Lower | … | … | … |
| Tail delay | Lower | … | … | … |
| Operational effort | Lower | … | … | … |

If the owner values each additional resolution at three units, the observed incremental value is twelve against eleven spent. One fewer incremental success would reduce value to nine. Treat that sensitivity as a reason to run a larger matched trial before expanding the pilot. Avoid combining raw seconds, percentages and money in a weighted sum.

## Decision to carry forward

Record the selected scope, deferred alternatives, evidence gaps, accountable sponsor, next experiment and a trigger for reversing the choice. Attach the workload manifest and case-level outcomes. Repeat the comparison when the case mix or manual review cost changes.

---

[← Previous](appendix-k-architecture-envelope-template.md) · [Contents](../../README.md) · [Next →](appendix-m-architecture-decision-record-template.md)
