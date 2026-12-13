---
id: mem-002-episodic-memory
title: "MEM-002 · Episodic Memory"
sidebar_label: "053 · Episodic Memory"
sidebar_position: 53
description: "Recall prior events with their circumstances and outcomes."
---

# Chapter 053 · MEM-002 · Episodic Memory

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | MEM-002 |
| Name | Episodic Memory |
| Alternative names | Experience recall, incident-based memory |
| Primary type | E · Research-derived structure |
| Category | Memory and State Management |
| Secondary classifications | Case-based retrieval, outcome-linked examples |
| Technical lineage | Event memory and retrieval of prior experiences |
| Maturity | Emerging |
| Implementation complexity | Medium with outcome confirmation and eligibility checks |
| Architecture layer | Memory service and context builder |
| Supported autonomy | A0 historical evidence, A1 proposed diagnostic question |
| Typical latency | One scoped history query before an optional drafting call |
| Typical cost | Storage, review and retrieval of bounded event records |

**Five-minute assessment.** Ask the incident lead to explain the last time the same symptom occurred. Which release was running? What did the team observe? What happened afterward? If those questions change the usefulness of the story, preserve the episode with its circumstances.

Chapter 052 retained a reference for one conversation. An episode can outlive the conversation when a separate process approves it for reuse. The incident remains an event in the past.

## 2. Intent (The "Why")

Recall a prior event with its circumstances, action and observed outcome so a team can form a testable hypothesis about a new case. Keep the historical result distinct from current evidence.

A single prompt may offer generic troubleshooting steps without knowing which observations helped this service before. A bare list of past actions loses the conditions under which each was tried. A reviewed episode can guide the next question. It cannot establish that a previous action caused recovery or that today's problem has the same explanation.

## 3. Motivation & Use Cases (The "When")

A platform desk investigates delayed shipment updates. A recent release changed how the service consumes carrier events. The incident dashboard contains several tickets with almost identical titles.

### Real-World Scenario

In episode E1 on day 20 the service ran build 3. The team checked processing lag and the incident later closed as resolved. In E2 on day 29 the older build 2 was still running in another deployment. That team compared duplicate event keys. Today's incident runs build 3 on day 30.

A newest-first search presents E2. The FDE asks whether the old duplicate-handling mechanism still applies. The service owner identifies the major build as a mandatory compatibility field. The recall service therefore offers E1 and asks the operator to inspect current lag before considering any intervention.

Measure time to the first useful diagnostic observation, the fraction of recalled cases judged applicable and unnecessary interventions avoided. A clicked historical ticket is a usage signal, not evidence of a better diagnosis.

### When to Use

Use episodic recall when similar situations recur, operators have recorded outcomes and the team can identify conditions that affect transfer. It helps repeated service incidents, customer exception handling and deployment reviews where an example is informative but cannot be a standing rule.

### When Not to Use

Avoid it when prior events lack provenance, incident notes contain unrestricted personal data or the process has changed too much for historical comparisons. Use an approved runbook when a mandatory procedure already exists. A successful anecdote must not bypass that procedure.

### Preconditions and Dependencies

Define the incident scope, normalized symptom vocabulary, compatibility fields, outcome authority and review owner. Obtain permission to reuse selected case details beyond the original ticket. Establish retention, correction and revocation rules. Separate event time from the date someone wrote a summary.

### Simpler Alternatives

Start with the current service dashboard and a short list of reviewed examples maintained by the on-call team. Compare newest matching ticket search with filtered retrieval. For deterministic symptoms a direct metric query may yield the useful observation faster than recalling any case.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Incident system | Record circumstances | Observations and actions | Case timeline | Original evidence | Incomplete event |
| Review owner | Approve reuse | Closed incident | Reviewed episode | Reuse decision | Anecdote presented as fact |
| Memory store | Maintain scoped records | Approved episode | Versioned entry | History and retention | Stale recall |
| Selector | Check compatibility | Current symptom and build | Eligible cases | Selection policy | Wrong release |
| Conflict gate | Resolve competing examples | Highest-ranked cases | Example or hold | Conflict reason | Arbitrary advice |
| Operator | Test current hypothesis | Episode and live metrics | New observation | Current incident | Misapplied remedy |

```mermaid
flowchart TD
  A["Closed incident"] --> B{"Reviewed for reuse?"}
  B -->|No| X["Keep in original case"]
  B -->|Yes| C["Scoped episode store"]
  D["Current symptom and build"] --> E["Filter compatible episodes"]
  C --> E
  E --> F{"Eligible history?"}
  F -->|No| G["Use current diagnostics"]
  F -->|Yes| H{"Latest examples conflict?"}
  H -->|Yes| I["Ask incident lead"]
  H -->|No| J["Present cited example"]
  J --> K["Check current evidence"]
  K --> L["Record present outcome"]
  L --> B
```

