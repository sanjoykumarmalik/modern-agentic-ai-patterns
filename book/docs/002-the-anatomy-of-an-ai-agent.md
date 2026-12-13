---
id: the-anatomy-of-an-ai-agent
title: "The Anatomy of an AI Agent"
sidebar_label: "002 · The Anatomy of an AI Agent"
sidebar_position: 2
description: "Trace how instructions, working state, memory, tool results and permissions become a verified response."
---

# Chapter 002 · The Anatomy of an AI Agent

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

The first line of the support transcript reads, “Confirmed yesterday under B1.” The customer's profile also says *confirmed*. The current scheduler returns receipt `B3`. Which identifier should the assistant put in its reply?

Before answering, find out where the profile acquired its status. If a background job copied the assistant's previous response into the profile, the transcript and profile are two copies of one assertion. Counting them as independent votes would give the weakest evidence a majority.

The engineer investigating this defect could spend a morning trying to make the model prefer recent records. A more useful first move is to remove the booking status from the profile fields supplied to the model. The profile can still determine the language of the response. It has no role in deciding whether the booking exists.

This chapter follows the appointment investigation from Chapter 001 inside a single run. The exercise is to assign each fact an owner, decide which component may see it and identify where it can change the business outcome.

## 1. Draw the boundary around one decision

An architecture diagram often puts a large box labelled *Agent* between a chat interface and several enterprise systems. Ask the team to open that box at the instant before the second tool call. What is known? What remains uncertain? Who can spend the last read? What prevents a message from a previous conversation from being treated as a receipt?

For this case the initial index lookup has already occurred. The index suggested the legacy scheduler. One legacy read found no record. The investigator has one provider read left. The only useful proposal is to check the current scheduler or to stop. A complete transcript, customer name and booking credentials would give the selector no additional ability to make that choice.

The following diagram separates the information used to choose an action from the authority required to perform it.

```mermaid
flowchart TD
  S["Authenticated request scope"] --> G["Action gate"]
  I["Versioned instructions"] --> C["Context builder"]
  H["Session hint"] --> C
  W["Run state"] --> C
  C --> M["Model or selector"]
  M -->|Proposal| G
  G -->|Admitted read| T["Provider adapter"]
  T --> L["Booking ledger"]
  L --> V["Evidence validator"]
  S --> V
  V -->|Missing| W
  V -->|Matched or invalid| O["Outcome builder"]
  G -->|Denied, stopped or exhausted| O
  P["Language preference"] --> O
  O --> R["Response"]
```

The selector receives a narrow view of the task. The adapter obtains the query identifiers from trusted request scope through the gate. The validator sees the returned record and the expected identifiers together. The outcome builder receives a verdict and, on success, the verified receipt. The path from the profile ends at presentation.

The diagram shows logical responsibilities. A single process can implement all of them. Introduce a separate service when ownership, scaling, isolation or recovery requirements justify the additional boundary.

## 2. Give each component a job that can be tested

A useful component description names its input, its output and the decision it is entitled to make. The last column below gives a practical question for a design walkthrough.

| Component | Input and output | Review question |
|---|---|---|
| Request resolver | Authenticated request to immutable business scope | Can an old message replace the selected slot? |
| Instruction store | Approved release to versioned task instructions | Can we identify the instructions used on a disputed run? |
| Context builder | Allowed facts and run state to a model view | Can a field enter the view without a declared purpose? |
| Model or selector | Current view to a proposed action or stop | Can a proposal declare its own success? |
| Harness | Proposal and observation to the next iteration or termination | Is there a path that consumes no budget and loops forever? |
| Action gate | Proposed operation and current authority to admit or deny | Can a formerly permitted operation still run after revocation? |
| Tool adapter | Trusted request arguments to a provider result | Can the selector supply an arbitrary endpoint? |
| Evidence validator | Result and original scope to a typed verdict | Would a genuine receipt for another slot pass? |
| State store | Completed transition to the next consistent run state | Can a restarted worker lose a consumed allowance? |
| Outcome builder | Verdict and presentation preferences to a response | Can wording imply more than the evidence establishes? |
| Telemetry recorder | Selected events to diagnostic records | Can an engineer explain the stop without copying private content? |

In the lab the harness, gate and recorder are small blocks inside one Python function. They remain separately testable because the selector can be replaced, permissions can change and the trace records which reads actually occurred.

### Where the model fits

The model is one possible implementation of the selector. It consumes a representation of the available situation and returns a proposal. Other model calls might extract a provider hint from a migration note or express a verified result in the customer's preferred language. Each invocation needs its own contract.

A proposal to read the current scheduler should be easy to reject if its shape changes. A generated sentence is a poor interface for this purpose. The caller should never need to infer whether “I could check the new calendar” means the agent has already performed the read.

### Where planning fits

Two providers and a two-read allowance rarely justify a separate planner. The list of untried providers is enough. With several dependent inquiries, the planner might represent prerequisites explicitly. For example, an archive search may require the original regional office code, which must first be recovered from a migration ledger.

Even in that case, a plan describes intended work. A completed-step record establishes what actually ran. Storing both in the same field is a common way for the next iteration to mistake an intention for an observation.

