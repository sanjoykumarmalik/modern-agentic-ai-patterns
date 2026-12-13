---
id: mem-001-session-memory
title: "MEM-001 · Session Memory"
sidebar_label: "052 · Session Memory"
sidebar_position: 52
description: "Retain conversational facts only within a scoped session."
---

# Chapter 052 · MEM-001 · Session Memory

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | MEM-001 |
| Name | Session Memory |
| Alternative names | Conversation state, session-scoped working memory |
| Primary type | P · Documented agent engineering practice |
| Category | Memory and State Management |
| Secondary classifications | Reference resolution, transient fact storage |
| Technical lineage | Conversation buffers and session attributes |
| Maturity | Practiced |
| Implementation complexity | Low for local demonstration, medium across service instances |
| Architecture layer | Agent harness and session store |
| Supported autonomy | A0 reference resolution, A1 follow-up proposal |
| Typical latency | Scoped lookup and optional conditional update per turn |
| Typical cost | Short-lived state and small prompt projection |

**Five-minute assessment.** Open the same customer account in two conversations and select different orders. Ask “When will it arrive?” in each. Then close one conversation and ask again in a new one. Those three answers reveal whether the application remembers the right thing for the right lifetime.

Chapter 051 disposed of a worker after computation. A conversation can outlive such a worker. Its useful state needs an explicit owner outside the disposable environment.

## 2. Intent (The "Why")

Retain the minimum verified conversational fact needed to interpret a follow-up within a particular session. Stop using that fact when scope, authority, topic or lifetime changes.

A single model call has no reliable access to a previous turn unless the application supplies it. Replaying a complete transcript can introduce competing references and unnecessary sensitive text. A typed session record can resolve a narrow reference without promoting it into a lasting preference.

## 3. Motivation & Use Cases (The "When")

A support operator helps a customer track two orders. The customer selects O1, asks about delivery and later switches to O2. The next message contains only “What about that one?”

### Real-World Scenario

The first prototype stores the last order under a customer account key. Two operators working on different issues can overwrite that value. A second prototype scans the last few messages. It occasionally selects an order mentioned only as a comparison.

The FDE makes order selection an explicit event. A verified session records one current order reference. The application binds the stored value to tenant, principal and conversation. An unambiguous follow-up may consult it. A denied replacement clears the old reference so a subsequent pronoun cannot silently refer to the wrong order.

Measure correct reference resolutions per follow-up, unnecessary clarification turns and references crossing session boundaries. An order reference says which resource to inspect. It says nothing about whether that order has shipped.

### When to Use

Use session memory when users naturally refer to a recently selected entity, when repeated entry creates friction and when the state has a defensible expiry. Other examples include the current report period or the selected workspace in a troubleshooting conversation.

### When Not to Use

Avoid remembering a reference when the current task involves several equally plausible entities. Do not infer a permanent customer preference from one conversation. A consequential action such as canceling an order requires explicit current intent and authorization even when a pronoun is easy to resolve.

### Preconditions and Dependencies

Obtain authenticated tenant and principal identity, a server-bound session identifier, an authoritative clock and current resource grants. Define which events set, replace and clear the reference. Agree whether activity extends lifetime. The lab uses a fixed lifetime measured from explicit selection.

### Simpler Alternatives

Keep a visible selected-order control in the application and pass its value with every request. Ask a short clarification question when the choice is ambiguous. Use a bounded session record only when the interaction benefits from carrying state across turns.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Session service | Bind active conversation | Verified session | Scope tuple | Session identity | Cross-user reuse |
| Intent adapter | Recognize reference action | Message or UI event | Select, use or clear | Interpretation version | Wrong reference |
| Resource policy | Check current access | Actor, order | Grant decision | Entitlements | Unauthorized reuse |
| Memory store | Retain current selection | Scope, ID, expiry | Scoped entry | Selection revision | Stale reference |
| Resolver | Apply expiry and ambiguity rules | Event and entry | ID or clarification | Turn outcome | Wrong lookup |
| Order service | Fetch current status | Authorized order ID | Fresh observation | Business state | Stale answer |

```mermaid
flowchart TD
  A["Authenticated turn"] --> B["Bind tenant, principal and session"]
  B --> C{"Event type"}
  C -->|Select| D{"Order permitted?"}
  D -->|Yes| E["Replace reference and set expiry"]
  D -->|No| F["Clear prior reference"]
  C -->|Clear| F
  C -->|Use| G["Read exact scoped entry"]
  G --> H{"Current and authorized?"}
  H -->|No| I["Remove stale state and clarify"]
  H -->|Yes| J["Return order reference"]
  J --> K["Fresh authorized order lookup"]
  E --> L["Await next turn"]
  L --> A
```

