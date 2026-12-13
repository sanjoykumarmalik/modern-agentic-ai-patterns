---
id: fin-004-prompt-caching
title: "FIN-004 · Prompt Caching"
sidebar_label: "125 · Prompt Caching"
sidebar_position: 125
description: "Reuse supported processing of a stable prefix across distinct requests."
---

# Chapter 125 · FIN-004 · Prompt Caching

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | FIN-004 |
| Name | Prompt Caching |
| Alternative names | Prefix caching, prompt prefix reuse |
| Primary type | P · Documented model-serving practice |
| Category | Model Routing, Performance and AI FinOps |
| Secondary classifications | Inference optimization and request assembly |
| Technical lineage | Reuse of previously processed input prefixes |
| Maturity | Practiced |
| Implementation complexity | Medium for supported managed inference |
| Architecture layer | Model gateway and context assembly |
| Supported autonomy | A0–A3 under the original request permissions |
| Typical latency impact | Potentially lower time to first token on eligible reuse |
| Typical cost impact | Conditional on write premium, read discount and traffic locality |

**Inspect a burst of real requests in an approved environment.** Find the first position at which two prompts differ. A timestamp at the beginning can make a long common handbook invisible to a prefix cache.

## 2. Intent (The "Why")

Reuse supported processing of a stable initial prompt segment across separate inference calls. Each request still receives a newly generated answer based on its own remaining input.

A model may repeatedly process the same instructions, schema and policy text for different questions. A conventional answer cache cannot reuse a prior answer safely when the question changes. Prefix caching can reduce repeated input work without replacing the new generation.

## 3. Motivation & Use Cases (The "When")

A warranty desk asks different questions about the same long product guide during a service shift. Every request begins with a newly generated incident identifier, followed by the identical guide.

### Real-World Scenario

The current service concatenates case metadata, policy excerpts, operating instructions and the latest question. The model must inspect the current question every time. The guide rarely changes within a shift, but a new case identifier appears at the first token. The engineering team proposes a stable instruction block and guide followed by each authorized case.

Compare a reordered uncached prompt with the original to detect quality changes from reordering. Then compare the same reordered prompt with caching enabled and disabled. Measure input accounting, time to first token, total charge and correct case-specific responses. This separates a prompt edit from a serving optimization.

### When to Use

Use this mechanism when several authorized requests share a long stable prefix within a provider's reuse window. Common examples include repeated document interrogation, stable tool definitions and a long classification rubric applied to different submissions.

### When Not to Use

Skip the optimization when each request uses different evidence, the stable material falls below service requirements, or retention conditions exclude the content. Avoid lengthening a concise prompt simply to qualify. For an identical approved answer, direct retrieval can remove inference entirely.

### Preconditions and Dependencies

Confirm provider support for the exact model, region, request interface and content type. Obtain permitted retention and isolation characteristics. Capture separate usage counters for ordinary input, cache creation, cache reads and output. Establish an uncached path with the same prompt semantics.

### Simpler Alternatives

Remove redundant text, keep only relevant policy and use deterministic templates where possible. Compare against the shortest prompt that still passes the evaluation suite. A shorter uncached request may cost less than repeatedly reading a long cached prefix.

## 4. Structure & Participants (The "Who/What")

The application builds the prompt. The inference service owns reusable computation. A gateway can estimate likely reuse, but actual provider usage determines the observed result.

| Component | Responsibility | Inputs | Outputs | State ownership | Failure implications |
|---|---|---|---|---|---|
| Policy resolver | Select current allowed guide | Scope and product | Approved revision | Evidence catalog | Stop stale requests |
| Prompt builder | Assemble stable and variable sections | Guide, instructions, case | Ordered content | Template revision | Prefix fragmentation |
| Gateway | Choose supported configuration | Content and model | Inference request | Request receipt | Unexpected ordinary billing |
| Serving layer | Reuse or compute prefix | Ordered prompt | New answer and usage | Provider cache | Additional input work |
| Validator | Check current answer | Evidence and question | Accepted draft or review | Evaluation record | Wrong case guidance |
| Meter | Reconcile cost | Usage categories | Cohort economics | Usage ledger | Misleading savings |

