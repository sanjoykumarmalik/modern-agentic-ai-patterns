---
id: eva-009-outcome-based-evaluation
title: "EVA-009 · Outcome-Based Evaluation"
sidebar_label: "102 · Outcome-Based Evaluation"
sidebar_position: 102
description: "Join run records to confirmed business events before counting success."
---

# Chapter 102 · EVA-009 · Outcome-Based Evaluation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | EVA-009 |
| Name | Outcome-Based Evaluation |
| Alternative names | Outcome verification, business-event evaluation |
| Primary type | D · Editorial synthesis |
| Category | Verification, Evaluation and Quality |
| Secondary classifications | Case reconciliation, follow-up measurement |
| Technical lineage | Business outcome measurement and event-time processing |
| Maturity | Proposed |
| Implementation complexity | High when records span multiple systems |
| Architecture layer | Business telemetry and value realization |
| Supported autonomy | A0 measurement with human ownership of resulting changes |
| Typical latency impact | Limited by follow-up time and event completeness |
| Typical cost impact | Record linkage, event retention and exception adjudication |

**Five-minute assessment.** Ask for a ticket the assistant closed last week. Find out whether the supplier reopened it, submitted the same request under another number or received help from a person afterward. Decide which of those facts changes the definition of success before asking for a percentage.

## 2. Intent (The "Why")

Connect agent activity to independent business records and measure the result after a declared observation period. Count each eligible business case once, even when it took multiple model calls, retries or handoffs.

A closing message can sound convincing and still leave the customer's problem unresolved. A model cannot observe future events in a single response. A case-level outcome ledger can reveal later rework, although it cannot establish that the agent caused the outcome.

## 3. Motivation & Use Cases (The "When")

The procurement team has a prompt revision that passed [Regression Evaluation](101-eva-008-regression-evaluation.md). Operations reports more completed conversations. The customer points to duplicate amendments entering a second queue and asks whether the change actually reduced work.

### Real-World Scenario

The service owner defines a pilot population of supplier amendments assigned to an assisted desk. Time zero is case registration. To qualify as durable, a case must close by elapsed hour 24 and have no linked duplicate or reopening from registration through hour 96 inclusive. This gives every timely closure at least 72 hours of follow-up. Early closures receive a longer observation period.

The conditions are deliberate. A duplicate at hour one counts even if the original later closes on time. A reopening at hour 97 belongs to longer-term monitoring. An initial close at hour 25 misses the service objective. Reclosing a reopened case cannot erase rework.

The desk uses the same rule for assisted and comparison groups. It also reports human effort, so a high resolution rate achieved through heavy manual intervention does not masquerade as unattended success.

### When to Use

Use this approach when the real result appears outside the conversation. Examples include attendance after a booking, an order delivered without a correction or a support issue resolved without repeat contact. Require an authoritative business event and an agreed time beyond which the initial outcome can be assessed.

### When Not to Use

Avoid definitive outcome claims when cases cannot be linked reliably or an upstream feed is incomplete. Do not treat customer silence as satisfaction without an agreed proxy and a validation study. An outcome measure delivered four days later cannot replace an immediate control against an unauthorized operation.

### Preconditions and Dependencies

Obtain a stable assignment register, case-to-run links, authoritative close and reopen events, duplicate-case mapping and a measure of feed completeness. Agree on whether elapsed or business time applies, how handoffs are counted and who resolves ambiguous links. Retain a record of assignment before knowing the outcome.

### Simpler Alternatives

If the transaction system already produces an authoritative completed-and-settled event, consume it directly. For a small pilot, reconcile a random case sample manually. Build an automated join when volume, late corrections or multiple identifiers make manual tracking unreliable.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Output |
|---|---|---|
| Assignment service | Cohort entry and exposure | One enrollment per eligible case |
| Agent harness | Attempt and handoff references | Run-to-case linkage |
| Case system | Authoritative business transitions | Close and reopen events |
| Duplicate desk | Confirmed related submissions | Linked duplicate events |
| Reconciler | Deduplication and completeness | Case timeline and watermark |
| Evaluation owner | Outcome definition and reporting | Mature results plus pending counts |