The feedback edge goes through a reviewer. A model suggestion does not write itself into the successful history. The offline lab starts with already recorded episodes and ends at the selected projection. The operator must still test the current hypothesis.

## 5. Collaboration & Execution Flow (The "How")

The synthetic recall policy permits resolved and reviewed events up to fourteen days old. The exercise uses a single service with two major builds.

### Successful Execution

1. Intake binds the active incident to tenant north, symptom delayed and build 3. The service clock supplies day 30.
2. The memory adapter returns a bounded candidate set. E1 and E2 have confirmed historical resolution and an approved review flag.
3. The selector checks tenant, symptom, build and age. E1 is ten days old and compatible. E2 is one day old but belongs to build 2.
4. The remaining top group contains E1 only. The gate exports the episode ID, event day, symptom, build, diagnostic action and historical outcome.
5. The operator asks whether current carrier-consumer lag is elevated. A fresh metric read is required before drawing a conclusion.
6. The present investigation records its own findings. Only after outcome confirmation and review can it become a new reusable episode.

### Failure and Recovery Path

Case 9 gives two approved, equally recent build-3 episodes with different diagnostic actions. The policy returns conflict and exports neither. A human can compare the missing distinguishing factors. Consider adding deployment mode or carrier integration version if it materially separates these cases.

Case 8 records a failed attempt. The success-example route returns none. Preserve failed attempts in the source history for negative evaluation. A dedicated warning view can surface repeated failures. Excluding failed actions from a positive example list must not erase evidence that a method often fails.

### Termination Conditions

The local scan accepts at most fifty candidates. It ends with one projection, no eligible case, a conflict or invalid input. The age bound is inclusive and future events cannot qualify. A tie with the same action uses a stable record ID for reproducibility.

A live memory service enforces query time, candidate count, token allowance and authorized purpose. Stop on a revoked record, cancellation or a repeated query without new circumstances. Do not progressively relax tenant or compatibility constraints to force a result. Fall back to current diagnostics.

## 6. Implementation & Prompt Mechanics

Keep the write path more selective than ordinary ticket logging. The most useful memory record is a small account of what was observed, what was tried and what the outcome owner could verify.

### Implementation Strategy

At incident closure capture the service version, symptom, diagnostic action, relevant evidence references and observation window. Separate the action from the outcome. Mark whether resolution was verified, whether the case reopened and who approved reuse. Remove customer details unnecessary to the later task.

The lab uses a deliberately conservative retrieval rule. Filter mandatory compatibility before applying recency. The same symptom under a different build cannot outrank an older compatible event. An open-ended similarity score could later rank survivors, but it must not override mandatory exclusions.

### State Model

```python
from typing import NamedTuple

class EpisodeRef(NamedTuple):
    tenant: str
    service: str
    incident_id: str
    source_revision: str
    occurred_at: int
    outcome_verified_at: int
    review_revision: str
```

Store observation and verification times separately. A case resolved days later should not appear in a historical evaluation before that outcome became known. Keep the current review decision and a revocation marker outside immutable incident evidence.

### Input and Output Contracts

Each case contains symptom, build and episodes. Symptom is delayed or duplicate. Build is a positive integer major release. Each historical record has a unique id, tenant, symptom, build, day, reviewed flag, outcome and action. Outcome is resolved, failed or unknown. Action is check_lag or compare_keys.

Output contains status and episode. Only recalled contains a projection with id, day, symptom, build, action and outcome. Other statuses are invalid, none or conflict. Times are synthetic days. The scope is a single service and support purpose.

```json
{
  "symptom": "delayed",
  "build": 3,
  "episodes": [
    {
      "id": "E1",
      "day": 20,
      "tenant": "north",
      "symptom": "delayed",
      "build": 3,
      "action": "check_lag",
      "outcome": "resolved",
      "reviewed": true
    },
    {
      "id": "E2",
      "day": 29,
      "tenant": "north",
      "symptom": "delayed",
      "build": 2,
      "action": "compare_keys",
      "outcome": "resolved",
      "reviewed": true
    }
  ]
}
```

The expected result follows.

```json
{
  "status": "recalled",
  "episode": {
    "id": "E1",
    "day": 20,
    "symptom": "delayed",
    "build": 3,
    "action": "check_lag",
    "outcome": "resolved"
  }
}
```

The replay includes trusted event metadata for testing. Production clients submit a current case reference, not arbitrary historical records. Load eligible candidates from an authorized source. The short action names identify diagnostic activities and confer no execution rights.

### Prompt Design

The optional downstream prompt uses the selected episode to prepare a question.

