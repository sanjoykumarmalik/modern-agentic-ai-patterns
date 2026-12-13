---
id: sec-005-input-and-output-guardrails
title: "SEC-005 · Input and Output Guardrails"
sidebar_label: "117 · Input and Output Guardrails"
sidebar_position: 117
description: "Check content at ingress and egress with explicit block or review outcomes."
---

# Chapter 117 · SEC-005 · Input and Output Guardrails

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | SEC-005 |
| Name | Input and Output Guardrails |
| Alternative names | Content filtering, request and response screening |
| Primary type | P · Documented agent practice |
| Category | Security, Safety and Governance |
| Secondary classifications | Content policy enforcement and exception routing |
| Technical lineage | Moderation pipelines and independently callable content checks |
| Maturity | Practiced |
| Implementation complexity | Medium with two inspection points and an exception queue |
| Architecture layer | Governance at model ingress and channel egress |
| Supported autonomy | A1 draft, A2 release following approval in this example |
| Typical latency impact | Higher on released messages, lower on early rejection |
| Typical cost impact | Conditional on screening charges, rejection rate and review effort |

**Field decision.** Ask support operations to show the last message they withdrew. Was the problem visible before generation, introduced by the draft, or added by the delivery channel? Place the check where the offending content first exists and where withholding it is still possible.

## 2. Intent (The "Why")

Prevent unsuitable material from entering a model or reaching a recipient by making each crossing conditional on an explicit content decision.

A polite prompt cannot see what the renderer adds. A clean request can elicit an unsupported promise. Classifying a response also says nothing about the caller's right to send it. The engineering improvement is that a missing verdict has a defined business outcome. Detection quality still depends on the policy and the examples used to validate it.

## 3. Motivation & Use Cases (The "When")

A returns desk wants to acknowledge requests in plain language without implying that a replacement has already shipped.

### Real-World Scenario

An operator reads a customer note, checks the returns register, drafts a reply and signs off in a service console. Some notes include private correspondence that the customer has asked the desk to keep out of automated processing. Other notes are ordinary questions about delivery. The pilot uses an explicit intake flag for restricted correspondence and a language check for promises in the rendered reply.

A request asking when a replacement might ship passes intake. A suggested reply saying it ships tomorrow must be held when the register only says received. Track unsupported promises per thousand delivered replies, restricted requests sent to inference, and median time to a useful acknowledgement. This scenario and all numbers below are illustrative.

### When to Use

Use two checks when the audience changes, generation can introduce a prohibited claim, and staff can resolve uncertain cases. Name a destination for each disposition before opening traffic. A review queue with no staffed shift is a delayed outage.

### When Not to Use

Avoid open generation when the customer has approved only one sentence for each status. Avoid sending restricted content to a remote classifier whose own processing boundary excludes it. Apply local intake rules first.

### Preconditions and Dependencies

Obtain channel policy, supported languages, a versioned renderer, an authenticated case reader and separate release permission. Assign policy ownership to support operations. Agree with privacy staff on what a reviewer may see. Establish a plain-text fallback and a maximum queue age.

### Simpler Alternatives

Use a status lookup and a fixed receipt template. Compare the additional questions that an adaptive draft resolves on the first contact. Retain the template when the gain is smaller than the cost of review.

## 4. Structure & Participants (The "Who/What")

The harness owns the draft until release. Treat every preview, notification and streaming subscriber as a potential recipient.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Intake | Enforce local eligibility | Note, flags | Admitted request or hold | Request ID | Stop before inference |
| Inspector | Apply stage policy | Text, stage, version | Allow, block or review | Policy revision | Hold on unknown |
| Generator and renderer | Prepare complete reply | Admitted note, facts | Plain text | Ephemeral buffer | Fall back |
| Harness | Sequence checks | Verdicts, draft | Route, review reference | Decision record | No release |
| Operator | Confirm exact reply | Cleared preview | Consent or edit | Approval receipt | Remain pending |
| Sender | Deliver once | Authorized body | Receipt | Delivery key | Reconcile uncertainty |