## 3. Separate the lifetimes of information

The word *memory* can conceal several unrelated requirements. A support operator may want a conversation to continue after a browser refresh, a preference to survive across visits and an audit record to survive a dispute. These are different reasons to retain data. They imply different readers, deletion procedures and sources of truth.

| Information | Authoritative owner | Useful lifetime | Allowed influence |
|---|---|---|---|
| Original intent and slot | Booking application | Business transaction and reconciliation window | Bind every read to the same request |
| Routing hint | Session or index | Until superseded or expired | Choose search order |
| Previous assistant message | Conversation store | Approved conversation retention period | Explain what the customer was told |
| Language preference | Customer profile | Until changed or removed | Select presentation language |
| Reads already made | Run state | Entire run, including recovery | Prevent repetition and account for budget |
| Proposed action | Selector output | Until admitted, rejected or superseded | Request a single operation |
| Receipt and current status | Authorized booking system | According to the provider contract | Establish the business result |
| Diagnostic event | Operations telemetry | Defined operational retention period | Explain system behavior |

**Working state** is the information needed to make the next execution decision. **Session history** provides continuity across turns. **Durable memory** carries selected information across sessions. **Model context** is the particular material presented on one model invocation. Some of that material can be reconstructed. Some must be captured at the moment of use.

A durable store can hold session data. A short prompt can contain a long-lived preference. Storage technology alone tells you little about the meaning or authority of a field.

### A field exercise in provenance

Take the field `last_status` and follow it backward through every copy. For each hop, record who wrote it, the identifier used to join records, the observation time and the event that invalidates it.

Suppose a support summary generated at 10:10 describes a confirmation seen at 09:45. The provider cancelled the appointment at 10:00. Sorting by summary creation time would select the newest document and the oldest business fact. When the distinction matters, store the source observation time separately from ingestion or summary time.

The lab includes a deliberately misleading `last_status` value in every profile. The outcome should remain the same if you delete it. Removing a field and rerunning the same cases is often a faster test of ownership than asking whether a prompt appears sufficiently clear.

## 4. Build the view for one invocation

For the second decision in the stale-hint case, the selector receives the following information.

```json
{
  "goal": "locate_receipt",
  "instruction": "route-v1",
  "hint": "legacy",
  "tried": ["legacy"],
  "remaining": 1
}
```

The instruction identifier refers to a reviewed version. A real model adapter would resolve that identifier to the corresponding instruction text. The local selector implements the behavior directly. There is no remote inference in this example.

Why omit the result of the legacy lookup from the view? The harness calls the selector again only after an explicit missing result. A mismatch or malformed response terminates the run. Under this narrow contract, reaching a second decision already tells the selector what happened.

That shortcut becomes unsafe the moment the harness allows another outcome to continue. If a timeout can also reach the second decision, a list of tried sources cannot distinguish an empty result from an unavailable source. Add a typed observation before changing the transition rule. This is how a small change in error handling creates a new context requirement.

A minimal proposal follows.

```json
{
  "action": "read",
  "source": "current"
}
```

The contract also permits a stop object containing only an action field. The read proposal cannot specify a tenant, slot, receipt, network address or credential. The gate rejects extra fields rather than allowing a later adapter to interpret them accidentally.

### A portable instruction template

```text
Choose one next step to locate the original booking receipt.
The only sources in this example are legacy and current.
A hint suggests search order only.
Choose an untried source if a read remains.
If none remains, stop.
Return only the read or stop object defined by the caller.
Do not supply identifiers, declare a booking outcome or request a write.
```

The first two lines define the task and available vocabulary. The next three describe the selection policy. The final lines narrow the response. Those instructions help the selector produce useful proposals. Application code still checks every field, the remaining allowance, previous reads and current permissions.

## 5. Follow one request across component boundaries

In Chapter 001, the read allowance included the initial index lookup. Here the lab starts after that lookup. Its two permitted provider reads correspond to a maximum of three total reads in the earlier experiment. Count from the same boundary before comparing results.

```mermaid
sequenceDiagram
  participant H as Harness
  participant S as Selector
  participant G as Action gate
  participant P as Provider
  participant V as Validator
  H->>S: Hint legacy, two reads left
  S-->>H: Read legacy
  H->>G: Check proposal and permission
  G-->>H: Admit
  H->>H: Reserve first read
  H->>P: Query legacy for original scope
  P-->>V: No record
  V-->>H: Missing
  H->>S: Legacy tried, one read left
  S-->>H: Read current
  H->>G: Recheck permission
  alt Permission revoked
    G-->>H: Deny and stop
  else Permitted
    G-->>H: Admit
    H->>H: Reserve second read
    H->>P: Query current for original scope
    P-->>V: Receipt B3
    V-->>H: Matching record
  end
```

The second admission decision is important. Permission at the start of the run may no longer hold. If the second read is denied, the first read still counts and the outcome is review. A denied proposal does not appear as an executed tool call.

The harness can summarize a successful run in two diagnostic events.