```text
System
Draft one diagnostic question for an operator. Treat the historical
episode as an example only. Mention its ID, the comparable symptom and
one current observation needed to check the hypothesis. Never claim
the historical cause is present now. Do not invoke a tool or change state.
Task
Current incident: {{incident_json}}
Reviewed episode: {{episode_json}}
```

Require the historical identifier and a current observation. This makes a statement such as “E1 resolved after the team checked lag” distinguishable from an unsupported conclusion about today's cause. Reject automatic remediation instructions in this advisory workflow.

### Control Logic

```text
bind current service, scope and symptom
load reviewed episodes within the authorized purpose
exclude incompatible, unverified, expired and future events
rank survivors by event time
hold conflicting top actions
export one cited example and request current evidence
```

The example treats same-day alternatives as tied. A production team should choose a time resolution based on actual event quality and evaluate whether recency deserves priority over stronger contextual matches.

### Reference Implementation

The Python function performs deterministic recall from synthetic records. It does not write incidents, call a diagnostic tool or create a causal explanation.

```python
import json
from pathlib import Path

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, episode=None)

    if (any(type(cfg[k]) is not int or cfg[k]<0 for k in ("now","max_age"))
            or type(cfg["tenant"]) is not str or not cfg["tenant"]):
        raise ValueError("bad recall policy")
    if (type(x) is not dict or set(x)!={"symptom","build","episodes"}
            or x["symptom"] not in ("delayed","duplicate")
            or type(x["build"]) is not int or x["build"]<1
            or type(x["episodes"]) is not list or len(x["episodes"])>50):
        return stop("invalid")
    seen, matches = set(), []
    for e in x["episodes"]:
        if type(e) is not dict:
            return stop("invalid")
        if e.get("tenant")!=cfg["tenant"]:
            continue
        if (set(e)!={"id","tenant","symptom","build","day","reviewed","outcome","action"}
                or type(e["id"]) is not str or not e["id"].strip() or e["id"] in seen
                or type(e["day"]) is not int or type(e["build"]) is not int
                or e["build"]<1 or e["day"]<0 or type(e["reviewed"]) is not bool
                or e["symptom"] not in ("delayed","duplicate")
                or e["outcome"] not in ("resolved","failed","unknown")
                or e["action"] not in ("check_lag","compare_keys")):
            return stop("invalid")
        seen.add(e["id"])
        if (e["reviewed"] and e["outcome"]=="resolved"
                and 0 <= cfg["now"]-e["day"] <= cfg["max_age"]
                and e["build"]==x["build"] and e["symptom"]==x["symptom"]):
            matches.append(e)
    if not matches:
        return stop("none")
    latest = max(e["day"] for e in matches)
    top = [e for e in matches if e["day"]==latest]
    if len({e["action"] for e in top})!=1:
        return stop("conflict")
    hit = min(top,key=lambda e:e["id"])
    fields = ("id","day","symptom","build","action","outcome")
    return dict(status="recalled",episode={k:hit[k] for k in fields})
```

### Tool and Integration Contracts

Use `find_episodes(scope, service, symptom, build, as_of)` with a bounded result count and explicit review status. Require the data store to filter tenant and purpose before returning content. The local fixture includes foreign records solely to exercise a second check.

Use `resolve_evidence(episode_id, source_revision)` to inspect an original observation within the caller's permissions. If a citation cannot be resolved, withhold the corresponding claim. A timeout should return an unavailable indicator distinct from an empty, successfully searched history.

### Production Controls

Record the episode source, eligibility policy and selected ID with the current case. Restrict raw transcripts and detailed incident notes. Cache projections only within the authorized scope and invalidate them when the underlying case reopens or its approval changes.

Log recall frequency, operator rejection reason, elapsed time to a useful observation and repeated citation of the same event. Repeated exposure can make one memorable case appear more representative than it is. Sample incidents where no episode was returned to assess missed opportunities. Roll back to the ordinary incident search if the index contains unreviewed material.

### Testing and Evaluation

The evaluator varies tenant, build, review flag, outcome and day. Only two of 96 combinations satisfy every eligibility condition. The two valid days are 16 and 30. The tests also cover tie conflict, duplicate identity, change of symptom and input order.

**Thirty-minute engineering assessment.** Compare the first case with newest-first recall. Change the age limit to nine. E1 expires and E2 remains incompatible. The correct result becomes none. Restore the original age limit and create two equally recent episodes with different actions. Confirm that the resolver refuses an arbitrary winner.

For field evaluation split incidents by time. At each test date include only evidence and outcomes already available then. Compare diagnostic usefulness against recent-ticket search and a no-memory control. Require zero cross-scope recall, zero use of revoked evidence and a measurable reduction in time to a verified observation without additional unnecessary interventions.

### Quick Start

Start at the repository root. Use Python 3.11 or later.

