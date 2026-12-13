---
id: rel-004-graceful-degradation
title: "REL-004 · Graceful Degradation"
sidebar_label: "106 · Graceful Degradation"
sidebar_position: 106
description: "Return an explicitly limited safe service when full completion is unavailable."
---

# Chapter 106 · REL-004 · Graceful Degradation

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | REL-004 |
| Name | Graceful Degradation |
| Alternative names | Reduced service, limited-function mode |
| Primary type | A · Adaptation of a conventional engineering pattern |
| Category | Reliability and Resilience |
| Secondary classifications | Capability selection, truthful response design |
| Technical lineage | Graceful degradation under partial dependency failure |
| Maturity | Established |
| Implementation complexity | Medium when response components can be separated |
| Architecture layer | Application orchestration and presentation |
| Supported autonomy | A0 information only in this design |
| Typical latency impact | Shorter path when optional work is removed |
| Typical cost impact | Lower inference demand with possible increases in assisted support |

**Five-minute assessment.** Turn off the language model and ask the desk to show what remains useful. Then turn off the case database and ask the same question. A live status without an explanation and a general guide without a status solve different parts of the user's problem. The interface should make that difference obvious.

## 2. Intent (The "Why")

Offer a smaller, explicitly described service when some capabilities are unavailable. Keep every prerequisite for the claims and actions that remain.

A model can produce a plausible account update from generic procedures even when the account record cannot be read. The application must decide what it knows before it asks for prose. Degradation improves continuity only when the remaining response helps the user without implying a result the system could not verify.

## 3. Motivation & Use Cases (The "When")

The supplier portal has opened its regional [Circuit Breaker](105-rel-003-circuit-breaker.md). Users asking “Has my amendment closed?” receive a generic error. Some submit the amendment again. The product owner asks for a useful page during the outage, and a designer proposes showing the most recent status held in the browser.

### Real-World Scenario

The team rejects the browser copy because a different user may have signed in and the case may have changed. It defines three useful modes. Full mode permits an explanation of a verified live record. Record mode presents that record in a fixed layout without model commentary. Guide mode offers an approved process page and explicitly says the live state is unavailable.

A supplier in guide mode sees “Live status unavailable. This link explains the general process.” No pending badge appears. The page does not advise resubmission. If the approved guide is stale or out of scope, the page gives a plain unavailable message. If access cannot be confirmed, even the case's existence remains undisclosed.

Measure customers who complete a useful next step without a repeat submission. Record full answers separately from guide visits. A page view cannot be counted as an answered status question.

### When to Use

Use degradation when a product has separable benefits and the team can specify the evidence required for each one. Examples include showing source links without a synthesized explanation, returning read-only records during a write outage and providing a saved draft without promising delivery.

### When Not to Use

Do not remove authorization, identity verification or a mandatory approval because a dependency is unavailable. Do not show cached decisions as current facts. If a partial answer would predictably lead the customer to take a harmful action, stop and provide a clear route to a qualified person.

### Preconditions and Dependencies

List the capabilities, mandatory evidence, optional enrichments, authorization boundaries and allowed response fields. Agree on freshness with the content owner. Prepare static messages and ensure they remain available without the failed service. Define how operations can force a restricted mode during an incident.

### Simpler Alternatives

For a rarely used action a clear error with a staffed support option may be sufficient. If a verified record is already easy to understand, render it directly and remove the generation dependency. Use a replacement service only if it can satisfy the original contract.

## 4. Structure & Participants (The "Who/What")

| Participant | Owns | Required output |
|---|---|---|
| Identity boundary | Current access decision | Trusted allow or restricted result |
| Case adapter | Fresh authorized status | Known state or unavailable |
| Guide registry | Approved route and scope | Version, age and eligibility |
| Mode selector | Ordered capability rules | Permitted response fields |
| Renderer | Static wording and optional explanation | Visible limitation |
| Operations lead | Recovery and impact review | Mode distribution and outcomes |

```mermaid
flowchart TD
  A["Check access"] -->|Unconfirmed| X["Restricted response"]
  A -->|Allowed| B["Live record available"]
  B -->|Yes| C["Explanation available"]
  C -->|Yes| F["Record with explanation"]
  C -->|No| R["Record only"]
  B -->|No| D["Approved current guide"]
  D -->|Yes| G["General guide only"]
  D -->|No| U["Unavailable response"]
```

The control flow discards unsupported fields before rendering. A guide is never used to predict a case state. Identity checks occur before private lookups in the deployed request path. The lab receives precomputed flags to test the selector separately.

## 5. Collaboration & Execution Flow (The "How")

