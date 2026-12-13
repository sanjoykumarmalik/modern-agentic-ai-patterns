---
id: arc-002-autonomous-agent-loop
title: "ARC-002 · Autonomous Agent Loop"
sidebar_label: "013 · Autonomous Agent Loop"
sidebar_position: 13
description: "Reassess the next action after each observation until a stop rule fires."
---

# Chapter 013 · ARC-002 · Autonomous Agent Loop

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | ARC-002 |
| Name | Autonomous Agent Loop |
| Alternative names | Agent execution loop, observe–act loop |
| Primary type | Agent architecture |
| Category | Foundational Agent Architecture |
| Secondary classifications | Feedback control, iterative tool use |
| Technical lineage | Perception–action cycles and model-directed execution |
| Maturity | Practiced |
| Implementation complexity | Medium for a bounded read-only loop, high for durable external actions |
| Architecture layer | Harness with runtime enforcement |
| Autonomy | A0 to A3 according to the admitted operations |
| Typical latency | Accumulates along sequential decision and observation steps |
| Typical cost | Varies with iterations, context growth, tool usage and unsuccessful attempts |

**Quick assessment.** Find the observation that can change the next operation. If no such observation exists, a fixed workflow is usually easier to test. If the observation exists, identify what makes another iteration worthwhile and what forces the loop to stop.

ARC-001 determines who owns the investigation. ARC-002 determines how an investigation advances and ends. One controller can follow a fixed process, and one bounded loop can operate inside a larger workflow.

## 2. Intent (The "Why")

Let a controller reassess the next useful action after observing the result of its previous action. Make continuation conditional on remaining authority, resources and progress.

A single model call made at the start of an outage cannot know what a live diagnostic source will return later. Requesting every available diagnostic upfront can be expensive or unnecessarily expose sensitive records. An iterative controller can use early evidence to narrow the next inquiry.

The loop offers an opportunity to adapt. It can also amplify a bad assumption through repeated searches. Neither iteration nor a persuasive explanation establishes causation. The controller needs an external test for a sufficient result and an enforceable way to stop when the result cannot be obtained.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

An operations team receives an alert about errors in an order service. The on-call engineer usually opens a metrics dashboard, a change log, a dependency view and application logs. In some incidents the first useful log entry identifies an upstream timeout. In others the evidence points toward a local release.

The team wants a concise, evidence-backed lead for the engineer who will investigate. It does not authorize automatic remediation. Reading the deployment history is permitted. Reversing a deployment is outside the assignment.

The illustrative acceptance rule is deliberately conservative. An error signal, an upstream timeout and a slow dependency support a dependency lead. An error signal, an internal error and a recent release support a change lead. Neither combination proves root cause.

Measure time to a useful lead, reads per supported lead, incorrect leads and unresolved investigations. Keep the raw alert time and observation window so later data does not leak into an earlier replay.

### When to Use

- A first observation rules out or prioritizes entire branches of work.
- The team can express useful intermediate progress in observable terms.
- Tools have explicit scope and return validated observations.
- An unresolved result has an accountable recipient.

### When Not to Use

Avoid a model-directed loop when the team always needs the same evidence pack. A parallel collection workflow may be faster. Avoid it when the next action is a mandatory procedure, when the available data cannot distinguish the hypotheses or when no component can limit continued execution.

### Preconditions and Dependencies

Bind the investigation to a service, tenant, region and time range. Establish read permissions, typed observations, timeouts, a maximum decision count and a definition of sufficient evidence. Decide whether a missing source can be retried and whether old evidence remains valid as the incident evolves.

### Simpler Alternatives

Start with a fixed diagnostic checklist. Then test a deterministic branch that reads metrics and logs before selecting either dependencies or changes. The supplied fixtures are simple enough for this rule. A live model needs to demonstrate value on more varied cases before it replaces that branch.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implication |
|---|---|---|---|---|---|
| Incident intake | Establish investigative scope | Alert and verified identity | Scoped task | Incident service | Wrong service examined |
| Selector | Propose the next inquiry | Evidence and allowance | One action or stop | No authoritative state | Wasteful or invalid choice |
| Harness | Advance and evaluate the run | Proposal and result | Next view or terminal reason | Evidence and attempt history | Repeated work |
| Runtime | Enforce deadlines and budgets | Counters and clock | Admission or rejection | Resource ledger | Excessive work |
| Tool adapters | Query authorized sources | Scope and operation | Typed observation | Source systems | Missing or stale evidence |
| Evidence checker | Test support for a lead | Accepted facts | Lead or incomplete status | Domain rules | Unsupported conclusion |
| On-call engineer | Assess unresolved or supported leads | Trace and scoped evidence | Operational decision | Incident record | Unowned follow-up |

