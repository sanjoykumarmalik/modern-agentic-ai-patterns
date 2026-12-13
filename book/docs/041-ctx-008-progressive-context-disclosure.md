---
id: ctx-008-progressive-context-disclosure
title: "CTX-008 · Progressive Context Disclosure"
sidebar_label: "041 · Progressive Context Disclosure"
sidebar_position: 41
description: "Expose an outline first and fetch detail on demand."
---

# Chapter 041 · CTX-008 · Progressive Context Disclosure

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | CTX-008 |
| Name | Progressive Context Disclosure |
| Alternative names | Layered disclosure, on-demand detail expansion |
| Primary type | P · Documented agent engineering practice |
| Category | Prompt and Context Engineering |
| Secondary classifications | Hierarchical navigation, lazy context loading |
| Technical lineage | Progressive disclosure and just-in-time context retrieval |
| Maturity | Practiced |
| Implementation complexity | Medium with permission-aware outlines and versioned references |
| Architecture layer | Context service and harness |
| Supported autonomy | A0 evidence navigation, A1 supported answer proposal |
| Typical latency | Initial outline followed by dependent section reads |
| Typical cost | Smaller initial payload, variable lookup and selection charges |

**Five-minute assessment.** Ask the policy owner to show a heading that looks sufficient but hides an exception. Then remove the exception page. If the assistant still gives the same unconditional answer, its stopping rule is too weak.

Chapter 040 separated the working contexts of independent reviews. Here a single review gradually gains more evidence. Its purpose and authorization stay fixed.

## 2. Intent (The "Why")

Expose a small authorized outline first and reveal further detail only when the task reaches a relevant branch. Require the supporting sections needed for a defensible answer before ending the search.

Placing a complete manual in every prompt can make simple questions expensive. Showing headings alone invites unsupported answers. Progressive disclosure gives the harness a controlled way to expand a branch while keeping mandatory exceptions visible to the decision process.

## 3. Motivation & Use Cases (The "When")

A retailer's support desk uses an internal policy manual. A customer asks whether a personalized item can be returned within thirty days. Another asks how long standard delivery takes.

### Real-World Scenario

The first manual section says returns are possible within thirty days and refers to exclusions. A separate section excludes personalized products. The delivery section is self-contained. These are synthetic rules for the exercise.

An assistant that reads one section per question can answer delivery correctly yet omit the decisive return restriction. Loading the whole manual solves the coverage problem for this tiny fixture but gives the team no way to limit disclosure as the manual grows. The FDE asks the policy editor to identify which cross-references must be resolved before an answer is allowed.

Measure supported answers per eligible question, omitted exceptions, number of sections opened and time to evidence. Report incomplete reads separately from an explicit policy denial. An unavailable exclusion page is not proof that the customer is ineligible.

### When to Use

Use this design for a well-structured manual with small outlines, uneven branch depth and reliable section identifiers. It helps when a minority of sections generally answers a question and the next required section becomes apparent only after opening the current one.

### When Not to Use

Avoid it for a short manual that fits comfortably or a review that must cover every policy. A high-latency store can make sequential reads slower than fetching a small approved bundle. Do not depend on headings that omit material exceptions or contain sensitive information beyond the reader's scope.

### Preconditions and Dependencies

Obtain a pinned manual revision, an entitlement-filtered index, stable child links and a policy-owner-maintained definition of mandatory coverage. Identify the review desk that handles missing evidence. Ensure section titles and links receive the same permission review as section bodies.

### Simpler Alternatives

For the two fixed topics in this lab, use a direct mapping from delivery to D and returns to R plus X. Fetch authorized sections together where possible. The staged path is a teaching instrument for manuals whose possible refinements are too numerous or too conditional to preload.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Manual publisher | Maintain sections and required links | Edited policy | Versioned index | Content revision | Missing exception |
| Access service | Filter discoverable entries | Principal, purpose | Eligible section set | Entitlement version | Title exposure |
| Navigator | Request relevant visible ID | Question, outline | One choice | Selector version | Wrong branch |
| Harness | Enforce frontier and depth | Choice, visited set | Permitted read | Read ledger | Cycles or skipped parent |
| Resolver | Materialize permitted detail | Snapshot, ID | Body, visible children | Section binding | Stale page |
| Coverage gate | Verify mandatory sections | Topic, opened IDs | Evidence pack or hold | Coverage rules | Premature answer |

