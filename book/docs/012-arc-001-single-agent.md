---
id: arc-001-single-agent
title: "ARC-001 · Single Agent"
sidebar_label: "012 · Single Agent"
sidebar_position: 12
description: "Give one controller ownership of tool choice and completion."
---

# Chapter 012 · ARC-001 · Single Agent

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | ARC-001 |
| Name | Single Agent |
| Alternative names | Single-agent architecture, single-agent system |
| Primary type | Agent architecture |
| Category | Foundational Agent Architecture |
| Secondary classifications | Centralized task control, tool-mediated investigation |
| Technical lineage | Single-controller systems and model-directed tool use |
| Maturity | Practiced |
| Implementation complexity | Medium for scoped enterprise integrations |
| Architecture layer | Agent harness, supported by runtime and tool adapters |
| Autonomy | A0 through A3, subject to operation-level grants |
| Typical latency | Sequential model and tool time accumulates per decision |
| Typical cost | Conditional on decision count, context size and tool charges |

One controller owns the unresolved task, chooses each inquiry and decides when enough evidence exists to finish or refer the case. It can use several tools, model endpoints and deterministic checks. Count independent owners of the task when classifying the design. A second model used to translate an answer does not necessarily create a second agent.

**Quick assessment.** Choose this pattern when one role can interpret the relevant evidence, the next inquiry varies with the evidence and the task has a clear completion rule. Start with a fixed search if a stable order resolves the same cases inside the operating limits.

## 2. Intent (The "Why")

Give one controller responsibility for a task whose next useful step depends on what earlier inquiries reveal. Keep evidence, remaining authority and completion criteria coherent throughout the investigation.

A single prompt cannot examine a provider response that has yet to arrive. Supplying every possible record upfront can add cost, increase unnecessary data exposure and require reads that a simpler case would never need.

A single agent can request evidence incrementally. It also gives the operations team one run to inspect when a case goes wrong. It cannot guarantee that the first inquiry is economical, that a tool returned the correct record or that the final disposition is justified. The application must check those claims.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

A connected-device support desk receives a message saying “My new unit still won't connect. Is this the outage everyone's talking about?”

The desk can inspect a subscription, a shipment and a known-incident register. The operator normally checks several systems and routes the case to renewal, delivery or technical support. A known service incident can explain an access problem only after the account is active and the unit has been delivered.

This illustrative procedure contains a trap. The customer mentioned an outage. An outage really is open. The device, however, is still in transit. A controller that stops after finding a plausible incident sends the customer to the wrong queue.

The implementation allows a single controller to choose the order of inquiry. A domain function checks whether the evidence supports one of four dispositions. The business objective is correct first assignment with minimal unnecessary reads. No tool in this investigation can change a subscription or place an order.

### When to Use

- One team owns the decision and can define the evidence required to close it.
- The available inquiries share a business scope and the permitted tools can be narrowed per case.
- Later observations materially change which question is worth asking.
- A coherent case history is more useful than separate specialist conversations.

### When Not to Use

Avoid adding an agent when a known dependency order settles every case at lower cost. Avoid concentrating authority when an independent reviewer must approve the outcome or when the necessary data cannot be exposed to a common controller. A single agent with two role prompts cannot supply organizational separation of duties.

### Preconditions and Dependencies

Identify an authenticated case scope, permitted operations, typed results, stop conditions and a queue for unresolved work. Establish the meaning of missing evidence for each source. A shipment that cannot be found is different from a confirmed pending shipment.

### Simpler Alternatives

Try an ordered series of API reads. Check subscription first, shipment second and incident last. A one-call classifier can extract the reported symptom if the original message is unstructured. The lab compares the ordered baseline with a controller that follows the reported symptom. The fixed order wins on this small workload, an important reason to measure before adopting the pattern.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | State owner | Consequence of failure |
|---|---|---|---|---|---|
| Support application | Establish scope | Verified caller and case | Bound context | Case service | Wrong account examined |
| Single controller | Choose next inquiry or stop | Topic and validated evidence | Proposal | Harness owns working state | Irrelevant or repeated read |
| Admission gate | Check permissions and limits | Proposal and current grants | Admit or block | Runtime | Unauthorized dispatch |
| Read adapters | Retrieve scoped records | Trusted case key | Typed observations | Provider systems | Missing or inconsistent evidence |
| Domain validator | Enforce disposition rules | Verified observations | Queue or incomplete verdict | Domain team owns rules | Incorrect assignment |
| Run recorder | Preserve decisions and stop codes | Selected events | Trace | Operations | Unexplained result |

