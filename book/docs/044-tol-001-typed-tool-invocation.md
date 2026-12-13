---
id: tol-001-typed-tool-invocation
title: "TOL-001 · Typed Tool Invocation"
sidebar_label: "044 · Typed Tool Invocation"
sidebar_position: 44
description: "Translate an action proposal into checked arguments for a named operation."
---

# Chapter 044 · TOL-001 · Typed Tool Invocation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | TOL-001 |
| Name | Typed Tool Invocation |
| Alternative names | Schema-bound tool call, typed operation dispatch |
| Primary type | P · Documented agent engineering practice |
| Category | Tool Use and Enterprise Integration |
| Secondary classifications | Named operations, argument validation, scoped dispatch |
| Technical lineage | Remote procedure calls and structured function calling |
| Maturity | Practiced |
| Implementation complexity | Low for a single local operation, medium for a live authorized lookup |
| Architecture layer | Harness, tool gateway and domain adapter |
| Supported autonomy | A1 proposed action, A3 scoped read in this example |
| Typical latency | One argument check and one domain read after proposal |
| Typical cost | One optional proposal call plus the authorized lookup |

**Five-minute assessment.** Ask the service owner to underline every argument the customer may choose. Then circle the values the application must supply independently. For an order lookup the customer may identify the order. The authenticated service supplies the account boundary.

Chapter 043 produced a typed record. This chapter adds a consequential step. A validated proposal can now cause an external operation, even if that operation is only a read.

## 2. Intent (The "Why")

Translate a proposed operation into a checked, fully bound invocation of one known implementation. Reject unknown operations, malformed arguments and unauthorized targets before contacting the domain service.

A model can describe a plausible action without knowing its actual interface. A generated JSON object may contain a valid identifier belonging to someone else. The dispatch boundary separates argument shape from permission and execution. It cannot establish that the customer meant the order the model selected.

## 3. Motivation & Use Cases (The "When")

A retail support desk wants an assistant to look up shipment status. Two customer workspaces use the same order numbering scheme. Order O-001 exists in both.

### Real-World Scenario

In the north workspace O-001 is packed. In the south workspace the same short identifier is shipped. A support agent who searches a global order table by identifier alone can confidently give the wrong answer. Even the right state is inappropriate if it comes from a different customer's record.

The FDE restricts the first integration to one read-only operation. A proposal contains its name and an order identifier. The service binds the authenticated workspace, checks that the current principal may read that order and calls a fixed adapter. The result must match the bound identity before the assistant receives a shipment state.

Measure verified correct statuses per eligible inquiry, clarification rate and the number of downstream calls on rejected requests. Compare against the desk's existing authenticated order lookup. A successful remote response is only one component of a correct answer.

### When to Use

Use a typed invocation when the system can name an operation precisely, validate its arguments and bind access through a trusted identity. It is particularly useful when the same service can be reached from multiple assistants or providers.

### When Not to Use

Avoid a model proposal when a selected order in the user interface already supplies an exact intent. Avoid exposing a generic operation that can query arbitrary records when the customer only needs one status. Do not combine cancellation and status lookup under an ambiguous action name.

### Preconditions and Dependencies

Obtain a domain-owned operation definition, identifier grammar, authenticated principal, scoped resource permissions and a response vocabulary. Define timeout behavior and the owner of missing or conflicting records. Ensure the order service can enforce the same tenant boundary independently.

### Simpler Alternatives

Use an authenticated order-status page or a direct API call for structured requests. A deterministic form can reject malformed identifiers before a model sees them. Add language interpretation only when free-text requests materially improve access or reduce operator work.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Intake | Bind customer and purpose | Session, question | Scoped request | Principal | Wrong account |
| Proposer | Name desired read | Question, tool description | Candidate | Model release | Wrong order |
| Binder | Validate operation and fields | Candidate, schema | Checked ID | Contract version | Ambiguous arguments |
| Policy gate | Check resource permission | Principal, order | Allow or deny | Entitlement revision | Unauthorized lookup |
| Adapter | Execute one fixed read | Bound lookup | Domain result | Connection and timeout | Unavailable status |
| Result gate | Check identity and vocabulary | Response, invocation | Allowed state | Receipt | Wrong answer |

```mermaid
flowchart TD
  A["Customer request"] --> B["Propose named lookup"]
  B --> C{"Known name and exact arguments?"}
  C -->|No| H["Clarify or reject"]
  C -->|Yes| D{"Authorized order?"}
  S["Authenticated session"] --> D
  D -->|No| X["Deny without domain call"]
  D -->|Yes| E["Bind tenant and order"]
  E --> F["Read order service"]
  F -->|Timeout or missing| U["Unavailable"]
  F -->|Reply| G{"Matching identity and state?"}
  G -->|No| M["Withhold and investigate"]
  G -->|Yes| I["Return scoped status"]
```

