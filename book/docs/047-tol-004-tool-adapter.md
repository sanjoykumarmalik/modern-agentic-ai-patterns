---
id: tol-004-tool-adapter
title: "TOL-004 · Tool Adapter"
sidebar_label: "047 · Tool Adapter"
sidebar_position: 47
description: "Translate a stable domain contract to provider-specific interfaces."
---

# Chapter 047 · TOL-004 · Tool Adapter

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | TOL-004 |
| Name | Tool Adapter |
| Alternative names | Connector adapter, domain interface translation |
| Primary type | A · Adaptation of a conventional design pattern |
| Category | Tool Use and Enterprise Integration |
| Secondary classifications | Message translation, provider abstraction |
| Technical lineage | Adapter pattern and enterprise integration translators |
| Maturity | Established |
| Implementation complexity | Medium for provider-specific identity and state mapping |
| Architecture layer | Integration boundary behind the tool gateway |
| Supported autonomy | A0 translation, A3 authorized read |
| Typical latency | One mapped provider read plus local translation |
| Typical cost | Provider request and mapping maintenance, no inference needed for conversion |

**Five-minute assessment.** Ask the sales lead whether “qualified” means the same thing in both customer relationship management systems. A field-name mapping takes minutes. Agreement on when a lead becomes qualified can take much longer. Start with the business transition.

Chapter 046 published versioned capabilities. The adapter lets the platform keep one reviewed business operation while the provider implementation differs by deployment.

## 2. Intent (The "Why")

Translate a stable domain request into a provider-specific call and project the reply back into the domain's vocabulary. Reject responses whose identity or meaning cannot be established.

A prompt that teaches every provider's field names ties business instructions to integration details. A model may accidentally mix identifiers or interpret an unfamiliar state as the nearest known category. A deterministic adapter localizes those differences. It cannot create equivalence where the underlying business definitions differ.

## 3. Motivation & Use Cases (The "When")

A sales operations desk supports two fictional CRM systems, Alpha and Beta. During a migration the desk needs the current lead stage for an authorized customer account.

### Real-World Scenario

Alpha accepts a workspace string and a contact identifier such as C01. It returns a letter code. Beta uses a numeric organization and an integer contact number. Its qualification stage is encoded as 20. Both providers have a documented mapping to the desk's three-state vocabulary for the pilot cohort.

Initially the assistant receives both provider manuals. A query for C01 sometimes loses the leading zero when copied back into the review record. A new Beta phase is occasionally described as qualified even though the business owner has not mapped it.

The FDE defines a single operation returning the original customer identifier and a canonical stage. A trusted deployment binding selects the adapter. The desk measures agreement with approved provider records, unmapped-code frequency and migration defects requiring operator correction.

### When to Use

Use adapters when a stable business operation spans providers, tenants are migrating on different dates or an upstream contract changes more frequently than the agent workflow. Favor deterministic transformations with explicit mapping ownership.

### When Not to Use

Avoid a universal interface when providers expose genuinely different business actions. If Beta distinguishes qualification by a person from a score threshold while Alpha records only the latter, a shared qualified label may erase a material distinction. Expose separate fields or capabilities.

### Preconditions and Dependencies

Obtain approved state definitions, tenant mappings, identifier rules, provider authorization and examples of missing, retired and unknown states. Agree which system is authoritative during migration. Maintain provider-specific fixtures independent of the implementation's mapping tables.

### Simpler Alternatives

For one stable provider a direct typed client is often sufficient. A single upstream reporting view can normalize read-only data when its freshness and permission model meet the desk's needs. Use a runtime adapter when the operation must consult the currently authoritative service.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Domain client | Express business intent | Customer ID | Lead-stage query | Request ID | Wrong customer |
| Gateway | Bind authority and deployment | Principal, account | Authorized adapter | Binding revision | Wrong provider |
| Request adapter | Translate identity | Domain key | Provider fields | Identity map | Lost leading zero |
| CRM client | Perform approved read | Scoped fields | Raw reply | Connection and timeout | Unavailable record |
| Response adapter | Verify and translate | Reply, expected key | Canonical lead | Code table | False qualification |
| Data owner | Resolve mapping gaps | Unknown states | Approved release | Semantic definitions | Unreviewed drift |

```mermaid
flowchart TD
  A["Lead-stage query"] --> B{"Authorized account and binding?"}
  B -->|No| X["Reject before call"]
  B -->|Alpha| C["Workspace and contact"]
  B -->|Beta| D["Organization and number"]
  C --> E["Alpha CRM"]
  D --> F["Beta CRM"]
  E --> G{"Expected shape and identity?"}
  F --> G
  G -->|No or unavailable| H["Withhold lead"]
  G -->|Yes| I{"Approved stage mapping?"}
  I -->|No| J["Data owner review"]
  I -->|Yes| K["Original ID and canonical stage"]
```

