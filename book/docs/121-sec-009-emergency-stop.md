---
id: sec-009-emergency-stop
title: "SEC-009 · Emergency Stop"
sidebar_label: "121 · Emergency Stop"
sidebar_position: 121
description: "Revoke admission and fence pending actions within a specified scope."
---

# Chapter 121 · SEC-009 · Emergency Stop

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | SEC-009 |
| Name | Emergency Stop |
| Alternative names | Operational kill switch, scoped suspension |
| Primary type | A · Conventional engineering adaptation |
| Category | Security, Safety and Governance |
| Secondary classifications | Incident containment, revocation and execution fencing |
| Technical lineage | Operational feature controls and fencing tokens |
| Maturity | Practiced |
| Implementation complexity | High when several systems can commit effects |
| Architecture layer | Governance at admission and the final effect boundary |
| Supported autonomy | A1–A3 for affected capabilities, A2 controlled restart here |
| Typical latency impact | Higher when each commit must check shared state |
| Typical cost impact | Higher control traffic and potential delay to legitimate work |

**Field question.** After the operator sees “stopped,” can yesterday's worker still complete a write? Ask for a demonstration with a paused worker and a real commit boundary. The answer determines what the incident commander can promise.

## 2. Intent (The "Why")

Suspend a defined capability, reject new admissions and prevent previously admitted work from taking effect after the stop takes authority. Restore service without silently restoring old permissions.

A request to stop in a conversation cannot reach detached workers. A worker that checked a flag before pausing can wake after service resumes and see the same enabled value. A monotonically advancing generation distinguishes those two periods of operation. Effects already accepted by another system still require reconciliation.

## 3. Motivation & Use Cases (The "When")

A scheduling assistant begins placing appointments in the wrong service lane after a mapping update. Operations wants to freeze one region's booking writes while leaving availability searches and other regions operational.

### Real-World Scenario

The existing runbook disables a front-end button. The queue continues draining, and several workers hold jobs fetched before the incident. A supervisor corrects the mapping and reopens the button. An old worker then submits its previously prepared booking. The calendar has received a valid request based on a superseded decision.

The field team moves enforcement to the booking authority. It defines the affected scope as east booking writes, records the generation at admission and requires that generation at commit. Measure time from operator request to confirmed enforcement, stale writes accepted after confirmation and unaffected bookings unnecessarily delayed.

### When to Use

Use a scoped stop for distributed write paths, long-lived workers, scheduled retries and any operation whose continued execution during an incident could compound harm. Require a clear incident owner and a credible way to identify every committing path.

### When Not to Use

A single transactional service may need only a guarded maintenance state checked under the same transaction as its writes. Avoid deploying a separate control plane for that case. Do not promise immediate cancellation of an external effect when the receiving system has already accepted it.

### Preconditions and Dependencies

Inventory connectors, administrative scripts, replay workers and manual paths. Map scopes to authoritative resource owners. Establish who may stop, who may resume and how to contact them during a control outage. Preserve a separate read-only route for investigation.

### Simpler Alternatives

Disable the only writer and drain its work under supervision when downtime is acceptable. For an ordinary unhealthy dependency, a circuit breaker can reduce unnecessary calls. A deliberate incident stop must survive the dependency becoming healthy again.

## 4. Structure & Participants (The "Who/What")

Admission and final acceptance share one ordered view of the scope. An authority can be a transactional service or a resource that conditionally accepts a generation. A flag propagated to worker memory alone provides a weaker guarantee.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Incident operator | Select affected capability | Evidence and authority | Stop request | Incident record | Wrong scope or delayed response |
| Control authority | Order transitions | Approved commands | State and generation | Durable scope record | Hold writes on uncertainty |
| Admission service | Bind new intent | Scope and intent | Ticket | Admission ledger | No new work |
| Worker | Prepare result | Ticket and source data | Commit request | Temporary draft | Stale attempt |
| Booking authority | Check and commit atomically | Ticket and booking | Receipt or refusal | Booking and deduplication | Uncertain effect if external |
| Recovery lead | Reconcile and authorize restart | Receipts and validation | New generation | Restart decision | Prolonged suspension |