The application owns the transition from proposal to invocation. The model cannot select a URL, supply credentials or choose a tenant. The result gate compares the returned resource with the actual bound query. A mismatch produces no customer-visible state.

## 5. Collaboration & Execution Flow (The "How")

Consider the request “Where is order O-001?” from a customer authorized for O-001 and O-002 in north. The model's proposal contains no tenant field.

### Successful Execution

1. Intake validates the session and resolves the permitted order set. In production this may be a scoped policy query instead of an enumerated list.
2. The proposer returns the name orders.status.v1 and a single argument, order_id equal to O-001.
3. The binder validates the exact envelope and identifier format. It refuses to normalize an unexpected value into another order.
4. The gate confirms that the operation is enabled and the order is within the current principal's scope.
5. The harness constructs an immutable lookup containing north and O-001. It calls the local order adapter once.
6. The adapter returns north, O-001 and packed. The result gate verifies both identifiers and checks the allowed state vocabulary.
7. The assistant receives packed. A deterministic presentation can say the order is packed. No evidence supports an arrival date.

### Failure and Recovery Path

Case 4 proposes O-003. The identifier is well formed, but the principal lacks permission. The harness returns denied with zero domain calls. The user-facing response should avoid disclosing whether the order exists elsewhere.

Case 12 simulates a result tagged south after a north request. The domain call already occurred. Withhold the response, record a restricted mismatch event and investigate the adapter's scope binding. Retrying under another tenant would compound the problem.

### Termination Conditions

The local path accepts one proposal and attempts at most one read. Null requires clarification. Unknown operations, extra fields, malformed identifiers and denied resources stop before dispatch. Timeout, missing result and identity mismatch end without a status. Success returns one approved state.

A deployed harness caps model output, spend, total attempts and elapsed time. Stop on cancellation, revoked access, human takeover or an unchanged invalid proposal. A repeated request for an order outside scope cannot enlarge the allowed set. Escalate ambiguous identity to an authenticated support channel.

## 6. Implementation & Prompt Mechanics

Define the domain operation first. Translate provider-specific calls into that interface only after the full response has arrived and passed strict parsing.

### Implementation Strategy

Publish a small input schema with a stable operation name and an explicit version. Use the exact identifier grammar accepted by the domain. Reject unknown fields at both the outer and inner levels. A syntactically valid extra field can carry a misleading request to change execution scope.

Construct the actual invocation using trusted context. Avoid forwarding the raw arguments object to a provider client. The adapter should accept only the fields it needs and return the smallest useful result. In this example the assistant has no use for customer address, order value or account details.

### State Model

```python
from typing import NamedTuple

class InvocationReceipt(NamedTuple):
    run_id: str
    operation: str
    contract_version: str
    resource_digest: str
    policy_revision: str
    outcome: str
```

Correlate proposal, decision, adapter call and checked response with an application-generated invocation ID. Persist the reason for a rejected call separately from execution failures. A zero-call denial and a one-call mismatch need different investigation paths.

### Input and Output Contracts

The fixture contains proposal and fault. Proposal is null or a parsed JSON object with exactly name and arguments. The only accepted name is orders.status.v1. Arguments must contain exactly order_id, a string O- followed by three ASCII digits. Fault is a simulation control outside the tool interface.

```json
{"type":"object","required":["order_id"],"additionalProperties":false,"properties":{"order_id":{"type":"string","pattern":"^O-[0-9]{3}$","minLength":5,"maxLength":5}}}
```

Output contains status, calls and state. Only ok returns a state from packed or shipped. Clarify, invalid and denied occur before dispatch. Unavailable and mismatch occur after one attempted read. The authenticated tenant and permitted orders come from trusted configuration.

```json
{
  "proposal": {
    "name": "orders.status.v1",
    "arguments": {
      "order_id": "O-001"
    }
  },
  "fault": null
}
```

The expected result follows.

```json
{
  "status": "ok",
  "calls": 1,
  "state": "packed"
}
```

The public operation takes only the inner argument object. The fault field exists exclusively in the replay harness. The application should retain the original customer reference to verify that the proposed ID came from the intended request.

### Prompt Design

```text
System
Propose one read-only order status lookup. Return only a JSON object
with name orders.status.v1 and arguments containing only order_id.
Copy the exact order identifier from the request. If no identifier is
provided, multiple identifiers appear or the request is for a change,
return null. Never supply a tenant, customer identifier or credentials.
Task
Customer request: {{request_json}}
```