```mermaid
flowchart TD
  A["Authorized case"] --> B["Resolve current guide"]
  B --> C["Build stable prefix and variable suffix"]
  C --> D{"Eligible caching configuration?"}
  D -->|No| E["Ordinary input processing"]
  D -->|Yes| F{"Serving layer finds prefix?"}
  F -->|No| G["Process and write prefix"]
  F -->|Yes| H["Reuse prefix processing"]
  E --> I["Generate fresh response"]
  G --> I
  H --> I
  I --> J{"Validate against current case"}
  J -->|Pass| K["Draft"]
  J -->|Fail| L["Review"]
  I --> M["Meter usage by category"]
  M -->|Reviewed tuning| C
```

All paths converge on fresh generation. Only the treatment of earlier input changes. Cache availability never determines which policy revision the application is permitted to submit.

## 5. Collaboration & Execution Flow (The "How")

The simulation defines an intentionally short four-word prefix and a ten-tick fixed lifetime. These are lab parameters. Consult the selected service configuration for actual token rules and expiry behavior.

### Successful Execution

1. At tick zero, authorize an east workspace question about an unused item.
2. Resolve model `m1` and policy revision P4.
3. Assemble `Policy P4 returns guide` before the two-word question.
4. The simulator counts four eligible prefix units.
5. No matching entry exists. Record a write valid until tick 10.
6. Process the suffix and generate a fresh answer. The meter assigns 36 cost units.
7. At tick 2, another east case asks about an opened item.
8. The prefix and model match. The simulator records a read.
9. Process the new question and assign 20 cost units including fresh output.
10. Validate each answer against its own condition.
11. Record two invocations, one write and one read.
12. Present the reviewed drafts separately. The lab returns accounting records only.

### Failure and Recovery Path

At tick 3 the guide changes to P5, producing a distinct entry. A west request and a model change also produce separate writes. At tick 10 the original entry has expired under the simulator's fixed lifetime. Reusing it at tick 2 did not extend that lifetime. Real services may refresh expiry on a hit.

When provider usage shows no reuse, inspect prompt order, model choice, length and spacing before changing settings. Do not return an old response or retry a successful generation solely because the cache missed.

### Termination Conditions

One submitted inference per request in the baseline policy. On unsupported caching, use the ordinary path only if authorized and affordable. Stop on stale evidence, insufficient full-price budget, deadline, cancellation or failed output checks. The gateway caps tokens. The provider owns expiry. A separate application control determines when an obsolete guide may no longer be submitted.

## 6. Implementation & Prompt Mechanics

Start with the actual serialized request. Repeated source files can produce different prompt sequences when an adapter changes field order, adds a timestamp or inserts a tool definition.

### Implementation Strategy

Group stable system instructions, approved reference material and compatible tool definitions in the order supported by the endpoint. Put request-specific content after the reusable boundary when that preserves meaning and the role hierarchy. Do not move external text into a privileged instruction role to improve reuse.

Version the builder and compare serialized examples in a restricted test environment. Keep a local fingerprint for diagnosing fragmentation, without assuming it is the provider's internal key. Verify the impact of changes to tools, model versions and prompt roles on measured usage.

### State Model

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Usage:
    regular_input: int
    cache_write: int
    cache_read: int
    generated_output: int
    request_id: str