```mermaid
flowchart TD
  A["Enrollment register"] --> J["Case join"]
  R["Agent runs"] --> J
  C["Case transitions"] --> D["Deduplicate events"]
  L["Linked duplicates"] --> D
  D --> J
  J --> W["Completeness check"]
  W -->|Too early| P["Pending cohort"]
  W -->|Mature| M["Apply outcome rule"]
  M --> O["Resolution and rework report"]
```

Enrollment drives the join. Starting with closed cases would remove open failures from the denominator. A run ID supports investigation. The case key defines the counting unit. An audited duplicate mapping can connect a second ticket to the original without counting it as a new success.

## 5. Collaboration & Execution Flow (The "How")

1. Register each eligible case once with its assigned treatment and time origin.
2. Link the original run, retries and handoffs to that case under the same tenant.
3. Resolve confirmed duplicate relationships and collect events by occurrence time.
4. Collapse identical redeliveries by event ID. Quarantine conflicting versions.
5. Wait for all required feeds to cover the common horizon. Keep younger cases pending.
6. Check timely closure and disqualifying rework. Publish mature results, pending count and linkage exceptions separately.

### Successful Execution

Case A has two run references and two identical deliveries of the same close event at hour 24. The reconciler keeps one event. The completeness watermark reaches 96 and no linked rework appears. Count one durable case. Both attempts still contribute to the cost calculation.

### Failure and Recovery Path

Case B receives a reopening at hour 96 before the earlier closure event reaches the reporting system. An arrival-order reducer might mark the case closed when that late event arrives. The exercise considers the entire event set and detects the reopening regardless of arrival order.

Case D appears closed at hour three, but the duplicate feed has progressed only through hour 95. Hold the result. If a late correction contradicts an earlier report, retain the old snapshot, publish the revised observation and identify the affected reporting period. A feed outage must never improve the reported outcome.

### Termination Conditions

A case remains pending until the minimum completeness point across required sources reaches hour 96. Mature records receive one classification under the chosen policy. An unresolved linkage incident has a separate operational deadline and owner. Do not repeatedly query the agent for confirmation of a fact owned by the case system.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes locating authoritative transitions for one real case, ten reconciling duplicate deliveries and ten changing the observation boundary by one hour. Ask the sponsor whether the revised result still answers the business question they intended.

### Implementation Strategy

Build a case projection from immutable events, then apply a pure classification function. The companion receives prejoined rows that include the related run IDs. It tests counting, event reconciliation and maturity. It does not infer that two free-text submissions refer to the same business request.

In production start with the enrollment register and left-join aggregated attempts and business events independently. Joining raw attempts directly to raw events can multiply rows. Two attempts and three transitions would produce six joined records for one case.

### State Model

A row contains a case key, a nonempty list of run references, a list of event triples and a watermark measured in elapsed hours. Each event contains an ID unique within the case, an occurrence hour and a kind. The lab covers assisted cases with recorded runs. Preserve enrolled cases with missing instrumentation in a separate reconciliation count, including them in sensitivity analysis.

The watermark here represents an operational assertion that required sources are complete through a particular hour. A maximum observed event time alone cannot establish that assertion. Events beyond the watermark can arrive before earlier gaps are resolved.

### Input and Output Contracts

```json
[["A",["r1","r2"],[["e1",24,"close"],["e1",24,"close"]],96]]
```

```json
{"outcomes":{"A":"durable"},"eligible":1,"mature":1,"durable":1}
```

Allowed outcomes are pending, late_or_open, rework and durable. Lack of timely closure takes precedence over rework for the primary classification. Preserve secondary reasons separately when operations needs them. Reject invalid hours, duplicate case keys and conflicting payloads under one event ID.

### Prompt Design

```text
System: Prepare an exception summary for a case analyst.
Task: Read the supplied case references and confirmed business events.
List missing links, conflicting identifiers and unresolved timestamps.
Return JSON with case_ref, event_refs and questions for the analyst.
Do not infer closure from conversation text. Do not merge two cases.
Do not assign success or alter the event record.
Records: {{restricted_case_projection}}
```

