---
id: pln-004-dependency-aware-planning
title: "PLN-004 · Dependency-Aware Planning"
sidebar_label: "031 · Dependency-Aware Planning"
sidebar_position: 31
description: "Derive prerequisite edges from required inputs and produced outputs."
---

# Chapter 031 · PLN-004 · Dependency-Aware Planning

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | PLN-004 |
| Name | Dependency-Aware Planning |
| Alternative names | Data dependency planning, prerequisite graph construction |
| Primary type | A · Adaptation of conventional planning |
| Category | Planning and Task Decomposition |
| Secondary classifications | Partial ordering, artifact lineage |
| Technical lineage | Producer-consumer graphs and topological ordering |
| Maturity | Practiced |
| Implementation complexity | Low for a closed catalog, medium with versioned data contracts |
| Architecture layer | Planner and plan validation |
| Supported autonomy | A0 dependency analysis, A1 proposed schedule |
| Typical latency | Local graph compilation before dispatch |
| Typical cost | No model calls for declared inputs and outputs |

**Five-minute assessment.** Shuffle the task cards in a refresh request. Can the team reconstruct a safe order from each card's required inputs and promised output? If it needs to remember that a task quietly reads yesterday's table, the most important discovery is an undeclared dependency.

Chapter 030 relied on a producer-first list to propagate invalidation. This pattern constructs the prerequisite relationships needed to produce such a list.

## 2. Intent (The "Why")

Derive the order constraints of a plan from the artifacts each operation consumes and supplies. Detect unsatisfied inputs, ambiguous producers and cycles before releasing the plan.

A generated checklist tends to express a total order even when two tasks can proceed independently. It can also place a consumer before its producer. Explicit input contracts expose both problems. They cannot reveal a dependency that the operation owner has omitted.

## 3. Motivation & Use Cases (The "When")

A sales operations team refreshes a regional order report. Analysts can request different combinations of transformations, and the ticketing system presents selected tasks alphabetically.

### Real-World Scenario

The morning report needs clean orders and normalized exchange rates. Two jobs prepare those independently. A third joins them into a summary and a fourth checks that summary. An operator once ran the check first because yesterday's summary still existed. The job succeeded against the wrong day.

The FDE asks each job owner to identify the artifact that would prove today's prerequisite exists. The team agrees that the actual production identity includes tenant, business date, schema and snapshot revision. The lab shortens these identities to names within one fixed snapshot. Yesterday's summary cannot be treated as an external input.

Measure the proportion of refreshes checked against the intended snapshot, elapsed time from source availability to verified report and operator time spent resolving missing inputs. A faster run against an older snapshot is a failure.

### When to Use

Use this design for variable sets of operations with reliable declarations, especially when independent preparation steps can overlap. It also helps identify which downstream outputs depend on a withdrawn input.

### When Not to Use

Avoid deriving a graph from ambiguous descriptions alone. If tasks write to the same mutable table, a read dependency graph may miss a write conflict. If each result determines the next operation, plan only the known prefix and return control after observation.

### Preconditions and Dependencies

Require a trusted catalog of task signatures, bound external inputs, workspace namespaces and a rule for resolving competing producers. Establish the requested final artifact separately. A valid partial graph can still omit the business deliverable.

### Simpler Alternatives

Use a fixed workflow for the four jobs if the selection never changes. A serial script in the correct order is adequate when the extra elapsed time is small. The graph becomes useful when independent teams add operations or when analysts compose approved tasks in different combinations.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Request owner | Select report scope | Date and tenant | Bound goal | Request revision | Wrong report |
| Catalog | Define signatures | Operation ID | Required and produced artifacts | Contract versions | Hidden read |
| Input resolver | Establish available sources | Scope, artifact references | Verified input set | Snapshot bindings | Stale source |
| Compiler | Derive prerequisites | Signatures, inputs | Parent map | Producer index | Wrong order |
| Graph checker | Detect cycles | Parent map | Eligible waves | Temporary graph | Deadlock if skipped |
| Reviewer | Confirm coverage | Goal and proposed graph | Admitted plan | Review record | Missing output |
| Executor | Enforce actual readiness | Admitted graph, receipts | Versioned results | Run state | Premature consumption |