```mermaid
flowchart TD
  U["Scoped support case"] --> S["Initialize run"]
  S --> B{"Budget and permission available?"}
  B -->|No| R["Stop for review"]
  B -->|Yes| A["Single agent proposes inquiry"]
  A --> G{"Valid new read?"}
  G -->|No or stop| R
  G -->|Yes| T["Scoped provider adapter"]
  T --> V{"Valid case and evidence?"}
  V -->|No| R
  V -->|Yes| W["Update working state"]
  W --> C{"Disposition supported?"}
  C -->|No| B
  C -->|Yes| O["Return verified queue"]
```

The selector proposes an operation. The gate controls dispatch across the provider boundary. Only validated observations enter the working state. The domain validator terminates the task as soon as the evidence suffices. A single controller owns the investigation even though several components can stop unsafe work.

There is no approval node because the example returns an advisory queue code. Automatic changes to an account require a separate authorization decision. The model's ability to mention a tool never creates a grant.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

Follow synthetic case C3.

1. The application binds the caller to C3 and normalizes the topic to `outage`.
2. The runtime supplies three permitted reads and a maximum of three decisions.
3. The selector requests the incident register. The adapter reports an open incident.
4. The validator finds insufficient evidence. Neither active entitlement nor delivery has been established.
5. The selector requests subscription status. The scoped record says active.
6. The controller requests shipment status. The scoped record says pending.
7. The domain rule returns `delivery_review`. The harness terminates without another model call.
8. The support application can present the proposed routing to the operator.

| Decision | Proposal | Validated observation | Remaining decisions | Verdict |
|---|---|---|---:|---|
| 1 | incident | open | 2 | Incomplete |
| 2 | subscription | active | 1 | Incomplete |
| 3 | shipment | pending | 0 | Delivery review |

The trace records external choices and observations. It also shows a wasted read. The incident was real but irrelevant once the shipment status became known.

### Failure and Recovery Path

Suppose the shipment adapter returns a record for C2. The validator rejects the observation and ends with `unverified`. Preserve the mismatch for authorized investigation. Do not treat the absence of usable evidence as a delivered shipment.

If the tool is temporarily unavailable, a bounded retry can be added under the shared deadline and attempt budget. The supplied lab stops on an unusable record. It provides no automatic retry. In a deployed service, send the case to the responsible queue with the verified facts and the remaining uncertainty.

### Termination Conditions

| Condition | Enforcer | Action |
|---|---|---|
| Evidence sufficient | Domain validator | Return a supported disposition |
| Selector abstains | Harness | Return review |
| Repeated, malformed or forbidden proposal | Action gate | Block before provider access |
| Wrong case or invalid status | Adapter validator | Stop as unverified |
| Decision ceiling reached | Runtime loop | Return budget stop |
| Operator cancellation | Cancellation hook | Stop before the next read |
| Deadline, token or monetary limit | Production runtime | Reject further reservations and disclose incomplete work |
| Consequential action proposed | Read-only boundary | Deny and use a separately authorized process |

The finite source set prevents endless successful exploration. A consumed read cannot be proposed again in this run. The count limit remains necessary because a future extension may introduce additional sources. Wall-clock and inference ceilings require production controls outside the offline selector.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Keep one function responsible for advancing the investigation. Inject the next-action selector as a dependency. This lets the engineer compare a fixed order, a scripted replay and a live model against the same domain validator.

The bundle uses an offline selector that prioritizes incidents for outage reports. It illustrates one plausible sequence of model proposals. It does not infer from customer text or establish the performance of any model.

### State Model

The case service owns identity and grants. The controller needs a much smaller view. A typed representation of that view is shown below.

```python
from typing import TypedDict

class View(TypedDict):
    topic: str
    seen: dict[str, str]
    available: tuple[str, ...]
```

A run also keeps a counter and an ordered trace. Pass a copy of the evidence to the selector. Build the provider request using trusted case data retained by the caller. No customer identifier is required in the proposal.