This optional prompt helps an analyst review linkage defects. A generated summary cannot create the missing business event. The core calculation needs no inference.

### Control Logic

```text
Group attempts and confirmed events by enrolled business case
Collapse identical event IDs and reject conflicting redeliveries
Wait for the common follow-up horizon
Require a close by the deadline
Disqualify any reopening or linked duplicate through the horizon
Count each mature case exactly once
```

The fixed horizon makes classification independent of which closure event arrived first. A different policy measuring 72 hours after each actual close requires a different algorithm and denominator.

### Reference Implementation

```python
def measure(rows, cfg):
    cutoff = cfg["close_by"]
    horizon = cutoff + cfg["observe"]
    seen = set()
    outcomes = {}
    for case, runs, events, watermark in rows:
        if type(case) is not str or not case or case in seen:
            raise ValueError("duplicate or invalid case")
        seen.add(case)
        if type(watermark) is not int or watermark < 0:
            raise ValueError("bad watermark")
        if type(runs) is not list or not runs or any(type(r) is not str or not r for r in runs):
            raise ValueError("bad linkage")
        if type(events) is not list:
            raise ValueError("bad ledger")
        unique = {}
        for key, hour, kind in events:
            if type(key) is not str or not key or type(hour) is not int or hour < 0:
                raise ValueError("bad event")
            if kind not in ("close","reopen","duplicate"):
                raise ValueError("bad event type")
            if key in unique and unique[key] != (hour,kind):
                raise ValueError("conflicting delivery")
            unique[key] = (hour,kind)
        values = list(unique.values())
        if watermark < horizon:
            result = "pending"
        elif not any(h <= cutoff and k == "close" for h,k in values):
            result = "late_or_open"
        elif any(h <= horizon and k != "close" for h,k in values):
            result = "rework"
        else:
            result = "durable"
        outcomes[case] = result
    return dict(outcomes=outcomes, eligible=len(seen),
                mature=sum(v!="pending" for v in outcomes.values()),
                durable=list(outcomes.values()).count("durable"))
```

The dictionary key removes identical event redeliveries inside a case. The comparison uses occurrence hours. It assumes trusted linkage and a positive follow-up interval in configuration. Preserve original timestamps and convert them to elapsed units consistently upstream. Avoid rounding an event just beyond the deadline down to hour 24.

### Tool and Integration Contracts

Use `enroll(tenant, case, assignment, opened_at)`, `link_run(case, run_id)` and `append_event(case, event_id, occurred_at, kind)` under distinct service identities. Return immutable receipts. Require tenant-scoped lookups and verify that the run belongs to the enrolled case.

Read feed checkpoints with a bounded deadline. If an illustrative two-second read fails, leave the previous watermark unchanged and retry on the next scheduled reconciliation. Do not advance a checkpoint merely because the consumer is idle. Use versioned corrections for disputed events.

### Production Controls

Track missing run links, pending age, repeated IDs, conflicting events, watermark lag and revised outcomes. Limit access to cross-system identifiers. Reconcile enrollment counts against source totals and alert on dropped cases. Keep evaluation read-only with respect to the customer workflow. Suspend publication if a feed completeness assertion proves unreliable.

### Testing and Evaluation

The fixture contains seven eligible cases, six mature cases and two durable outcomes. The mature rate is two of six, approximately 33.3%. If the pending case eventually fails, the final cohort rate is two of seven. If it succeeds, the rate is three of seven. These bounds describe this cohort only.

The matrix tests 200 combinations of closure time, reopening time, watermark and arrival order. Add integration tests for cross-tenant references, an enrolled case with no run and a delayed duplicate feed. Require exact agreement with independently adjudicated histories before publishing a dashboard.