Only an explicit selection writes a new reference. A read does not extend expiry. The follow-up path ends at a resource reference in the lab. A separate domain call is required to provide current order status.

## 5. Collaboration & Execution Flow (The "How")

Follow the session north, ana, s1 under a five-unit lifetime. Time is a synthetic monotonic sequence for the replay.

### Successful Execution

1. At time 0 the authenticated application records an explicit selection of O1. The policy confirms that ana can read that order in north.
2. The store writes O1 and expiry 5 under the complete scope tuple. The result is remembered. No status is fetched.
3. At time 2 an unambiguous follow-up becomes a use event. The resolver finds the exact entry and checks that 2 is earlier than 5.
4. The current grant still permits O1. The resolver returns resolved and O1. A downstream lookup can now obtain the current status.
5. If the same user selects O2 at time 2 instead, the replacement expires at 7. A use event at time 3 resolves O2.
6. An explicit topic change clears the reference. A later use with no active entry produces clarify.

### Failure and Recovery Path

Case 2 reads at time 4 and again at time 5. The first read succeeds. The second reaches the exclusive expiry boundary and receives no ID. The earlier read did not renew the reference.

Case 8 selects O1 and then attempts to select unauthorized O9. The handler removes O1 before checking the replacement. It denies O9. The next follow-up asks for clarification. Preserving O1 would risk answering a question the customer intended for O9.

### Termination Conditions

Each turn performs one scoped decision. The replay accepts at most twenty turns. Invalid time or malformed identity produces no reference. Missing, expired or cleared state requires clarification. Denied scope yields no order. An unsupported event under a valid scope clears that selection.

Production sessions also terminate on logout, explicit deletion, revoked consent or a hard session deadline. Cancel outstanding lookups after takeover or topic change. Bound any optional interpretation call by time, tokens and cost. Stop after repeated ambiguous replies and offer a visible order picker.

## 6. Implementation & Prompt Mechanics

Model session memory as a small application record with explicit write authority. A conversational transcript can remain in a separate system under its own retention policy.

### Implementation Strategy

Use an authenticated event for selection. In the simplest implementation a user clicks an order in a list already filtered by permission. A language adapter can identify that the current question refers to the selection, but it cannot write an arbitrary order ID into memory.

Make the scope composite. Reusing a session string across tenants or principals must not return the same entry. When a conversation supports independent threads or tabs, include a verified thread identity too. Define what happens when a user changes workspace or account within a session.

### State Model

```python
from typing import NamedTuple

class Scope(NamedTuple):
    tenant: str
    principal: str
    session: str

class Selection(NamedTuple):
    order_id: str
    selected_at: int
    expires_at: int
    revision: int
```

The demonstration stores only ID and expiry. A durable implementation includes the revision so a delayed earlier turn cannot replace a newer selection. Use a server-generated sequence or conditional write. A physical eviction timer helps cleanup, but read-time expiry remains necessary even when deletion is delayed.

### Input and Output Contracts

A replay is an array of one to twenty turns. A turn is a six-element array containing integer time, tenant, principal, session, operation and argument. The first four values simulate trusted runtime context. Supported operations are select with one authorized order, use with null, and clear with null. The service has fixed order grants for this fixture.

Each result is a pair of status and reference. Only resolved includes the order identifier. Remembered, cleared, clarify, denied and invalid return null. A selection expires at selection time plus ttl. Reads do not prolong it.

```json
[
  [
    0,
    "north",
    "ana",
    "s1",
    "select",
    "O1"
  ],
  [
    2,
    "north",
    "ana",
    "s1",
    "use",
    null
  ]
]
```

The expected result follows.

```json
[
  [
    "remembered",
    null
  ],
  [
    "resolved",
    "O1"
  ]
]
```

The array form is a compact fixture representation. A public API should take an opaque session reference and an explicit event. Resolve the principal and current time outside the model. Reject untrusted attempts to set session scope, clock or lifetime.

### Prompt Design

The following optional classifier handles references to an already selected order. An explicit UI selection is handled separately.

```text
System
Identify whether this follow-up refers to the previously selected order.
Return one JSON string: use for an unambiguous reference to that order,
clear for an explicit topic change, or ask when uncertain. Do not infer
a new identifier, change permissions or claim a shipment status.
Task
Current message: {{message_json}}
```