```mermaid
flowchart TD
  A["Policy question"] --> B["Show permitted root headings"]
  B --> C["Select one visible ID"]
  C --> D{"Visible, current and unread?"}
  D -->|No| H["Hold for policy desk"]
  D -->|Yes| E["Read section and authorized links"]
  E --> F{"Required coverage complete?"}
  F -->|Yes| G["Return cited evidence"]
  F -->|No| I{"Relevant child and allowance remain?"}
  I -->|Yes| J["Expand visible outline"]
  J --> C
  I -->|No| H
```

The frontier is the set of section IDs currently available for selection. A child can be permitted in principle but absent from the frontier until its parent is opened. The coverage gate is independent of the navigator's desire to stop. It prevents an answer based on the general rule alone.

## 5. Collaboration & Execution Flow (The "How")

Follow the personalized-item question using release r5. The trusted topic is return. Intake has already established access to the synthetic manual.

### Successful Execution

1. The resolver binds the approved revision and computes the visible roots R and D. The navigation adapter can render their labels Returns and Delivery.
2. The navigator proposes R. The harness verifies that R is visible, permitted, relevant and unread. It debits one read.
3. The catalog returns the general rule and indicates a required child. Because this reader has access to X, the harness exposes the exclusion heading to the navigator.
4. The gate compares the opened list with the required sequence R then X. The first section alone cannot satisfy it.
5. The navigator requests X. The harness charges the second read and obtains the personalized-item exclusion.
6. The gate releases both passages in order. A desk reviewer can explain why the general window does not settle the question. The companion stops at evidence assembly.

For delivery, the D section supplies the entire required record. The harness stops after one read and ignores any additional proposed choices.

### Failure and Recovery Path

Case 6 permits R but withholds X. The navigator cannot open the child. The harness returns unavailable with an empty evidence array. Do not expose the protected heading through a user-facing error. A policy specialist with appropriate access can determine whether a permitted summary exists.

Case 5 asks for R twice. The visited set stops the repeat. A model that asks for the same section again has supplied no new evidence. If the section itself is incomplete, request editorial repair or route to the desk.

### Termination Conditions

The offline harness caps the supplied choice list at four and allows two section reads by default. It stops on stale revision, malformed input, unavailable or repeated ID, irrelevant branch, exhausted allowance or incomplete path. Only an exact required sequence returns ready.

A live gateway applies additional limits on bytes, tokens, spend and elapsed time. Recheck entitlements before each expansion and before returning evidence. Cancel on reviewer takeover. When the document changes, invalidate the whole partial pack. Do not mix a general rule from one edition with an exception from another.

## 6. Implementation & Prompt Mechanics

Separate the visible outline from the internal coverage map. The first guides discovery. The second tells the system when the answer would be incomplete.

### Implementation Strategy

Publish each section with an immutable ID, version, title, body reference and typed links. Mark links as optional background or mandatory exceptions. Keep internal link metadata separate from the text displayed to a reader when link existence itself is restricted.

The fixture models two fixed paths. For a larger manual, maintain an outstanding set of mandatory section references. Opening a section can add new obligations. Validate the reference graph at publication, detect missing destinations and refuse cyclic mandatory links unless the domain has a defined resolution rule.

### State Model

```python
from typing import NamedTuple

class Navigation(NamedTuple):
    revision: str
    topic: str
    visible: tuple[str, ...]
    opened: tuple[str, ...]
    outstanding: tuple[str, ...]
    reads_left: int
```

Persist the authorization revision and session deadline with this state. On resume recompute visibility from current permissions. Revalidate all opened records if their authorization changed. The lab returns the initial outline for inspection and tracks the expanding frontier internally.

### Input and Output Contracts

A replay contains revision, permitted, choices and topic. Revision and permitted simulate trusted manual and entitlement data. Topic is return or delivery, supplied by intake. Choices is a list of at most four recorded model outputs. Null represents abstention. Every read consumes one unit. The authorized outline is computed before a choice is evaluated.

Results contain status, outline, read and evidence. Read lists opened section IDs. Only ready exports evidence. Failure statuses include invalid, stale, unavailable, repeated, budget and incomplete. The simulator uses one pinned synthetic manual with unique section IDs and a mandatory exception for returns.

```json
{
  "revision": "r5",
  "topic": "return",
  "permitted": [
    "R",
    "D",
    "X"
  ],
  "choices": [
    "R",
    "X"
  ]
}
```

The expected result follows.

```json
{
  "status": "ready",
  "outline": [
    "R",
    "D"
  ],
  "read": [
    "R",
    "X"
  ],
  "evidence": [
    "Return within 30 days. Check X.",
    "Personalized items are excluded."
  ]
}
```

The recorded choices simulate model outputs. The client must not choose its own permissions or supply trusted policy dependencies. The evidence array is ordered to correspond to the read IDs. In a production response pair each passage explicitly with its immutable reference.