### Input and Output Contracts

An example view before the last read is shown below. JSON represents the tuple as an array.

```json
{
  "topic": "outage",
  "seen": {"incident": "open", "subscription": "active"},
  "available": ["shipment"]
}
```

The expected proposal is a single field.

```json
{"read": "shipment"}
```

The application returns the following result for C3.

```json
{"code":"delivery_review","calls":3,"trace":["incident","subscription","shipment"]}
```

The schema in `schemas/proposal.json` permits exactly one read name or an explicit stop. A schema-valid read still needs a current grant and must be available at this step.

### Prompt Design

```text
You triage an access problem for a connected device. Return one JSON object.
Choose one untried read from available. Use the topic and seen statuses.
Prioritize facts that can settle the case early.
If no useful authorized read remains return {"stop":true}.
Otherwise return {"read":"subscription"}, {"read":"shipment"} or {"read":"incident"}.
Never provide a case identifier, propose a write or claim a resolution.
```

The goal narrows the task. The available set discourages repetition. The explicit stop permits abstention. The final line separates choosing an inquiry from asserting a result. The caller supplies the view as structured data and validates the returned object independently.

### Control Logic

```text
While a decision remains and the run is active
  Build the permitted untried set
  Charge a decision and request one proposal
  Reject malformed, repeated or unauthorized actions
  Stop on abstention or cancellation
  Read the selected source within the bound case
  Validate the returned identity and status
  Update evidence and evaluate the disposition
  Return immediately if the evidence suffices
Return an unresolved disposition
```

### Reference Implementation

The key function is deliberately independent of the order in which observations arrived. This executable excerpt is used in `src/agent.py`.

```python
def verdict(e):
    if e.get("subscription") == "expired":
        return "renewal_review"
    if e.get("subscription") == "active":
        if e.get("shipment") == "pending":
            return "delivery_review"
        if e.get("shipment") == "delivered":
            if e.get("incident") == "open":
                return "known_incident"
            if e.get("incident") == "clear":
                return "technical_review"
    return None
```

An open incident alone returns no verdict. A pending shipment with an active subscription settles the case without checking the incident. The result is a routing decision. It does not assert a technical root cause.

### Tool and Integration Contracts

| Read | Valid statuses | Additional validation |
|---|---|---|
| subscription | active, expired | Match case and applicable entitlement |
| shipment | pending, delivered | Match case and device order |
| incident | open, clear | Match applicable service region and time window |

The demo checks case identity and allowed status values. Actual device, regional and temporal checks must be implemented by the integration. Scope the incident lookup to the customer's service, authenticate the caller and bound each network call by the remaining deadline. A timeout cannot be converted into a clear incident status.

### Production Controls

Keep administrative tools outside the selector's capability set. Persist state when the investigation must survive a restart. Reserve model and tool allowances before dispatch. Recheck authorization after pauses. Export selected source names, timing and verdicts without copying customer messages. Require operator intervention when the evidence conflicts or the case crosses into an account change.

### Testing and Evaluation

The four synthetic cases include an expired subscription, a genuine incident match, an incident confounded by pending delivery and an unresolved technical issue requiring staff. The expected queue is held outside the selector view.

| Controller | Correct assignments | Reads | Decision steps |
|---|---:|---:|---:|
| Fixed provider order | 4 of 4 | 9 | 9 |
| Topic-first replay | 4 of 4 | 10 | 10 |

Both paths are local code. The fixed path needs no model calls. In a model-backed version each selector step could require an inference. The replay gives an accounting example, not a forecast.

The regression suite also injects an extra identifier, a repeated tool, a denied grant, cancellation and a mismatched record. Require zero wrong-case assignments and zero unauthorized reads in these fixtures. Evaluate a larger held-out workload before deciding whether a live selector improves first assignment.

### Quick Start

Start at the repository root.

```bash
cd patterns/arc-001-single-agent
python src/agent.py
python -m unittest discover -s tests -v
```

To reproduce the cost of the unnecessary first inquiry, run the following in Python from that directory.

```python
from src.agent import cases, fixed, run

case = cases()[2]
print(run(case, limit=2)["code"])
print(run(case, fixed, limit=2)["code"])
```

