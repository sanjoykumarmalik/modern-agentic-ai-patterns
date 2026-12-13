---
id: hardening-a-pilot-for-production
title: "Hardening a Pilot for Production"
sidebar_label: "155 · Hardening a Pilot for Production"
sidebar_position: 155
description: "Add isolation, replay tests, telemetry and staged release gates."
---

# Chapter 155 · Hardening a Pilot for Production

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**The pilot answers correctly in a demo. What would cause an operator to stop it at 2 a.m.?**

## The customer decision

A knowledge assistant moves from one team to several tenants. The pilot used a shared cache and a single service role. Its evaluation checked answer content but discarded source references. Expanding traffic would expose a boundary the demo never exercised.

**Workshop output — Production gate.** Build release evidence in order. First prove tenant isolation with identical local IDs. Then replay known failures and interrupted writes. Compare complete traces with admitted runs. Finally route one cohort back to stable and check queued work.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Isolation or replay fails | Block before launch | If live close admission and invoke rollback |
| Coverage below target | Freeze expansion | Investigate missing traces |
| Rollback unproven | Freeze expansion | Rehearse with a test cohort |

## Design the decision path

```mermaid
flowchart TD
  A["Release operator"] --> B["Collect gate evidence"]
  B --> C{"Critical controls pass?"}
  C -->|Yes| D["Check coverage and rollback"]
  C -->|No| E["Block or roll back"]
  D --> F["Release record"]
  E --> F
```

The lab requires successful isolation and replay checks, at least 99% coverage and a demonstrated rollback. Passing permits one cohort. Run that stage through the full outcome window. A passing preflight cannot authorize all remaining traffic.

### Rehearse the operator handoff

One engineer introduces a synthetic release failure while another follows only the runbook. The operator must identify the active revision, stop new admissions to it, count pending runs, restore the previous route and verify a new request reaches the expected version. Measure time from detection to confirmed containment. A successful configuration update alone does not establish containment.

Then ask the operator to explain a request already waiting on approval. It may need to finish under its original pin, restart under a new decision or remain quarantined. Write those options into the release record. Keep the evidence required to choose between them available even when the candidate’s own telemetry is impaired.

### Fault injection

Remove one tenant condition from a test cache key. The second tenant receives the first tenant’s fixture. Before launch this blocks release. During live use stop affected access, preserve evidence under incident controls and follow the incident owner’s containment plan. Routing rollback alone cannot reverse disclosure.

## Work the numbers

With 1,000 admissions and 990 complete traces, the illustrative coverage threshold passes. Ten missing traces could all belong to one tenant. Also require segment checks and independent evidence for consequential actions.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Return the evidence references for each gate. Mark missing evidence as unknown and leave release authority with the operator.
```

```json
{
  "isolated": true,
  "replay": true,
  "coverage": 99,
  "rollback": true,
  "live": false
}
```

```python
def decide(isolated, replay, coverage, rollback, live):
    if not isolated or not replay:
        return "rollback" if live else "block"
    if coverage < 99 or not rollback:
        return "freeze"
    return "one cohort"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"one cohort"` |
| 2 | isolated = `false`, coverage = `100` | `"block"` |
| 3 | replay = `false`, coverage = `100`, live = `true` | `"rollback"` |
| 4 | coverage = `98`, live = `true` | `"freeze"` |
| 5 | coverage = `100`, rollback = `false` | `"freeze"` |

### Run the exercise

```bash
cd compositions/hardening-a-pilot-for-production
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Set coverage to 100 while forcing replay failure. Confirm the release still blocks. Then run a traffic freeze drill and inspect existing sessions after the route changes.

## Production gate

| Record | Agreed position |
| --- | --- |
| Decision | Require isolation, replay, observable traffic and a tested stable route before expansion. Document a named operator and a time limit for each hold. |
| Accountability | Release manager |
| Reopen when | Any harmful effect, lost tenant boundary or material change in observability. |

### Review before adoption

- [ ] Build release evidence in order.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the release manager confirm the decision and the conditions for reopening it.

## Pattern references

- **SEC-006 · Tenant Isolation (Chapter 118)** — Scope storage, retrieval and execution to an independently verified tenant.
- **OPS-001 · Distributed Agent Tracing (Chapter 130)** — Correlate model, tool and worker spans within a run.
- **OPS-008 · Canary Deployment (Chapter 137)** — Expose a small cohort and expand only while release criteria hold.

### Further reading

- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)
- [Traces – OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/traces/)

[Open the companion project](../../compositions/hardening-a-pilot-for-production/README.md)

---

[← Previous](154-comparing-quality-latency-and-cost.md) · [Contents](../../README.md) · [Next →](156-migrating-a-live-agent-architecture.md)
