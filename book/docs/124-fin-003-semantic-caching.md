---
id: fin-003-semantic-caching
title: "FIN-003 · Semantic Caching"
sidebar_label: "124 · Semantic Caching"
sidebar_position: 124
description: "Reuse an eligible prior answer when meaning, permissions and freshness match."
---

# Chapter 124 · FIN-003 · Semantic Caching

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-003 |
| Name | Semantic Caching |
| Alternative names | Semantic response caching, approximate memoization |
| Primary type | E · Research-derived structure |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Similarity retrieval and governed answer reuse |
| Technical lineage | Nearest-neighbor search applied to prior responses |
| Maturity | Emerging |
| Implementation complexity | Medium for a curated FAQ, high for changing permissions |
| Architecture layer | Model gateway and knowledge access layer |
| Supported autonomy | A0 informational answers in this example |
| Typical latency impact | Lower on a hit, higher on a miss |
| Typical cost impact | Conditional on safe reuse frequency, embedding cost and invalidation |

**Try the smallest possible change.** Replace “unopened” with “opened” in a return question. If both requests can receive the same high similarity score but require different instructions, put product condition in an exact eligibility test.

## 2. Intent (The "Why")

Reuse a previously validated answer when a new question has equivalent operational meaning, current permission and matching evidence. Avoid paying for another generation when those conditions can be established more cheaply than recreating the answer.

A generated response is reusable only within its original assumptions. A similarity score measures proximity in a representation. It does not establish entitlement, current policy or interchangeable outcomes.

## 3. Motivation & Use Cases (The "When")

A service desk receives many paraphrases of “How do I return an unused item?” Agents want immediate access to the right form. An opened item requires an inspection instead.

### Real-World Scenario

The desk currently searches the policy, asks a model to draft a short response and checks the result. The same two sentences appear hundreds of times. A first experiment retrieves the nearest previous question. A request about an opened item receives the unused-item form because most words are identical.

During discovery, collect question pairs that look similar but change one decision-bearing fact. Record the correct procedure, workspace, role and policy revision for each. Measure incorrect reuse separately from missed opportunities. A miss costs another lookup. A false hit can send the customer through the wrong process.

### When to Use

Consider semantic caching for repeated read-only questions with stable answers, controlled evidence and an effective way to identify consequential differences. It works best when many expressions map to a comparatively small set of approved responses.

### When Not to Use

Exclude account balances, personalized eligibility decisions, availability checks, action confirmations and requests whose answer depends on an unobserved conversation turn. Never represent a prior tool receipt as the result of a new action. Avoid reuse when source revocation cannot reach the serving path.

### Preconditions and Dependencies

Require an authoritative scope resolver, current policy revision, trusted clock, versioned representation model, reviewed response store and a safe miss path. Establish which dimensions require exact matching. For this example they include workspace, audience and product condition.

### Simpler Alternatives

If the form already records product condition and region, return a maintained lookup table. The sample's small domain supports that simpler solution. The vector search demonstrates the additional decision needed when natural-language variants span a larger approved answer collection.

## 4. Structure & Participants (The "Who/What")

Treat the cache as a source of candidate answers with a limited lifetime. Restrict the search population before exposing any result to the caller.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Request adapter | Resolve allowed question | Session and form | Scope and intent | Request context | Bypass reuse |
| Policy service | Report current revision | Audience and policy | Revision and entitlement | Access rules | Withhold if unknown |
| Encoder | Represent question | Permitted text | Query vector | Encoder version | Use ordinary lookup |
| Scoped index | Locate candidates | Vector and filters | Candidate references | Entries and expiry | Miss or conflict |
| Reuse gate | Verify applicability | Evidence and scores | Answer or miss | Decision record | Incorrect reuse |
| Source workflow | Resolve misses | Authorized request | Validated response | Source evidence | Review |