The branch is chosen by the deployment binding. A model cannot switch providers after an unsuccessful read. Both response paths converge on the same domain contract, but their identity checks and code tables remain provider-specific.

## 5. Collaboration & Execution Flow (The "How")

The pilot contains one tenant, north, and two authorized customer IDs. In Beta the approved organization mapping for north is 7.

### Successful Execution

1. The desk requests the stage for C01. The domain binder checks the exact three-character grammar and confirms the account grant.
2. For an Alpha deployment, the adapter constructs a workspace of north and a contact of C01. The recorded reply repeats both fields and supplies stage Q.
3. The response adapter verifies the exact field set, checks identity and maps Q to qualified.
4. In a separate Beta deployment replay, the same domain input produces organization 7 and number 1. The recorded phase is the integer 20.
5. The Beta adapter checks numeric types and values before mapping 20 to qualified. It copies the original canonical key C01 into the result rather than reconstructing it from display text.
6. The two replay results agree. In normal operation the harness invokes only the bound provider. Dual reads require a separately approved migration comparison.

| Domain meaning | Alpha | Beta |
|---|---|---|
| New | N | 10 |
| Qualified | Q | 20 |
| Closed | C | 90 |

These mappings are synthetic. Closed makes no distinction between won and lost. A revenue forecast would require a richer contract.

### Failure and Recovery Path

Case 4 returns Beta phase 25. The type is correct but the meaning is unapproved. Return unmapped with no lead. Ask the CRM owner for the phase definition and review historical examples before updating the table.

Case 6 returns Boolean true in the numeric identifier position. Python can compare true equal to one. Checking the exact type as well as the value prevents this malformed response from passing as customer C01. A wrong organization also stops the result even when the phase is valid.

### Termination Conditions

One query selects one adapter and consumes at most one recorded reply. Invalid queries and unauthorized accounts stop before translation. Missing replies, malformed shapes, mismatched identity and unmapped states end without a canonical lead. No automatic provider switch or generated mapping is allowed.

A live gateway stops on revocation, cancellation, service deadline or exhausted retry and spend allowance. Bound any optional model proposal separately. A repeated unknown stage should open one mapping incident rather than trigger a sequence of provider reads.

## 6. Implementation & Prompt Mechanics

Design the canonical contract around the exact business question. A small, stable result is easier to test than a union of every field each provider might return.

### Implementation Strategy

Write an explicit mapping table for the supported cohort. Record the source of each semantic equivalence and the owner who can approve changes. Use a dedicated identity resolver for customer IDs that do not follow the lab's simple numeric rule. Check for collisions and missing mappings before migration.

The request translator keeps the original key. The response translator verifies the provider's echoed identity and then maps a known code. If an upstream service omits identity from the response, establish a trustworthy association through an authenticated request correlation or a scoped lookup contract.

### State Model

```python
from typing import NamedTuple

class Binding(NamedTuple):
    tenant: str
    provider: str
    organization: str
    mapping_version: str
    adapter_version: str

class LeadStage(NamedTuple):
    customer_id: str
    stage: str
```

Persist the binding revision and source observation time with a restricted receipt. Keep provider credentials outside the request object. A migration can change the binding for new calls while requiring old in-flight replies to be discarded or reconciled.

### Input and Output Contracts

The lab envelope contains query, adapter and reply. Only query is the caller's domain input, a closed object with customer_id matching C and two ASCII digits. Adapter is a trusted fixture binding, alpha or beta. Reply is the recorded provider response, with null simulating timeout. Trusted configuration supplies tenant and permitted accounts.

Output contains status, request and lead. Request is a synthetic provider request shown for testing only. Invalid and denied return no request. Unavailable, mismatch, malformed and unmapped return a request but no lead. Only ok returns the canonical customer_id and stage. Stage is new, qualified or closed.

```json
{
  "query": {
    "customer_id": "C01"
  },
  "adapter": "alpha",
  "reply": {
    "workspace": "north",
    "contact": "C01",
    "stage": "Q"
  }
}
```

The expected result follows.

```json
{
  "status": "ok",
  "request": {
    "workspace": "north",
    "contact": "C01"
  },
  "lead": {
    "customer_id": "C01",
    "stage": "qualified"
  }
}
```

The request field in the result lets the lab inspect the outbound transformation. A production model should receive only the canonical lead or a limited error classification. The public caller cannot set adapter or reply.