```

Normalize provider counters into mutually exclusive billing categories before applying rates. Retain provider and model revision, region, rate schedule and prompt revision. The offline meter stores an expiration tick for each scope, model and exact prefix string, with no answer data.

### Input and Output Contracts

Rows contain tick, scope, model, stable prefix and variable question. The exercise uses whitespace-separated words for accounting and exact strings for prefix identity.

```json
[2,"east","m1","Policy P4 returns guide","opened item"]
```

After the tick-zero write, this request returns:

```json
{"mode":"read","charge":20,"calls":1,"baseline":32}
```

Require monotonically nondecreasing, nonnegative integer ticks and nonblank strings. Reject malformed input. The simulation bills one fixed output unit per invocation at a charge of eight. It assumes different scopes have independent entries. Confirm real service boundaries before enabling customer data.

### Prompt Design

```text
System: Answer warranty questions using only the approved guide.
Preserve distinctions between opened and unused items.
If the guide does not resolve the case, return REVIEW.
Include the supporting section identifier and one next step.
Reference material: {{approved_guide_revision_and_text}}
Task: Answer this case only.
Question: {{current_case_question}}
```

The system instruction establishes the answer contract. Supply reference material in a supported data role and position the cache boundary after that stable material. Keep the question in the variable segment. Use provider request fields for the boundary instead of adding a literal marker to the user's question.

### Control Logic

```pseudocode
authorize and obtain the current guide
build a deterministic sequence of permitted content blocks
reserve enough funds for an uncached request or eligible write
if supported and permitted then mark the stable boundary
invoke once with the complete ordered content
validate the fresh response and reconcile reported usage
```

The simulator models internal hit and write decisions. A managed service generally makes those decisions itself. An application-side prediction must never justify omitting required context from the request.

### Reference Implementation

The executable meter demonstrates a fixed, nonrenewing lifetime and independent scopes. It deliberately charges a write premium. The program predicts a particular synthetic cost model and does not count model tokens.

```python
class Meter:
    def __init__(self,cfg):
        self.cfg,self.until,self.clock=cfg,{},-1

    def invoke(self,row):
        now,scope,model,prefix,question=row
        if (type(now) is not int or now<0 or now<self.clock
            or any(type(x) is not str or not x.strip() for x in row[1:])):
            raise ValueError("invalid request")
        self.clock=now
        cfg=self.cfg
        key=(scope,model,prefix)
        n,m=len(prefix.split()),len(question.split())
        if n<cfg["minimum"]:
            mode="regular"
        elif now<self.until.get(key,0):
            mode="read"
        else:
            self.until[key]=now+cfg["ttl"]
            mode="write"
        charge=n*cfg[mode]+m*cfg["regular"]+cfg["output"]
        return dict(mode=mode,charge=charge,calls=1,
                    baseline=(n+m)*cfg["regular"]+cfg["output"])
