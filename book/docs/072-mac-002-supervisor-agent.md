---
id: mac-002-supervisor-agent
title: "MAC-002 · Supervisor Agent"
sidebar_label: "072 · Supervisor Agent"
sidebar_position: 72
description: "Inspect ongoing work and intervene or redirect specialists."
---

# Chapter 072 · MAC-002 · Supervisor Agent

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | MAC-002 |
| Name | Supervisor Agent |
| Alternative names | Supervisory agent, specialist oversight |
| Primary type | E · Research-derived structure |
| Category | Multi-Agent Collaboration |
| Secondary classifications | Progress monitoring, bounded intervention |
| Technical lineage | Supervisory control and managed collaborator architectures |
| Maturity | Emerging |
| Implementation complexity | Medium for one observed worker, high for concurrent interventions |
| Architecture layer | Agent runtime and execution policy |
| Supported autonomy | A1 advisory work with bounded read-only redirection |
| Typical latency impact | Checkpoint evaluation on the worker's critical path |
| Typical cost impact | Progress events and optional supervisory inference |

**Five-minute assessment.** Open a stalled execution and hide the generated narrative. Can the desk lead identify the last useful result, the next missing item and a safe intervention from observable events alone? If the team can see only elapsed time, instrument the worker before adding a supervisor.

## 2. Intent (The "Why")

Inspect work while it is underway and intervene when observable progress, policy or the remaining budget warrants a change. An initial assignment cannot predict whether a specialist will keep retrieving the same evidence.

The supervisor needs permission to continue, redirect, stop or request review. It does not need access to private reasoning. An intervention can limit waste and help recover incomplete work. It cannot create evidence that the governing source lacks.

## 3. Motivation & Use Cases (The "When")

The contract specialist from [Chapter 071](071-mac-001-orchestrator-worker.md) keeps returning the service scope from terms26. The adviser also needs the applicable exclusion record. Each search succeeds technically. The handoff remains incomplete.

### Real-World Scenario

The FDE reconstructs two runs with the desk lead. In the first the specialist needs a single reminder to inspect the exclusion section. In the second the exclusion has no indexed entry. Repeating the reminder consumes the remaining time and leaves the reviewer no better informed.

The team defines progress as a newly verified evidence category for the current case. Two consecutive observations without a new category permit one redirect. A second stall sends the case to staff. This is a local trial policy. Its value depends on how often a redirect recovers evidence and how often it interrupts useful investigation.

### When to Use

Use a supervisor when work lasts long enough to intervene, intermediate results can be independently checked and there is a meaningful alternative to simply waiting. Examples include a researcher covering required jurisdictions or a support assistant collecting a specific set of records.

### When Not to Use

For a single short lookup use a timeout. For fixed obligatory steps use an explicit workflow. If the supervisor can only restate the original instruction, a retry limit may be sufficient. Avoid relying on a model to override a denial or extend a hard deadline.

### Preconditions and Dependencies

Define accepted progress events, trusted event producers and explicit terminal states. Establish who may redirect an active worker and how to fence obsolete attempts. A worker must support checkpoints or cancellation. Without either capability an intervening supervisor can accidentally start a second investigation while the first continues.

### Simpler Alternatives

Replay historical traces against a fixed event cap and a deterministic missing-item check. Introduce language interpretation only where progress is genuinely ambiguous and human labels support the additional cost. The companion implements the deterministic control policy so an agent proposal can later be compared against it.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Approved task and limits] --> B[Worker checkpoint]
  B --> C[Validate source and evidence event]
  C -->|Invalid| D[Stop and isolate]
  C -->|Valid| E[Update verified coverage]
  E -->|Complete| F[Ready for handoff review]
  E -->|Incomplete| G{Capacity remains?}
  G -->|No| H[Human review]
  G -->|Yes| I{Stalled?}
  I -->|No| B
  I -->|Yes| J{Redirect unused?}
  J -->|No| H
  J -->|Yes| K[Target one missing category]
  K --> B