```mermaid
flowchart TD
  A["Staff question"] --> B{"Current access verified?"}
  B -->|No| H["Withhold"]
  B -->|Yes| C["Derive scope and condition"]
  C --> D["Search eligible partition"]
  P["Policy revision and clock"] --> D
  D --> E{"Fresh equivalent answer?"}
  E -->|Yes| F["Recheck access and serve"]
  E -->|No or conflict| G["Resolve from current policy"]
  G --> I{"Validated for reuse?"}
  I -->|No| J["Single response or review"]
  I -->|Yes| K["Store approved scoped entry"]
  K --> J
  K -->|Future questions| D
```

A miss enters the current source workflow. It does not expand the search to another audience. A missing authorization decision terminates the request before the cache. Writing a new entry requires a separate decision about future reuse.

## 5. Collaboration & Execution Flow (The "How")

Follow a staff member in the east workspace asking about packaging already opened. The query vector is deliberately identical to the stored unused-item vector.

### Successful Execution

1. Authenticate the staff session and resolve scope `east:staff`.
2. Read policy revision 4 at clock tick 100.
3. Validate the form's product condition as `opened`.
4. Obtain the synthetic question representation `[1,0]`.
5. Limit search to approved east staff entries at revision 4.
6. Exclude entries expiring at or before the current tick.
7. Remove the unused-item entry even though its vector matches exactly.
8. Compare the opened-item vector `[0.98,0.2]` with the query. Cosine similarity is about 0.98.
9. The score clears the example threshold of 0.90. No different answer qualifies.
10. Recheck delivery authorization and current source revision.
11. Record a hit without starting generation.
12. Return “Request an inspection.” No inspection is actually scheduled.

### Failure and Recovery Path

Advance the clock to tick 120. Both east entries expire at that instant. Return a miss and read current policy. A revision advance to 5 forces a miss even at tick 100. If two valid entries offer different instructions, withhold both cached answers, resolve from source and alert the content owner.

If current policy cannot be obtained, distinguish an ordinary cache failure from an authorization failure. A failed vector service can be bypassed. Unknown entitlement cannot be bypassed through another index.

### Termination Conditions

Use one bounded search with a candidate limit, one applicability check and at most one transition to the normal source workflow. Stop reuse on ambiguity, expired evidence, cancellation, insufficient time or missing permission. The miss path must disable recursive cache lookup. The gateway accounts for encoder costs even when reuse fails.

## 6. Implementation & Prompt Mechanics

Write the reuse contract before choosing a distance threshold. Decide which facts can vary without changing the correct response and which require an exact match.

### Implementation Strategy

Build a labeled set of equivalent and deceptively similar pairs. For each pair ask a domain reviewer whether returning the earlier answer verbatim would still satisfy the second request. Include negation, date changes, role changes, product variants and missing conditions. Split by underlying question family to avoid near duplicates across calibration and test sets.

Store only reviewed, audience-appropriate responses. Attach the evidence revision, absolute expiry and exact eligibility fields. Compute cosine similarity inside that partition. Reject conflicting qualified answers even when one is marginally closer. A production approximate search can miss competitors, so enforce a unique approved answer per decision key where possible.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Entry:
    scope: str
    revision: int
    until: int
    intent: str
    vector: tuple[float, float]
    answer: str
