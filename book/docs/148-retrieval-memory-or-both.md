---
id: retrieval-memory-or-both
title: "Retrieval, Memory or Both"
sidebar_label: "148 · Retrieval, Memory or Both"
sidebar_position: 148
description: "Decide which facts expire, which need provenance and which require a fresh lookup."
---

# Chapter 148 · Retrieval, Memory or Both

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**A returning customer prefers afternoon slots. Yesterday there were two appointments available. The cancellation policy changed overnight. Which of those facts can travel into the next session?**

## The customer decision

A prototype stores the entire conversation and retrieves it for every request. It preserves the preference, repeats stale availability and quotes a withdrawn rule. The storage mechanism is the same for all three facts, but their authority and expiration rules differ.

**Workshop output — Retention map.** Write a retention map by fact. Include purpose, owner, allowed use, freshness, deletion trigger and fallback. Apply permission before freshness. A perfectly current fact can still be unavailable for this customer or purpose.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Afternoon preference | Consented memory | Discard at expiry or withdrawal and ask again |
| Cancellation policy | Revisioned retrieval | Verify effective date and cite the source |
| Slot availability | Live scheduling read | Recheck before any reservation |

## Design the decision path

```mermaid
flowchart TD
  A["Context assembler"] --> B["Classify fact and purpose"]
  B --> C{"Reuse currently allowed?"}
  C -->|Yes| D["Apply source-specific rule"]
  C -->|No| E["Omit protected fact"]
  D --> F["Context manifest"]
  E --> F
```

A policy reference aged four units with lifetime five remains usable if its revision is current. At age five retrieve again. A stock record of age zero still requires a live read in this design because the resource is contested. The preference can rank alternatives but cannot authorize a booking.

### The invalidation rehearsal

At 09:00 record an afternoon preference under an approved purpose. At 09:01 index a policy with a future effective date. At 09:02 show available slots. At 09:03 withdraw the preference and book the last slot through another channel. At 09:04 start a new session.

The next response must follow four independent rules. Remove the preference from ranking. Resolve the policy effective at the decision time. Refresh the contested slot. Preserve a restricted record of which policy was previously used if retention permits. A single global cache lifetime cannot satisfy all four. Ask the team to identify every derived object that must change, including summaries, search fragments and precomputed suggestions.

### Fault injection

Withdraw permission while a cached preference remains inside its lifetime. The omit branch must precede reuse. Then simulate a disconnected source. An expired policy cannot become valid because retrieval failed. Give the customer a pending answer and route the unresolved policy question to a person.

## Work the numbers

For 1,000 sessions with 600 eligible preference hits, 400 preference reads remain. The 1,000 live availability checks remain necessary if every session requests slots. Estimate savings by fact class to avoid counting prohibited reuse.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Use a preference only to rank current choices. Verify availability and cite the current policy before describing terms.
```

```json
{
  "kind": "policy",
  "allowed": true,
  "age": 4,
  "ttl": 5,
  "revision_ok": true
}
```

```python
def decide(kind, allowed, age, ttl, revision_ok):
    if not allowed:
        return "omit"
    if kind == "stock":
        return "live read"
    if kind == "policy":
        return "cite" if revision_ok and 0 <= age < ttl else "retrieve"
    if kind == "preference" and 0 <= age < ttl:
        return "remember"
    return "discard"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"cite"` |
| 2 | age = `5` | `"retrieve"` |
| 3 | kind = `"stock"`, age = `0` | `"live read"` |
| 4 | kind = `"preference"`, allowed = `false`, age = `1` | `"omit"` |
| 5 | kind = `"preference"`, age = `5` | `"discard"` |

### Run the exercise

```bash
cd compositions/retrieval-memory-or-both
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Change only the policy revision flag at age zero. Add a rule that records whether a preference was explicitly stated or inferred. Explain which form your customer permits.

## Retention map

| Record | Agreed position |
| --- | --- |
| Decision | Remember the approved preference under its own expiry. Retrieve policy by effective revision. Query slots live and discard availability after use. |
| Accountability | Data steward |
| Reopen when | The source changes revocation or retention terms, or an external commitment relies on a cached fact. |

### Review before adoption

- [ ] Write a retention map by fact.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the data steward confirm the decision and the conditions for reopening it.

## Pattern references

- **MEM-003 · Semantic Memory (Chapter 054)** — Maintain sourced facts independent of individual exchanges.
- **KNO-001 · Retrieval-Augmented Generation (Chapter 060)** — Condition generation on passages fetched for the request.

### Further reading

- [Effective context engineering for AI agents  Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Memory overview - Docs by LangChain](https://docs.langchain.com/oss/python/concepts/memory)

[Open the companion project](../../compositions/retrieval-memory-or-both/README.md)

---

[← Previous](147-the-minimum-viable-agent.md) · [Contents](../../README.md) · [Next →](149-choosing-a-coordination-model.md)