```sh
cd patterns/mem-002-episodic-memory
python3 -m src.demo
sh scripts/check.sh
```

Case 1 recalls E1. Case 9 returns conflict. The evaluator reports two eligible combinations among 96. No incident system or model is contacted.

## 7. Trade-offs & Consequences

An episode provides context about an earlier event. It can bias an investigation toward a familiar story if the team mistakes an example for a prediction.

### Advantages

Operators can reuse specific diagnostic experience without scanning a complete archive. Explicit outcome and build fields help explain relevance. Reviewed episodes can also seed regression cases and identify recurring gaps in runbooks.

### Disadvantages

Review and redaction consume staff time. Successful incidents are often better documented than failed attempts. Sparse compatibility metadata can exclude useful cases or admit weak analogies. A single remembered success can distort expectations about an unreliable action.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong build | Recency dominates | Older release suggested | Wasted investigation | Compatibility replay | Hard build filter | Retrieve current evidence |
| Self-confirmation | Generated advice stored as success | Repeated unsupported claim | Bad recommendations | Audit outcome source | Independent review | Revoke episode |
| Historical leakage | Future outcome included | Inflated offline scores | Poor rollout | As-of evaluation | Separate timestamps | Rebuild evaluation set |
| Conflicting cases | Missing distinguishing fact | Equal-ranked alternatives | Arbitrary advice | Tie check | Hold for review | Enrich metadata |

### Cost and Performance Implications

Assume 600 incidents per month and a five-minute review for each reusable episode. Reviewing every incident requires 50 staff hours. If a triage rule selects 120 representative cases, review requires ten hours, but that selection can introduce coverage bias. Audit the excluded population.

At 350 input tokens per recalled example and 400 recalls, the extra context is 140,000 input tokens. Compare review, storage, retrieval and inference costs against the value of reduced investigation time. Count the outcome only when the current team verifies a useful observation.

### Security and Governance Implications

An incident may include customer names, operational secrets and access-restricted logs. A reusable episode needs a separate permission and redaction decision. Retain links to protected evidence rather than unrestricted copies. Ensure correction and deletion processes reach indexes and cached examples.

### Production Readiness Checklist

- [ ] Record circumstances, action and independently verified outcome.
- [ ] Separate event time from outcome availability.
- [ ] Check tenant, service, build and purpose before ranking.
- [ ] Test failed, expired, revoked and conflicting examples.
- [ ] Confirm that recalled actions cannot execute without current authority.
- [ ] Evaluate against recent-ticket search with temporal splits.

### Architectural Verdict

Use episodic recall to suggest a useful next observation when prior cases are comparable and reviewed. Keep the live investigation authoritative. If the same method becomes mandatory, publish it through a separately controlled procedure.

## 8. Related Patterns

The distinction between an event, a durable fact and an approved method determines how historical information may guide future behavior.

### Complementary Patterns

[CTX-004 · Chapter 037](./037-ctx-004-context-selection.md) chooses relevant records. [MEM-005 · Chapter 056](./056-mem-005-shared-working-state.md) can hold current findings separately from historical examples. [EVA-009 · Chapter 102](./102-eva-009-outcome-based-evaluation.md) connects a run to confirmed outcomes before reuse.

### Alternative Patterns

[MEM-003 · Chapter 054](./054-mem-003-semantic-memory.md) stores a sourced fact without preserving the full episode. [MEM-004 · Chapter 055](./055-mem-004-procedural-memory.md) supplies a reviewed procedure. [MEM-008 · Chapter 059](./059-mem-008-state-checkpointing.md) retrieves documents when the source of truth is a manual.

### Conflicting Patterns

Unsupervised [MEM-006 · Chapter 057](./057-mem-006-memory-consolidation.md) consolidation can turn several correlated incident reports into a misleading general rule. Preserve source diversity and require owner review before promoting an observation into guidance.

### Pattern Variants

An incident exemplar records one case. A contrastive view presents a success beside a comparable failure. A trajectory record preserves selected external actions and results for later evaluation without storing private model reasoning.

### Pattern Composition Example

An operator recalls E1, checks current lag and records the new result. The incident owner confirms recovery later. A review team may retain the episode, update a factual service record or revise a procedure through different approval paths.

### Further Reading

- Park et al., [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442), describe an architecture that records and retrieves experiences. The incident eligibility rules here are an application adaptation.
- LangChain, [Memory overview](https://docs.langchain.com/oss/python/concepts/memory), discusses episodic, semantic and procedural memory in agent applications.

[Open the companion project](../../patterns/mem-002-episodic-memory/README.md)

---

[← Previous](052-mem-001-session-memory.md) · [Contents](../../README.md) · [Next →](054-mem-003-semantic-memory.md)