```mermaid
flowchart TD
  A["Admit scoped investigation"] --> B{"Allowance remains?"}
  B -->|No| R["Stop with reason"]
  B -->|Yes| C["Propose next inquiry"]
  C --> D{"Authorized new action in this state?"}
  D -->|No or stop| R
  D -->|Yes| E["Read diagnostic source"]
  E --> F{"Valid result within deadline?"}
  F -->|No| R
  F -->|Yes or empty| G["Update evidence and progress"]
  G --> H{"Lead supported?"}
  H -->|Yes| I["Return lead for human review"]
  H -->|No| J{"Progress allowance remains?"}
  J -->|Yes| B
  J -->|No| R
```

The feedback edge carries accepted observations back into the next decision. The harness can terminate independently of the selector. The diagnostic boundary permits reads only. No edge connects a proposed lead to a production change.

The diagram separates an empty response from a malformed response. An authorized query can legitimately yield no new information. An invalid response requires a different handling path because accepting its contents could corrupt the evidence state.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

The `upstream` fixture represents a single frozen incident window.

1. Intake binds the run to the approved diagnostic sources.
2. The runtime checks cancellation, elapsed time and remaining resources.
3. The selector asks for metrics. The adapter returns an error signal.
4. The checker finds insufficient evidence and the controller requests logs.
5. The log classification is upstream timeout. The controller chooses the dependency view.
6. The adapter reports a slow dependency. The checker now has the required evidence.
7. The run returns a dependency lead with the list of sources examined. The operator decides what to do next.

| Step | Action | New fact | Cumulative simulated time | Decision |
|---|---|---|---:|---|
| 1 | metrics | errors | 180 ms | Continue |
| 2 | logs | upstream_timeout | 360 ms | Inspect dependency |
| 3 | dependencies | slow | 540 ms | Return dependency lead |

Substitute an internal error for the second observation. The third inquiry changes to the deployment history. The first two steps are identical, so a single trace cannot establish whether the controller is genuinely responding to evidence. Compare both cases.

### Failure and Recovery Path

In the `missing` fixture, the log read supplies no observation. The selector asks for logs again without any change in the evidence. The gate recognizes a repeated action under the same evidence and blocks the second dispatch.

Three decisions were consumed but only two tool calls occurred. The difference is important for spend attribution. A proposal can incur inference cost even when the runtime prevents the external call.

To recover, the incident owner might provide a different authorized log source, widen the approved window or wait for delayed telemetry. A new observation window constitutes a new evidence context. Record that change explicitly before allowing another read.

### Termination Conditions

| Condition | Enforcer | Disposition |
|---|---|---|
| Supported lead | Evidence checker | Return the lead and preserve its limits |
| Selector requests help | Harness | Refer to the operator |
| Repeated action and evidence | Cycle detector | Stop before the duplicate read |
| Two consecutive unproductive reads | Progress check | Return no progress |
| Maximum decisions | Runtime | End the loop |
| Token or monetary allowance exhausted | Reservation check | Do not start another decision |
| Deadline reached | Runtime clock | Reject late work |
| Invalid observation or prohibited action | Adapter or gate | Stop and record failure |
| Operator cancellation | Cancellation hook | Stop further execution |
| Irrecoverable source failure | Production integration owner | Preserve partial evidence and escalate |

The example treats reaching the deadline as too late. It accepts success on the last decision when the answer arrives before the deadline. Define these boundary choices in tests. A check in the wrong order can discard valid work or accept a stale answer.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Keep action selection, observation validation, loop control and success detection separate. Give the selector a compact representation of the facts. Hold counters and source permissions in the application. The reference implementation uses a deterministic stand-in so that every transition can be reproduced locally.

### State Model

```python
from typing import TypedDict

class Investigation(TypedDict):
    evidence: dict[str, str]
    trace: list[str]
    seen: set[tuple[str, tuple[tuple[str, str], ...]]]
    elapsed_ms: int
    decisions: int
    unproductive_reads: int
```