### Prompt Design

The optional proposal prompt is provider-independent.

```text
System
Propose a read of a customer's current lead stage. Return one JSON
object with customer_id copied from the message. Use null if the identifier
is missing or ambiguous. Do not name a provider, select a tenant, propose
an update or infer the stage.
Task
Message: {{message_json}}
```

Copy the customer ID exactly. The harness independently verifies the ID against the current customer context. No provider stage dictionary belongs in the prompt. The same wording can serve the migration cohort because translation occurs after proposal.

### Control Logic

```text
validate the canonical query
bind the current tenant, account grant and adapter
map the domain key to an approved provider key
read once under the provider-specific identity
check response fields, types and echoed identity
return only a known mapped state with the original ID
hold an unknown state for semantic review
```

Keep failure categories distinct. An unavailable provider calls for service investigation. An unknown business code calls for a mapping decision. Sending both to a generic retry queue obscures the owner.

### Reference Implementation

This Python example uses a recorded response in place of network access. It deliberately treats unexpected projected fields as a contract error. The provider client should request only the documented projection when the upstream API supports it.

```python
import json
import re
from pathlib import Path

A = {"N":"new","Q":"qualified","C":"closed"}
B = {10:"new",20:"qualified",90:"closed"}

def run(x, cfg):
    request = None

    def stop(status, lead=None):
        return dict(status=status, request=request, lead=lead)

    if (type(x) is not dict or set(x)!={"query","adapter","reply"}
            or x["adapter"] not in ("alpha","beta")):
        return stop("invalid")
    q = x["query"]
    if (type(q) is not dict or set(q)!={"customer_id"}
            or type(q["customer_id"]) is not str
            or not re.fullmatch("C[0-9]{2}",q["customer_id"])):
        return stop("invalid")
    key = q["customer_id"]
    if (cfg["tenant"]!="north" or type(cfg["accounts"]) is not list
            or key not in cfg["accounts"]):
        return stop("denied")

    r = x["reply"]
    alpha = x["adapter"]=="alpha"
    request = ({"workspace":"north","contact":key} if alpha else
               {"org":7,"number":int(key[1:])})
    if r is None:
        return stop("unavailable")
    field = "stage" if alpha else "phase"
    if type(r) is not dict or set(r)!=set(request)|{field}:
        return stop("malformed")
    if any(type(r[k]) is not type(v) or r[k]!=v for k,v in request.items()):
        return stop("mismatch")
    if type(r[field]) is not (str if alpha else int):
        return stop("malformed")
    mapping = A if alpha else B
    if r[field] not in mapping:
        return stop("unmapped")
    return stop("ok",{"customer_id":key,"stage":mapping[r[field]]})
```

### Tool and Integration Contracts

Expose `lead_stage(scope, customer_id, deadline) -> LeadStage` internally. Map to `alpha_read(workspace, contact)` or `beta_read(org, number)` behind a controlled binding. The provider client resolves credentials from its own runtime. Require read-only access and a finite deadline.

If exposed as an MCP tool, declare one domain input schema and one documented output contract. Keep provider-specific errors out of the model-visible response. Do not rely on a common transport to reconcile provider semantics. A retry of a read can observe a newer stage, so record observation time and never claim replay equivalence without a source revision.

### Production Controls

Pin adapter and mapping versions in the registry. During migration run approved shadow comparisons on a limited cohort with no writes. Compare observations from equivalent time windows to distinguish genuine mapping defects from a lead changing between reads.

Track latency, unmapped codes, malformed replies and identity mismatches by adapter release. Restrict diagnostic payloads and strip unrelated personal data. On a mapping defect suspend the affected projection. Roll back only if the previous mapping still matches the provider contract and remains authoritative.

### Testing and Evaluation

The evaluator checks two customers across three canonical stages and two providers, giving twelve explicit mapping observations. It uses an independently stated set of expected values. The negative fixtures cover unauthorized accounts, an unexpected property, a mismatched organization, a Boolean identifier and a string where an integer is required.

**Thirty-minute engineering assessment.** Compare the first two canonical outputs and their outbound requests. Add a new Beta phase in a disposable fixture. Verify that it produces unmapped. Then change the organization while preserving the valid phase. The result must fail identity checking before any stage can be used.

