---
id: kno-006-multi-hop-retrieval
title: "KNO-006 · Multi-Hop Retrieval"
sidebar_label: "065 · Multi-Hop Retrieval"
sidebar_position: 65
description: "Use one retrieved fact as the key for a subsequent lookup."
---

# Chapter 065 · KNO-006 · Multi-Hop Retrieval

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | KNO-006 |
| Name | Multi-Hop Retrieval |
| Alternative names | Evidence chaining, multi-hop lookup |
| Primary type | A · Adaptation of iterative retrieval |
| Category | Knowledge Retrieval and Grounding |
| Secondary classifications | Temporal joins, provenance |
| Technical lineage | Multi-hop question answering and relational traversal |
| Maturity | Practiced |
| Implementation complexity | Medium with stable identifiers, high with ambiguous entities |
| Architecture layer | Retrieval orchestration and evidence service |
| Supported autonomy | A0 retrieval and A1 suggestions only |
| Typical latency | Serial lookups along the longest dependency path |
| Typical cost | Per-hop reads, disambiguation and evidence retention |

**Five-minute assessment.** Ask an adviser to prove an answer starting from the original incident. Cover the final name on the screen. Which field from the incident identifies the policy? Which field from that policy identifies the duty role? If the adviser cannot point to those intermediate facts, a correct-looking name is insufficient evidence.

## 2. Intent (The "Why")

Use a fact returned by one lookup as the key for the next and retain the links supporting the final answer. A one-pass prompt can associate familiar names without establishing that each relationship held at the relevant time. A complete path supports an answer only as far as its underlying sources are reliable.

## 3. Motivation & Use Cases (The "When")

Chapter 064 identified a recurring approval issue in warehouse report D. The reviewer now asks who held the required approval role when the incident occurred. Today's directory lists U8. A colleague remembers U4. A note mentions U9.

### Real-World Scenario

In this synthetic operation, a report is governed by a policy. That policy requires a role. A dated roster assigns the role to a staff identifier. The report never stores the final staff ID. On day 9, policy P7 required R2 and U4 held R2. On day 10, U8 took over. Both directory entries can be correct.

The reviewer asks who was assigned, not who actually approved the release. Answering the latter requires a separate approval receipt. The team measures correct historical assignments with a complete evidence path, mistaken attribution and manual research time. A correct name reached through an unrelated mention counts as a failed explanation.

### When to Use

Use multi-hop retrieval for questions that cross dependent identifiers, such as identifying the owner of the deployment behind an incident or the agreement governing an invoice adjustment. Require a specific relationship at each step and a meaningful stopping condition.

### When Not to Use

Avoid chaining when the authoritative transaction contains the answer directly. Do not infer historical assignment from a current-only directory. Do not traverse an inaccessible intermediate record even when the final employee is visible elsewhere.

### Preconditions and Dependencies

Obtain a stable starting identifier, typed relations, source-specific access checks, consistent temporal semantics and a way to cite each link. Clarify whether the question concerns business-effective time or the state of knowledge at an earlier audit date. The latter may require both effective and recording timestamps.

### Simpler Alternatives

Use a parameterized join when the data resides in one relational store. For frequent identical questions, consider a versioned materialized view with source pointers. A model adds little when keys and relationships already have deterministic mappings.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  Q[Reviewer and incident time] --> A[Authorize and pin scope]
  A --> B[Look up governing policy]
  B --> C[Look up required role]
  C --> D[Look up dated roster]
  B -->|missing or disputed| H[Hold for review]
  C -->|missing or disputed| H
  D -->|missing or disputed| H
  B --> P[(Evidence references)]
  C --> P
  D --> P
  P --> V[Verify full ordered path]
  D -->|one assignment| V
  V -->|valid| R[Return historical assignment]
  V -->|changed evidence| H
  H -->|corrected source and new request| A