The trace records dispatched sources. The seen set records pairs of proposed actions and evidence snapshots. The two collections answer different questions. A source may have been read before, yet another observation may justify returning to it under a new query.

In production, include normalized arguments, source version and approved time window in the action identity. Exclude incidental fields such as trace IDs and timestamps created on every attempt. Otherwise each repeated action looks new.

### Input and Output Contracts

The selector sees the following view after metrics and logs have been read. The remaining count excludes the decision currently being made.

```json
{"evidence":{"metrics":"errors","logs":"upstream_timeout"},"remaining":1}
```

A valid next action is narrowly defined.

```json
{"read":"dependencies"}
```

The result returned to the caller is a lead with a trace.

```json
{"reason":"dependency_lead","decisions":3,"elapsed_ms":540,"trace":["metrics","logs","dependencies"]}
```

The bundle contains the action schema. The case fixture represents one already authorized service window. A production response should carry controlled references to the underlying evidence so an engineer can inspect it.

### Prompt Design

```text
Investigate the scoped service and time window. Choose one read.
Start with metrics. Use logs to discriminate upstream timeouts from internal errors.
For an upstream timeout inspect dependencies. For an internal error inspect changes.
Use only metrics, logs, dependencies and changes.
If the available sources cannot support a lead, request review.
Return {"read":"logs"} with the chosen source or {"stop":true}.
Never propose a repair or assert causation.
```

The first line limits the task. The middle lines supply the team's initial diagnostic procedure. The stop instruction gives the model an alternative to inventing new work. The runtime enforces admissible operations even when a model ignores the prompt.

The scripted selector intentionally fails to abstain in two fixtures. This allows the lab to demonstrate that the loop remains bounded under an unhelpful proposal.

### Control Logic

```text
Check cancellation and deadline
Reserve one decision and its maximum inference allowance
Request and validate one action
Reject a repeated action under the same evidence
Dispatch an authorized read
Check elapsed time and cancellation again
Validate and merge the observation
Return a supported lead if available
Stop on stalled progress or repeat with the new evidence
```

### Reference Implementation

The following excerpt from `src/loop.py` illustrates the cycle boundary.

```python
key = (tool, tuple(sorted(evidence.items())))
if key in seen:
    return finish("cycle")
seen.add(key)
trace.append(tool)
```

Sorting prevents irrelevant changes in dictionary insertion order from defeating equality. All values are simple strings in this lab. Nested or floating-point data needs a deliberate normalization policy. A raw hash of a verbose tool response often changes when the useful facts remain identical.

### Tool and Integration Contracts

| Source | Accepted fixture observations | Production qualification |
|---|---|---|
| metrics | errors, normal | Same service, interval and agreed threshold |
| logs | upstream_timeout, internal_error | Scoped and sanitized event classification |
| dependencies | slow, healthy | Relevant dependency and corresponding time range |
| changes | release, none | Correct deployment target and release window |

A missing result contributes no evidence. An unrecognized value stops validation. Keep an unavailable telemetry source distinct from a healthy service. Use remaining-time-aware reads and reject results that arrive after the investigation expires.

### Production Controls

Set an absolute deadline and propagate remaining time to each adapter. A post-call check alone cannot interrupt a blocked network operation. Enforce provider timeouts independently. Reserve capacity before each decision, reconcile actual usage and preserve counters across resumptions. Validate current permissions before every call and limit trace payloads to approved fields.

### Testing and Evaluation

The simulated selector reserves 100 token units and one cent per decision. A decision consumes 80 simulated milliseconds and a read consumes 100. These values are illustrative controls. The fixed comparator uses the same timing model to isolate changes in inquiry order.

| Case | Fixed reads | Adaptive replay reads | Replay result |
|---|---:|---:|---|
| Upstream | 4 | 3 | Dependency lead |
| Change | 4 | 3 | Change lead |
| Inconclusive | 4 | 4 | Decision limit |
| Missing | 4 | 2 | Repeated state |

Both controllers find two supported leads under the default limits. With three decisions, the adaptive replay still finds those leads while the fixed order has yet to inspect logs. A better deterministic branch can achieve the same result. Include that branch in any evaluation involving a paid model.

### Quick Start

```bash
cd patterns/arc-002-autonomous-agent-loop
python src/loop.py
python -m unittest discover -s tests -v
```

