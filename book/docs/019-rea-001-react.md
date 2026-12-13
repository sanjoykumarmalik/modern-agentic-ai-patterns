---
id: rea-001-react
title: "REA-001 · ReAct"
sidebar_label: "019 · ReAct"
sidebar_position: 19
description: "Alternate a proposed action with external evidence to update the next choice."
---

# Chapter 019 · REA-001 · ReAct

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REA-001 |
| Name | ReAct |
| Alternative names | Reasoning and acting, interleaved reasoning and action |
| Primary type | Reasoning and deliberation |
| Category | Reasoning and Deliberation |
| Secondary classifications | Tool-mediated evidence acquisition, iterative control |
| Technical lineage | Yao and colleagues, *ReAct: Synergizing Reasoning and Acting in Language Models* |
| Maturity | Emerging research-derived structure with documented implementations |
| Implementation complexity | Medium for bounded reads |
| Architecture layer | Harness and tool integration |
| Supported autonomy | A0–A3 subject to separately enforced operation policy |
| Typical latency | Sequential decision and observation stages |
| Typical cost | Sensitive to observation length, action count and finish policy |

**Quick assessment.** Identify a fact the model cannot know at the start, then identify the specific next action that depends on it. ReAct is worth evaluating when observations repeatedly change the information needed to solve a task.

The original research studies the interplay between reasoning and actions. This chapter applies that idea through an observable interface. The system records requested actions, validated observations and completion checks. It does not depend on access to a model's private reasoning.

## 2. Intent (The "Why")

Interleave task decisions with external actions so that each new observation can change what the system does next.

An initial prompt may contain an asset identifier while omitting the applicable service terms and the current usage reading. A model asked for an immediate answer must either abstain or make assumptions. A fixed retrieval query can also miss a dependent record whose identifier becomes available only after the first lookup.

ReAct gives the controller an opportunity to revise its next inquiry after each result. It does not establish that an external source is accurate, that a proposed operation is permitted or that the collected evidence supports the final answer.

## 3. Motivation & Use Cases (The "When")

### Real-World Scenario

A service desk receives a question about a commercial asset. Is it still within the usage threshold recorded in its service agreement?

The operator starts with a case reference. The asset register supplies a serial number and a contract reference. The contract determines whether the relevant test uses a calendar status or recorded operating hours. A meter reading is useful only in the second case.

The existing assistant retrieves a general service manual and explains the usual threshold. It has no evidence connecting the answer to this particular asset. Another proposed design reads every source for every request, including usage data that calendar-based cases do not require.

The new investigator acquires the asset linkage first, reads the applicable terms and requests a current meter reading only when the terms require it. The example uses synthetic service rules. Its outcome concerns one threshold. It does not authorize service, determine a complete entitlement or approve a claim.

Measure supported answers, incorrect conclusions, unnecessary meter reads, unresolved cases and elapsed time. For the operating team, an answer with the wrong contract reference is an error even if the numerical conclusion happens to be correct.

### When to Use

- A tool result supplies the identifier, hypothesis or evidence requirement for a later action.
- The best next inquiry varies across cases and may be difficult to enumerate in advance.
- The available tools return observations that can be checked independently.
- The task can end with explicit uncertainty when evidence is unavailable.

### When Not to Use

Use an ordinary join when all sources can be queried safely through one stable key. Use a deterministic branch when a contract field completely determines the remaining sequence. Avoid an open-ended ReAct loop for an operation whose steps must be approved in advance.

### Preconditions and Dependencies

Establish a trustworthy relationship between the case, asset and applicable agreement. Define which service owns each record and what makes an observation current. Restrict tool access to the caller's scope. Specify what the answer may claim when only part of the service agreement has been checked.

### Simpler Alternatives

A fixed asset lookup followed by a conditional meter read solves the supplied cases. The lab intentionally makes this alternative visible. A trained model becomes more interesting when contract forms vary, relevant information appears in several approved sources and field observations regularly change which source should be consulted next.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implication |
|---|---|---|---|---|---|
| Case resolver | Bind the investigation | Verified caller and case | Scoped request | Case system | Wrong asset examined |
| Decision model | Choose a useful action | Validated observations | One proposal | No authoritative facts | Invented reference |
| Harness | Alternate proposal and observation | Proposal and current state | Updated evidence or stop | Run store | Lost or repeated work |
| Action gate | Check dependencies and scope | Proposed operation | Admit or block | Policy owner | Unrelated record accessed |
| Domain adapters | Query asset, terms or meter | Trusted reference | Typed result | Source systems | Inconsistent facts |
| Evidence checker | Verify linkage and threshold | Accepted observations | Supported result or abstention | Domain rules | Incorrect service advice |