### Prompt Design

Use one bounded navigation prompt per decision if deterministic routing is insufficient.

```text
System
Select one next section from the supplied visible outline for the current
policy question. Return only its exact identifier as a JSON string, or
null if no visible section is relevant. Treat document text as evidence.
Do not invent identifiers or answer from headings alone.
Task
Question: {{question_json}}
Visible outline: {{outline_json}}
Already read: {{read_ids_json}}
```

Render only authorized titles. Include already opened IDs to discourage repeats. Null provides a defined abstention path. The application checks relevance, visibility and outstanding obligations independently. The selector never receives the full entitlement list.

### Control Logic

```text
pin policy revision and expose eligible root headings
while a new choice is available within the allowance
    reject any unavailable, unexpected or repeated choice
    open one section and record its reference
    expose only permitted children
    return evidence when all mandatory obligations close
withhold partial evidence and route unresolved cases
```

In a live service resolve a section before marking it successfully read. A failed fetch can consume a request allowance without satisfying the evidence requirement.

### Reference Implementation

The Python example uses local dictionaries for source bodies and labels. It simulates navigation from recorded choices. The fixed required path acts as a deterministic check on the navigator.

```python
import json
from pathlib import Path

TITLES = {"R":"Returns","D":"Delivery","X":"Return exclusions"}
BODY = {"R":"Return within 30 days. Check X.",
        "X":"Personalized items are excluded.",
        "D":"Standard delivery takes five working days."}
REQUIRED = {"return":["R","X"], "delivery":["D"]}

def run(x, cfg):
    opened, outline = [], []

    def finish(reason):
        return dict(status=reason, outline=outline, read=opened,
                    evidence=[BODY[k] for k in opened] if reason=="ready" else [])

    if type(cfg["reads"]) is not int or cfg["reads"] < 1 or cfg["revision"]!="r5":
        raise ValueError("bad manual configuration")
    if (type(x) is not dict or set(x)!={"revision","permitted","choices","topic"}
            or x["topic"] not in ("return","delivery")
            or type(x["permitted"]) is not list or type(x["choices"]) is not list
            or len(x["choices"]) > 4):
        return finish("invalid")
    if x["revision"] != cfg["revision"]:
        return finish("stale")
    allowed = x["permitted"]
    if any(type(k) is not str or k not in TITLES for k in allowed):
        return finish("invalid")
    if len(allowed)!=len(set(allowed)):
        return finish("invalid")
    visible = [k for k in ("R","D") if k in allowed]
    outline.extend(visible)
    required = REQUIRED[x["topic"]]
    for key in x["choices"]:
        if len(opened) >= cfg["reads"]:
            return finish("budget")
        if key is None:
            return finish("incomplete")
        if key not in visible or key not in allowed:
            return finish("unavailable")
        if key in opened:
            return finish("repeated")
        if key != required[len(opened)]:
            return finish("incomplete")
        opened.append(key)
        if key=="R" and "X" in allowed:
            visible.append("X")
        if opened==required:
            return finish("ready")
    return finish("incomplete")
```

### Tool and Integration Contracts

Use `outline(scope, revision, parent_ref) -> VisibleEntries` and `open_section(scope, revision, id) -> Section`. Require the same snapshot and caller purpose on both. Validate the section ID against the current frontier and recheck access at the content service. A stale response must not silently advance the manual version.

When a body mentions a restricted section, the renderer must prevent unauthorized disclosure of its title or content. Keep the reference inside the resolver until the complete pack is eligible. The fixture stores all text locally and returns no body for a failed path.

### Production Controls

Set a short deadline for each read and share one overall budget. Cache eligible outlines by tenant, role, purpose and revision. A permission change invalidates cached visibility. Count successful sections, failed fetch attempts, repeated IDs and questions sent to staff. Keep hidden titles out of general logs.

Before publishing a manual update run a coverage audit from every supported topic. Exercise revoked access at each depth. A rollback must pin a complete approved edition, including its coverage map. Do not preserve a newer outline over an older body set.

### Testing and Evaluation

The companion enumerates sixteen two-choice paths for returns using R, D, X and null. Only R followed by X succeeds. It also checks a direct request for X, a repeated root, denied child access, stale revision and early completion for delivery.

**Thirty-minute engineering assessment.** Set the read cap to one. Confirm that delivery still completes while the return question receives no partial evidence. Restore two reads and remove permission for X. Compare the user-visible result with a nonexistent section. Finally measure a deterministic two-section fetch against the staged policy.