```mermaid
flowchart TD
  A["Booking request"] --> B{"Scope open?"}
  B -->|No| H["Hold"]
  B -->|Yes| C["Issue generation ticket"]
  C --> D["Worker prepares booking"]
  D --> E{"Atomic scope and ticket check"}
  E -->|Stale or stopped| H
  E -->|Current and unused| F["Commit and store receipt"]
  G["Authorized stop"] --> I["Close scope and advance generation"]
  I --> B
  I --> E
  I --> J["Reconcile accepted work"]
  J --> K{"Restart approved?"}
  K -->|No| H
  K -->|Yes| L["Open with new generation"]
  L --> B
```

A stop updates both decisions through the same authority. A restart allows fresh admission. There is deliberately no path from a held ticket directly to commit. Investigation can query prior receipts without reopening booking writes.

## 5. Collaboration & Execution Flow (The "How")

Use the short names east and west for two independent booking scopes. A letter identifies one immutable business intent. The companion's commands represent an already authenticated control and data stream.

### Successful Execution

1. Start east and west open at generation 1.
2. Admit east intents `a` and `b` after ordinary business checks.
3. Bind both tickets to east generation 1.
4. The first worker finishes. Commit `a` and record its receipt.
5. An authorized operator stops east. The authority advances east to 2 and closes it.
6. A delayed commit for `b` returns `held`. New intent `c` is held too.
7. West admits and commits `d` under its unchanged generation.
8. Reconcile `a` against the calendar and review the corrected mapping.
9. An authorized restart opens east at generation 3.
10. The original worker retries `b`. The authority returns `fenced` because its ticket still says 1.
11. A new booking `e` is admitted and committed.
12. Repeating the commit for `e` returns `already_done`. The console can display the existing receipt.

### Failure and Recovery Path

If an operator loses the response to a stop, query the durable scope record and confirm the command identity before trying again. Until confirmation, describe the affected capability as unconfirmed and restrict incoming work. A local worker acknowledgement cannot establish that every connector stopped.

If the remote calendar accepted a booking before the stop but returned no receipt, look it up using the original intent key. Mark its status unresolved if that lookup is inconclusive. Cancellation of a real booking needs its own authorization and customer handling. Never manufacture a new intent solely to bypass a fenced ticket.

### Termination Conditions

One admission and one conditional commit are sufficient for a valid intent. Stop on a closed scope, stale generation, missing authority, cancellation or deadline. Suppress duplicate completions. Apply a separate, bounded reconciliation schedule to uncertain outcomes. The control authority keeps a stopped scope closed until an authorized transition. A timeout must not reopen it.

## 6. Implementation & Prompt Mechanics

Choose the exact instant after which the service can guarantee no new covered effect. In the lab that instant is the ordered stop transition. For a distributed deployment, document the authority that serializes each competing write.

### Implementation Strategy

Store mode and generation together. Bind each ticket to scope, operation, payload fingerprint, intent and admission generation. At the resource owner, check current mode, generation and prior completion inside the transaction that creates the effect. Increment the generation on both close and reopen. A restored database must never reissue an old generation.

For a connector outside this transaction, distinguish local dispatch from remote acceptance. If the remote service cannot validate the generation, the enforceable guarantee ends at local dispatch. Drain outstanding calls and reconcile remote receipts before claiming wider containment.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Ticket:
    scope: str
    intent: str
    generation: int
    payload_digest: str

@dataclass(frozen=True)
class Scope:
    generation: int
    stopped: bool
    last_command_id: str