1. Resolve authorization and tenant identity for the requested case.
2. Attempt a live read only when permitted and within the remaining deadline.
3. If a verified record is available, determine whether explanation is supported.
4. Otherwise resolve the approved guide for the user's scope and check its age.
5. Construct a fresh response object containing only fields allowed in that mode.
6. Replace the previous interface state and record the mode and next customer action.

### Successful Execution

A live read reports closed. The generation service is unavailable. The selector emits record with the status closed and a fixed notice explaining the missing commentary. The user can answer the original question without waiting for another model. No guide lookup is needed.

### Failure and Recovery Path

The live read fails while generation remains healthy. The selector omits status entirely from the visible response and supplies a scoped guide link. The same guide at age 60 minutes has reached its exclusive expiry. It must no longer appear. The application returns unavailable and records the reason.

A subtler failure occurs in a browser that merges the new response into an old view. The old green closed badge survives beside the outage message. Replace the entire response state, clear accessibility labels and test browser history restoration after account switches.

### Termination Conditions

Choose one mode per response. A failed optional explanation can downgrade to record once. A failed guide check stops at unavailable. Do not loop between renderers or automatically replay a customer mutation during recovery. Refresh current evidence and authorization on the next request.

## 6. Implementation & Prompt Mechanics

**Thirty-minute assessment.** Spend ten minutes mapping claims to evidence, ten disabling services independently and ten testing the transition from a full response to a restricted one. Inspect visible text, cached data, screen-reader output and any action buttons.

### Implementation Strategy

Use a deterministic selector and a closed response schema. The offline companion describes which capabilities the renderer may use. Full mode enables a separate explanation step. It does not call a model. Record, guide, unavailable and restricted are fully expressible with preapproved messages.

### State Model

The input tuple contains an authorization boolean, a live state or null, generation availability, guide availability, guide age in minutes and guide scope match. The live state must already be bound to the authenticated case and fresh. The guide has an exclusive lifetime of 60 minutes in the exercise.

In production keep separate reason codes for missing evidence, failed retrieval and an open circuit. Do not expose operational details in the customer message. Record a content revision for each approved route.

### Input and Output Contracts

```json
[true,null,true,true,59,true]
```

```json
{"mode":"guide","status":null,"link":"/help/transfers","message":"Live status unavailable. This link explains the general process.","can_submit":false}
```

The path is illustrative and local to a fictional portal. A null status means that the application has no value to display. Never convert it to pending. All modes prohibit submission because this is a read-only question. Validate flags strictly and reject unknown states.

### Prompt Design

```text
System: Explain a verified case record in one short sentence.
Task: Describe only the supplied state. Do not infer a reason, predict
completion or recommend resubmission. Keep the state unchanged.
If the record is missing or ambiguous, return RECORD_ONLY.
Verified record: {{authorized_state}}
```

Use this prompt only for full mode. The record itself remains visible as the authoritative field. Reject unsupported commentary and retain the direct record if explanation fails. Other modes use fixed language without inference.

### Control Logic

```text
If access cannot be confirmed return restricted
If a live state exists return full or record according to availability
If a scoped guide is present and unexpired return guide without a state
Otherwise return unavailable with no state, link or submit capability
```

The order expresses business priority. An available guide cannot override a valid direct answer or an authorization failure.

### Reference Implementation

```python
def respond(row, cfg):
    authorized, live, generation, guide, age, scope = row
    if any(type(x) is not bool for x in (authorized,generation,guide,scope)):
        raise ValueError("invalid flag")
    if type(age) is not int or age < 0:
        raise ValueError("invalid age")
    def output(mode, status=None, link=None):
        return dict(mode=mode, status=status, link=link,
                    message=cfg["messages"][mode], can_submit=False)
    if not authorized:
        return output("restricted")
    if live is not None:
        if live not in cfg["states"]:
            raise ValueError("invalid live status")
        return output("full" if generation else "record", live)
    if guide and scope and age < cfg["ttl"]:
        return output("guide", link=cfg["path"])
    return output("unavailable")
```

The output helper creates a new object for each call. The implementation trusts configuration, including the relative link. The real registry should permit only approved destinations and recheck access when the customer follows the link.

### Tool and Integration Contracts

Define `read_status(case_ref, deadline)` to return a versioned status, a verified absence or an unavailable disposition. Handle a verified missing case through its own authorized product path. The sample models only unavailable and valid records.

Define `guide_for(scope, procedure_revision)` to return a trusted local route and expiry. Set an illustrative 50-millisecond lookup allowance within the response reserve. On timeout omit the link. Keep this read independent of the failed case backend. Make interface updates idempotent by binding each response to the current request and discarding older completions.

### Production Controls

Test every supported dependency combination. Record full, record, guide, unavailable and restricted separately. Monitor transitions, duration in each mode, stale-link rejections, repeat submissions and support contacts. A sudden rise in restricted responses warrants an identity-service investigation. Do not remove access checks to improve the availability chart.