```

The operational path follows one new identifier per step. The evidence path preserves the original relationships. Verification waits for all three links. A correction opens a fresh investigation, so the reviewer never sees a conclusion assembled from two incompatible runs.

| Component | Responsibility | Inputs | Outputs | Owns | Failure implication |
|---|---|---|---|---|---|
| Review gateway | Bind purpose and incident | Request, principal | Authorized scope | Session | Inappropriate disclosure |
| Case adapter | Resolve governing policy | Report and time | Policy key | Case history | Wrong contract |
| Policy adapter | Resolve required role | Policy key and time | Role key | Policy versions | Wrong duty |
| Roster adapter | Resolve assignment | Role and time | Staff ID | Assignment intervals | False attribution |
| Harness | Carry key and enforce limits | Typed lookup results | Ordered proof | Run state | Skipped link |
| Verifier | Recheck continuity | Evidence and revisions | Release or hold | Review receipt | Unsupported answer |

## 5. Collaboration & Execution Flow (The "How")

Use one incident time throughout. A later step must not quietly substitute the current date because an adapter defaults to today's roster.

### Successful Execution

1. Authenticate the reviewer for report D in the northern partition. Bind day 9 and allow three reads.
2. Query `governed_by(D, 9)`. Evidence A identifies P7. Ignore the note mentioning U9 because it has the wrong relation.
3. Query `requires(P7, 9)`. Evidence B identifies R2. The harness records the new key only after the result is unambiguous.
4. Query `assigned_to(R2, 9)`. Evidence C identifies U4. The southern assignment is outside scope.
5. Verify that the right side of each fact equals the left side of the next and that each interval covers day 9. Resolve the cited records for the reviewer.
6. Return U4 as the historical assignee with proof A, B and C. No assertion about whether U4 actually approved anything follows.

### Failure and Recovery Path

At day 25, P9 requires R3. Roster records I and J both cover the date but name different people. The first two hops remain valid. The final hop returns `ambiguous`. The roster owner must determine whether an overlap is a defect or whether the role legitimately permits several assignees.

If record B is unavailable, the existence of a visible R2 assignment cannot establish that P7 required R2. Return no person. Preserve the first reference for an authorized investigator. Requery after the missing source is restored, using the original incident time.

### Termination Conditions

The lab walks a fixed three-relation list. A cap of zero through three limits attempted lookups. Stop on the first missing relation, distinct competing targets, exhausted allowance or successful final assignment. No model calls or open-ended traversal occur. In production, enforce a common deadline and cancellation before each read. A timeout terminates the current proof. Retry only under the original scope and remaining budget.

## 6. Implementation & Prompt Mechanics

Write the question as an ordered chain of predicates before choosing a search engine. The predicate list is stable here even though its argument values are discovered at runtime.

### Implementation Strategy

Index relations by tenant, source key, relation and validity interval. Check permission before returning candidates. Collapse duplicate evidence only when all matching rows point to the same target. Preserve additional references in an audit record if the customer needs all corroborating sources. Never select the first target simply because its search score is higher.

### State Model

```python
from typing import TypedDict

class Edge(TypedDict):
    evidence_id: str
    tenant: str
    source: str
    relation: str
    target: str
    start: int
    end: int
```

The fixture arrays use this order. Start is inclusive and end exclusive. Keep incident time, caller, source revision vector, current node, next predicate, remaining reads and proof in run state. An immutable evidence ID must resolve to the exact historical fact. A link to a mutable current page is inadequate.

### Input and Output Contracts

The driver accepts incident, synthetic tenant, effective day, unavailable evidence IDs and read cap.

```json
["D","north",9,[],3]
```

```json
{"status":"resolved","result":"U4","proof":["A","B","C"]}
```

Other outcomes are `missing`, `ambiguous` and `budget`, each with a null result. The proof may contain a completed prefix for restricted troubleshooting. The unavailable list is a failure-injection aid. A real caller must never choose which contradictory records to suppress.

### Prompt Design

The deterministic traversal needs no prompt. A language assistant can turn the verified result into a short reviewer note after the access check.

```text
System: Explain a historical assignment from the supplied verified record.
Use only the supplied incident time, staff identifier and evidence IDs.
Say "assigned to the role", never "approved the release".
For any unresolved status, state that assignment could not be established.
Do not guess a name, reveal partial identifiers or initiate contact.
Input: {{authorized_result}}
```

Check rendered identifiers against the result. The verb restriction prevents a common error in audit narratives. Where the wording carries consequences, render a fixed sentence and link the proof directly.

### Control Logic

```text
bind a single tenant, effective time and starting record
for each required relationship in order
  check remaining budget and current access
  read targets matching the current node and time
  stop if no target or more than one distinct target exists
  append a stable evidence reference and advance to the target