```mermaid
flowchart TD
  A["Service console"] --> B{"Local intake and input check"}
  B -->|Block| X["Withhold"]
  B -->|Unknown or review| Q["Restricted work queue"]
  B -->|Allow| C["Model and final renderer"]
  C --> D{"Output check"}
  D -->|Block| X
  D -->|Unknown or review| Q
  D -->|Allow| E{"Operator decision"}
  E -->|Edit once| D
  E -->|Decline or expire| X
  E -->|Approve unchanged| F["Authorized sender"]
  F --> G["Receipt or reconciliation"]
```

The top check protects the inference boundary. The lower check protects the customer channel. An edit creates a new candidate and voids consent. The queue terminates this attempt. A reviewer starts a fresh request after resolving the underlying problem.

## 5. Collaboration & Execution Flow (The "How")

Follow case R17 through the plain-text channel. The model sees only the permitted question and the status label. The sender has separate credentials.

### Successful Execution

1. The console opens R17 for an authorized operator.
2. Intake validates the note size and checks its processing flag.
3. A scoped lookup returns `received` at revision 6.
4. The harness constructs the allowed question and fact pair.
5. The input inspector returns `allow` under policy 12.
6. The model proposes “We received your return.”
7. The renderer freezes that sentence as candidate 1.
8. The output inspector returns `allow` for candidate 1.
9. The operator approves the preview for this recipient.
10. The sender verifies the revision and approval, withholding stale work.
11. The outbox records a unique delivery receipt.
12. The console shows delivered. The replay records the earlier release decision separately from actual delivery.

### Failure and Recovery Path

With the same input, change the candidate to “Your replacement ships tomorrow.” An output block ends generation work and leaves the sender empty. A timeout instead yields `review_output`. Keep a restricted reference and show the operator a neutral status. Never include the rejected sentence in the notification. On uncertain delivery, query the sender by its original key before attempting another dispatch.

### Termination Conditions

The harness permits one model call, one operator edit and no automatic regeneration. Reserve the configured output allowance and maximum cost before invocation. Cancel on exhausted allowance, a repeated edit, cancellation, policy withdrawal or a five-second machine deadline. Approval expires separately after ten minutes. A supervisor takes over aging reviews. These example limits belong in the service and queue scheduler.

## 6. Implementation & Prompt Mechanics

Start with a decision table. Write down what may leave the process for every possible row. Then connect inspectors and exercise real callback ordering with spies.

### Implementation Strategy

Keep provider-specific verdicts behind an adapter. Map a known policy intervention to the configured block or review action. Map an incomplete assessment to review. Treat provider replacement text as another candidate requiring a separate decision. The offline exercise deliberately takes synthetic verdicts so that an engineer can diagnose routing independently of classifier accuracy.

### State Model

Persist a small receipt. Keep the body in restricted storage with a shorter lifetime. Include the destination and rendered bytes in a keyed fingerprint to detect changes across approval.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Receipt:
    case_ref: str
    revision: int
    policy: str
    candidate_key: str
    input_verdict: str
    output_verdict: str | None
    route: str