```

The lab uses a single encoder and a single policy family. Add language, geography, embedding revision, response contract and evidence references wherever they affect interchangeability. Keep deletion and revocation indexes so a source update can invalidate all derived copies.

### Input and Output Contracts

The fixture contains resolved scope, current revision, current tick, product condition and an artificial two-dimensional vector. The form supplies condition in the exercise. A production resolver must reject contradictory or uncertain indications.

```json
["east:staff",4,100,"opened",[1,0]]
```

```json
{"route":"hit","answer":"Request an inspection."}
```

A miss has only a route. Require a nonzero vector of the expected dimension, bounded finite coordinates and nonnegative integer ticks. The threshold is inclusive. Expiry is exclusive. The customer cannot supply the clock, revision or scope.

### Prompt Design

A hit requires no prompt. On a miss, generate only from the currently approved source if a direct answer is unavailable.

```text
System: Answer one return-procedure question using the approved policy.
Respect the supplied product condition. Do not decide personal eligibility.
If the condition is missing or the policy is inconsistent, return REVIEW.
Give the next procedural step and the supporting policy section ID.
Task: Prepare a short staff-facing answer.
Condition: {{verified_condition}}
Question: {{permitted_question}}
Policy excerpt: {{current_section}}
```

The supporting section enables later evidence checks. Excluding personal eligibility limits accidental personalization. Only the content service may admit a reviewed answer to the shared cache. The generator cannot grant that permission.

### Control Logic

```pseudocode
verify access and derive exact decision fields
obtain current revision and compatible representation
search only eligible fresh entries
retain candidates meeting the calibrated similarity threshold
if one distinct approved answer remains then revalidate and return
otherwise bypass cache and resolve from current source
store only if separate reuse policy permits
```

A cache outage should not trigger unlimited parallel source calls. Coalesce equivalent misses inside the same authorized partition or apply backpressure.

### Reference Implementation

The reference uses `import math` and an exhaustive scan so every candidate can be inspected. Coordinates are fixtures, not measured embeddings. The function assumes already authorized input and a trusted registry.

```python
def unit(v):
    if (type(v) is not list or len(v)!=2
        or any(type(x) not in (int,float) or not -1<=x<=1 for x in v)):
        return None
    length=math.hypot(*v)
    return [x/length for x in v] if length>=1e-10 else None

def lookup(row,cfg):
    scope,rev,now,intent,vector=row
    miss={"route":"miss"}
    query=unit(vector)
    if (not query or any(type(x) is not int or x<0 for x in (rev,now))
        or intent not in ("opened","unused")):
        return miss
    answers=set()
    for e in cfg["entries"]:
        if e["scope"]!=scope or e["revision"]!=rev or now>=e["until"]:
            continue
        if e["intent"]!=intent:
            continue
        v=unit(e["vector"])
        if v and sum(x*y for x,y in zip(query,v))>=cfg["threshold"]:
            answers.add(e["answer"])
    if len(answers)!=1:
        return miss
    return {"route":"hit","answer":answers.pop()}
```

The dot product of normalized vectors is cosine similarity. The set collapses identical response strings. In production compare approved answer IDs and evidence revisions, since identical wording can carry different source obligations.

### Tool and Integration Contracts

Expose `lookup(context_ref, query_vector, condition)` behind the gateway. Resolve the scoped index server-side and use a separate credential for `admit(answer_ref, evidence_revision, expiry)`. Bind writes to an approved answer revision for idempotency. Reject a write if the source changed while the answer was under review.

Set the search timeout below the cost of the ordinary source path and preserve enough time for a miss. Limit candidate count. A truncated search with uncertain exclusivity should miss when competing answers carry material risk.

### Production Controls

Separate tenant namespaces, protect vectors as derived data and block unreviewed writes. Invalidate entries on entitlement changes, policy withdrawals or encoder migrations. Enforce expiry on read even when background deletion is late. Avoid extending validity just because an entry is popular.

Track eligible lookups, hits, audited incorrect hits, conflict misses and source fallback load. On an incorrect answer, disable the affected namespace, purge linked entries and review prior deliveries using authorized references. Restore from the approved source after regression tests.

### Testing and Evaluation

Use exact question matching and direct lookup as baselines. Evaluate safe hit rate as correct reused answers divided by eligible requests. Measure false reuse among hits separately. Review a random sample of apparent successes and all near-threshold disagreements. A threshold chosen on one encoder must be recalibrated after migration.

The lab checks 36 scope, revision, clock and intent combinations. It also injects conflicting instructions and invalid vectors. Require zero foreign, expired or contradictory answers in the release fixtures. For real embeddings, set an explicit maximum tolerated false-reuse rate with domain owners and estimate uncertainty on held-out traffic.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-003-semantic-caching
python3 main.py
sh verify.sh
```

The first three rows yield form R7, an inspection and form W1. The remaining six miss. Increase the threshold to one in a working copy and compare the first paraphrase with the original result. Restore the configuration before verifying.

## 7. Trade-offs & Consequences

False reuse and missed reuse have asymmetric consequences. An aggressive threshold can reduce spend while making the business process less reliable.