```

The sample stores the generation against a scope and intent pair. It assumes one immutable payload per intent and uses in-memory sets for closed scopes and completed work. Production requires durable tickets, a durable command ledger and protection against out-of-order control messages.

### Input and Output Contracts

The local input consists of an operation, scope and intent or control marker. A trusted driver supplies the fixture. A public client must never be able to turn a booking request into a control command.

```json
["commit","east","b"]
```

```json
"fenced"
```

That output is correct after reopening. During the suspension the same command returns `held`. A production command must also include a unique command ID, expected prior generation, authorized actor and incident reference. Reject invalid identifiers and unknown scopes before creating state.

### Prompt Design

A read-only assistant may help communicate the incident. Give it no ability to invoke the control interface.

```text
System: Write a short booking service status update from verified facts.
Name only the affected scope. Distinguish requested, confirmed and
resumed states. Do not claim cancellation of any accepted booking.
Report unresolved deliveries separately. Do not estimate a restart time.
Task: Prepare an operator preview using the following status record.
Record: {{approved_incident_summary}}
```

State distinctions keep acknowledgement separate from actual enforcement. A supervisor reviews the text. The authority derives every state from committed records independently of the model.

### Control Logic

```pseudocode
stop under scope lock: close and advance generation
admit under scope lock: require open and issue current ticket
commit under scope lock:
    return prior receipt if already completed
    require open and equal generation
    write effect and receipt together
resume under scope lock: require approved recovery and advance generation
```

Avoid holding a local lock while calling a remote calendar. That lock cannot compel the remote service to observe the same ordering.

### Reference Implementation

The runnable class models a single serialized authority. Each call completes before the next begins. The `done` update represents the business commit in this small state machine. The class is unsuitable as a shared concurrent database.

```python
class Gate:
    def __init__(self, cfg):
        self.epoch = cfg.copy()
        self.stopped = set()
        self.tickets = {}
        self.done = set()

    def step(self, row):
        op, scope, intent = row
        if scope not in self.epoch:
            return "unknown_scope"
        key = (scope, intent)
        if op in ("stop", "resume"):
            if (scope in self.stopped) == (op=="stop"):
                return "unchanged"
            self.epoch[scope] += 1
            if op == "stop":
                self.stopped.add(scope)
                return "stopped"
            self.stopped.remove(scope)
            return "resumed"
        if op not in ("admit","commit"):
            return "invalid"
        if key in self.done:
            return "already_done"
        if scope in self.stopped:
            return "held"
        if op == "admit":
            if key in self.tickets:
                return "duplicate"
            self.tickets[key] = self.epoch[scope]
            return "admitted"
        if self.tickets.get(key) != self.epoch[scope]:
            return "fenced"
        self.done.add(key)
        return "committed"
