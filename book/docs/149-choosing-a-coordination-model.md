---
id: choosing-a-coordination-model
title: "Choosing a Coordination Model"
sidebar_label: "149 · Choosing a Coordination Model"
sidebar_position: 149
description: "Compare parallel tasks, delegation and ownership transfer."
---

# Chapter 149 · Choosing a Coordination Model

*Modern Agentic AI Patterns*  
*Part III · Pattern Selection, Composition and Solution Architecture*  
Sanjoy Kumar Malik

**Who owns the next customer reply after a specialist joins the case? Answer that before choosing how many agents to run.**

## The customer decision

An order desk needs delivery status and payment status. Those reads are independent. Interpreting a disputed fee requires a specialist. When a formal dispute starts, a separate team may take ownership. Treating all three situations as delegation leaves the customer waiting during the handoff.

**Workshop output — Ownership agreement.** Write down the final decision owner before and after each transition. Parallel branches return evidence. A delegate returns a bounded deliverable. A transfer changes who can advance the case after an acceptance receipt is durable.

## Compare the options

| Observation | Candidate or decision | Verification |
| --- | --- | --- |
| Independent reads | Parallel join | Original owner checks required results |
| Specialist opinion | Delegate and retain | Original owner checks the recommendation |
| Formal responsibility change | Handoff | Receiver acknowledges the exact case generation |

## Design the decision path

```mermaid
flowchart TD
  A["Case owner"] --> B["Inspect transfer request"]
  B --> C{"Ownership change required?"}
  C -->|Yes| D["Wait for receiver acceptance"]
  C -->|No| E["Retain final decision"]
  D --> F["Ownership register"]
  E --> F
```

The first case joins two independent observations. The second requests specialist analysis but keeps the order desk accountable. In the third the receiving team has yet to accept. The desk owns the wait, reminders and customer communication. Only the last case changes the recorded owner.

### The two-message handoff

The current owner writes an offer containing case ID, generation, requested responsibility and an expiry. The receiver either declines or submits an acceptance for that generation. A conditional write changes the case owner and records the acceptance together. The receiver reads the committed record before sending a customer reply. The sender stops advancing the case once ownership changes.

Now lose the acceptance response. Both teams must query the same owner record. A second offer created solely because the response timed out could leave two specialists preparing incompatible resolutions. Give the original owner a deadline for unresolved offers and a route back to a supervisor. A delegate returning analysis does not need this transfer protocol because responsibility never moved.

### Fault injection

Delay the acceptance message until the request has expired. Compare its transfer ID and generation against the active offer. A late acceptance must not revive a superseded transfer. If both teams believe the other has ownership, freeze further actions and reconcile the authoritative case record.

## Work the numbers

Two independent reads taking 80 and 140 ms have a 140 ms ideal parallel critical path versus 220 ms sequentially. Include join overhead and the slower team’s waiting time. Parallel calls consume the same aggregate read work.

## Implementation workshop

Use the following inputs in parameter order. The values describe an illustrative case and the code evaluates one decision on a closed snapshot. The model, where present, can prepare evidence under this instruction.

```text
Return evidence to the current owner. Do not announce a transfer until the receiving team has accepted the case.
```

```json
{
  "independent": true,
  "specialist": false,
  "transfer": false,
  "accepted": false
}
```

```python
def decide(independent, specialist, transfer, accepted):
    if transfer:
        return "new owner" if accepted else "original owner waits"
    if specialist:
        return "delegate and retain"
    return "parallel join" if independent else "sequence"
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"parallel join"` |
| 2 | specialist = `true` | `"delegate and retain"` |
| 3 | specialist = `true`, transfer = `true` | `"original owner waits"` |
| 4 | specialist = `true`, transfer = `true`, accepted = `true` | `"new owner"` |

### Run the exercise

```bash
cd compositions/choosing-a-coordination-model
python3 main.py
sh verify.sh
```

The first case supplies the reference values for the comparison table. The offline runner checks each expected result twice and verifies that the original inputs remain unchanged. Use a copy of the fixture for the next exercise.

Send the same acceptance twice, then deliver an acceptance for an older generation. Define the expected owner after each event and test the conditional update in the case store.

## Ownership agreement

| Record | Agreed position |
| --- | --- |
| Decision | The order desk owns evidence gathering and delegated analysis. The dispute desk becomes accountable only after a conditional ownership update succeeds. |
| Accountability | Service manager |
| Reopen when | A transfer can leave both teams authorized to issue the final response. |

### Review before adoption

- [ ] Write down the final decision owner before and after each transition.
- [ ] Reproduce the failure in a controlled environment and record the observed branch.
- [ ] Have the service manager confirm the decision and the conditions for reopening it.

## Pattern references

- **EXE-008 · Fan-Out and Fan-In (Chapter 086)** — Dispatch independent work and join under a completeness rule.
- **MAC-005 · Agent Delegation (Chapter 075)** — Lend a specialist a scoped task while retaining responsibility.
- **MAC-004 · Agent Handoff (Chapter 074)** — Transfer active ownership with a bounded case record.

### Further reading

- [Parallel workflow state - AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html)
- [Use multi-agent collaboration with Amazon Bedrock Agents - Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html)

[Open the companion project](../../compositions/choosing-a-coordination-model/README.md)

---

[← Previous](148-retrieval-memory-or-both.md) · [Contents](../../README.md) · [Next →](150-autonomy-by-risk-class.md)