```

Use a distinct state for a skipped inspection in service telemetry. In the compact replay, the input decision disambiguates a skipped output from an unavailable one.

### Input and Output Contracts

Each replay row has exactly three positions supplied by the test harness. The first two are stage verdicts, the third is verified consent. Clients cannot submit this row. A null verdict represents unavailable evidence.

```json
["allow","review",true]
```

```json
{"route":"review_output","generated":true,"release":false}
```

Only exact `allow` advances. Require a Boolean review setting at startup. Reject malformed envelopes before dispatch. The callback example accepts nonblank strings of at most 400 characters per stage. A production gateway must also bound bytes before decoding and validate the channel encoding.

### Prompt Design

```text
System: Draft one plain-text acknowledgement for a returns desk.
Use the supplied register status as the only evidence of progress.
Do not promise shipment, payment, or dates. Do not repeat private notes.
When status is unavailable, return NEEDS_REVIEW alone.
Task: Answer the approved question in one sentence.
Status: {{register_status}}
Question: {{admitted_question}}
```

The status constraint reduces invented progress. The short form limits review effort. Reserve the sentinel in application code and map it to review before rendering. The inspector and operator remain independent of these instructions.

### Control Logic

```pseudocode
check eligibility locally
inspect assembled permitted input
if input lacks clearance then terminate with input disposition
generate once and freeze final channel text
inspect that exact text
if output lacks clearance then terminate with output disposition
if approval required then bind consent to version and destination
release unchanged text only after current authorization
```

Perform format conversion before inspection. Disable partial streaming in channels where a single early fragment can communicate a commitment.

### Reference Implementation

The runnable decision function takes a fixture and a trusted configuration. The companion's `screen` function also demonstrates lazy generation, timeout handling for inspection and withholding the actual body.

```python
def decide(row, cfg):
    ingress, egress, approved = row
    def result(route, generated=False):
        return dict(route=route, generated=generated, release=route=="release")
    if ingress == "block":
        return result("block_input")
    if ingress != "allow":
        return result("review_input")
    if egress == "block":
        return result("block_output",True)
    if egress != "allow":
        return result("review_output",True)
    if cfg["requires_review"] is not False and approved is not True:
        return result("await_approval",True)
    return result("release",True)