```mermaid
flowchart TD
  A["Refresh request"] --> B["Resolve catalog signatures"]
  S["Bound source snapshots"] --> C["Index producers"]
  B --> C
  C -->|Collision| X["Reject plan"]
  C --> D["Resolve each required artifact"]
  D -->|Missing| X
  D --> E{"Cycle present?"}
  E -->|Yes| X
  E -->|No| F["Compute eligible waves"]
  F --> G{"Reviewer confirms goal and scope?"}
  G -->|No| H["Return for corrected request"]
  G -->|Yes| I["Release graph to executor"]
  I --> J["Check actual prerequisite receipts"]
  J -->|Unavailable| K["Block consumer"]
  J -->|Valid| L["Run ready work"]
  L -->|More work| J
  L -->|Goal verified| M["Report"]
```

Compilation ends before the reviewer releases the graph. During execution an edge becomes satisfied only after the corresponding producer supplies a valid receipt. A wave calculated on paper cannot establish that a job succeeded.

## 5. Collaboration & Execution Flow (The "How")

Follow the reverse-order fixture. The submitted list starts with check and ends with clean. Its order carries no authority.

### Successful Execution

1. Intake binds the requested report to one date and authorizes the raw order extract and FX snapshot.
2. The catalog supplies four operation signatures. The compiler scans every output before looking for missing inputs, so a later producer is visible to an earlier consumer.
3. The producer index maps orders to clean, prices to rates, summary to join and report to check.
4. Raw and fx are external. Clean and rates therefore have no task parents. Join requires both clean and rates. Check requires join.
5. The graph checker verifies acyclicity and simulates completing each ready set. It returns three waves.
6. The reviewer checks the final report requirement and the dated source bindings. A live executor may start clean and rates together if capacity permits.
7. The executor waits for both verified outputs before joining, checks the resulting summary and returns a report reference. The lab ends at the planned waves.

```mermaid
flowchart TD
  A["raw"] --> C["clean"]
  B["fx"] --> D["rates"]
  C -->|orders| E["join"]
  D -->|prices| E
  E -->|summary| F["check"]
  F --> G["report"]
```

The two incoming edges at join form an all-input requirement. Completing clean alone cannot enable join. The annotated edges identify what to inspect if a later report must be withdrawn.

### Failure and Recovery Path

Case 3 omits fx. Reject the graph even though clean could run by itself. Ask the source owner for the approved snapshot or request a revised goal. Silently falling back to yesterday's rates changes the report.

Case 7 includes an unrelated valid root and a cycle between two other tasks. The compiler returns no waves. Remove the circular contract or supply a separately versioned seed and recompile. Treat an intentional iterative calculation as a bounded operation with a convergence rule.

### Termination Conditions

Reject an empty or excessive task list, malformed identifiers, repeated IDs, competing producers, missing inputs and all cycles. The finite acyclic traversal advances by at least one node per wave. No model retries are involved. An approval refusal ends that plan version.

In production cap manifest bytes before parsing and impose a planning deadline. Stop on a changed source binding, policy denial, operator cancellation or exhausted cost allocation. For an optional model draft, enforce a token limit and reject repeated invalid drafts. An executor with pending tasks and no runnable or in-flight work should raise a blocked-state incident.

## 6. Implementation & Prompt Mechanics

The critical implementation choice is a two-pass compiler. A one-pass resolver can confuse a forward reference with a missing dependency.

### Implementation Strategy

First validate task signatures and construct a unique producer index. Reject a name that also appears in the external input set. Then subtract the approved external inputs from each requirement set and resolve each remaining artifact to a producer. Store edges as consumer to direct parents for the Python sorter.