### Testing and Evaluation

The seven fixtures include a healthy record, missing generation, usable guide, expired guide, denied access, mismatched scope and total content failure. The matrix covers 192 combinations of authorization, live state, generation, guide availability, age and scope. Every response must exclude submission. Every restricted response must omit both private state and guide.

For field acceptance, compare a generic error page with the limited design during a controlled exercise. Ask users what they believe happened to their case. Require zero unsupported status claims and no stale badges in browser transition tests. Measure repeat submissions and correct understanding separately. Do not expose customers to a deliberately misleading control.

### Quick Start

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-004-graceful-degradation
sh verify.sh
python3 main.py
```

Expect full, record, guide, unavailable, restricted, unavailable and unavailable. Change the third fixture's age from 59 to 60. Observe the removal of the link. Restore the input before replaying expected output.

## 7. Trade-offs & Consequences

A smaller service can be more useful than a delayed complete response. The principal danger is that a partial result will look like confirmation of a fact the system never checked.

### Advantages

- Direct evidence remains accessible during a generation outage.
- Approved messages can render without a model call.
- Separate response modes expose the real impact of a dependency failure.

### Disadvantages

Every mode adds interface states and test obligations. A general guide may increase support calls if it is mistaken for personalized advice. An apparently successful page can conceal a long-running outage from conventional uptime monitoring.

### Failure Modes and Mitigations

| Failure | Signal | Recovery |
|---|---|---|
| Old badge remains visible | Status present in guide view | Replace the complete view state |
| Guide is outside tenant scope | Destination scope mismatch | Suppress link and review registry |
| Missing status becomes pending | Unsupported default in rendering | Preserve null and show limitation |
| Model invents a closure reason | Commentary exceeds record | Drop explanation |
| Availability appears normal | Full-answer fraction collapses | Alert on mode distribution |

### Cost and Performance Implications

Suppose 5,000 requests arrive during a generation outage and 3,500 have verified live records. Direct rendering answers 70% of the original status questions. If 1,000 more receive a guide, report 1,000 limited responses separately. The remaining 500 lack that benefit. At a hypothetical $0.003 per attempted explanation, omitting 5,000 calls avoids up to $15 in request charges. Include support demand and customer delay in the assessment.

### Security and Governance Implications

Access control remains mandatory even if the content service is healthy. Use approved route identifiers and prevent tenant-specific details from appearing in shared caches. Disable controls in the service layer as well as the interface. Record administrative overrides with expiry and owner.

### Production Readiness Checklist

- [ ] Map each claim to its minimum evidence.
- [ ] Demonstrate loss of generation separately from loss of live data.
- [ ] Test expired content, scope mismatch and account switching.
- [ ] Verify that no reduced mode can submit a change.
- [ ] Report full answers independently of general guidance.

### Architectural Verdict

Prefer a direct verified answer when only enrichment fails. Offer a general guide when its limits are clear and the user has permission to see it. When neither condition holds, say what is unavailable and stop.

## 8. Related Patterns

A reduced contract differs from restoring the original contract through a second provider.

### Complementary Patterns

[Circuit Breaker](105-rel-003-circuit-breaker.md) makes dependency failure explicit. [Deadline Propagation](104-rel-002-deadline-propagation.md) preserves rendering time. [Continuous Evaluation](100-eva-007-continuous-evaluation.md) tracks the quality of delivered alternatives.

### Alternative Patterns

REL-005 in Chapter 107 selects an authorized compatible replacement. [Human Escalation](091-hum-004-human-escalation.md) is appropriate where a specialist can recover missing information.

### Conflicting Patterns

A cached response presented as live breaks the evidence contract. Automatic substitution of a more privileged service undermines tenant restrictions. Counting guide delivery as case resolution conceals the outage.

### Pattern Variants

Read-only mode removes mutations. Evidence-only mode removes synthesis. Deferred mode accepts a request for later processing only when a durable receipt exists and the customer agrees to wait.

### Pattern Composition Example

Attempt the live record within the caller's deadline. When the primary fails, consider a compatible authorized replica. If none qualifies, return a guide or an explicit unavailable response. Chapter 107 defines the replacement decision.

### Further Reading

- [AWS Well-Architected Reliability Pillar, Implement graceful degradation](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_mitigate_interaction_failure_graceful_degradation.html) discusses reducing dependence on optional components.
- [Google Site Reliability Engineering, Handling Overload](https://sre.google/sre-book/handling-overload/) discusses degraded responses and their limits under heavy load.

[Open the companion project](../../patterns/rel-004-graceful-degradation/README.md)

---

[← Previous](105-rel-003-circuit-breaker.md) · [Contents](../../README.md) · [Next →](107-rel-005-dependency-fallback.md)