```

A checkpoint can finish the work on the last allowed observation. A scope violation takes precedence even if that observation appears to complete the evidence set. The redirect changes the focus of the next step within the same approved source.

| Participant | Responsibility | Input | Output | Owns | Failure implication |
|---|---|---|---|---|---|
| Assignment owner | Set obligations | Case and policy | Required categories | Definition of done | Wrong goal |
| Specialist | Attempt bounded reads | Current target | Candidate evidence | Local search | Repetition |
| Evidence adapter | Validate findings | Source and passage | Trusted category event | Provenance | Fabricated progress |
| Supervisor | Assess progress | Events and state | Continue or redirect | Intervention policy | Oscillation |
| Runtime | Enforce limits | Decision and allowance | Permitted next step | Cancellation and budget | Runaway execution |
| Reviewer | Resolve missing items | Evidence and gaps | Disposition | Exception decision | Unsupported closure |

## 5. Collaboration & Execution Flow (The "How")

Track what changed since the last accepted checkpoint. Tool success, token volume and a long explanation are poor substitutes for an additional verified finding.

### Successful Execution

1. Bind the assignment to terms26. Require scope and exclusion. Reserve at most five observations and one redirect.
2. The first validated event supplies scope. Add it to the covered set and reset the stall counter.
3. The second event repeats scope. It consumes an observation and increases the counter to one.
4. The third repeats scope again. The supervisor requests the missing exclusion and records that the redirect has been spent.
5. The fourth supplies exclusion from the same authority. Mark the evidence ready and cease observation.
6. Return the packet for the parent to inspect. Ready means the required categories have evidence. A contract reviewer still decides the business consequence.

### Failure and Recovery Path

Replay four empty findings. The first pair triggers a redirect. The second pair triggers review while one observation remains. That unused capacity is deliberate. The policy has exhausted its intervention options.

If a specialist switches to the repair manual, stop immediately. A valid-looking scope field from another collection cannot contribute to coverage. In production isolate the offending result, cancel pending work and ask the access owner whether any unauthorized read actually occurred. Checking a returned event is too late to prevent the original read. The adapter must enforce permissions before dispatch.

### Termination Conditions

The runtime checks policy first, completion second and the observation cap third. At most one redirect is available. A second stall or a prematurely ended stream produces review. No redirect resets the overall budget. The simulator reads a finite list. A live coordinator must separately enforce a wall-clock deadline even when no events arrive, stop on grant withdrawal or reviewer takeover and charge all inference and reads to one shared allowance.

## 6. Implementation & Prompt Mechanics

Treat the supervisor as a consumer of verified state changes. Keep the progress measure small enough for an operator to reproduce an intervention from recorded events.

### Implementation Strategy

Begin with a monotone set of verified categories for one immutable source revision. Adding a previously unseen category counts as progress. A repeated category or an empty result does not. A corrected document revision invalidates that assumption. Close the old attempt and rebuild coverage against the new revision.

Separate repeated attempts from repeated delivery of one message. A new search that returns the same record consumes a step. A duplicate network delivery of the same event should be discarded by event ID before applying the policy. The lab assumes each entry represents a distinct completed attempt.

### State Model

```python
from typing import TypedDict

class Checkpoint(TypedDict):
    task_id: str
    generation: int
    observed: int
    seen: set[str]
    stalls: int
    redirected: bool