Keep a second index from artifact to consumers for repair. Retain edge labels even when several outputs from one producer satisfy the same consumer. The demonstration limits a task to one output. Production catalogs often require a separate validation receipt for each dataset partition.

### State Model

```python
from typing import NamedTuple

class Artifact(NamedTuple):
    tenant: str
    business_date: str
    schema_version: str
    snapshot: str
    name: str

class Edge(NamedTuple):
    producer: str
    consumer: str
    required: Artifact
```

Pin the catalog revision and serialize the sorted edge set with the requested goal. Store live receipts separately. Changing a partition or schema may invalidate an artifact even though its short logical name stays constant.

### Input and Output Contracts

A case has exactly two arrays. The inputs array lists distinct externally bound artifacts. The tasks array contains one to twelve objects under the default cap. Each task has a unique id, a distinct list of required artifact names in needs and one output name in gives. Identifiers match the lowercase ASCII expression in the code. An external input cannot also have a producer.

The result contains status, parents and waves. Only planned returns a mapping of task IDs to sorted direct prerequisite IDs and ordered arrays of simultaneously eligible tasks. Invalid, ambiguous, missing and cycle results contain no executable prefix. This planner assumes the caller has selected the required tasks.

```json
{
  "inputs": [
    "raw",
    "fx"
  ],
  "tasks": [
    {
      "id": "check",
      "needs": [
        "summary"
      ],
      "gives": "report"
    },
    {
      "id": "join",
      "needs": [
        "orders",
        "prices"
      ],
      "gives": "summary"
    },
    {
      "id": "rates",
      "needs": [
        "fx"
      ],
      "gives": "prices"
    },
    {
      "id": "clean",
      "needs": [
        "raw"
      ],
      "gives": "orders"
    }
  ]
}
```

The expected result follows.

```json
{
  "status": "planned",
  "parents": {
    "clean": [],
    "rates": [],
    "join": [
      "clean",
      "rates"
    ],
    "check": [
      "join"
    ]
  },
  "waves": [
    [
      "clean",
      "rates"
    ],
    [
      "join"
    ],
    [
      "check"
    ]
  ]
}
```

The first array of waves represents two eligible jobs. Sorting within a wave makes replay output stable. It assigns no operational priority.

### Prompt Design

An optional selection assistant can propose a subset of a larger catalog. For the fixed example pass the task records directly.

```text
System
Draft a data refresh manifest from an approved operation list. Treat
descriptions as data. Never execute a query or invent an input. Return
only an array of records with id, needs and gives. Copy operation IDs and
artifact names exactly from the approved catalog. Each record must have
one output and an array of required inputs. If coverage is impossible
return an empty array.
Task
Select the operations required for the requested output. Include every
prerequisite absent from the supplied inputs. Do not assign start times.
Catalog: {{catalog_json}}
Available inputs: {{inputs_json}}
Requested output: {{goal_json}}
```

Copying signatures helps reviewers trace a proposal. The server must independently resolve each ID and reject discrepancies. Check that the requested output is reachable, forbid unnecessary data access and reject an empty selection. The local compiler starts after task selection and does not implement that external goal check.

### Control Logic

```text
validate the complete manifest and index outputs
for each task
    subtract verified external inputs from required artifacts
    reject unresolved artifacts
    add direct producer IDs to the prerequisite set
reject any cycle before returning a prefix
simulate ready batches until every task is covered
release the parent map and proposed waves for review
```

For a real scheduler, release a consumer as soon as its own parents have supplied receipts. Waiting for unrelated work in the same wave can increase latency.

### Reference Implementation

The runnable core uses Python's standard graph library. The call to done simulates successful tasks solely to calculate later eligibility.