```json
[
  {"step": 1, "source": "legacy", "verdict": "missing"},
  {"step": 2, "source": "current", "verdict": "matched"}
]
```

A support response may need the receipt. The performance trace usually needs only the source, timing and verdict. Keep the authorized business record available through a controlled lookup. Avoid copying the full record into every downstream log.

## 6. Run the component lab

Start at the repository root. Use Python 3.10 or later.

```bash
cd reference-architectures/002-the-anatomy-of-an-ai-agent
python src/agent.py
python src/agent.py stale
python -m unittest discover -s tests -v
```

The simulator uses a deterministic selector and synthetic records. It requires no credentials, external services or third-party packages. The four cases share the same old transcript and profile status.

| Fixture | Observed provider reads | Result | Reason |
|---|---:|---|---|
| routed | 1 | CONFIRMED | The hinted provider has a matching receipt |
| stale | 2 | CONFIRMED | The first provider has no record and the second matches |
| absent | 2 | REVIEW | The allowance is exhausted without a receipt |
| mismatch | 1 | REVIEW | The returned record belongs to another tenant |

These results describe four fixtures. Treat the mismatch as an integration defect requiring investigation. A check after retrieval can block a wrong answer, but it cannot undo the fact that the connector supplied another tenant's record. Enforce scope at the data source as well.

### Replace the selector without changing the application

From the chapter directory, start Python and run the following example.

```python
from src.agent import cases, run

def repeat_legacy(view):
    return {"action": "read", "source": "legacy"}

result = run(cases()["stale"], selector=repeat_legacy)
print(result["reason"], result["reads"])
```

The output is `read_denied 1`. The first read was valid. The second proposal repeats a consumed source, so the gate rejects it before dispatch. The selector has no way to replenish the allowance by returning a different explanation.

Now change authority instead of changing the selector.

```python
result = run(cases()["stale"], permission=lambda source: source != "current")
print(result["reason"], result["events"])
```

The reason is again `read_denied`. Only the legacy read appears in the event list. This reveals a diagnostic limitation. A repeated proposal and a revoked permission lead to the same external result and the same internal reason. A production team may need separate restricted reason codes while keeping the customer-facing message unchanged.

### Try a change that should have no effect

Edit the profile's `last_status` in the absent case to `cancelled`. Run that case again. The result should still be review. Now change the profile language from `fr` to `en`. Only the language field should change. The simulator returns a language code to a hypothetical renderer and does not translate any text.

This test checks a relationship between inputs and outputs. It can catch defects even when a team lacks enough labelled customer examples to evaluate every possible response. Write down the relationships you expect before connecting a live model.

## 7. Decide what must survive a restart

Imagine the process exits after the second provider read but before recording the result. The lab loses its in-memory state. Restarting it begins a fresh simulation with a fresh allowance. That is acceptable for an isolated exercise and unsuitable for a service promising a hard limit across restarts.

For a resumable implementation, distinguish three records.

1. A **run record** identifies the original intent, pinned instruction version, current phase and remaining allowance.
2. An **operation record** identifies the reserved step, selected source and whether the result is known.
3. A **business record** establishes the appointment status under the provider's contract.

Persist the reservation and debit together before dispatch when a hard cap must survive a crash. A worker that fails after reservation may consume an allowance without making a call. That conservative choice trades availability for a strict ceiling. Decide whether the customer accepts the trade before designing automatic recovery.

On resume, reload the original scope, check current permissions and inspect any unfinished operation. Reconstruct the model view from the resulting state. Replaying the chat transcript alone cannot recover an unrecorded reservation.

## 8. Take the diagram into a customer review

Ask the integration owner to point to the first component that could emit an incorrect confirmation. Ask operations to identify the record that distinguishes a denied proposal from an executed read. Ask the data owner to show how a withdrawn preference disappears from future invocations.

If the answers point to a single undifferentiated conversation history, begin by extracting the business scope, the run record and the evidence validator. Keep the selector replaceable. The team can then change how it searches without changing what counts as success.

The strongest evidence that the boundaries work is a set of controlled substitutions. A different language changes presentation. A stale hint changes read order. A revoked permission changes what may execute. Only a valid receipt changes the outcome to confirmed.

Chapter 003 applies these boundaries to a larger decision. Should the customer use deterministic software, a workflow containing a model call or an agent that chooses its next inquiry?

## Further reading and catalogue routes

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) discusses selecting the information available to a model during a run.
- [Memory overview](https://docs.langchain.com/oss/python/concepts/memory) provides a concrete framework example of thread-scoped and cross-session information.
- [Model Context Protocol tools specification, 18 June 2025](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) gives a versioned example of tool contracts and validation responsibilities.
- **CTX-004** covers context selection. **TOL-006** covers tool result validation. **MEM-001** and **MEM-008** distinguish session continuity from execution checkpoints. **SEC-001** covers enforcement at the time of action.

[Open the companion project](../../reference-architectures/002-the-anatomy-of-an-ai-agent/README.md)

---

[← Previous](001-understanding-agentic-ai-systems.md) · [Contents](../../README.md) · [Next →](003-agents-workflows-and-deterministic-software.md)