The null option covers missing or multiple identifiers without guessing. The prompt excludes write requests. Application code independently fixes the operation name and implementation. A live intake should verify the requested intent against the customer action before allowing a read, especially if the user asks to cancel an order.

### Control Logic

```text
require a complete, unambiguous proposal
look up the exact operation contract
validate all and only declared arguments
check current principal and resource permission
construct a new typed request using trusted scope
invoke the fixed read adapter within the deadline
validate response identity and state
release the permitted field or withhold the result
```

The order matters. Checking access after a remote read would allow a denied request to reach the domain service. Checking only the request would leave a wrong-record response undetected.

### Reference Implementation

The following Python implementation uses a frozen data class and a synthetic order table. The same short ID deliberately has different states in two tenants. Fault injection models service timeout and incorrect response fields.

```python
import json
import re
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Lookup:
    tenant: str
    order_id: str

def read_order(query, fault):
    if fault == "timeout":
        raise TimeoutError
    data = {("north","O-001"):"packed", ("north","O-002"):"shipped",
            ("south","O-001"):"shipped"}
    key = (query.tenant, query.order_id)
    if key not in data:
        return None
    return ("south" if fault=="tenant" else query.tenant,
            "O-999" if fault=="order" else query.order_id,
            "unknown" if fault=="state" else data[key])

def run(x, cfg):
    calls = 0

    def stop(status, state=None):
        return dict(status=status, calls=calls, state=state)

    if (type(x) is not dict or set(x)!={"proposal","fault"}
            or x["fault"] not in (None,"timeout","tenant","order","state")):
        return stop("invalid")
    p = x["proposal"]
    if p is None:
        return stop("clarify")
    if (type(p) is not dict or set(p)!={"name","arguments"}
            or p["name"]!="orders.status.v1"):
        return stop("invalid")
    args = p["arguments"]
    if (type(args) is not dict or set(args)!={"order_id"}
            or type(args["order_id"]) is not str
            or not re.fullmatch("O-[0-9]{3}",args["order_id"])):
        return stop("invalid")
    if (cfg["enabled"] is not True or type(cfg["orders"]) is not list
            or args["order_id"] not in cfg["orders"]
            or cfg["tenant"] not in ("north","south")):
        return stop("denied")

    query = Lookup(cfg["tenant"], args["order_id"])
    calls += 1
    try:
        result = read_order(query, x["fault"])
    except TimeoutError:
        return stop("unavailable")
    if result is None:
        return stop("unavailable")
    if result[:2] != (query.tenant, query.order_id) or result[2] not in ("packed","shipped"):
        return stop("mismatch")
    return stop("ok", result[2])
```

### Tool and Integration Contracts

Use `get_status(principal, lookup, deadline, invocation_id) -> StatusResult` behind the gateway. Bind a service credential with read-only access and propagate the authorized resource scope. Validate the domain response shape before unpacking. The local adapter always returns a fixed three-element tuple or no result.

With an Amazon Bedrock agent configured to return control, the application can receive elicited action information and perform its own validation and fulfillment. For an MCP integration, map the declared tool name and input schema to the same internal contract. Keep correlation identifiers from the transport separate from business resource identifiers. Neither integration is required by the simulator.

### Production Controls

Set an illustrative overall deadline of two seconds and reserve 600 ms for the domain read. Refuse to start if the remaining time cannot cover response checking. Limit reads by principal and tenant. A read-only lookup may be retried under a separate bounded policy, but freshness can change between attempts. Include the observation time in a live response.

Disable the operation centrally during a scope incident. Keep logs limited to operation name, decision class, timing and protected identifiers. Use a short-lived cache only when the freshness requirement permits it and access is rechecked. Never cache by order number alone.

### Testing and Evaluation

The evaluator generates all 1,000 syntactically valid three-digit identifiers against the local fixture. Only two are authorized. Unit tests spy on the adapter to verify that invalid and denied requests do not reach it. Separate tests compare the same short identifier under the two synthetic tenants.

**Thirty-minute engineering assessment.** Replay the two allowed orders, a valid but denied order and a proposal that adds tenant inside arguments. Then inject a mismatched response. Ask the operator to distinguish which cases involved a real adapter attempt. Compare against a direct form lookup using the same access policy.

