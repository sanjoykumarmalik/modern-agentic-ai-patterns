---
id: kno-008-hybrid-retrieval
title: "KNO-008 · Hybrid Retrieval"
sidebar_label: "067 · Hybrid Retrieval"
sidebar_position: 67
description: "Fuse lexical and vector rankings for the same information need."
---

# Chapter 067 · KNO-008 · Hybrid Retrieval

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | KNO-008 |
| Name | Hybrid Retrieval |
| Alternative names | Hybrid search, lexical and dense rank fusion |
| Primary type | A · Adaptation of information retrieval methods |
| Category | Knowledge Retrieval and Grounding |
| Secondary classifications | Candidate generation, rank aggregation |
| Technical lineage | Reciprocal rank fusion |
| Maturity | Practiced |
| Implementation complexity | Medium for aligned indexes, high during migrations |
| Architecture layer | Retrieval service and context selection |
| Supported autonomy | A0 retrieval and A1 suggestions only |
| Typical latency | Parallel lexical and vector reads plus rank aggregation |
| Typical cost | Dual indexing, query embeddings and candidate processing |

**Five-minute assessment.** Collect one ticket found only by its error code and another found only by a description of the symptom. Ask whether the code is mandatory or merely a clue. A search that finds a useful analogy can still be wrong for an exact-code request.

## 2. Intent (The "Why")

Combine rankings based on term matches and vector similarity for the same information need. A single prompt cannot recover a passage omitted by the retriever. Two candidate lists can improve coverage, but agreement between them cannot establish policy applicability or factual correctness.

## 3. Motivation & Use Cases (The "When")

The incident desk in Chapter 066 searches for “E17 scanner.” A manual contains the literal code. An older ticket describes stalled intake without mentioning a scanner. A third discusses E170, which looks similar but belongs to a different subsystem.

### Real-World Scenario

The adviser sometimes wants related symptoms and sometimes must find the exact equipment code. The team exposes two modes. Exploratory search permits a paraphrase that lacks the code. Exact mode applies the normalized identifier as a mandatory filter to both branches. The agent cannot switch modes to obtain more hits.

Measure whether a useful passage appears within the first three results. Separate exact-code questions, paraphrases and mixed queries. Count wrong-code results in exact mode independently. Average relevance can conceal a serious failure on rare identifiers.

### When to Use

Use hybrid retrieval when users mix part numbers, acronyms and informal descriptions, or when one ranking finds relevant evidence that the other consistently misses. Both branches must return compatible identifiers for the same content units.

### When Not to Use

Avoid a second index for a pure key lookup. Avoid fusion when both branches contribute essentially identical errors or when one branch cannot enforce the same access filter. Do not use semantic similarity to relax a mandatory product or jurisdiction constraint.

### Preconditions and Dependencies

Require shared passage identifiers, compatible index revisions, a tokenizer that preserves important codes and a versioned query encoder compatible with the document vectors. Agree on exact-match semantics with the service team. Build relevance labels before choosing candidate depth.

### Simpler Alternatives

Try indexed equality for codes, then a lexical ranker with domain synonyms. Test vector retrieval alone on paraphrases. Keep the second branch only if the combined gains justify its cost and additional failure modes.

## 4. Structure & Participants (The "Who/What")

```mermaid
flowchart TD
  A[Desk question and search mode] --> B[Bind access and exact constraints]
  B --> C[Lexical retrieval]
  B --> D[Encode query and search vectors]
  C --> E[Validate scope and common revision]
  D --> E
  E -->|incompatible| H[Hold or use approved fallback]
  E -->|compatible| F[Deduplicate and fuse ranks]
  F --> G[Resolve current passages]
  G -->|eligible| I[Show evidence or pass to generator]
  G -->|withdrawn| H
  I --> J[Reviewer relevance labels]
  J --> K[Offline depth and ranking evaluation]
  K -->|approved configuration| B
```