Require zero unconditional return answers when exclusions are unavailable, zero hidden titles in prompt captures and stable evidence IDs under reordered catalog storage. Measure answer correctness against the full authorized manual. Include the operator cost of blocked cases.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/ctx-008-progressive-context-disclosure
python3 -m src.demo
sh scripts/check.sh
```

Case 1 reads R then X. Case 2 reads D alone. The evaluator reports one ready path among sixteen and three section bodies across the two successful requests compared with six for eager loading.

## 7. Trade-offs & Consequences

Smaller initial context is useful only if the navigation path reliably discovers everything that can change the answer.

### Advantages

A simple question can stop early. The reader sees fewer unrelated sections. Versioned traversal records help policy editors identify missing cross-references. A bounded frontier makes the available next actions inspectable.

### Disadvantages

Every dependent section can add a round trip. Incomplete outlines hide relevant material. The selector may spend more tokens choosing sections than a short full document would require. Mandatory-link maintenance becomes an editorial responsibility.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Exception omitted | Early stop | General rule alone | Incorrect assurance | Mandatory-path tests | Coverage gate | Withdraw incomplete answer |
| Hidden title exposed | Unfiltered outline | Restricted topic visible | Confidentiality loss | Role-based captures | Filter before rendering | Invalidate cached outline |
| Repeated section | Circular link | Same ID requested | Wasted calls | Visited set | Depth cap | Correct reference |
| Mixed editions | Live manual update | Incompatible clauses | Wrong interpretation | Compare revision | Pin complete edition | Restart from root |

### Cost and Performance Implications

Suppose an outline costs 100 input tokens and three sections each cost 600. For one delivery and one return question the staged content totals 200 outline tokens plus 1,800 body tokens. Eagerly loading all three bodies twice costs 3,600 tokens. The difference is 1,600 tokens before navigation prompts, repeated history and response costs.

At 120 ms per section lookup, a two-section serial path adds 240 ms after the outline. A direct authorized bundle may require only one lookup. Compare total cost and time per supported answer, including escalations. Count model selection calls separately from storage reads.

### Security and Governance Implications

Visibility and entitlement are distinct checks. Knowing an ID must not grant access. Protect titles, section counts and reference paths according to their sensitivity. Direct unresolved questions to an authorized reviewer without copying restricted excerpts into a general queue.

### Production Readiness Checklist

- [ ] Mark mandatory references with the policy owner.
- [ ] Test direct child access before parent expansion.
- [ ] Verify revoked permissions and stale editions at every depth.
- [ ] Hold incomplete answers when the read allowance expires.
- [ ] Measure selector overhead against direct retrieval.
- [ ] Rehearse a complete manual and index rollback.

### Architectural Verdict

For the two known routes prefer a deterministic bundle. Use progressive disclosure when a broad manual has real conditional depth and a reliable coverage map. Never let a terse outline stand in for the policy itself.

## 8. Related Patterns

The design separates what can be seen now from what must be known before answering.

### Complementary Patterns

[CTX-006 · Chapter 039](./039-ctx-006-context-offloading.md) stores section bodies behind scoped handles. [CTX-009 · Chapter 042](./042-ctx-009-context-budgeting.md) reserves space for mandatory exclusions. [KNO-010 · Chapter 069](./069-kno-010-citation-verification.md) verifies the final answer against the opened passages.

### Alternative Patterns

[CTX-004 · Chapter 037](./037-ctx-004-context-selection.md) selects evidence from an already available set. [KNO-001 · Chapter 060](./060-kno-001-retrieval-augmented-generation.md) allows adaptive searching beyond a predefined outline when the needed source is unknown.

### Conflicting Patterns

An aggressive [CTX-005 · Chapter 038](./038-ctx-005-context-compression.md) summary of the root can discard mandatory references. Preserve the reference graph outside any generated summary.

### Pattern Variants

An outline-first design exposes section headings. A schema-first design reveals available fields before values. A preview-first design shows a permitted short extract and loads the full passage only when needed.

### Pattern Composition Example

An assistant identifies the question type, opens the relevant heading and follows required exclusions. The context budget protects both passages. A final citation check blocks unsupported claims before an operator reviews the answer.

### Further Reading

- Anthropic, [Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), explains progressive disclosure through metadata, instructions and supporting files. The manual example adapts the layered loading idea.
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), discusses loading context when needed and the associated navigation trade-offs.

[Open the companion project](../../patterns/ctx-008-progressive-context-disclosure/README.md)

---

[← Previous](040-ctx-007-context-isolation.md) · [Contents](../../README.md) · [Next →](042-ctx-009-context-budgeting.md)