```

Persist the last accepted sequence number and terminal state alongside this checkpoint. Serialize the set as a sorted array. Use a conditional write against the current generation when recording a redirect so two supervisors cannot exercise the same allowance. Store the dispatch intent with that update.

### Input and Output Contracts

An event consists of a source and a verified category. The empty string denotes an attempted read with no new finding. The fixture represents trusted adapter output after structural validation.

```json
[["terms26","scope"],["terms26","scope"],["terms26","scope"],["terms26","exclusion"]]
```

```json
["continue","continue","redirect:exclusion","ready"]
```

The trace ends in ready, stop or review. An exhausted input stream may add a terminal review after the final event decision. Count consumed events separately from the length of a decision log. A production event should include task ID, generation, event ID, source revision and a verifiable locator. Reject malformed envelopes before passing them to the policy.

### Prompt Design

An optional agent can propose which missing category to target when several remain. The runtime alone decides whether a redirect is permitted.

```text
System: Recommend the next focus for one read-only specialist.
Choose one category from the supplied missing list that the approved
source can address. If no defensible target exists, propose review.
Return JSON with action and target only. Allowed actions are redirect
and review. Use an empty target for review. Do not change sources,
request more time, infer findings or emit instructions for tools.
Missing categories: {{missing}}
Approved source capabilities: {{capabilities}}
Verified event summaries: {{events}}
```

A narrow output lets the runtime reject unknown actions, completed targets and attempts to change authority. A free-form supervisor message passed directly to a worker could carry untrusted instructions from an earlier result. Construct the worker's actual instruction from an approved template and a validated target.

### Control Logic

```pseudocode
for each checkpoint within the original allowance
    stop on disallowed source or unexpected evidence category
    update coverage and consecutive stalls
    return ready on full coverage
    return review when the allowance is exhausted
    on a stall redirect once, then require review
    otherwise permit the next step
return review if the event stream ends early
```

### Reference Implementation

The following standard-library function replays a list of observations. It selects the first missing category in sorted order when a redirect is allowed. The function records a proposed intervention. It does not cause the next prerecorded observation.

```python
def supervise(events, cfg):
    required = set(cfg["required"])
    seen, actions = set(), []
    stalls = 0
    redirected = False
    for source, fact in events[:cfg["budget"]]:
        if source not in cfg["allowed"] or (fact and fact not in required):
            return actions + ["stop"]
        if fact and fact not in seen:
            seen.add(fact)
            stalls = 0
        else:
            stalls += 1
        if seen == required:
            return actions + ["ready"]
        if len(actions) + 1 == cfg["budget"]:
            return actions + ["review"]
        if stalls >= cfg["stalls"]:
            if redirected:
                return actions + ["review"]
            redirected = True
            stalls = 0
            actions.append("redirect:" + sorted(required - seen)[0])
        else:
            actions.append("continue")
    return actions + ["review"]
