---
id: appendix-t-cost-estimation-worksheet
title: "Appendix T · Cost Estimation Worksheet"
sidebar_label: "T · Cost Estimation Worksheet"
sidebar_position: 192
---

# Appendix T · Cost Estimation Worksheet

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Choose the accounting boundary

Use one currency, one price revision and one eligible cohort per sheet. Record the time window, environment, region, capacity assumptions and the business record that proves completion. Include the cost of failed attempts and unresolved cases incurred by the cohort. For delayed outcomes, state when the estimate becomes final. See [Chapter 129 · Cost per Successful Outcome](129-fin-008-cost-per-successful-outcome.md).

| Input | Definition | Value or source |
| --- | --- | --- |
| N | Eligible requests in the cohort | … |
| S | Distinct verified successful outcomes | … |
| Usage | Metered units by route, including retries | … |
| Prices | Contracted unit rates, units per price and effective date | … |
| Labor | Review, exception and recovery minutes at agreed loaded rates | … |
| Shared services | Allocated cost and allocation rule | … |
| Exclusions | Charges outside this decision and the reason | … |

## Calculate the estimate

For each usage line, multiply measured units by the quoted price and divide by units per price. Separate input, output and cached input when the provider prices them differently. Include reservations or minimum charges once. Reconcile the sum to the billing extract before using the estimate to justify expansion.

| Cost line | Quantity | Price basis | Extended amount |
| --- | ---: | ---: | ---: |
| Input tokens | 12 million | 2 per million | 24 |
| Output tokens | 2 million | 8 per million | 16 |
| Retrieval | 3,000 lookups | 0.004 per lookup | 12 |
| Runtime and messaging | 2,000 executions | 0.004 per execution | 8 |
| Staff review | 200 minutes | 0.20 per minute | 40 |
| Shared capacity | 10 percent of a 200-unit pool | Allocated share | 20 |
| **Total** | | | **120** |

These are invented currency units for a worked estimate. Replace every rate with the applicable agreement. The usage quantities already include retries. Multiplying the total by a retry factor again would double count them.

## Compute and challenge the result

For 1,000 eligible requests and 800 verified successes, the success rate is 80 percent. Spend per request is 120 divided by 1,000, or 0.12. Spend per success is 120 divided by 800, or 0.15. With zero successes report spend and an undefined unit cost. Do not enter zero.

| Sensitivity case | Total spend | Successes | Spend per success |
| --- | ---: | ---: | ---: |
| Base | 120 | 800 | 0.15 |
| Staff minutes double | 160 | 800 | 0.20 |
| Only 600 outcomes verified | 120 | 600 | 0.20 |
| Both changes | 160 | 600 | 0.2667 |

At a ceiling of 0.18 per verified success and 800 successes, the cohort can spend 144. The 24 units of headroom buy 120 additional staff minutes at the example rate if every other input stays fixed. That is a planning estimate. Keep hard per-run limits separate.

## Reconcile and approve

- [ ] Match each attempt to one cohort and each confirmed outcome to one business key.
- [ ] Reconcile shared allocations across tenants to the actual pool total.
- [ ] Compare expected and measured units, price changes and idle capacity separately.
- [ ] Report quality, tail latency and risk alongside cost. Hold candidates that fail mandatory controls.
- [ ] Record who owns the forecast, who verified the billing data and which volume or price change triggers recalculation.

Copy the line-item table for the incumbent and candidate. Calculate incremental spend divided by incremental successes only when the candidate produces additional successes. If the difference is zero, compare total spend and operational consequences directly.

---

[← Previous](appendix-s-production-readiness-checklist.md) · [Contents](../../README.md) · [Next →](appendix-u-customer-discovery-questionnaire.md)