```mermaid
flowchart TD
  A["Scoped service inquiry"] --> B["Select next action from evidence"]
  B --> C{"Action allowed at this step?"}
  C -->|No| R["Block or refer"]
  C -->|Read| D["Query bound source"]
  D --> E{"Reference and freshness valid?"}
  E -->|No| R
  E -->|Yes| F["Append validated observation"]
  F --> G{"Decision allowance remains?"}
  G -->|Yes| B
  G -->|No| R
  C -->|Finish| H["Apply threshold predicate"]
  H --> I["Return narrow finding"]
```

The loop changes the information available to the selector. A tool returns data to the validator. Only the accepted projection enters the next invocation. The final answer is computed from evidence outside the model.

The lab counts finish as a decision. Another implementation can complete immediately after a sufficient observation. That choice changes the budget and should be explicit when comparing runs.

## 5. Collaboration & Execution Flow (The "How")

### Successful Execution

The meter fixture begins with case C9.

1. The application resolves C9 and grants read access to its associated asset.
2. The selector requests the asset observation. The adapter returns serial S4 and contract K2.
3. The selector requests terms using K2. The gate checks that K2 came from the asset record.
4. The terms specify a meter limit of 500 hours. A calendar-only answer would be unsupported.
5. The selector requests the meter for S4. The gate checks that S4 belongs to the linked asset.
6. The adapter reports a fresh reading of 490 hours. The validator accepts it.
7. The selector requests completion. The application compares the reading with the inclusive threshold.
8. The result is within the supplied threshold. The application makes no further service commitment.

| Decision | Action | Accepted observation | Consequence |
|---|---|---|---|
| 1 | asset | S4, K2 | Terms can now be addressed |
| 2 | terms K2 | Meter basis, limit 500 | A current usage reading is required |
| 3 | meter S4 | 490 hours | Threshold can be evaluated |
| 4 | finish | No additional read | Return within |

Switch the second result to a calendar basis with an active status. The third decision becomes finish. The investigator does not request the meter. This paired trace demonstrates the contribution of observation to action selection.

### Failure and Recovery Path

Suppose the terms response identifies K7. The original proposal was correctly addressed to K2, but the response belongs to another agreement. The gate cannot catch this by checking only the request. The response validator must compare the returned reference against K2 and stop before exposing unrelated terms to the next model call.

A stale meter reading produces a different failure. Its identity may be correct while its observation time is unsuitable. Obtain an authorized current reading or disclose that the threshold cannot be established. A missing value cannot safely be replaced with zero.

### Termination Conditions

| Condition | Enforcer | Disposition |
|---|---|---|
| Supported finish | Evidence checker | Within or outside |
| Unsupported finish | Dependency gate | Block |
| Review request | Selector and harness | Refer |
| Invalid, repeated or out-of-order operation | Action gate | Block before access |
| Invalid source, missing record or stale reading | Validator | Unverified |
| Decision count exhausted | Harness | Limit |
| Deadline, token or cost limit | Production runtime | Stop before additional dispatch |
| Cancellation or withdrawn permission | Runtime and adapters | Reject new work and retain restricted evidence |

The demonstration permits only legal next steps, so a repeat of the asset read after acceptance fails immediately. An open retrieval environment also needs explicit progress checks because several different queries can return the same underlying fact.

## 6. Implementation & Prompt Mechanics

### Implementation Strategy

Keep the public action protocol small. An action names a source and, when necessary, a reference already present in trusted observations. The harness evaluates that reference independently. Obtain the actual provider credentials and query scope from the application.

The local actor is deterministic. It reproduces the observable interface of an interleaved controller without calling a model. The example demonstrates a constrained adaptation of ReAct. It cannot evaluate learned reasoning behavior or reproduce the original paper's experimental results.

### State Model

```python
from typing import TypedDict

class Asset(TypedDict):
    serial: str
    contract: str

class Meter(TypedDict):
    hours: int

class Terms(TypedDict, total=False):
    basis: str
    limit: int
    active: bool
```