```

Each nonterminal iteration appends exactly one action. That invariant makes the budget comparison valid in this implementation. A service emitting extra diagnostic actions must instead maintain a dedicated observation counter. Validate configuration at deployment, including positive limits and a nonempty set of required categories.

### Tool and Integration Contracts

Use `checkpoint(task, generation, sequence, event_id, evidence_ref)` to submit an observation. Resolve the evidence reference inside the authorized case. Return a decision ID and the permitted next target. Require worker acknowledgement before dispatching more work. A duplicate decision ID should reproduce the previous acknowledgement without scheduling another read.

For an illustrative five-second task reserve 500 ms for final persistence and review routing. Stop issuing work when the remaining 4.5-second execution window cannot accommodate another read. Check deadlines independently of the event handler. A silent worker must not hold a supervisor indefinitely.

### Production Controls

Run one active decision writer per task generation or use conditional updates. Limit outstanding reads so a redirect has practical effect. Record the categories before and after each decision, remaining budget, worker acknowledgement and termination reason. Restrict access to evidence locators. Alarm on repeated late acknowledgements and on a rise in human reviews after a policy change.

### Testing and Evaluation

The suite enumerates 1,365 traces of length zero through five over four observations. It checks terminal outcomes, the one-redirect limit and evidence requirements for readiness. Targeted tests cover recovery, repeated stalls, foreign sources, unknown categories, empty input, last-step success and a result arriving beyond the budget.

For a thirty-minute assessment replay ten stalled cases. Compare a fixed five-step cap against early review and one redirect. Label unnecessary interventions and useful work lost to early stopping. Recorded traces can establish when the policy would intervene. To measure whether intervention actually helps, run a controlled pilot in which the worker receives the redirect. Count verified completions per eligible stalled case and additional reads per recovery. Require zero releases after a policy stop.

### Quick Start

Start at the repository root.

```sh
cd patterns/mac-002-supervisor-agent
python3 main.py
sh verify.sh
```

The first trace reaches ready after one redirect. The second ends in review. The third stops on an unapproved source. Reduce the observation budget to three and rerun the first case. Review now replaces the redirect because no step remains to use it. Restore five before verification.

## 7. Trade-offs & Consequences

Intervention only pays when the supervisor can recognize useful progress and has a better next move available.

### Advantages

Early detection can reserve time for staff, expose repeated reads and focus a specialist on missing evidence. A decision trace gives operators a reproducible account of why work stopped.

### Disadvantages

Frequent checks add latency. A poor progress measure penalizes legitimate exploration. Workers may optimize for producing category labels instead of useful evidence if the verifier trusts self-reports. Multiple controllers can undermine each other's decisions.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| False progress | Worker self-certifies | New labels without support | Incomplete handoff | Resolve evidence | Independent validation | Rebuild coverage |
| Premature review | Duplicate delivery | Stall count jumps | Wasted staff time | Compare event IDs | Deduplicate first | Replay unique events |
| Redirect storm | Concurrent supervisors | Multiple targets issued | Excess work | Check decision generation | Conditional update | Cancel obsolete jobs |
| Endless wait | Silent worker | No checkpoint arrives | Deadline breach | Independent timer | Enforce expiry | Fence attempt and escalate |

### Cost and Performance Implications

Assume five possible reads at $0.01 each and four supervisory checks at $0.002 each. Stopping after four reads costs $0.048 versus $0.05 for five unchecked reads. At $0.005 per check the same early stop costs $0.06. Include reviewer time and completion quality before adopting either policy.

If four synchronous checks take 80 ms each, they consume 320 ms on the critical path. A deterministic counter can avoid an inference call at routine checkpoints. Reserve semantic interpretation for decisions that actually require it.

### Security and Governance Implications

A supervisor may observe several specialist contexts. Limit it to verified categories and opaque references wherever possible. Restrict permission to redirect separately from permission to change scope. Preserve the event history needed to investigate a disputed stop without retaining hidden reasoning or unrestricted document text.

### Production Readiness Checklist

- [ ] Define measurable progress with a domain reviewer.
- [ ] Distinguish duplicate messages from repeated attempts.
- [ ] Test silent workers and late results after cancellation.
- [ ] Verify a redirect cannot reset spend or change sources.
- [ ] Compare the live intervention with a fixed-cap baseline.

### Architectural Verdict

Add supervision where a timely decision can change the outcome. Use deterministic limits for routine stalls and reserve agent judgment for choosing among defensible alternatives. If no safe alternative remains, return the case to a person.

## 8. Related Patterns

Supervision concerns decisions during work. Assignment, ownership and organizational hierarchy are separate design choices.

### Complementary Patterns

MAC-001 provides the original assignment and collector. KNO-010 can verify each observation before it counts as progress. HUM-001 allows staff to resolve missing evidence after automated options expire.

### Alternative Patterns

An ordinary timeout handles silence. A state machine in EXE-001 handles predictable transitions. MAC-004 transfers ownership when an adviser must take over the entire case.

### Conflicting Patterns

Two independent supervisors issuing redirects to one worker can create contradictory targets. Unbounded retry beneath the worker can also consume the budget before the supervisor sees its first event.

### Pattern Variants

A passive monitor records would-be decisions during shadow evaluation. A rule-based supervisor enforces fixed thresholds. A model-assisted supervisor proposes a target within the remaining permitted set.

### Pattern Composition Example

A regional service lead may supervise several contract desks while each desk controls its own specialists. Chapter 073 examines how to divide those decision rights without letting local controllers expand the parent budget.

### Further Reading

- AWS, [Use multi-agent collaboration with Amazon Bedrock Agents](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html), describes supervisor and collaborator roles. The event protocol and stall thresholds in this exercise are application design choices.
- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), discusses coordination and evaluation of specialist work. The offline replay makes no claim about live model performance.

[Open the companion project](../../patterns/mac-002-supervisor-agent/README.md)

---

[← Previous](071-mac-001-orchestrator-worker.md) · [Contents](../../README.md) · [Next →](073-mac-003-hierarchical-agent-teams.md)