A result of ask leads to clarification without retrieving a business record. Only an accepted use result can invoke the resolver. The classifier never needs the entire order history. Keep authority checks in the application regardless of the predicted intent.

### Control Logic

```text
bind the turn to authenticated session scope
reject malformed or out-of-order events
discard the entry if its deadline has passed
on selection clear the prior value and verify the replacement
on clear delete the scoped reference
on use recheck permission and return one current ID or clarify
```

Rejecting a stale turn should not overwrite a newer selection. In a distributed service, perform the version check and update in one atomic operation. The local replay assumes serialized turns and a shared monotonic clock.

### Reference Implementation

The Python core processes one synthetic history in a fresh dictionary. Fixed grants simulate an authorization service. Repeated calls to run do not share state. A real application must use a store whose lifetime matches the session.

```python
import json
from pathlib import Path

GRANTS = {("north","ana"):{"O1","O2"}, ("north","ben"):{"O1"},
          ("south","ana"):{"O1"}}

def run(x, cfg):
    ttl = cfg["ttl"]
    if type(ttl) is not int or ttl < 1:
        raise ValueError("bad lifetime")
    if type(x) is not list or not 1 <= len(x) <= 20:
        raise ValueError("bad scenario")
    memory, results, last = {}, [], -1
    for turn in x:
        if type(turn) is not list or len(turn)!=6:
            results.append(["invalid",None])
            continue
        now, tenant, actor, session, op, arg = turn
        if (type(now) is not int or now<0 or now<last
                or any(type(v) is not str or not v.strip() or len(v)>32
                       for v in (tenant,actor,session))):
            results.append(["invalid",None])
            continue
        last = now
        scope = (tenant,actor,session)
        grants = GRANTS.get((tenant,actor),set())
        entry = memory.get(scope)
        if entry and now >= entry[1]:
            del memory[scope]
            entry = None
        if not grants:
            memory.pop(scope,None)
            results.append(["denied",None])
        elif op=="select":
            memory.pop(scope,None)
            if type(arg) is not str or arg not in grants:
                results.append(["denied",None])
            else:
                memory[scope] = (arg,now+ttl)
                results.append(["remembered",None])
        elif op=="clear" and arg is None:
            memory.pop(scope,None)
            results.append(["cleared",None])
        elif op=="use" and arg is None:
            if entry and entry[0] in grants:
                results.append(["resolved",entry[0]])
            else:
                memory.pop(scope,None)
                results.append(["clarify",None])
        else:
            memory.pop(scope,None)
            results.append(["invalid",None])
    return results
```

### Tool and Integration Contracts

Use `read_selection(scope, now) -> Selection | None`, `replace_selection(scope, expected_revision, order_id)` and `clear_selection(scope, expected_revision)`. Check the resource permission on both selection and reuse. Pass a resolved ID to a scoped read adapter and verify its response independently.

On Amazon Bedrock Agents, session attributes and prompt session attributes have different intended lifetimes. Map a value to the appropriate scope and keep the authoritative entitlement check outside generated content. A managed session feature does not define the desk's topic-change or order-selection policy.

### Production Controls

On store timeout request clarification or use an explicitly supplied current order. Do not scan another session for a plausible substitute. Set a per-turn deadline and limit state size. Encrypt retained records as appropriate and restrict direct store access to the session service.

Track resolutions, clarifications, expiry, rejected stale turns and corrected references. Avoid raw order numbers in general analytics. For incident response disable implicit reference resolution and require explicit selection. Purge affected state under the customer's deletion process before restoring the feature.

### Testing and Evaluation

The evaluator varies two tenants, two principals, two session strings and seven times after a single O1 selection. Of 56 combinations, only the original scope at times zero through four resolves the order. The unit suite also tests explicit replacement, clearing, malformed use and isolation between separate histories.

**Thirty-minute engineering assessment.** Change the lifetime to two and replay the first case. Open a second session for the same principal and select O2 there. Return to s1 and verify that O1 remains selected within its lifetime. Then revoke access in a staging policy service between selection and use. The fixture's fixed grants cannot establish live revocation behavior.