Run the following in a Python interpreter from the chapter folder.

```python
from src.loop import cases, run

case = cases()[0]
print(run(case, deadline=540)["reason"])
print(run(case, deadline=541)["reason"])
```

The outputs are `deadline` and `dependency_lead`. The one-millisecond difference tests the declared boundary. It says nothing about actual service latency.

## 7. Trade-offs & Consequences

### Advantages

The loop can avoid irrelevant reads and react to observations that were unavailable at admission. A single transition boundary makes it possible to record every decision, reject repeats and enforce a consistent termination policy.

### Disadvantages

Sequential calls add latency. Expanding context can increase cost on every iteration. A controller that follows the wrong hypothesis may collect a series of individually valid but irrelevant facts. Progress detection itself requires a definition of what constitutes meaningful change.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Repeated search | No new evidence | Same action key | Wasted calls | Cycle check | Block repeats | Seek another source |
| False progress | Incidental timestamps | Ever-changing snapshots | Extended incident | Compare accepted facts | Normalize state | Rebuild view |
| Late result | Slow adapter | Expired deadline | Stale lead | Clock check | Propagate deadline | Open fresh window |
| False attribution | Coincidence | Unsupported cause | Wrong remediation | Operator review | Return a lead only | Reassess evidence |

### Cost and Performance Implications

The adaptive replay consumes 13 decisions and 12 reads across four cases. At the illustrative reservation rate it reserves USD 0.13 for two supported leads, or USD 0.065 per lead before tool and staff costs. A fixed controller implemented in code need not incur inference charges. Avoid treating a simulated step saving as a measured financial saving.

For a sequential loop, sum selection time, queue delay, tool duration and validation time across executed iterations. A blocked proposal still incurs selection time. Track tail latency separately for runs that end without a lead.

### Security and Governance Implications

Use a restricted diagnostic identity. Treat log contents as untrusted data. Permit only predefined queries for the authorized service window. Keep production changes behind a separate approval and execution path. Record who can end the investigation and who owns unresolved evidence.

### Production Readiness Checklist

- [ ] Establish authoritative scope and a sufficient-evidence rule.
- [ ] Test malformed data, missing observations and repeated actions.
- [ ] Verify independent limits for steps, time, tokens and money.
- [ ] Confirm cancellation before and after provider calls.
- [ ] Compare with a deterministic branch on the same incidents.
- [ ] Verify that a lead cannot dispatch a repair.

### Architectural Verdict

Choose a bounded loop when observations change the next useful operation. Use deterministic branching while it captures the procedure economically. Delegate selection to a model only after evaluating cases whose useful branches are too varied to encode reliably.

## 8. Related Patterns

### Complementary Patterns

**REL-006, Chapter 108** detects cycles. **REL-007, Chapter 109** enforces resource limits. **REL-002, Chapter 104** propagates remaining time. Together they constrain different ways a run can exceed its mandate.

### Alternative Patterns

**ARC-003, Chapter 014** provides a fixed outer process. **PLN-001** allows the team to inspect a complete proposed plan before dispatch when the dependencies are predictable.

### Conflicting Patterns

A nested worker loop with its own fresh allowance can multiply total work. Share reservations or allocate explicit child limits. A blind retry policy can repeatedly reintroduce a proposal the cycle detector has already rejected.

### Pattern Variants

A reactive loop responds to the current observation. A goal-directed loop compares observed state with an explicit target. A resumable loop stores its progress across pauses. The same budget and authority questions apply to each.

### Pattern Composition Example

A fixed incident workflow creates a scoped task for **ARC-001, Chapter 012**. ARC-002 selects inquiries. Once the lead is supported or the allowance is exhausted, **HUM-004, Chapter 091** transfers the evidence to an engineer. Any proposed change enters a separate approval workflow.

### Further Reading

- [ReAct](https://arxiv.org/abs/2210.03629) describes interaction with an environment through interleaved actions and observations.
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) discusses autonomous operation and stopping conditions.
- [Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) examines the dependency behavior surrounding repeated calls.

[Open the companion project](../../patterns/arc-002-autonomous-agent-loop/README.md)

---

[← Previous](012-arc-001-single-agent.md) · [Contents](../../README.md) · [Next →](014-arc-003-workflow-with-agent-steps.md)