Require exact parity for approved mappings, zero canonical results on unauthorized or mismatched identities and review of every unknown code. Compare this approach with direct provider-specific clients using the same migration data. Include adapter maintenance effort and the time to onboard a new stage.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/tol-004-tool-adapter
python3 -m src.demo
sh scripts/check.sh
```

Cases 1 and 2 both return C01 qualified. Case 4 returns unmapped. The evaluator prints twelve provider mappings. No live CRM or model is contacted.

## 7. Trade-offs & Consequences

A stable domain interface can simplify clients while making the adapter team responsible for reconciling differences that previously appeared in every workflow.

### Advantages

Provider changes remain localized. Domain tests can run against both implementations. An assistant no longer needs provider field names in its context. Operators can compare a small set of consistent error categories across deployments.

### Disadvantages

A common vocabulary may erase meaningful distinctions. A new upstream field can break strict projection checks. Mapping ownership, versioning and migration comparisons add work. A hidden fallback can return plausible data from the wrong system of record.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Lost identity | Numeric conversion | C01 becomes 1 in output | Bad record association | Round-trip fixture | Preserve canonical ID | Rebuild projection |
| False qualification | Unknown code defaulted | Phase 25 appears qualified | Incorrect follow-up | Unknown-code test | Explicit map | Owner review |
| Wrong organization | Stale migration binding | Echoed org differs | Data exposure | Check bound identity | Scoped credentials | Suspend adapter |
| Type drift | Provider changes number to text | Malformed reply | Missing status | Contract replay | Pin version | Approve new adapter |

### Cost and Performance Implications

Assume Alpha takes 180 ms and Beta takes 260 ms per read. With a 60 percent Alpha and 40 percent Beta mix, mean provider time is 212 ms. Add an illustrative 3 ms of local binding and translation for 215 ms before queueing. This weighted mean cannot establish a tail latency objective.

A five percent dual-read comparison on 10,000 inquiries adds 500 provider requests. Include those charges, mapping maintenance and reviewer effort in cost per correct stage. The translation itself needs no model tokens. Compare prompt savings only against an alternative that actually includes provider descriptions.

### Security and Governance Implications

A tenant's migration state can be sensitive. Resolve it through a restricted binding service. Keep production identifiers and provider payloads away from untrusted prompts. Scope credentials independently for each deployment. An authorized Alpha read does not automatically authorize a Beta comparison.

### Production Readiness Checklist

- [ ] Obtain business sign-off on every state equivalence.
- [ ] Test leading zeros, identifier collisions and type changes.
- [ ] Reject mismatched organization and account responses.
- [ ] Separate unmapped codes from service timeouts.
- [ ] Compare providers on an approved, time-aligned cohort.
- [ ] Exercise rollback of the adapter and mapping together.

### Architectural Verdict

Use an adapter when the business meaning is stable across providers. Keep divergent semantics explicit. A missing mapping is an actionable integration finding and should never become a guessed lead stage.

## 8. Related Patterns

An adapter translates a contract. The surrounding platform remains responsible for admission, discovery and active enforcement.

### Complementary Patterns

[TOL-001 · Chapter 044](./044-tol-001-typed-tool-invocation.md) checks client arguments. [TOL-003 · Chapter 046](./046-tol-003-tool-registry-and-discovery.md) pins the adapter release. [TOL-006 · Chapter 049](./049-tol-006-tool-result-validation.md) validates the domain result and its freshness.

### Alternative Patterns

A shared reporting store can normalize historical reads. [MAC-001 · Chapter 071](./071-mac-001-orchestrator-worker.md) can coordinate genuinely distinct provider tasks when one canonical operation cannot express the business need.

### Conflicting Patterns

[REL-005 · Chapter 107](./107-rel-005-dependency-fallback.md) can introduce a second provider whose data have different authority or freshness. Permit fallback only after the owner establishes semantic equivalence, current access and acceptable staleness.

### Pattern Variants

A thin adapter renames fields. A semantic adapter reconciles vocabularies and units. A migration adapter also binds customers to provider versions and records comparison evidence.

### Pattern Composition Example

A lead assistant proposes a stage lookup. [TOL-005 · Chapter 048](./048-tol-005-tool-execution-gateway.md) authorizes the customer resource, resolves the tenant's binding and invokes the adapter. An unmapped phase creates a review case. A verified stage can support a later sales recommendation.

### Further Reading

- Hohpe and Woolf, [Message Translator](https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageTranslator.html), describe translation between message formats. The CRM example adds explicit identity and semantic checks.
- Model Context Protocol, [Tools specification, 18 June 2025](https://modelcontextprotocol.io/specification/2025-06-18/server/tools), describes the external tool contract that can sit above provider-specific adapters.

[Open the companion project](../../patterns/tol-004-tool-adapter/README.md)

---

[← Previous](046-tol-003-tool-registry-and-discovery.md) · [Contents](../../README.md) · [Next →](048-tol-005-tool-execution-gateway.md)