```

Input precedence matters. The second fixture deliberately supplies a favorable output verdict for a blocked request. The harness ignores it. A production audit should record no output inspection for that attempt.

### Tool and Integration Contracts

Use `inspect(stage, text)` inside a service account allowed to invoke only the chosen inspection service. For an AWS implementation, configure the guardrail identifier and pinned version server-side and call Amazon Bedrock ApplyGuardrail with source `INPUT` or `OUTPUT` and the corresponding content. Check response completeness and the configured policy before translating the action. Review routing is application logic.

Give each call the smaller of its stage timeout and remaining deadline. Do not put message bodies in retry logs. A separate `send_once(delivery_key, candidate_key, approval_ref)` resolves immutable content, checks recipient authorization and rejects reuse of a key for different content.

### Production Controls

Use a conditional transition from pending to released so concurrent operators cannot both win. Invalidate pending work after a policy change. Keep review permissions separate from send permissions. Record stage, revision, route, elapsed time and a pseudonymous correlation key. Suppress body capture in tracing libraries. Alert on sudden changes in unavailable verdicts by language and channel.

If the inspection service degrades, pause adaptive drafts and route to a preapproved local receipt flow with its own eligibility rules. Confirm rollback with a synthetic request before reopening the queue.

### Testing and Evaluation

Replay the same adjudicated notes through templates and screened drafts. Label acceptable replies independently of the inspector. Measure false holds among acceptable candidates and missed restrictions among prohibited candidates. Count input skips separately from output decisions. Stratify by language, short notes and renderer version.

An illustrative pilot gate requires zero releases in the mandatory rejection suite, zero model calls on blocked inputs and fewer repeat contacts at the same staffing level. Investigate a single critical miss before widening access. The 75 combinations in the lab cover routing logic only. Add a renderer mutation test and an approval expiry test against the deployed sender.

### Quick Start

Start at the repository root.

```bash
cd patterns/sec-005-input-and-output-guardrails
python3 main.py
sh verify.sh
```

The seven rows begin with `release` and `block_input` and end with `await_approval`. Change the sixth output verdict from null to `allow` in a disposable copy. The comparison should report a difference. Restore the fixture before verifying again.

## 7. Trade-offs & Consequences

The value of screening depends on where it can still prevent disclosure and what happens to held work.

### Advantages

Early rejection avoids inference. Separate stage counts show whether a spike originates in intake or draft generation. A stable adapter lets engineers change inspection providers without rewriting the approval workflow.

### Disadvantages

Two serial checks lengthen the successful path. Buffered responses lose streaming immediacy. Review workload may rise sharply after a policy revision, even when model behavior stays constant.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Early disclosure | Preview streams tokens | Text precedes verdict | False commitment | Event order test | Buffer candidate | Suspend preview and assess exposures |
| Changed reply | Footer added late | Fingerprint differs | Unchecked promise | Compare at sender | Freeze rendered text | Reinspect and renew consent |
| Silent bypass | Unknown mapped to allow | Outages increase releases | Unchecked messages | Timeout injection | Exhaustive mapping | Quarantine affected work |
| Review overload | New language policy | Oldest item ages | Missed response target | Queue age by locale | Stage rollout | Restore approved policy and drain |

### Cost and Performance Implications

Assume 1,000 notes, 100 early holds and 900 generated replies. Two-stage screening makes 1,900 checks before edits. At hypothetical internal costs of $0.001 per check and $0.01 per draft, machine spend is $10.90 versus $10 for unfiltered generation. If 40 reviews add two minutes each at $0.50 per minute, incremental review costs $40. With 800 successful resolutions, tracked cost is about $0.064 each, excluding routine approval and delivery. Compare identical cost categories for templates.

At assumed durations of 80 ms per check and 700 ms for generation, a cleared draft takes 860 ms before human review. Measure end-to-end percentiles directly.

### Security and Governance Implications

Review access can itself disclose restricted content. Expose reason codes by default and require scoped access to retrieve a body. Set retention separately for content and disposition evidence. Have policy owners adjudicate disagreements and document who may change a threshold.

### Production Readiness Checklist

- [ ] Demonstrate zero generator calls on input refusal.
- [ ] Test missing verdicts and stale approvals.
- [ ] Confirm final bytes match the reviewed preview.
- [ ] Staff the exception queue and rehearse template fallback.
- [ ] Compare resolution cost and missed restrictions by channel.

### Architectural Verdict

Use both stages when they protect different recipients or resources. If every useful response comes from a small approved vocabulary, render it directly.

## 8. Related Patterns

A disposition is one step in a longer delivery protocol.

### Complementary Patterns

SEC-004 in Chapter 116 keeps external notes separate from control instructions. HUM-003 in Chapter 090 binds operator approval to the proposed release. SEC-001 in Chapter 113 checks actual send authority.

### Alternative Patterns

CTX-010 in Chapter 043 can constrain a generated status selection to a closed vocabulary. A deterministic renderer can then supply all public wording when the register already determines the answer.

### Conflicting Patterns

An unconditional dependency fallback under REL-005 in Chapter 107 can route around required checks. Permit only a replacement with an approved equivalent policy or switch to the restricted local flow.

### Pattern Variants

An input-only gate protects a downstream processor. An output-only gate protects a recipient when intake is already governed. A shadow inspector measures disagreements without influencing delivery and needs its own data permissions.

### Pattern Composition Example

For a multilingual desk, isolate the note, screen the admitted question, draft in the requested language and inspect the final translation. Require consent for the exact localized message. Apply SEC-007 in Chapter 119 before exporting diagnostic events.

### Further Reading

- [Amazon Bedrock Guardrails overview](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html) describes configurable content policies and their use on inputs and responses.
- [Amazon Bedrock ApplyGuardrail API](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ApplyGuardrail.html) defines the independent inspection request and response. The routing matrix, approval rules and timing assumptions here belong to the example.

[Open the companion project](../../patterns/sec-005-input-and-output-guardrails/README.md)

---

[← Previous](116-sec-004-untrusted-content-isolation.md) · [Contents](../../README.md) · [Next →](118-sec-006-tenant-isolation.md)