```

The key contains the exact prefix, including spaces. Two strings can have the same simulated word count and different identities. A live tokenizer and provider serialization can behave differently. Avoid inferring service-specific matching rules from the fixture.

### Tool and Integration Contracts

For supported Amazon Bedrock Converse configurations, use the documented `cachePoint` block in an allowed location. Inspect `cacheReadInputTokens` and `cacheWriteInputTokens` in the response usage alongside ordinary input and output. Verify the model-specific minimum, available lifetimes and checkpoint limits in the official documentation. Use a deployment role restricted to approved inference destinations.

A timeout after submission can still represent billable work. Record the original request identifier, apply the parent deadline and reconcile usage before assuming a replay is free. Cache state never supplies an idempotency guarantee for subsequent tools.

### Production Controls

Disable caching for excluded material. Avoid receiving raw prompt bodies in central metrics. Group by reviewed template revision and endpoint. Distinguish cold traffic after a deployment from persistent fragmentation. Alert on a rising ratio of written to read tokens and a rising charge per accepted answer.

Roll back by removing the cache configuration while preserving prompt ordering. Keep evidence selection current even while an older prefix might remain resident. Review provider retention behavior before storing sensitive reference content. Changing a prompt revision is not proof that earlier data was deleted.

### Testing and Evaluation

Run three comparisons using the same questions. Evaluate original versus reordered prompts for evidence quality, reordered prompts with and without caching for cost, and stable versus frequently changed prefixes for sensitivity. Validate both first-token and completion latency by cohort.

The companion checks 32 combinations of time, scope, model, whitespace and question. It also checks a repeated identical question still counts as a call. Require no increase in wrong-case answers, independently reconciled billing categories and savings under the measured arrival distribution. Include sparse traffic in the pilot.

### Quick Start

Start at the repository root.

```bash
cd patterns/fin-004-prompt-caching
python3 main.py
sh verify.sh
```

Expect five writes, one read and one ordinary request. All seven incur output charges. Run `python3 -m unittest test_main.Prefix.test_reuse` for the contrasting burst of seven requests with one stable prefix. Change the second question and observe that prefix identity remains unchanged.

## 7. Trade-offs & Consequences

Prefix reuse can be economically attractive in a burst and a net expense over an entire shift. The denominator is every qualified request, including cold starts.

### Advantages

Different questions can benefit from shared input work while retaining fresh answers. A stable builder reduces accidental variation. A rollback can preserve the same logical prompt and validator.

### Disadvantages

Writes may be more expensive than ordinary processing. Model changes split reuse groups. Traffic spread across regions or short-lived workers can reduce locality. Poorly chosen boundaries encourage unnecessarily long prompts.

### Failure Modes and Mitigations

| Failure mode | Root cause | Symptom | Business impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Repeated writes | Dynamic header | Few read tokens | Higher bills | Compare ordered blocks | Move permitted metadata later | Restore stable builder |
| Stale guidance | Old source selected | Outdated section | Wrong advice | Check evidence revision | Resolve before assembly | Withdraw obsolete template |
| Sparse reuse | Long arrival gaps | Writes dominate | Negative savings | Interarrival analysis | Limit eligible cohorts | Disable cache option |
| Inflated report | Categories counted twice | Invoice mismatch | Misleading forecast | Reconcile raw usage | Normalize provider fields | Recompute ledger |

### Cost and Performance Implications

In the lab a four-unit prefix costs 16 normally, 20 to write and four to read. A two-word suffix and fresh output add 16 on every call. The first write costs four extra units. A later read saves 12. With one write and one read the pair costs 56 versus 64 ordinarily.

Across the supplied mixed sequence, five writes add 20 and one read saves 12. Total cost is 224 versus 216 uncached. Seven closely spaced calls sharing the same prefix instead cost 36 plus six times 20, or 156 versus 224. These illustrative values include no network or evaluation costs. Use measured time to first token to evaluate latency independently.

### Security and Governance Implications

Review the permitted scope and retention of every reusable segment. Avoid moving customer identifiers into common system text. Treat diagnostic fingerprints and cache timing as potentially identifying information. Confirm that the provider's documented isolation matches the customer's Architecture Envelope. Disable reuse when assurance is insufficient.

### Production Readiness Checklist

- [ ] Verify endpoint support and billing semantics.
- [ ] Compare prompt ordering for quality regressions.
- [ ] Test first write, warm read, revision change and expiry.
- [ ] Measure total spend across sparse and bursty traffic.
- [ ] Rehearse uncached operation at full traffic.

### Architectural Verdict

Choose prefix caching for stable, frequently reused context when measured read savings exceed write premiums. Preserve source freshness and case-specific generation even if doing so reduces reuse.

## 8. Related Patterns

Context assembly determines what can be reused. Serving and accounting determine whether that reuse pays.

### Complementary Patterns

CTX-004 in Chapter 037 limits the selected evidence. CTX-009 in Chapter 042 protects space for the variable question and output. OPS-005 in Chapter 134 attributes the resulting usage.

### Alternative Patterns

FIN-003 in Chapter 124 reuses an entire answer where applicability is established. A shorter prompt or direct rule lookup can outperform both methods for simple questions.

### Conflicting Patterns

FIN-001 in Chapter 122 can distribute repeated prompts across several endpoints and reduce reuse. Never override an eligibility restriction for a potential cache hit. Compare the joint policy on actual traffic.

### Pattern Variants

Explicit checkpoint configurations mark a supported boundary. Automatic prefix caching delegates identification to the serving system. Several checkpoints may suit layered content when supported. Each introduces provider-specific accounting and expiry behavior.

### Pattern Composition Example

For a warranty desk, resolve the current product guide, choose an approved endpoint, submit the stable guide and current question, then validate the section reference. Compare the measured charge per accepted answer under FIN-008 in Chapter 129 before enabling additional product groups.

### Further Reading

- [Amazon Bedrock, Prompt caching for faster model inference](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html) describes supported models, checkpoints, expiry and usage reporting. The exercise's four-word threshold and fixed ten-tick lifetime are invented simulation settings.
- [Microsoft Learn, Semantic cache lookup](https://learn.microsoft.com/en-us/azure/api-management/llm-semantic-cache-lookup-policy) provides a comparison with answer-level reuse.

[Open the companion project](../../patterns/fin-004-prompt-caching/README.md)

---

[← Previous](124-fin-003-semantic-caching.md) · [Contents](../../README.md) · [Next →](126-fin-005-cost-aware-planning.md)