Require zero cross-scope references, zero resolutions at or after expiry and exact agreement with explicit selections. Compare the number of clarification turns with a user interface that always requires reselection. Include the cost of wrong-reference corrections.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/mem-001-session-memory
python3 -m src.demo
sh scripts/check.sh
```

The first case remembers O1 and resolves it at time 2. The second clarifies at time 5. The evaluator prints five resolutions among 56 follow-ups. No order system or persistent session store is contacted.

## 7. Trade-offs & Consequences

Remembering a reference improves continuity only when its ownership and lifetime remain clear.

### Advantages

A small record can resolve common follow-ups without repeatedly processing the complete conversation. The desk can explain why a particular reference was chosen. Explicit replacement and clearing give users control over topic changes.

### Disadvantages

Shared storage adds availability and concurrency concerns. Expiry can interrupt a legitimate long conversation. A wrong selection can influence several later turns. An overly broad scope can expose a record to the wrong principal.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Session collision | Keyed by account alone | Wrong order appears | Disclosure | Parallel session tests | Composite binding | Clear affected records |
| Stale reference | Delayed physical eviction | Expired ID returned | Wrong answer | Boundary tests | Check expiry on read | Ask for selection |
| Silent fallback | Denied replacement preserves old value | O1 used after O9 | Confusion | Transition replay | Clear on replacement | Explicit clarification |
| Lost update | Earlier turn arrives late | Old choice restored | Wrong lookup | Version telemetry | Conditional updates | Reload current selection |

### Cost and Performance Implications

Assume a 200-token record projection replaces a 2,000-token transcript on each of five follow-ups. The difference is 9,000 input tokens if the omitted history is otherwise unnecessary. A direct application lookup may avoid sending the reference to a model at all.

At an assumed 8 ms per store read and 12 ms per permission check, five sequential resolutions add 100 ms of aggregate service time. Count storage, authorization, clarification and correction costs per correctly resolved follow-up. These are illustrative values, not measured deployment results.

### Security and Governance Implications

Session state is scoped data, not durable user consent. A remembered order never authorizes a change or proves current ownership. Prevent cross-tenant cache reuse, revoke access promptly and separate logical expiry from physical deletion. Keep durable preference storage subject to its own review.

### Production Readiness Checklist

- [ ] Bind tenant, principal and conversation independently of model text.
- [ ] Test identical session strings across distinct scopes.
- [ ] Define replacement, topic change and denied-selection behavior.
- [ ] Recheck resource permission on every use.
- [ ] Exercise exact expiry and late turn handling.
- [ ] Verify logout cleanup and explicit-selection fallback.

### Architectural Verdict

Keep one verified reference for a narrowly defined conversational purpose. Prefer clarification when the user could mean more than one entity. A session is a poor place to store an enduring preference or a current business status.

## 8. Related Patterns

Memory patterns differ in what they preserve, why it may be reused and when it should be forgotten.

### Complementary Patterns

[CTX-007 · Chapter 040](./040-ctx-007-context-isolation.md) limits subtask context. [MEM-007 · Chapter 058](./058-mem-007-memory-expiration.md) removes obsolete state. [TOL-001 · Chapter 044](./044-tol-001-typed-tool-invocation.md) binds the resolved reference to a checked domain read.

### Alternative Patterns

[MEM-002 · Chapter 053](./053-mem-002-episodic-memory.md) recalls a past incident and its outcome. [MEM-003 · Chapter 054](./054-mem-003-semantic-memory.md) stores a sourced fact that can outlive an individual conversation. Neither should be populated automatically from every transient selection.

### Conflicting Patterns

A [MEM-005 · Chapter 056](./056-mem-005-shared-working-state.md) workspace shared by several actors can accidentally collapse independent selections into one mutable field. Keep personal session references separate from collaborative case state.

### Pattern Variants

A last-reference store retains one active entity. A typed slot store retains several independent fields. A bounded conversation buffer preserves recent turns when the task needs wording as well as structured facts.

### Pattern Composition Example

A customer selects an order, asks a follow-up and receives a current status after a fresh read. The session clears on topic change. If a later investigation produces a reusable resolution, a separately approved process can create an episodic record.

### Further Reading

- AWS, [Control agent session context](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session-state.html), explains session and prompt session attributes. The five-unit lifetime is a local exercise choice.
- LangChain, [Memory overview](https://docs.langchain.com/oss/python/concepts/memory), distinguishes thread-scoped short-term memory from longer-lived stores.

[Open the companion project](../../patterns/mem-001-session-memory/README.md)

---

[← Previous](051-tol-008-sandboxed-tool-execution.md) · [Contents](../../README.md) · [Next →](053-mem-002-episodic-memory.md)