release only after the full path is established
```

### Reference Implementation

The companion's `lookup` filters by organization, left endpoint, relation and time, then sorts by evidence ID. Its immutable local data makes continuity a consequence of the traversal itself.

```python
def chain(case,tenant,at,blocked,cap,cfg=CFG):
    if (type(at) is not int or at<0 or type(cap) is not int or not 0<=cap<=3
        or type(blocked) is not list or not all(type(k) is str for k in blocked)
        or type(case) is not str or type(tenant) is not str):
        raise ValueError("request")
    proof=[]
    node=case
    rows=[r for r in cfg["edges"] if r[0] not in blocked]
    def stop(status,result=None):
        return {"status":status,"result":result,"proof":proof}
    for relation in cfg["path"]:
        if len(proof)>=cap:
            return stop("budget")
        hits=lookup(rows,tenant,node,relation,at)
        if not hits:
            return stop("missing")
        if len({value for _,value in hits})!=1:
            return stop("ambiguous")
        key,node=hits[0]
        proof.append(key)
    return stop("resolved",node)
```

Sorting selects a reproducible witness among equivalent rows. The distinct-target check precedes that selection. The implementation assumes a trusted fixed path and validated source rows. For a configurable service, reject empty paths, unsupported relation sequences and invalid target types when publishing configuration.

### Tool and Integration Contracts

Define `lookup(scope, node, relation, effective_at, revision)` to return a complete page set of eligible targets with stable references. An adapter that returns only its first match can conceal overlapping assignments. Require a completeness indicator or process all pages within the read budget. Route partial pagination to review.

For separate systems, record each source revision and revalidate the links before release. A shared business date alone cannot guarantee a consistent read across changing stores. Use an immutable snapshot where available. Allow, for example, 300 ms per adapter within a 1.2-second overall deadline, reserving the balance for final checks.

### Production Controls

Use purpose-bound read identities. Recheck permissions on each hop, since roster access can be more restrictive than policy access. Keep detailed paths in an audit store with restricted retention. Emit only relation name, latency, candidate count and reason codes to ordinary metrics. Alert on spikes in ambiguity at roster changeovers. Revoke cached paths when any supporting edge is corrected.

### Testing and Evaluation

The companion exercises 512 combinations of eight dates, two tenants, four budgets and eight evidence-removal masks. An independent expected-result table checks staff identity. Other tests cover duplicate rows, reversed order, unavailable bridge facts and a misleading mention.

In a thirty-minute field review, label each required edge for a sample of historical cases. Score answer accuracy and complete-path accuracy separately. Repeat at exact assignment boundaries and with a stale current-only roster. Require no released identity after an inaccessible intermediate link and no declaration of actual approval without separate evidence.

### Quick Start

From the repository root, enter `patterns/kno-006-multi-hop-retrieval` before running these commands.

```sh
python3 main.py
sh verify.sh
```

The first two results change from U4 to U8 at day 10. The fourth is ambiguous. The sixth stops after evidence A. Change day 25 to 24 in the fourth case and inspect the single assignment before restoring the fixture.

## 7. Trade-offs & Consequences

Every extra hop creates a new point at which a correct investigation can stop. That cost can be justified when attribution requires evidence across independent systems.

### Advantages

An ordered proof lets reviewers isolate a disputed relationship. Temporal predicates distinguish past and present assignments. Typed transitions reduce the chance that a nearby name becomes the answer by association.

### Disadvantages

The slowest dependency can hold up the whole investigation. A source without historical versions limits the quality of every later result. Partial paths expose organizational structure and need protection.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong person | Current roster substituted | Old cases change today | False attribution | Historical replay | Pin effective time | Rerun against history |
| Missing bridge | Policy link absent | Role guessed | Unsupported answer | Validate ordered proof | Require every link | Restore source |
| Ambiguous target | Overlap | Two active staff IDs | Unclear ownership | Distinct target count | Enforce cardinality | Roster owner review |
| Hidden alternative | Truncated response | One result on first page | False certainty | Pagination check | Require completeness | Read full snapshot |

### Cost and Performance Implications

For 1,000 investigations, suppose 900 reach the second lookup and 810 reach the third. The service performs 2,710 reads before retries or verification. At 0.001 units per read, that is 2.71 units. If 750 paths are verified, read cost is about 0.0036 units per verified path. Include operator time for unresolved cases when comparing with a materialized view.

Three serial reads taking 80, 120 and 150 ms require 350 ms before validation under those assumptions. The second and third keys are unavailable at entry. A precomputed join can reduce latency at the cost of update propagation and more complex invalidation.

### Security and Governance Implications

The ability to view a report does not necessarily allow discovery of staff assignments. Enforce authorization independently at the roster and final release. Keep the reason for denied access out of unauthorized responses. Treat an assignment as evidence of responsibility for a role, never proof of personal action.

### Production Readiness Checklist

- [ ] Prove every transition against the same effective time.
- [ ] Reject unrelated mentions and missing intermediate evidence.
- [ ] Test simultaneous assignments and incomplete pages.
- [ ] Revoke one intermediate permission and repeat the request.
- [ ] Verify that the answer distinguishes assignment from action.

### Architectural Verdict

Choose multi-hop retrieval when the answer depends on intermediate facts that must be discovered and cited. Use a conventional join when the relationships already share a reliable query boundary.

## 8. Related Patterns

A question can require several facts without needing a discretionary agent. The defining feature is that one fact supplies the next lookup key.

### Complementary Patterns

KNO-002 handles uncertain next actions. KNO-003 can repair incomplete evidence. MEM-008 can preserve expensive verified prefixes subject to revalidation.

### Alternative Patterns

KNO-005 summarizes relationships across a population. KNO-001 is sufficient when one passage directly supplies the complete answer. KNO-007 can collect independent results from several systems.

### Conflicting Patterns

Unconditional parallel calls cannot safely invent dependent keys. A top-one ranking strategy can hide genuine conflicts. A cache keyed only by incident ID can mix historical dates.

### Pattern Variants

A fixed path works for known schemas. A branching path can return a set when the business relationship is genuinely many-to-many. For unstructured text, retain supporting spans and resolve ambiguous entity names before issuing a subsequent query.

### Pattern Composition Example

Global analysis identifies report D. A dated chain identifies the assigned reviewer. An auditor next wants independent policy, training and incident evidence held by different repositories. Chapter 066 examines how to retrieve across those sources while preserving their authority boundaries.

### Further Reading

- Yang et al., [HotpotQA](https://arxiv.org/abs/1809.09600), provides a multi-hop question-answering dataset with supporting facts for evaluating explanations.
- Xiong et al., [Answering Complex Open-Domain Questions with Multi-Hop Dense Retrieval](https://arxiv.org/abs/2009.12756), investigates iterative retrieval across passages. The typed temporal lookup in this chapter adapts the dependency structure to enterprise records.

[Open the companion project](../../patterns/kno-006-multi-hop-retrieval/README.md)

---

[← Previous](064-kno-005-graphrag.md) · [Contents](../../README.md) · [Next →](066-kno-007-federated-retrieval.md)