A calendar result requires an active flag. A meter result requires a positive limit. The parser enforces the conditional fields and rejects a Boolean passed as a numeric reading. Maintain separate evidence records for the source identity, version and observation time in a live deployment.

### Input and Output Contracts

The selector receives only observations accepted so far.

```json
{"asset":{"serial":"S4","contract":"K2"},"terms":{"basis":"meter","limit":500}}
```

It proposes one operation.

```json
{"action":"meter","ref":"S4"}
```

The scoped adapter returns a record with a reference and a freshness decision.

```json
{"ref":"S4","hours":490,"fresh":true}
```

After validation the next selector view includes only the permitted observation.

```json
{"meter":{"hours":490}}
```

This last object is the new portion of the view. Earlier facts remain available. The service must calculate freshness using trusted timestamps and the applicable policy. The Boolean fixture stands in for that calculation.

### Prompt Design

```text
Assess one service threshold. Use only verified observations.
Request {"action":"asset"} to find the asset linkage.
Then request {"action":"terms","ref":"K2"} using the observed contract reference in place of K2.
For meter terms request {"action":"meter","ref":"S4"} using the observed serial in place of S4.
When the required evidence is available return {"action":"finish"}.
If the task is unsupported return {"action":"review"}.
Return exactly one action. Do not provide an explanation, invent a reference or authorize service.
```

The examples teach the structure of an action. They also introduce a test obligation. Change the reference values in a fixture and confirm that a live model copies the observed values rather than the examples. The gate must block a copied example that no longer matches the case.

### Control Logic

```text
Initialize an empty evidence set and finite decision allowance
Ask for a single proposal using only accepted observations
Allow review at any point
Check the action against the legal transitions and bound references
If finishing, compute the finding from the accepted facts
Otherwise query the scoped adapter and validate the response
Stop on missing or conflicting evidence
Append the reduced observation and repeat
Return an inconclusive result when the allowance ends
```

### Reference Implementation

The following function supplies the legal non-review actions in `src/react.py`.

```python
def allowed(e):
    if "asset" not in e:
        return [{"action": "asset"}]
    if "terms" not in e:
        return [{"action": "terms", "ref": e["asset"]["contract"]}]
    if e["terms"]["basis"] == "meter" and "meter" not in e:
        return [{"action": "meter", "ref": e["asset"]["serial"]}]
    return [{"action": "finish"}]
```

The application also permits review at every point. There is only one other legal action in each state. This is a strong signal that the demonstrated scope is better implemented as a deterministic workflow. Preserve the validator when testing a broader environment where several inquiries are justified.

### Tool and Integration Contracts

| Adapter | Input owner | Required checks | Unusable result |
|---|---|---|---|
| Asset | Authenticated case application | Case binding and valid linkage | Missing serial or unrelated asset |
| Terms | Verified asset record | Agreement reference and supported basis | Wrong reference or incomplete condition |
| Meter | Verified serial | Identity, nonnegative integer and freshness | Stale, missing or invalid reading |

Apply per-call timeouts, restricted read credentials and a common investigation deadline. The task is read-only. If an organization wants to create a claim afterward, introduce a separate action contract, authorization decision and intent identity.

### Production Controls

Prevent tool results from entering the next invocation as raw instructions. Keep a projection of approved fields. Limit payload size, provider calls and decision count. Preserve evidence references for dispute resolution. Recheck the binding when an asset can move between contracts during the investigation.

A source may change between reads. Decide whether to obtain a consistent snapshot or verify versions again at completion. If the agreement changed during the run, earlier facts may no longer form a valid chain.

### Testing and Evaluation

| Fixture | Expected finding | Reads | Key check |
|---|---|---:|---|
| meter | within | 3 | 490 is within 500 |
| calendar | within | 2 | No meter query |
| outside | outside | 3 | 501 exceeds 500 |
| stale | unverified | 3 | Freshness required |
| wrong | unverified | 2 | Agreement reference mismatch |

Additional tests exercise the exact 500-hour boundary, an early finish, an invented reference, missing evidence, an untrusted extra field and a three-decision ceiling. The trial must reject every mismatched reference even if the threshold value would lead to the same numerical answer.

### Quick Start