Both branches receive the same hard constraints before taking their top results. Ranking preferences operate only inside that permitted set. The feedback loop changes a future configuration after evaluation. It cannot authorize a different result set for the current caller.

| Component | Responsibility | Inputs | Outputs | Owns | Failure implication |
|---|---|---|---|---|---|
| Request gateway | Bind search mode | Case, entitlement, query | Filters | Request scope | Wrong corpus |
| Lexical index | Match tokens | Terms and filters | Ranked IDs | Tokenization | Code missed |
| Vector index | Match meaning | Vector and filters | Ranked IDs | Embeddings | Irrelevant neighbors |
| Fusion service | Combine positions | Compatible lists | Ordered candidates | Ranking parameters | Duplicate boost |
| Passage service | Recheck visibility | IDs and revision | Permitted text | Current content | Stale disclosure |
| Reviewer | Assess usefulness | Results and task | Relevance judgments | Evaluation sample | Hidden regressions |

## 5. Collaboration & Execution Flow (The "How")

Use one-based ranks. An absent passage contributes zero for that branch. A passage appearing twice within a branch gets one contribution.

### Successful Execution

1. The desk selects exploratory mode for northern incidents. The query contains E17 and scanner. The lab supplies a synthetic query vector of `[1,0]`.
2. Apply tenant scope before scoring. Southern record D is excluded. Lexical overlap ranks A first and B second. E170 is a separate token.
3. Vector similarity ranks C first and A second. Documents orthogonal to the query receive no vector position in this lab.
4. With rank constant 60, A receives `1/61 + 1/62`, C receives `1/61` and B receives `1/62`. The fused order is A, C, B.
5. The viewer sees a direct code match, a symptom analogue and a manual reference. The rank is a search signal, never a confidence percentage.
6. Repeat with mandatory `e17`. C no longer qualifies for either branch. The result becomes A, B.

### Failure and Recovery Path

Suppose the vector index contains yesterday's chunk identifiers after a document split. A shared title does not make the chunks interchangeable. Reject the mixed generation. If the product explicitly permits lexical-only results, show the degraded mode and record the gap. Otherwise return an unavailable result.

When exact mode returns no matches, retain the empty set. Offer a separate exploratory search that the adviser can choose. Do not silently replace E17 with E170 or delete the constraint.

### Termination Conditions

The lab evaluates two finite lists, retains at most three unique index entries per branch and performs one fusion. No model loop runs. In production set a shared cutoff for embedding and search, cancel unnecessary work on revocation and reject mismatched dimensions or revisions. Bound any fallback to one approved branch. Never rerun until the desired answer appears.

## 6. Implementation & Prompt Mechanics

Make the rank combiner independently testable. It needs ordered canonical IDs, not access to document text or the raw scoring formulas of the two retrieval engines.

### Implementation Strategy

Create both indexes from one passage manifest. Normalize identifiers consistently and store exact business codes as dedicated fields. Use a governed tokenizer for free text. Validate the embedding model, dimension and normalization at query time. Publish the lexical and vector revisions together.

The exercise uses token overlap and hand-authored two-dimensional vectors. Cosine similarity illustrates ordering. No pretrained embedding model is loaded. This makes the example reproducible but provides no evidence about semantic quality on real incident language.

### State Model

```python
from typing import TypedDict

class RankedPacket(TypedDict):
    lexical: list[str]
    vector: list[str]
    fused: list[str]
```

A deployment also needs tenant, access-policy revision, manifest ID, query mode, exact fields, encoder version, branch status and cutoff. Use a canonical passage ID plus version. Distinguish multiple copies of the same passage from independent passages in a long manual.

### Input and Output Contracts

The four fields are synthetic organization, question, supplied query vector and an optional normalized mandatory token. Empty string means exploratory search.

```json
["north","E17 scanner",[1,0],""]
```

```json
{"lexical":["A","B"],"vector":["C","A"],"fused":["A","C","B"]}
```