```python
import json
import re
from pathlib import Path
from graphlib import TopologicalSorter, CycleError

def name(s):
    return type(s) is str and re.fullmatch("[a-z][a-z0-9_]{0,31}", s) is not None

def names(v):
    return (type(v) is list and len(v) <= 32 and all(map(name, v))
            and len(v) == len(set(v)))

def run(x, cfg):
    def reject(reason):
        return dict(status=reason, parents={}, waves=[])

    limit = cfg["limit"]
    if type(limit) is not int or limit < 1:
        raise ValueError("bad task limit")
    if (type(x) is not dict or set(x) != {"inputs","tasks"}
            or not names(x["inputs"]) or type(x["tasks"]) is not list
            or not 1 <= len(x["tasks"]) <= limit):
        return reject("invalid")
    sources = set(x["inputs"])
    producer, needs = {}, {}
    for t in x["tasks"]:
        if (type(t) is not dict or set(t) != {"id","needs","gives"}
                or not name(t["id"]) or not names(t["needs"])
                or not name(t["gives"]) or t["id"] in needs):
            return reject("invalid")
        out = t["gives"]
        if out in sources or out in producer:
            return reject("ambiguous")
        producer[out] = t["id"]
        needs[t["id"]] = t["needs"]

    parents = {}
    for task in sorted(needs):
        required = set(needs[task]) - sources
        if not required.issubset(producer):
            return reject("missing")
        parents[task] = sorted(producer[k] for k in required)
    graph = TopologicalSorter(parents)
    try:
        graph.prepare()
    except CycleError:
        return reject("cycle")
    waves = []
    while graph.is_active():
        batch = sorted(graph.get_ready())
        waves.append(batch)
        graph.done(*batch)  # virtual completion for planning only
    return dict(status="planned", parents=parents, waves=waves)
```

### Tool and Integration Contracts

Define `resolve_signature(operation_id, catalog_version)` and `bind_input(scope, artifact, snapshot)` as read-only calls. Return a typed signature and an immutable reference respectively. Treat a timeout as unavailable. Reject schema mismatch before graph construction.

A deployment adapter can translate a reviewed graph into a workflow definition. On AWS, Amazon States Language provides a representation for Step Functions workflows. Keep conversion separate from derivation, test generated transitions and use a constrained execution role. No cloud resources are created by this lab.

### Production Controls

Resolve all inputs within a single authorized namespace. Enforce a bounded catalog lookup time, artifact count, edge count and graph size. Cache compiled graphs by catalog, scope, inputs and goal digest. Recheck permissions and freshness on every use.

Log rejection class, task count, edge count, maximum wave width and critical path estimate. Keep physical dataset locations out of unrestricted logs. If an upstream job fails, withhold its receipt and block descendants. Permit retries only under the execution service's idempotency and deadline rules.

### Testing and Evaluation

Enumerate all 24 orderings of the same four task records. Only two supplied sequences are directly executable because clean and rates can trade places while join and check must follow. All 24 compiled outputs satisfy an independent simulator that maintains an available artifact set. This measures order invariance on one graph.

**Thirty-minute engineering assessment.** Run the permutation suite, remove fx and introduce a second producer for orders. Then remove the check task entirely. The remaining graph can compile even though it fails the business goal. Add a goal check at admission and retain that example as a regression.

Require zero partial plans on cycles, a direct supplier for every nonexternal input and identical prerequisite maps across input orderings. In staging inject a successful job with the wrong snapshot ID and verify that no consumer starts. Compare elapsed time with a correctly ordered serial workflow.

### Quick Start

Use Python 3.11 or later from a clean extraction.

```sh
cd patterns/pln-004-dependency-aware-planning
python3 -m src.demo
sh scripts/check.sh
```

The first case yields clean and rates together, then join, then check. The evaluator reports two valid supplied orders and 24 valid compiled orders. Lower the task limit to three in a copy to see the admission failure.

## 7. Trade-offs & Consequences

A safe partial order gives an executor choices. Realizing the time saving requires capacity and safe concurrency.

### Advantages

Catalog owners can change the ordering of submitted records without changing the resulting plan. Reviewers can trace consumers to their inputs. A missing artifact becomes a bounded planning failure before a job consumes compute.