### Advantages

Approved answers can be returned quickly and consistently across paraphrases. Separating exact applicability from similarity makes many errors reproducible. Source-level revocation limits the lifetime of wrong answers.

### Disadvantages

Encoding every request adds cost. Frequent policy changes reduce reuse. Exact audience and intent filters fragment the index. Approximate search and changing embeddings complicate reproduction of borderline decisions.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong procedure | Negation ignored | Opened item gets unused form | Repeat contact | Contrast pair test | Exact condition | Withdraw answer and review cases |
| Stale policy | Expiry checked only at deletion | Old form still served | Rejected returns | Revision replay | Read-time checks | Purge derived records |
| Audience leak | Shared namespace | Foreign form appears | Disclosure | Paired account test | Scoped access | Disable affected partition |
| Contradictory hits | Duplicate approvals | Answers alternate | Inconsistent guidance | Conflict counter | Unique decision key | Reconcile against source |

### Cost and Performance Implications

Assume a source answer costs ten units and every semantic lookup costs one, including encoding. At a safe 40 percent hit rate, 1,000 requests cost 1,000 lookup units plus 6,000 source units, versus 10,000 without caching. The break-even hit rate is 10 percent before storage, review and errors. If each incorrect reuse costs 300 units to repair, ten such incidents consume the entire 3,000-unit saving.

With 40 ms lookup time and 600 ms source time, assumed mean latency at 40 percent hits is 400 ms. A miss takes 640 ms. Protect the tail during mass invalidation.

### Security and Governance Implications

Treat response text, vectors and query histories as potentially sensitive. Scope access to both the index and underlying answer store. Do not expose score differences that reveal inaccessible records. Validate the destination again before delivery. Keep generated action confirmations outside shared reuse entirely.

### Production Readiness Checklist

- [ ] Test a near-identical question with a decisive changed fact.
- [ ] Check cross-tenant, role-change and exact-expiry cases.
- [ ] Revoke an evidence revision and verify immediate misses.
- [ ] Audit apparent hits for business correctness.
- [ ] Exercise source capacity with the cache disabled.

### Architectural Verdict

Use semantic reuse for stable, reviewed information where exact constraints remove consequential ambiguity. If those constraints determine the entire answer, a direct lookup is usually cheaper and easier to defend.

## 8. Related Patterns

A semantic hit reuses an answer. Other forms of reuse preserve different parts of the computation.

### Complementary Patterns

SEC-006 in Chapter 118 constrains the search population. KNO-010 in Chapter 069 verifies cited evidence before admission. FIN-008 in Chapter 129 accounts for downstream correction costs.

### Alternative Patterns

KNO-001 in Chapter 060 retrieves evidence for a fresh answer. FIN-004 in Chapter 125 reuses processing of a common prompt prefix while still generating a new response. Exact memoization works for identical normalized inputs.

### Conflicting Patterns

A stale fallback under REL-004 in Chapter 106 can violate a mandatory policy withdrawal. Avoid reusing an answer after a failed permission check even when a cached response would improve availability.

### Pattern Variants

A curated cache accepts only owner-approved responses. A read-through cache admits validated misses. A two-tier cache checks exact keys first and pays the semantic lookup cost only on an exact miss.

### Pattern Composition Example

For returns support, identify the product condition, restrict the audience, check current policy and search approved answers. On a miss retrieve current evidence, validate the proposed step and send it for review. A subsequent booking request starts a separately authorized operation.

### Further Reading

- [Microsoft Learn, Semantic cache lookup policy](https://learn.microsoft.com/en-us/azure/api-management/llm-semantic-cache-lookup-policy) documents similarity lookup and cache variation controls. The exact filters and conflict rule here are application decisions.
- [Amazon Bedrock, Prompt caching](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html) describes the distinct mechanism of prefix reuse.

[Open the companion project](../../patterns/fin-003-semantic-caching/README.md)

---

[← Previous](123-fin-002-model-cascading.md) · [Contents](../../README.md) · [Next →](125-fin-004-prompt-caching.md)