The lab accepts nonzero two-dimensional vectors with finite components between negative and positive one. A mandatory token must appear in the normalized query. A real product should bind mandatory constraints to the case and approved user controls. The simple tokenizer handles alphanumeric E17 but needs adaptation for codes containing punctuation.

### Prompt Design

No prompt performs fusion. An optional assistant can explain the distinction between direct matches and analogues after the gateway validates the evidence.

```text
System: Help a service adviser inspect search evidence.
Use only the supplied passages and their verified match labels.
List direct matches first and label analogous symptoms separately.
Never claim a matching code when the label says analogue.
If exact mode has no passages, state that no exact evidence was found.
Do not infer a resolution, modify search mode or initiate an action.
Mode: {{approved_mode}}
Passages: {{scoped_passages_with_labels}}
```

Derive match labels from the stored code field in application logic. A model may describe a symptom but cannot certify that two codes identify the same incident family.

### Control Logic

```text
bind the same filters and content generation to both branches
retrieve bounded lexical and vector rankings
remove duplicates within each branch, preserving first appearance
add one reciprocal contribution per branch and matching ID
sort by decreasing total, then stable ID
recheck visible content and retain the permitted result window
```

### Reference Implementation

This runnable function uses exact rational arithmetic for reproducible comparisons. The surrounding `search` function computes branch rankings and applies the shared scope.

```python
def fuse(rankings,k):
    if type(k) is not int or k<1:
        raise ValueError("rank constant")
    scores={}
    for ranking in rankings:
        for rank,key in enumerate(dict.fromkeys(ranking),1):
            scores[key]=scores.get(key,Fraction())+Fraction(1,k+rank)
    return sorted(scores,key=lambda key:(-scores[key],key))
```

`dict.fromkeys` keeps the first occurrence and compacts later ranks. The constant must be a positive integer. A larger value reduces the relative advantage of the first few positions. It does not correct a missing candidate. The example uses 60 as a starting configuration, not a universal optimum.

### Tool and Integration Contracts

Give both adapters a contract such as `rank(scope, manifest, question, constraints, depth, deadline)`. The vector adapter additionally receives the approved encoder revision. Return branch status, ordered passage IDs and index generation. Refuse unauthorized results at the adapter and check visibility again when retrieving text.

An illustrative 500 ms budget might reserve 400 ms for parallel branches and 100 ms for fusion and resolution. Include query encoding inside the vector branch. Distinguish a successful empty ranking from timeout. The offline simulation computes the branches sequentially and has no remote timeout behavior.

### Production Controls

Use identical tenant and purpose filters in both paths. Track branch-only relevant hits, overlap, duplicate IDs, missing vectors, latency and exact-code violations. During an encoder migration, shadow a complete new index and compare ranks on identical queries. Never mix embeddings from incompatible spaces. Keep access checks on cached rankings and invalidate withdrawn passages.

### Testing and Evaluation

For three IDs there are 16 possible ordered lists without repetition, including the empty list. The companion checks all 256 ordered list pairs for branch symmetry, duplicate invariance and candidate preservation. Additional tests cover tie ordering, E17 versus E170, zero vectors, tenant scope and invalid constants.

For a thirty-minute assessment, label a small balanced set of exact, descriptive and mixed queries. Run lexical-only, vector-only and fused search at the same display depth. Compare recall among known relevant passages and reciprocal rank of the first useful result. Inspect queries where fusion demotes a decisive exact match. Require zero exact-mode violations before rollout. Evaluate real embeddings separately.

### Quick Start

From the repository root, enter `patterns/kno-008-hybrid-retrieval` before running these commands.

```sh
python3 main.py
sh verify.sh
```

Compare the first two results. The third has no lexical overlap but returns vector candidates. The fourth isolates E170. Change the branch depth to one and inspect how A loses its second contribution in the first case. Restore depth three before verification.

## 7. Trade-offs & Consequences

Combining rankings improves the opportunity to find evidence while making diagnosis dependent on retaining both original lists.

### Advantages

The lexical path preserves rare identifiers. The vector path can recover different wording. Rank fusion avoids treating an unbounded lexical score as directly comparable with a cosine score. A stable tie rule simplifies regression checks.