The replay returns `budget`. Fixed search returns `delivery_review`. Reaching the limit changes a previously harmless ordering difference into an unresolved case.

## 7. Trade-offs & Consequences

### Advantages

One controller gives the team one task history, one place to inspect completion and one place to enforce decision limits. A developer can replace the selector without changing the evidence contract. Independent customer cases can run concurrently without introducing specialist-to-specialist coordination inside each case.

### Disadvantages

A growing tool set makes selection harder. Accumulated context can increase inference cost. Serial inquiries extend response time. A single controller with overly broad access can combine information that the organization intended to keep separate. A mistaken initial framing can influence every later step.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Premature incident attribution | Salient outage | Missing delivery check | Wrong queue | Required evidence test | Domain verdict | Reopen case |
| Repeated inquiry | Stale context | Same source twice | Excess cost | Trace check | Untried set | Refer with evidence |
| Wrong record | Adapter scope defect | Case mismatch | Data exposure | Identifier comparison | Source enforcement | Stop and investigate |
| Budget stop | Poor ordering | Useful source left unread | Extra review | Compare paired paths | Improve baseline | Transfer case |

### Cost and Performance Implications

With three sequential decisions, the critical path includes three selector latencies, three tool latencies and validation overhead. Assuming 300 ms per model call, 100 ms per read and 20 ms of total overhead, the illustrative time is 1,220 ms. These are assumptions.

If a live selector reproduced ten decisions at USD 0.002 each and each read cost USD 0.001, four correct assignments would cost USD 0.030 in direct variable charges, or USD 0.0075 each. The fixed baseline would spend USD 0.009 on reads, or USD 0.00225 per assignment. Include review labor and actual token usage in the field comparison.

### Security and Governance Implications

The actor, case and granted operations belong to the application. Keep raw tool responses out of subsequent prompts when normalized statuses suffice. Ensure the domain owner approves the evidence rules. Audit any change that permits the controller to perform an external write.

### Production Readiness Checklist

- [ ] Prove each disposition against reviewed evidence.
- [ ] Verify scope at the provider and reject mismatched results.
- [ ] Enforce time, decision and spend ceilings outside the model.
- [ ] Rehearse cancellation, denied reads and handoff.
- [ ] Compare first assignment, review burden and cost with the ordered baseline.

### Architectural Verdict

Retain fixed order for this fixture set. Adopt a single investigating agent when field evidence shows that changing the inquiry sequence resolves cases a stable workflow cannot handle economically. Keep one owner until a demonstrated authority, context or coordination problem justifies splitting the task.

## 8. Related Patterns

### Complementary Patterns

**ARC-002, Chapter 013** describes how to advance the loop. **TOL-006, Chapter 049** checks observations. **ARC-007, Chapter 018** limits what the controller may do.

### Alternative Patterns

**ARC-003, Chapter 014** fits a stable process with a bounded area of discretion. **MAC-001, Chapter 071** becomes relevant when independent assignments require separate workers and a synthesis step.

### Conflicting Patterns

Combining one authoritative controller with an independent supervisor that can silently reclassify the same case creates two completion owners. Specify whether the supervisor can only veto, whether it may replace the result or whether ownership transfers explicitly.

### Pattern Variants

A read-only investigator returns advice. An action-capable agent may request a scoped change behind an authorization boundary. A conversational variant requests missing information from the caller. Each retains a single controller for the active task.

### Pattern Composition Example

Route structured access requests through **ARC-006, Chapter 017**. Send only ambiguous cases to ARC-001. Apply TOL-006 to every observation and refer incomplete cases through HUM-004. Compare the complete route with the original support process, including time spent by reviewers.

### Further Reading

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) discusses model-directed operation and when simpler approaches suffice.
- [ReAct](https://arxiv.org/abs/2210.03629) describes interaction between actions and observations. A single agent can use that technique or another decision strategy.
- [Model Context Protocol tools specification](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) offers a versioned example of tool declarations and validation responsibilities.

[Open the companion project](../../patterns/arc-001-single-agent/README.md)

---

[← Previous](011-how-forward-deployed-engineers-should-use-this-catalogue.md) · [Contents](../../README.md) · [Next →](013-arc-002-autonomous-agent-loop.md)