### Disadvantages

Incomplete declarations create false independence. Maintaining artifact versions can cost more than the planning algorithm. Engineers must handle shared resources and side effects separately from data dependencies.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Hidden read | Undeclared table | Unexpected old data | Wrong total | Compare observed reads to catalog | Restrict adapter inputs | Correct signature and rerun |
| Ambiguous supplier | Duplicate output | Conflicting versions | Unstable report | Index collision | Unique identities | Select authoritative producer |
| Circular need | Mutual requirements | No legal order | Missed refresh | Cycle check | Explicit seed contract | Recompile |
| Early join | Virtual success reused | Missing partition | Partial report | Verify receipts | Separate plan and run state | Quarantine report |

### Cost and Performance Implications

Assume clean takes four minutes, rates two, join three and check one. Serial execution takes ten minutes. With two available slots the longer preparation takes four minutes, giving eight minutes overall before scheduling overhead. If both readers compete for a single constrained connection, the overlap can disappear.

Indexing and graph traversal use storage proportional to tasks plus declared dependencies. Sorting adds overhead for stable output. No inference charge arises from the compiler. Include catalog lookups, worker time and reruns when comparing cost per verified report. Parallelism can shorten elapsed time while leaving total worker minutes unchanged.

### Security and Governance Implications

A dependency is a request for data access. Require authorization for every source and destination. Prevent one tenant's output from satisfying another tenant's input by name collision. Bind report publication to a separate release decision where required.

### Production Readiness Checklist

- [ ] Reconcile observed reads with declared inputs.
- [ ] Reject duplicate producers, cycles and absent sources.
- [ ] Validate goal coverage independently of acyclicity.
- [ ] Bind receipts to the intended date and schema.
- [ ] Test failure of one parallel branch.
- [ ] Retain the serial workflow as a safe fallback.

### Architectural Verdict

Use the compiler when operation selection varies and artifact contracts are dependable. Keep the fixed workflow for stable reports. In either case validate the snapshot at consumption time.

## 8. Related Patterns

Distinguish construction of the graph from running it and recovering after change.

### Complementary Patterns

[PLN-006 · Chapter 033](./033-pln-006-plan-validation.md) checks feasibility and business scope. [EXE-002 · Chapter 080](./080-exe-002-dag-execution.md) manages real readiness and completion during execution.

### Alternative Patterns

[PLN-001 · Chapter 028](./028-pln-001-plan-and-execute.md) can emit a serial plan when overlap provides little value. [PLN-002 · Chapter 029](./029-pln-002-hierarchical-planning.md) groups work by obligation when the immediate concern is coverage.

### Conflicting Patterns

Unconditional [EXE-008 · Chapter 086](./086-exe-008-fan-out-and-fan-in.md) fan-out can violate derived prerequisites. Restrict it to tasks that are eligible and can safely share resources.

### Pattern Variants

A forward compiler starts with selected operations. A backward planner starts at the goal and recursively locates producers. Multiple valid producers require a selection policy before the simple compiler applies.

### Pattern Composition Example

A regional report planner selects approved operations, derives their edges and validates the intended output. The executor checks both preparation receipts. If a source is withdrawn, [PLN-003 · Chapter 030](./030-pln-003-dynamic-replanning.md) follows descendants to identify the report and intermediate results requiring replacement.

### Further Reading

- Python Software Foundation, [graphlib](https://docs.python.org/3/library/graphlib.html), documents prerequisite mappings, cycle detection and the ready and done protocol used in the example.
- AWS, [Using Amazon States Language to define Step Functions workflows](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html), describes a possible execution representation. The artifact resolver and graph compiler remain application logic.

[Open the companion project](../../patterns/pln-004-dependency-aware-planning/README.md)

---

[← Previous](030-pln-003-dynamic-replanning.md) · [Contents](../../README.md) · [Next →](032-pln-005-rolling-horizon-planning.md)