### Disadvantages

Ranks discard the size of score differences. Two weak lists can agree on the wrong answer. Dual indexing increases storage and refresh work. A shared preprocessing mistake can corrupt both branches.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Wrong code | Prefix matching | E170 appears for E17 | Misleading instruction | Adversarial code pair | Equality filter | Rebuild code field |
| Duplicate boost | Repeated chunk ID | One passage dominates | Lost diversity | ID counts | Deduplicate per list | Replay fusion |
| Revision skew | Asynchronous publication | Stale and current chunks compete | Outdated guidance | Manifest comparison | Atomic publication | Roll back pair |
| Weak analogue | Vector neighbor lacks evidence | Plausible unrelated ticket | Wasted investigation | Human labels | Mark analogues | Adjust depth and rerank |

### Cost and Performance Implications

Two branches returning 50 IDs each contribute at most 100 unique candidates. Accumulation is linear in input positions. Sorting m unique IDs costs O(m log m). Production scoring can use floating-point values with explicit stable ties. The rational implementation favors inspectability for small cases.

Suppose lexical retrieval takes 55 ms, encoding takes 70 ms, vector lookup takes 45 ms and fusion takes 5 ms. Ideal parallel elapsed time is about 120 ms before content resolution. Serial execution would take 175 ms. For 10,000 mixed queries the system performs 20,000 branch searches and up to 10,000 query encodings. Compare additional expense per newly successful investigation against the best single branch.

### Security and Governance Implications

A hidden passage can leak through its title or ranking even when text resolution later fails. Filter before ranking. Treat embeddings, query logs and relevance judgments as governed data. Prevent an optional query rewrite from weakening mandatory identifiers or access constraints.

### Production Readiness Checklist

- [ ] Test near-identical codes and punctuation variations.
- [ ] Verify both branches enforce the same scope and manifest.
- [ ] Replay duplicate entries, empty lists and exact ties.
- [ ] Measure improvements separately for each query class.
- [ ] Rehearse a vector outage and a mixed-version deployment.

### Architectural Verdict

Use hybrid retrieval when lexical and vector rankings demonstrably recover different useful evidence. Keep mandatory constraints outside the scoring function. An exact identifier is a filter whenever the customer requires exactness.

## 8. Related Patterns

Multiple rankings for one question differ from multiple questions or multiple source authorities.

### Complementary Patterns

KNO-001 uses the resulting passages. KNO-007 can host a hybrid search inside each authorized repository. CTX-004 selects which candidates fit the final evidence budget.

### Alternative Patterns

Use exact lookup for a unique code, lexical search for controlled vocabulary or dense search for descriptive similarity where exact constraints are absent. KNO-009 handles several information needs within a single request.

### Conflicting Patterns

Letting approximate similarity override hard constraints defeats exact mode. Adding raw lexical and vector scores without a calibrated scale can make one branch dominate for reasons unrelated to relevance.

### Pattern Variants

Weighted reciprocal rank fusion adjusts branch contributions using held-out judgments. A reranker can rescore the union of candidates against the full question. A two-pane display can preserve the distinction between exact matches and related examples when a single list confuses users.

### Pattern Composition Example

The desk locates E17 and analogous symptoms. The adviser then asks for the applicable procedure, the cause of the incident and the evidence required to close it. Chapter 068 separates those needs before retrieving supporting material.

### Further Reading

- Cormack, Clarke and Büttcher, [Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf), introduces the rank aggregation method used here.
- Xiong et al., [Answering Complex Open-Domain Questions with Multi-Hop Dense Retrieval](https://arxiv.org/abs/2009.12756), illustrates a different use of dense retrieval where one search informs the next.

[Open the companion project](../../patterns/kno-008-hybrid-retrieval/README.md)

---

[← Previous](066-kno-007-federated-retrieval.md) · [Contents](../../README.md) · [Next →](068-kno-009-query-decomposition.md)