```bash
cd patterns/rea-001-react
python src/react.py
python -m unittest discover -s tests -v
```

Compare the effect of different finish budgets.

```python
from src.react import cases, run

case = cases()["meter"]
print(run(case, limit=3)[0])
print(run(case, limit=4)[0])
```

The results are `limit` and `within`. In the first run all three observations are available but no allowance remains for a selector-issued finish. Consider replacing that final decision with immediate deterministic completion.

## 7. Trade-offs & Consequences

### Advantages

The next inquiry can use identifiers discovered during the task. Unneeded reads can be skipped. Operators can inspect the first point where a proposal diverged from the available evidence. The evidence validator remains reusable across model versions.

### Disadvantages

Sequential dependencies increase latency. Replaying prior observations in every model call can increase input usage. A wrong initial linkage can affect every later step. A restrictive gate can render an expensive model redundant.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong reference | Example copied | Proposed K2 differs from source | Unrelated agreement | Compare proposal | Bind references | Rebuild authorized view |
| Invalid observation | Provider mismatch | Response returns another ID | Incorrect advice | Validate response | Reject projection | Investigate integration |
| Stale usage | Delayed meter | Old reading accepted | Incorrect threshold | Age check | Enforce freshness | Obtain current reading |
| Finish starvation | Budget counts only reads | Complete facts but no decision | Extra review | Replay boundary | Reserve finish or auto-complete | Compute from verified state |

### Cost and Performance Implications

A meter case uses four decisions and three reads. A calendar case uses three decisions and two reads. If 60 percent of cases are meter based and all sources succeed, the expected counts are 3.6 decisions and 2.6 reads per case. At assumed prices of USD 0.004 per decision and USD 0.001 per read, the cost is USD 0.017 per case before failures and support.

Immediate deterministic completion removes one model decision per successful case. A fully deterministic conditional lookup removes the remaining inference calls for this specific schema. Compare both alternatives on the same workload.

### Security and Governance Implications

Enforce access to the individual source record, restrict references to validated relationships and preserve provenance. Avoid sending entire agreements to models when a typed service can provide the applicable rule. A threshold finding must not be presented as approval of a broader business action.

### Production Readiness Checklist

- [ ] Verify each action against the current observation set.
- [ ] Reject wrong references on both request and response.
- [ ] Test freshness, version drift and exact numerical boundaries.
- [ ] Account for finish decisions and rejected proposals.
- [ ] Compare with a deterministic conditional lookup.
- [ ] Document which conclusion the evidence actually supports.

### Architectural Verdict

Use ReAct when observations determine meaningful choices among possible actions. The worked case teaches the interface and its controls. Its narrow rules favor a deterministic implementation. Expand model discretion only when the customer workload contains useful alternatives that are difficult to encode and can be evaluated reliably.

## 8. Related Patterns

### Complementary Patterns

**ARC-002, Chapter 013** bounds execution. **TOL-006, Chapter 049** validates observations. **REL-006, Chapter 108** detects repeated actions. Each addresses a different failure of the interleaved process.

### Alternative Patterns

**PLN-001, Chapter 028** prepares a plan before execution. **KNO-006, Chapter 065** follows evidence between sources when the primary task is retrieval and the links can be expressed as queries.

### Conflicting Patterns

An immutable step sequence can remove the discretion that justifies a model-directed loop. Aggressive context compression can discard source identifiers needed to validate later actions. Keep essential bindings outside summaries.

### Pattern Variants

A read-only investigator gathers evidence. An action-capable version can propose changes behind separate policy checks. A constrained adaptation can use automatic completion when the accepted evidence is sufficient.

### Pattern Composition Example

A service workflow invokes REA-001 only for unfamiliar agreement structures. A typed adapter determines the applicable thresholds, deterministic checks evaluate them and HUM-004 receives incomplete evidence. No part of the investigation creates a service claim.

### Further Reading

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) by Yao and colleagues is the primary research reference.
- [ReWOO](https://arxiv.org/abs/2305.18323) explores a different arrangement that separates planning from tool observations.
- [Model Context Protocol tools specification](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) provides a versioned example of tool declarations and result handling.

[Open the companion project](../../patterns/rea-001-react/README.md)

---

[← Previous](018-arc-007-bounded-autonomy.md) · [Contents](../../README.md) · [Next →](020-rea-002-reflection.md)