```

An existing ticket cannot be refreshed by resubmitting its admission. A genuine rebooking follows renewed business validation and reconciliation of the original intent. An already completed intent returns a status without repeating the effect.

### Tool and Integration Contracts

Separate `stop(scope, expected_generation, command_id)` and `resume(scope, expected_generation, command_id)` from `commit(ticket, payload)`. Authorize control operations through an incident role. Require independent restart approval for consequential automation. Check expected generation to reject an old resume command arriving after a later stop.

Use bounded calls to the control authority. If a strong read or transaction cannot complete by deadline, withhold the write. Return a receipt for a previously committed command so that a lost response does not advance the generation twice. The local simulation only demonstrates consecutive duplicate commands.

### Production Controls

Persist each transition and its actor in the audit trail. Monitor pending admissions, confirmed enforcement by connector, stale attempts and external outcomes still unknown. Put alarms on unexpected new commits within a confirmed closed scope. Keep recovery access independent of the affected model or tool.

An AWS deployment can distribute an operational flag through AWS AppConfig to reduce new traffic. Keep a separate authoritative commit condition. A cached flag may lag the operator's decision. Rehearse regional isolation and require confirmation from every relevant authority before announcing a fleet-wide stop.

### Testing and Evaluation

Compare a front-end-only pause with resource-side enforcement using workers paused before commit. Test stop before admission, stop after admission, restart before worker recovery, duplicate commit, unknown scope and an unaffected region. The companion enumerates 1,024 five-command sequences for one intent and compares commit behavior with an independent eligibility model.

Require zero new covered commits after the ordered stop and before resume, zero stale completions after reopening and successful unaffected operations in the fixture. Separately measure propagation, recovery and reconciliation on deployed infrastructure. Concurrent scheduling and network failures require integration tests.

### Quick Start

Start at the repository root.

```bash
cd patterns/sec-009-emergency-stop
python3 main.py
sh verify.sh
```

The 13 commands produce two held outcomes, a west commit during the stop and a fenced east attempt after restart. The last two outcomes are `committed` and `already_done`. Swap the first east commit and stop in a disposable fixture and observe the changed outcome before restoring it.

## 7. Trade-offs & Consequences

A strong stop trades some write availability for a precise containment promise. Make that trade visible to the customer before an incident.

### Advantages

A scoped suspension preserves unaffected work. Monotonic generations protect against delayed attempts even after restart. A durable intent ledger supports recovery without guessing which bookings succeeded.

### Disadvantages

A shared authority can become a bottleneck. Broad scopes unnecessarily interrupt legitimate work. A prolonged partition can keep writes unavailable. Recovery requires people who understand both the workflow and the incident controls.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Old work returns | Boolean flag reused | Commit after restart | Wrong appointment | Delayed worker test | Generation fence | Reconcile and review affected bookings |
| Partial suspension | Alternate writer omitted | New receipts during stop | Continued errors | Connector receipt audit | Cover all writers | Isolate missing path |
| Accidental restart | Delayed control request | Unexpected open state | Premature recovery | Command history | Expected generation | Stop again and investigate |
| Unknown delivery | Lost response | No final receipt | Duplicate risk | Intent lookup | Idempotent acceptance | Escalate unresolved items |

### Cost and Performance Implications

Assume 40 booking attempts per second and a five-second delay before all admission caches refresh. Up to 200 attempts could reach workers during that interval at a constant arrival rate. The commit fence should reject affected writes ordered after the stop even during that window. Measure the actual arrival burst separately.

At 100,000 daily bookings, two additional checks at a hypothetical $0.00001 each cost $2 per day. If each adds 3 ms serially, the nominal increment is 6 ms per booking. Include incident staffing and the cost of held appointments when comparing against a full shutdown.

### Security and Governance Implications

Stopping a capability is itself privileged. Make rapid suspension available to the designated on-call role and require evidence for restart. Log the scope, initiating authority, command ID, generation, enforcement confirmations and residual uncertainty. Exclude booking details from broad incident notifications.

### Production Readiness Checklist

- [ ] Identify every writer and the final enforceable boundary.
- [ ] Pause a worker across stop and restart.
- [ ] Confirm a healthy region can still operate.
- [ ] Simulate a lost stop acknowledgement and a delayed resume.
- [ ] Reconcile remote effects and require explicit recovery approval.

### Architectural Verdict

Use a scoped emergency stop when work can outlive the decision that authorized it. Report exactly which boundary is closed, which effects predate closure and which outcomes remain unknown.

## 8. Related Patterns

The stop changes permission to proceed. Other patterns preserve evidence and resolve unfinished work.

### Complementary Patterns

SEC-008 in Chapter 120 preserves transitions. TOL-007 in Chapter 050 prevents duplicate deliveries during reconciliation. HUM-003 in Chapter 090 can require an independent restart decision.

### Alternative Patterns

REL-003 in Chapter 105 responds to dependency failures. Use it for a transient service outage where automatic recovery is appropriate. A supervised maintenance window may suffice for a single writer.

### Conflicting Patterns

An automatic retry under REL-001 in Chapter 103 must treat a fenced ticket as terminal. Restoring a workflow checkpoint must never restore the authority's prior generation.

### Pattern Variants

An admission pause prevents new starts. A commit fence additionally blocks stale pending work. A fleet-wide stop combines several scopes and needs explicit confirmation for each. A drain mode deliberately permits existing work to finish and carries a different promise.

### Pattern Composition Example

When a scheduling mapping fails, stop affected writes, retain receipts, reconcile pending appointments, correct the mapping and validate a controlled cohort under OPS-008 in Chapter 137. Reopen with fresh admission and keep historical tickets invalid.

### Further Reading

- [Martin Kleppmann, How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) explains the delayed-client problem and enforcement of fencing tokens by the resource owner.
- [AWS AppConfig, Creating a configuration profile](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-profile.html) describes operational feature flags. The transactional stop and restart protocol is an application design.

[Open the companion project](../../patterns/sec-009-emergency-stop/README.md)

---

[← Previous](120-sec-008-immutable-audit-trail.md) · [Contents](../../README.md) · [Next →](122-fin-001-model-routing.md)
