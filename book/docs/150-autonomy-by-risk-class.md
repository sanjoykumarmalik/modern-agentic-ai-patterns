---
id: autonomy-by-risk-class
title: "Autonomy by Risk Class"
sidebar_label: "150 · Autonomy by Risk Class"
sidebar_position: 150
description: "Map action reversibility and sensitivity to approval, escalation and intervention rights."
---

# Chapter 150 · Autonomy by Risk Class

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**A draft, an internal tag and a customer-facing commitment may all come from one conversation. Granting autonomy to the entire conversation hides the risk of the last step.**

## The customer decision

A service team wants to automate triage. A reversible internal label is within scope. A message carrying sensitive details needs a bound approval even if it can later be deleted. A prohibited disclosure remains outside the workflow under every approval state.

**Workshop output — Authority schedule.** Create an action register with scope, reversibility, sensitivity, approver, expiry and intervention owner. Assign the autonomy level per action. A0 informs, A1 proposes, A2 requires approval and A3 operates inside a revocable grant. Risk and autonomy are separate axes.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Read-only low impact | R1 and A0 | Return only permitted evidence |
| Reversible internal label | R2 and bounded A3 | Record old value and support reversal |
| Consequential action | R3 and A2 | Require a fresh action-specific receipt |

## Design the decision path

```mermaid
flowchart TD
  A["Action adapter"] --> B["Resolve current grant"]
  B --> C{"In scope and active?"}
  C -->|Yes| D["Apply risk rule"]
  C -->|No| E["Deny operation"]
  D --> F["Decision record"]
  E --> F
```

The exercise assumes the action is already proposed. A reversible ordinary action passes under its narrow grant. A sensitive action waits. A consequential one proceeds once with matching approval. The approval flag stands for a validated receipt covering actor, resource, payload, expiry and policy generation.

### An approval is a narrow grant

Draft a sample receipt for changing the delivery label on order 73 from standard to priority. Bind the action type, order, old value, new value, requester, approver, expiry and rule revision. Change only the order number to 74. A valid signature on the original receipt still covers order 73. The adapter must compare the request with the signed scope before consumption.

Repeat the exercise with an unchanged payload and a newly revoked requester. The binding still matches but the underlying permission has disappeared. This is why a release test needs both mutation and revocation cases. A person with intervention rights must also be able to stop pending work without needing the model to cooperate.

### Fault injection

Revoke the grant after approval and before dispatch. The denial must take precedence. Treat out-of-scope R4 work as a refusal requiring a scope decision by the accountable owner. Reissuing an approval cannot enlarge the underlying grant. If a tool has already committed, initiate the agreed remedy separately.

## Work the numbers

At 200 proposed actions daily and 15% requiring four minutes of review, budget two reviewer hours before escalations. Record queue age and expired approvals. Throughput targets must not drive automatic approval.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Describe the proposed change and affected resource. State when staff review is pending. Never represent an approval as completed execution.
```

```json
{
  "in_scope": true,
  "sensitive": false,
  "reversible": true,
  "approved": false,
  "revoked": false
}
```

```python
def decide(in_scope, sensitive, reversible, approved, revoked):
    if revoked or not in_scope:
        return "deny"
    if sensitive or not reversible:
        return "one approved action" if approved else "wait"
    return "bounded action"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"bounded action"` |
| 2 | sensitive = `true` | `"wait"` |
| 3 | reversible = `false`, approved = `true` | `"one approved action"` |
| 4 | sensitive = `true`, reversible = `false`, approved = `true`, revoked = `true` | `"deny"` |
| 5 | in_scope = `false`, approved = `true` | `"deny"` |

### Run the exercise

```bash
cd compositions/autonomy-by-risk-class
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Change the target after approval. Explain why the fixture must now receive approved as false. Add a spent receipt and demonstrate rejection of a second use.

## Authority schedule

| Record | Agreed position |
| --- | --- |
| Decision | Keep the label automatic, limit the model to drafting sensitive messages and require the designated reviewer for release. Operations can suspend the action class immediately. |
| Accountability | Process owner |
| Reopen when | An effect cannot be reversed within the promised window or the data class changes. |

### Review before adoption

- [ ] Create an action register with scope, reversibility, sensitivity, approver, expiry and intervention owner.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the process owner confirm the decision and the conditions for reopening it.

## Pattern references

- **ARC-007 · Bounded Autonomy (Chapter 018)** — Constrain the permitted action space by scope and consequence.
- **HUM-003 · Approval Gate (Chapter 090)** — Bind expiring consent to the exact proposed operation before commit.
- **SEC-001 · Policy-Enforced Execution (Chapter 113)** — Evaluate the precise action and current context at the enforcement point.

### Further reading

- [Interrupts - Docs by LangChain](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [Return control to the agent developer by sending elicited information in an InvokeAgent response - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-returncontrol.html)

[Open the companion project](../../compositions/autonomy-by-risk-class/README.md)

---

[← Previous](149-choosing-a-coordination-model.md) · [Contents](../../README.md) · [Next →](151-pattern-dependencies-and-compatibility.md)