Require zero calls on preflight rejection, zero returned states after a mismatched identity and exact agreement with the source on valid observations. Test provider-specific argument parsing, revoked access and mid-flight cancellation separately. Report wrong but authorized order selections as semantic errors.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/tol-001-typed-tool-invocation
python3 -m src.demo
sh scripts/check.sh
```

The first two statuses are packed and shipped. The evaluator prints two authorized reads across the local identifier space. Set enabled to false in a copy to verify that even a valid proposal produces no call.

## 7. Trade-offs & Consequences

A typed interface narrows what a model can ask for. Correct authorization and meaningful results still depend on the surrounding service.

### Advantages

Adapters become independently testable. An operation can move between model providers without changing the business contract. The desk can distinguish malformed proposals, policy denials and service failures. Narrow results reduce unnecessary exposure.

### Disadvantages

Schema and provider versions can drift. An exact grammar may reject a valid future identifier format. Maintaining separate input and output checks requires domain ownership. A well-formed proposal can refer to the wrong order even when both orders are permitted.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong order | Ambiguous request | Valid unrelated ID | Misleading status | Compare original reference | Clarify ambiguity | Repeat verified lookup |
| Scope override | Extra argument | Tenant supplied by model | Cross-case risk | Exact field check | Trusted binding | Reject proposal |
| Adapter drift | New state value | Unknown result | Missing answer | Contract tests | Versioned vocabulary | Review mapping |
| Late response | Timeout race | Result after cancellation | Stale disclosure | Invocation epoch | Fence completion | Discard result |

### Cost and Performance Implications

Suppose 1,000 proposals contain 100 malformed requests and 50 distinct policy denials among the remaining 900. The gate forwards 850 reads. At an illustrative 200 ms service time that represents 170 aggregate service seconds, ignoring parallelism. The 150 withheld calls save 30 aggregate service seconds compared with blindly forwarding every request.

If each proposal uses 250 input tokens and 40 output tokens, the model workload is 290,000 tokens. A direct form lookup avoids that inference entirely. Compare the cost per correct inquiry resolved without operator intervention, including clarification and review time.

### Security and Governance Implications

Treat even a read as a privileged operation when records are customer-specific. The application must derive permission from the current user and service policy. Do not expose credentials, storage keys or unrestricted response objects to the model. A change operation needs its own contract, approval and recovery rules.

### Production Readiness Checklist

- [ ] Check exact operation name, version and argument fields.
- [ ] Bind tenant and principal independently of generated data.
- [ ] Test identical order IDs across permitted test workspaces.
- [ ] Verify zero adapter calls on rejection.
- [ ] Withhold incorrect, stale or unexpected results.
- [ ] Rehearse disabling the tool and using authenticated manual lookup.

### Architectural Verdict

Use typed invocation whenever a model can propose a business-system call. Prefer a direct authenticated lookup when intent is already structured. Keep model interpretation, resource authorization and domain execution separately testable.

## 8. Related Patterns

This pattern starts after a candidate operation is proposed. Selecting, discovering and governing operations are related decisions.

### Complementary Patterns

[CTX-010 · Chapter 043](./043-ctx-010-structured-output-enforcement.md) checks the original response representation. [TOL-005 · Chapter 048](./048-tol-005-tool-execution-gateway.md) enforces dispatch policy. [TOL-006 · Chapter 049](./049-tol-006-tool-result-validation.md) checks the returned record in greater depth.

### Alternative Patterns

[TOL-002 · Chapter 045](./045-tol-002-dynamic-tool-selection.md) shortlists operations before proposal when many are available. [TOL-004 · Chapter 047](./047-tol-004-tool-adapter.md) translates provider interfaces behind one domain operation. A direct UI call bypasses model selection altogether.

### Conflicting Patterns

Unrestricted dynamic operation names undermine a closed contract. A [TOL-003 · Chapter 046](./046-tol-003-tool-registry-and-discovery.md) discovery result must still resolve to an authorized, versioned implementation before binding.

### Pattern Variants

A function-call adapter accepts provider-native arguments. A protocol adapter receives a named tool request. A return-control design sends the proposed action to the application for fulfillment. All can share the same internal lookup and checks.

### Pattern Composition Example

The assistant selects order status, binds the authorized lookup, validates the returned resource and presents a short status. If the customer next requests cancellation, the harness starts a separate intent and requires the relevant approval. The read confers no write authority.

### Further Reading

- AWS, [Return control to the agent developer](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-returncontrol.html), describes receiving elicited action information for application-side fulfillment.
- Model Context Protocol, [Tools specification, 18 June 2025](https://modelcontextprotocol.io/specification/2025-06-18/server/tools), defines tool descriptions, input schemas and invocation messages. The local example is a domain adapter, not a protocol implementation.

[Open the companion project](../../patterns/tol-001-typed-tool-invocation/README.md)

---

[← Previous](043-ctx-010-structured-output-enforcement.md) · [Contents](../../README.md) · [Next →](045-tol-002-dynamic-tool-selection.md)
