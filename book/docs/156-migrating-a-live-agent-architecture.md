---
id: migrating-a-live-agent-architecture
title: "Migrating a Live Agent Architecture"
sidebar_label: "156 · Migrating a Live Agent Architecture"
sidebar_position: 156
description: "Pin versions for active runs, test state migration and retire the old contract after a safe drain."
---

# Chapter 156 · Migrating a Live Agent Architecture

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**The dashboard shows zero traffic on v1. A customer still has an open v1 approval link. Is it safe to remove the reader?**

## The customer decision

A support workflow changes a free-text action into a structured request. New runs can use the new schema. A suspended run contains an approval over the old payload. Converting its fields might change what the customer accepted. Traffic migration and state migration need different evidence.

**Workshop output — Migration record.** Inventory writers, readers, queues, callbacks and pending approvals. Build old and new readers over the same protected fixtures. Compare business meaning, target, amount, scope and approval binding. Pin active runs until a reviewed conversion can preserve those invariants.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Approved old pin | Resume old reader | Keep current action checks |
| Revoked pin with unsafe conversion | Hold | Seek a new decision |
| Zero references after fence | Retire old reader | Retain approved recovery artifacts |

## Design the decision path

```mermaid
flowchart TD
  A["Migration owner"] --> B["Inspect pinned work"]
  B --> C{"Existing run present?"}
  C -->|Yes| D["Resume or review conversion"]
  C -->|No| E["Check drain and fence"]
  D --> F["Migration ledger"]
  E --> F
```

A v1 request resumes on its approved reader. New work starts on v2 after comparison passes. A fenced old writer prevents new v1 references. The retirement path waits for the last old callback and confirms the count is zero. The lab treats null pin as a fleet-level decision.

### Compare meaning across schemas

An old record contains a date string and an implicit branch time zone. The new format requires a timestamp with an explicit offset. Parsing both records successfully does not show equivalence. Retrieve the source branch and original booking intent. If the time zone cannot be resolved, mark conversion ambiguous and ask the owner for a new decision.

For each converted record preserve the source generation, converter revision, target digest and comparison result. Run the same converter twice on a copy and check that the second pass cannot apply the shift again. Restore a test copy from the pre-migration snapshot and verify the old reader before cutting over. A database backup that no remaining application can read is weak rollback evidence.

### Fault injection

If v1 is revoked, a pinned request cannot resume. A verified conversion can proceed only to an approved target and any changed action needs fresh approval. If the new route fails preflight, retaining the old route assumes it is still approved. Otherwise close admission.

## Work the numbers

At 300 outstanding records and a verified conversion rate of 25 per hour, the ideal drain takes twelve hours. Budget separately for manual reviews and delayed arrivals. Report the oldest unresolved record and remaining counts by schema.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Preserve the original action and approval references. Ask for review if conversion changes the proposed effect.
```

```json
{
  "pin": "v1",
  "new": "v2",
  "equivalent": true,
  "allowed": [
    "v1",
    "v2"
  ],
  "outstanding": 12,
  "fenced": false
}
```

```python
def decide(pin, new, equivalent, allowed, outstanding, fenced):
    if pin:
        if pin in allowed:
            return "resume " + pin
        return "convert" if equivalent and new in allowed else "hold"
    if new not in allowed or not equivalent:
        return "keep old route"
    if outstanding or not fenced:
        return "new traffic only"
    return "retire old reader"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"resume v1"` |
| 2 | equivalent = `false`, allowed = `["v2"]`, outstanding = `1`, fenced = `true` | `"hold"` |
| 3 | pin = `null`, allowed = `["v2"]`, outstanding = `1`, fenced = `true` | `"new traffic only"` |
| 4 | pin = `null`, allowed = `["v2"]`, outstanding = `0`, fenced = `true` | `"retire old reader"` |
| 5 | allowed = `["v2"]`, outstanding = `1`, fenced = `true` | `"convert"` |

### Run the exercise

```bash
cd compositions/migrating-a-live-agent-architecture
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Submit a delayed v1 callback after the count reaches zero but before the fence. The reader must stay available. Repeat with a revoked reader and a changed target to force the hold branch.

## Migration record

| Record | Agreed position |
| --- | --- |
| Decision | Pin existing work, shadow the new reader, cut over new admissions, fence the old writer and retire only after a verified drain. Keep a tested recovery reader for retained records. |
| Accountability | Migration lead |
| Reopen when | A callback arrives after the declared horizon or a transformed record loses meaning. |

### Review before adoption

- [ ] Inventory writers, readers, queues, callbacks and pending approvals.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the migration lead confirm the decision and the conditions for reopening it.

## Pattern references

- **PLT-006 · Agent Lifecycle Management (Chapter 143)** — Promote, pin and retire complete agent versions with rollback rules.
- **OPS-007 · Shadow Deployment (Chapter 136)** — Mirror permitted inputs to a side-effect-free candidate.

### Further reading

- [Persistence - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/durable-execution)
- [Shadow tests - Amazon SageMaker AI](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html)
- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)

[Open the companion project](../../compositions/migrating-a-live-agent-architecture/README.md)

---

[← Previous](155-hardening-a-pilot-for-production.md) · [Contents](../../README.md) · [Next →](157-customer-service-and-return-exceptions.md)