Compare groups using the same eligibility rule and follow-up. Where feasible assign treatments prospectively at a unit that limits spillover. Otherwise disclose differences in case mix and avoid attributing the entire observed change to the agent. Report manual interventions and reopened cases alongside the headline rate.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-009-outcome-based-evaluation
sh verify.sh
python3 main.py
```

Expect A and F durable, B and E rework, C and G late_or_open and D pending. Move F's reopening from hour 97 to 96 in a temporary copy. The durable count falls from two to one. Restore the input before comparing expected results.

## 7. Trade-offs & Consequences

The strongest feature of outcome evaluation is also its operational inconvenience. The team has to wait for the customer process to develop before drawing conclusions.

### Advantages

- Repeated agent attempts cannot inflate the success count.
- A later reopening can overturn an apparently successful interaction.
- Explicit pending counts expose incomplete follow-up.

### Disadvantages

Reliable linkage takes work across system owners. Long observation periods slow experiments. Different populations can produce different rates even with identical agent performance.

### Failure Modes and Mitigations

| Failure | Detection | Recovery |
|---|---|---|
| Closed-only population | Enrollment exceeds report count | Rebuild from assignments |
| Duplicate event delivery | Same key and payload | Collapse once |
| Conflicting event key | Same ID with changed time or kind | Quarantine and consult owner |
| Late feed treated as complete | Checkpoint audit fails | Retract affected report and recompute |
| Human rescue credited to automation | Handoff record present | Report assisted and unattended results separately |

### Cost and Performance Implications

Suppose 1,000 mature cases generate 1,600 agent runs at an illustrative $0.03 each and consume 20 staff hours at $25 per hour. Direct cost is $548. If 800 cases resolve durably, cost per durable resolution is $0.685 before platform overhead. Dividing by 1,600 attempts would answer a different question. Include the full observation delay when estimating time to a rollout decision.

### Security and Governance Implications

Cross-system linkage can reveal more about a customer than either system alone. Use opaque case references, restrict the mapping table and retain only the necessary observation period and audit evidence. Require independent approval for definition changes. Never let a model alter the ledger used to evaluate it.

### Production Readiness Checklist

- [ ] Define case identity, eligibility, deadline and follow-up inclusivity.
- [ ] Reconcile attempts and events without multiplying cases.
- [ ] Test exact boundaries, redelivery and late corrections.
- [ ] Show missing links and pending results beside the denominator.
- [ ] Separate business outcomes, human assistance and causal claims.

### Architectural Verdict

Use outcome-based evaluation when a customer can identify a durable result in an independent system. Keep operational signals for fast detection and use mature cohorts for value review. The seven fixtures demonstrate counting rules only.

## 8. Related Patterns

The evaluation family closes with a measurement that spans the entire customer process. Reliability patterns become important because attempts can fail or repeat while the business case remains the same.

### Complementary Patterns

[Continuous Evaluation](100-eva-007-continuous-evaluation.md) measures delivered quality. [Durable Execution](083-exe-005-durable-execution.md) preserves attempts across interruptions. FIN-008 connects expenditure with successful outcomes.

### Alternative Patterns

Use [Regression Evaluation](101-eva-008-regression-evaluation.md) for immediate release comparisons. Use direct transaction receipts for effects whose success is fully established at commit.

### Conflicting Patterns

Counting tool calls as completed cases rewards retries. Dropping cases with incomplete follow-up hides uncertainty. Interpreting a simple before-and-after change as causal ignores other operational changes.

### Pattern Variants

A fixed cohort horizon gives all cases a shared cutoff. A rolling horizon starts after each qualifying event. A time-to-resolution analysis retains information about how long successful and still-open cases have been observed.

### Pattern Composition Example

Join the supplier's original amendment to every lookup and notice attempt, then inspect later transitions. Chapter 103 can recover a throttled lookup through bounded retry. That retry should increase the attempt count without creating another eligible customer case.

### Further Reading

- [Apache Beam Programming Guide, Watermarks and late data](https://beam.apache.org/documentation/programming-guide/#watermarks-and-late-data) provides background on event time and late arrivals. The lab uses an explicit business completeness assertion.
- [OpenTelemetry, Traces](https://opentelemetry.io/docs/concepts/signals/traces/) explains tracing relationships useful in reconstructing attempts. The case definition and business success rule remain application responsibilities.

[Open the companion project](../../patterns/eva-009-outcome-based-evaluation/README.md)

---

[← Previous](101-eva-008-regression-evaluation.md) · [Contents](../../README.md) · [Next →](103-rel-001-bounded-retry.md)
