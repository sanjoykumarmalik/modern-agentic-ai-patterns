---
id: appendix-a-complete-pattern-quick-reference
title: "Appendix A · Complete Pattern Quick Reference"
sidebar_label: "A · Complete Pattern Quick Reference"
sidebar_position: 173
---

# Appendix A · Complete Pattern Quick Reference

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Find the smallest useful change

Start with the observation that would change the next action. Locate the family below, then use the last column to check whether the neighboring mechanism better explains the failure. Each linked chapter supplies the implementation and its source notes. The 133 entries follow Chapters 012–144. The family codes stay stable when an implementation changes.

**At the service desk.** A return is one day outside the window. If both dates are authoritative, ARC-006 can select the exception route. If the customer disputes the delivery event, HUM-004 gives someone responsibility for resolving it. Adding KNO-001 can surface the applicable provision. Retrieval alone leaves ownership of the dispute unresolved.

**At the integration desk.** A booking request times out. REL-002 tells the caller when to stop waiting. TOL-007 addresses a different fact, whether repeating the same intent can create another booking. Before enabling REL-001, look up the original receipt and prove the provider recognizes that intent across attempts. Leave an unresolved write pending.

## How to use the reference in a design review

1. Circle one responsibility. Name the component that currently owns it.
2. Demonstrate one failure on the simplest existing path. Record the expected external state.
3. Select a second pattern only if the first leaves a distinct failure uncovered. Test the handoff with a missing or stale observation.
4. Record the owner, operating limit and evidence required to remove the added component.

The boundary column identifies an alternative or a complement. It does not establish a prerequisite. Maturity and effort depend on the implementation and are deliberately excluded from this first pass.

## Foundational Agent Architecture

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [ARC-001 · Single Agent](012-arc-001-single-agent.md) | Give one controller ownership of tool choice and completion. | MAC-001 splits work |
| [ARC-002 · Autonomous Agent Loop](013-arc-002-autonomous-agent-loop.md) | Reassess the next action after each observation until a stop rule fires. | REA-001 interleaves explicit action proposals with observations |
| [ARC-003 · Workflow with Agent Steps](014-arc-003-workflow-with-agent-steps.md) | Fix the process transitions and delegate only designated steps. | EXE-001 specifies legal transitions |
| [ARC-004 · Reactive Agent](015-arc-004-reactive-agent.md) | Choose a local response from the current signal without maintaining a plan. | EXE-003 transports events |
| [ARC-005 · Goal-Driven Agent](016-arc-005-goal-driven-agent.md) | Test candidate actions against an explicit desired end state. | PLN-001 materializes a plan |
| [ARC-006 · Deterministic Fast Path](017-arc-006-deterministic-fast-path.md) | Resolve known cases in rules and divert ambiguous cases to an agent. | ARC-003 fixes the entire sequence |
| [ARC-007 · Bounded Autonomy](018-arc-007-bounded-autonomy.md) | Constrain the permitted action space by scope and consequence. | REL-007 meters resource use |


## Reasoning and Deliberation

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [REA-001 · ReAct](019-rea-001-react.md) | Alternate a proposed action with external evidence to update the next choice. | ARC-002 defines the enclosing loop |
| [REA-002 · Reflection](020-rea-002-reflection.md) | Retain a critique of a failed attempt to guide the next trial. | REA-004 revises the current artifact |
| [REA-003 · Self-Consistency](021-rea-003-self-consistency.md) | Aggregate independent samples by normalized final answer. | MAC-008 combines distinct agents |
| [REA-004 · Self-Refinement](022-rea-004-self-refinement.md) | Have the generator critique and revise its own draft within a fixed budget. | EVA-001 separates evaluation |
| [REA-005 · Tree of Thoughts](023-rea-005-tree-of-thoughts.md) | Explore alternative partial solutions and prune weak branches. | REA-006 also merges branches |
| [REA-006 · Graph of Thoughts](024-rea-006-graph-of-thoughts.md) | Merge and transform intermediate candidates through a graph of operations. | EXE-002 schedules dependencies |
| [REA-007 · Least-to-Most Reasoning](025-rea-007-least-to-most-reasoning.md) | Solve simpler subproblems first and reuse their results in harder ones. | PLN-002 expands a task hierarchy |
| [REA-008 · Generate and Verify](026-rea-008-generate-and-verify.md) | Accept a candidate only after it passes an independent check. | EVA-001 returns feedback for revision |
| [REA-009 · Adaptive Reasoning](027-rea-009-adaptive-reasoning.md) | Spend additional inference effort only on unresolved decisions. | FIN-002 switches models |


## Planning and Task Decomposition

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [PLN-001 · Plan-and-Execute](028-pln-001-plan-and-execute.md) | Produce a reviewable action sequence before dispatching work. | ARC-005 can operate without a stored plan |
| [PLN-002 · Hierarchical Planning](029-pln-002-hierarchical-planning.md) | Refine abstract objectives into executable tasks at successive levels. | MAC-003 distributes authority |
| [PLN-003 · Dynamic Replanning](030-pln-003-dynamic-replanning.md) | Invalidate affected steps and replace them when assumptions change. | PLN-005 refreshes at a planned boundary |
| [PLN-004 · Dependency-Aware Planning](031-pln-004-dependency-aware-planning.md) | Derive prerequisite edges from required inputs and produced outputs. | EXE-002 runs the graph |
| [PLN-005 · Rolling-Horizon Planning](032-pln-005-rolling-horizon-planning.md) | Commit only near-term steps and revisit distant choices at each horizon. | PLN-003 reacts to invalidation |
| [PLN-006 · Plan Validation](033-pln-006-plan-validation.md) | Reject an infeasible or disallowed plan before admitting its first step. | SEC-001 rechecks actual calls |


## Prompt and Context Engineering

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [CTX-001 · Prompt Chaining](034-ctx-001-prompt-chaining.md) | Pass a checked intermediate artifact between fixed model stages. | MAC-004 transfers case ownership |
| [CTX-002 · Prompt Routing](035-ctx-002-prompt-routing.md) | Dispatch a task to the instruction set suited to its class. | FIN-001 chooses the model |
| [CTX-003 · Dynamic Prompt Assembly](036-ctx-003-dynamic-prompt-assembly.md) | Bind versioned instructions to validated runtime fields. | CTX-004 selects evidence |
| [CTX-004 · Context Selection](037-ctx-004-context-selection.md) | Rank eligible material for relevance to the current decision. | KNO-001 retrieves external evidence |
| [CTX-005 · Context Compression](038-ctx-005-context-compression.md) | Replace verbose history with a compact representation preserving key facts. | CTX-006 preserves full payload externally |
| [CTX-006 · Context Offloading](039-ctx-006-context-offloading.md) | Keep large artifacts outside the prompt and pass scoped handles. | MEM-002 preserves reusable experiences |
| [CTX-007 · Context Isolation](040-ctx-007-context-isolation.md) | Give each subtask a separate working context and export only agreed results. | SEC-006 enforces tenant boundaries |
| [CTX-008 · Progressive Context Disclosure](041-ctx-008-progressive-context-disclosure.md) | Expose an outline first and fetch detail on demand. | CTX-004 selects upfront |
| [CTX-009 · Context Budgeting](042-ctx-009-context-budgeting.md) | Reserve input capacity by content class and protect response headroom. | REL-007 caps the whole run |
| [CTX-010 · Structured Output Enforcement](043-ctx-010-structured-output-enforcement.md) | Constrain and validate generated records against a typed contract. | EVA-003 checks business invariants |


## Tool Use and Enterprise Integration

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [TOL-001 · Typed Tool Invocation](044-tol-001-typed-tool-invocation.md) | Translate an action proposal into checked arguments for a named operation. | CTX-010 covers generic output |
| [TOL-002 · Dynamic Tool Selection](045-tol-002-dynamic-tool-selection.md) | Shortlist suitable permitted tools before requesting a call. | TOL-003 describes available operations |
| [TOL-003 · Tool Registry and Discovery](046-tol-003-tool-registry-and-discovery.md) | Publish versioned capabilities for runtime lookup. | PLT-002 registers agents |
| [TOL-004 · Tool Adapter](047-tol-004-tool-adapter.md) | Translate a stable domain contract to provider-specific interfaces. | TOL-005 mediates execution |
| [TOL-005 · Tool Execution Gateway](048-tol-005-tool-execution-gateway.md) | Route calls through a common enforcement and dispatch boundary. | PLT-001 admits agent runs |
| [TOL-006 · Tool Result Validation](049-tol-006-tool-result-validation.md) | Check returned data for schema, scope and freshness before reuse. | EVA-003 checks domain rules |
| [TOL-007 · Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) | Bind a business intent key to its payload and prior result. | REL-001 controls retry timing |
| [TOL-008 · Sandboxed Tool Execution](051-tol-008-sandboxed-tool-execution.md) | Run generated operations inside a disposable restricted environment. | SEC-003 limits granted credentials |


## Memory and State Management

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [MEM-001 · Session Memory](052-mem-001-session-memory.md) | Retain conversational facts only within a scoped session. | CTX-007 separates tasks |
| [MEM-002 · Episodic Memory](053-mem-002-episodic-memory.md) | Recall prior events with their circumstances and outcomes. | MEM-003 stores facts |
| [MEM-003 · Semantic Memory](054-mem-003-semantic-memory.md) | Maintain sourced facts independent of individual exchanges. | KNO-001 queries a corpus |
| [MEM-004 · Procedural Memory](055-mem-004-procedural-memory.md) | Retrieve approved task methods as reusable instructions. | CTX-003 assembles the prompt |
| [MEM-005 · Shared Working State](056-mem-005-shared-working-state.md) | Coordinate concurrent updates through versioned common records. | MAC-006 schedules by contributions |
| [MEM-006 · Memory Consolidation](057-mem-006-memory-consolidation.md) | Reconcile repeated observations into curated durable records. | MEM-003 is the resulting fact store |
| [MEM-007 · Memory Expiration](058-mem-007-memory-expiration.md) | Retire records and derived copies according to explicit lifecycle rules. | CTX-009 evicts for space |
| [MEM-008 · State Checkpointing](059-mem-008-state-checkpointing.md) | Persist a consistent execution snapshot at a recovery boundary. | EXE-005 governs replay semantics |


## Knowledge Retrieval and Grounding

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [KNO-001 · Retrieval-Augmented Generation](060-kno-001-retrieval-augmented-generation.md) | Condition generation on passages fetched for the request. | KNO-002 revisits search decisions |
| [KNO-002 · Agentic Retrieval](061-kno-002-agentic-retrieval.md) | Let the controller inspect evidence and choose subsequent searches. | KNO-006 links facts across hops |
| [KNO-003 · Corrective Retrieval](062-kno-003-corrective-retrieval.md) | Grade retrieved evidence and trigger a repair route when inadequate. | KNO-004 uses learned critique signals |
| [KNO-004 · Self-RAG](063-kno-004-self-rag.md) | Use trained reflection tokens to decide retrieval and assess generation. | KNO-003 uses an external repair stage |
| [KNO-005 · GraphRAG](064-kno-005-graphrag.md) | Build entity communities and aggregate their summaries to answer global questions. | KNO-006 follows a specific chain |
| [KNO-006 · Multi-Hop Retrieval](065-kno-006-multi-hop-retrieval.md) | Use one retrieved fact as the key for a subsequent lookup. | KNO-009 splits questions upfront |
| [KNO-007 · Federated Retrieval](066-kno-007-federated-retrieval.md) | Query independently governed sources and merge permitted results. | KNO-011 chooses destinations |
| [KNO-008 · Hybrid Retrieval](067-kno-008-hybrid-retrieval.md) | Fuse lexical and vector rankings for the same information need. | KNO-007 spans separate authorities |
| [KNO-009 · Query Decomposition](068-kno-009-query-decomposition.md) | Break a compound question into separately retrievable evidence needs. | PLN-002 builds executable tasks |
| [KNO-010 · Citation Verification](069-kno-010-citation-verification.md) | Check each claim against the passage it cites and flag unsupported text. | EVA-002 scores broader quality |
| [KNO-011 · Knowledge Source Routing](070-kno-011-knowledge-source-routing.md) | Choose an authoritative collection by question type and scope. | KNO-007 queries several sources |


## Multi-Agent Collaboration

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [MAC-001 · Orchestrator-Worker](071-mac-001-orchestrator-worker.md) | Create request-specific assignments and synthesize returned results. | EXE-008 distributes a predetermined set |
| [MAC-002 · Supervisor Agent](072-mac-002-supervisor-agent.md) | Inspect ongoing work and intervene or redirect specialists. | MAC-001 emphasizes decomposition |
| [MAC-003 · Hierarchical Agent Teams](073-mac-003-hierarchical-agent-teams.md) | Delegate control through nested teams with local decision rights. | PLN-002 structures tasks |
| [MAC-004 · Agent Handoff](074-mac-004-agent-handoff.md) | Transfer active ownership with a bounded case record. | MAC-005 retains caller ownership |
| [MAC-005 · Agent Delegation](075-mac-005-agent-delegation.md) | Lend a specialist a scoped task while retaining responsibility. | MAC-004 transfers responsibility |
| [MAC-006 · Blackboard](076-mac-006-blackboard.md) | Allow independent specialists to react to gaps in a shared solution. | MEM-005 only coordinates writes |
| [MAC-007 · Multi-Agent Debate](077-mac-007-multi-agent-debate.md) | Exchange counterarguments before an adjudicated choice. | MAC-008 aggregates independent votes |
| [MAC-008 · Agent Voting](078-mac-008-agent-voting.md) | Apply a voting rule and abstention threshold to independent decisions. | REA-003 samples one generator |


## Workflow and Execution Control

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [EXE-001 · State Machine](079-exe-001-state-machine.md) | Enforce legal transitions and explicit terminal states. | ARC-003 places model steps |
| [EXE-002 · DAG Execution](080-exe-002-dag-execution.md) | Dispatch ready nodes after their prerequisites succeed. | PLN-004 constructs dependencies |
| [EXE-003 · Event-Driven Execution](081-exe-003-event-driven-execution.md) | Start or advance work from a correlated event. | EXE-004 decouples caller waiting |
| [EXE-004 · Asynchronous Job](082-exe-004-asynchronous-job.md) | Return a job handle while workers process queued work. | EXE-005 provides restart guarantees |
| [EXE-005 · Durable Execution](083-exe-005-durable-execution.md) | Record progress so interrupted work can resume without blindly repeating effects. | MEM-008 defines snapshots |
| [EXE-006 · Interrupt and Resume](084-exe-006-interrupt-and-resume.md) | Suspend work at an explicit wait and validate the resumption signal. | HUM-003 decides approval |
| [EXE-007 · Saga and Compensation](085-exe-007-saga-and-compensation.md) | Coordinate local commits and define recovery for completed steps. | TOL-007 deduplicates one operation |
| [EXE-008 · Fan-Out and Fan-In](086-exe-008-fan-out-and-fan-in.md) | Dispatch independent work and join under a completeness rule. | MAC-001 decides the work dynamically |
| [EXE-009 · Map-Reduce](087-exe-009-map-reduce.md) | Partition a large input and reduce partial outputs into a final result. | EXE-008 can join without reduction |


## Human-Agent Collaboration

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [HUM-001 · Human-in-the-Loop](088-hum-001-human-in-the-loop.md) | Require human input to complete a decision that lacks machine-readable evidence. | HUM-003 requests consent for an exact action |
| [HUM-002 · Human-on-the-Loop](089-hum-002-human-on-the-loop.md) | Expose live activity with a practical intervention window. | SEC-009 stops an entire scope |
| [HUM-003 · Approval Gate](090-hum-003-approval-gate.md) | Bind expiring consent to the exact proposed operation before commit. | HUM-006 separates roles |
| [HUM-004 · Human Escalation](091-hum-004-human-escalation.md) | Route unresolved cases with evidence to a responsible queue. | HUM-001 may resume inline |
| [HUM-005 · Progressive Autonomy](092-hum-005-progressive-autonomy.md) | Expand permitted actions only after evidence meets release thresholds. | OPS-008 changes traffic exposure |
| [HUM-006 · Maker-Checker](093-hum-006-maker-checker.md) | Require an independent reviewer distinct from the proposer. | HUM-003 need not separate identities |


## Verification, Evaluation and Quality

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [EVA-001 · Evaluator-Optimizer](094-eva-001-evaluator-optimizer.md) | Feed criterion-specific feedback to a generator until a threshold or limit is reached. | REA-004 uses self-feedback |
| [EVA-002 · LLM-as-a-Judge](095-eva-002-llm-as-a-judge.md) | Apply a calibrated model rubric to outputs requiring interpretation. | EVA-003 applies exact checks |
| [EVA-003 · Deterministic Validation](096-eva-003-deterministic-validation.md) | Reject candidates violating explicit domain invariants. | CTX-010 validates shape |
| [EVA-004 · Confidence-Based Routing](097-eva-004-confidence-based-routing.md) | Use calibrated error estimates to choose acceptance or further review. | FIN-001 selects a model |
| [EVA-005 · Cross-Model Verification](098-eva-005-cross-model-verification.md) | Use a separate model to challenge a proposed answer and surface disagreement. | MAC-008 uses a group vote |
| [EVA-006 · Execution-Based Verification](099-eva-006-execution-based-verification.md) | Run a candidate against controlled fixtures and inspect outcomes. | TOL-008 supplies containment |
| [EVA-007 · Continuous Evaluation](100-eva-007-continuous-evaluation.md) | Sample live outputs and assess them against a stable rubric. | EVA-008 compares candidate releases |
| [EVA-008 · Regression Evaluation](101-eva-008-regression-evaluation.md) | Replay fixed cases against candidate and baseline under a release rule. | OPS-007 mirrors live inputs |
| [EVA-009 · Outcome-Based Evaluation](102-eva-009-outcome-based-evaluation.md) | Join run records to confirmed business events before counting success. | FIN-008 attaches spend |


## Reliability and Resilience

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [REL-001 · Bounded Retry](103-rel-001-bounded-retry.md) | Retry transient faults with capped attempts, backoff and jitter. | TOL-007 protects repeated writes |
| [REL-002 · Deadline Propagation](104-rel-002-deadline-propagation.md) | Pass remaining time to downstream calls and cancel stale work. | REL-007 meters more resources |
| [REL-003 · Circuit Breaker](105-rel-003-circuit-breaker.md) | Stop repeated calls to a failing dependency until a probe succeeds. | REL-001 treats individual failures |
| [REL-004 · Graceful Degradation](106-rel-004-graceful-degradation.md) | Return an explicitly limited safe service when full completion is unavailable. | REL-005 substitutes a dependency |
| [REL-005 · Dependency Fallback](107-rel-005-dependency-fallback.md) | Switch to a compatible authorized backup after failure. | FIN-002 escalates for quality |
| [REL-006 · Loop Detection](108-rel-006-loop-detection.md) | Detect repeated action and state combinations without meaningful progress. | REL-007 imposes hard ceilings |
| [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Reserve and debit finite step, token, time and spend allowances before dispatch. | CTX-009 partitions one prompt |
| [REL-008 · Dead-Letter Queue](110-rel-008-dead-letter-queue.md) | Quarantine exhausted messages for diagnosis and controlled redrive. | REL-001 handles transient errors |
| [REL-009 · Bulkhead](111-rel-009-bulkhead.md) | Partition capacity so a failing workload cannot exhaust all workers. | SEC-006 protects data boundaries |
| [REL-010 · Backpressure](112-rel-010-backpressure.md) | Signal producers to slow or defer work as downstream capacity falls. | REL-009 partitions resources |


## Security, Safety and Governance

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [SEC-001 · Policy-Enforced Execution](113-sec-001-policy-enforced-execution.md) | Evaluate the precise action and current context at the enforcement point. | PLN-006 checks planned steps |
| [SEC-002 · Identity Propagation](114-sec-002-identity-propagation.md) | Carry verified user and actor identities across service boundaries. | SEC-003 scopes authority |
| [SEC-003 · Delegated Authorization](115-sec-003-delegated-authorization.md) | Issue narrowly scoped authority to act for a principal. | SEC-002 carries identity |
| [SEC-004 · Untrusted Content Isolation](116-sec-004-untrusted-content-isolation.md) | Separate external instructions from control inputs and constrain consequential sinks. | CTX-007 limits context sharing |
| [SEC-005 · Input and Output Guardrails](117-sec-005-input-and-output-guardrails.md) | Check content at ingress and egress with explicit block or review outcomes. | SEC-001 controls operations |
| [SEC-006 · Tenant Isolation](118-sec-006-tenant-isolation.md) | Scope storage, retrieval and execution to an independently verified tenant. | REL-009 protects capacity |
| [SEC-007 · Sensitive Data Redaction](119-sec-007-sensitive-data-redaction.md) | Remove or tokenize restricted values before crossing a boundary. | SEC-005 decides content disposition |
| [SEC-008 · Immutable Audit Trail](120-sec-008-immutable-audit-trail.md) | Retain protected action evidence under a defined retention policy. | OPS-001 traces performance |
| [SEC-009 · Emergency Stop](121-sec-009-emergency-stop.md) | Revoke admission and fence pending actions within a specified scope. | REL-003 trips on dependency health |


## Model Routing, Performance and AI FinOps

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [FIN-001 · Model Routing](122-fin-001-model-routing.md) | Select an eligible model before inference using task and service constraints. | FIN-002 evaluates prior output |
| [FIN-002 · Model Cascading](123-fin-002-model-cascading.md) | Escalate a failed quality check to a more capable eligible model. | REL-005 reacts to outages |
| [FIN-003 · Semantic Caching](124-fin-003-semantic-caching.md) | Reuse an eligible prior answer when meaning, permissions and freshness match. | FIN-004 reuses computation |
| [FIN-004 · Prompt Caching](125-fin-004-prompt-caching.md) | Reuse supported processing of a stable prefix across distinct requests. | FIN-003 reuses answers |
| [FIN-005 · Cost-Aware Planning](126-fin-005-cost-aware-planning.md) | Compare feasible plans by expected total spend before committing. | REL-007 enforces limits |
| [FIN-006 · Latency-Aware Scheduling](127-fin-006-latency-aware-scheduling.md) | Schedule or omit optional work according to remaining time and critical path. | REL-002 propagates deadlines |
| [FIN-007 · Request Batching](128-fin-007-request-batching.md) | Group compatible independent requests within a waiting limit. | EXE-009 aggregates related outputs |
| [FIN-008 · Cost per Successful Outcome](129-fin-008-cost-per-successful-outcome.md) | Compare policies using total attributable cost divided by verified successes. | OPS-005 collects spend |


## Observability and Production Operations

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [OPS-001 · Distributed Agent Tracing](130-ops-001-distributed-agent-tracing.md) | Correlate model, tool and worker spans within a run. | SEC-008 preserves evidence |
| [OPS-002 · Trajectory Monitoring](131-ops-002-trajectory-monitoring.md) | Compare observed action sequences with expected paths and bounds. | REL-006 stops one run |
| [OPS-003 · Tool Call Observability](132-ops-003-tool-call-observability.md) | Record sanitized call outcomes, retries and dependency timings. | OPS-001 links spans |
| [OPS-004 · Context Provenance Tracking](133-ops-004-context-provenance-tracking.md) | Record source versions and selection decisions without copying sensitive text. | KNO-010 checks claim support |
| [OPS-005 · Cost Attribution](134-ops-005-cost-attribution.md) | Allocate model and shared execution charges to workload owners. | FIN-008 measures efficiency |
| [OPS-006 · Production Feedback Loop](135-ops-006-production-feedback-loop.md) | Convert reviewed field failures into versioned regression cases. | EVA-007 samples production |
| [OPS-007 · Shadow Deployment](136-ops-007-shadow-deployment.md) | Mirror permitted inputs to a side-effect-free candidate. | OPS-008 serves real traffic |
| [OPS-008 · Canary Deployment](137-ops-008-canary-deployment.md) | Expose a small cohort and expand only while release criteria hold. | HUM-005 changes authority |


## Enterprise Agent Platform Architecture

| Pattern and chapter | Responsibility | Boundary to check |
| --- | --- | --- |
| [PLT-001 · Enterprise Agent Gateway](138-plt-001-enterprise-agent-gateway.md) | Admit and route run requests through a shared policy boundary. | TOL-005 mediates individual calls |
| [PLT-002 · Agent Registry](139-plt-002-agent-registry.md) | Publish owned versioned agent contracts with deployment status. | TOL-003 lists operations |
| [PLT-003 · Agent Factory](140-plt-003-agent-factory.md) | Generate deployable agent projects from tested templates and controls. | PLT-002 records deployed versions |
| [PLT-004 · Enterprise Context Layer](141-plt-004-enterprise-context-layer.md) | Provide permission-aware context assembly through shared interfaces. | KNO-007 combines search results |
| [PLT-005 · Control Plane and Data Plane Separation](142-plt-005-control-plane-and-data-plane-separation.md) | Distribute versioned operating policy independently of request processing. | PLT-006 governs promotion |
| [PLT-006 · Agent Lifecycle Management](143-plt-006-agent-lifecycle-management.md) | Promote, pin and retire complete agent versions with rollback rules. | OPS-008 stages exposure |
| [PLT-007 · Federated Agent Architecture](144-plt-007-federated-agent-architecture.md) | Allow domain-owned agents to cooperate under shared contracts and local policy. | MAC-003 assumes nested authority |


## Decision slip

| Field | Worked entry | Your case |
| --- | --- | --- |
| Evidence | One intent, two provider receipts | … |
| Smallest repair | Store and reconcile the intent across retries under TOL-007 | … |
| Separate concern | REL-001 sets the retry limit after reconciliation | … |
| Test | Lose the reply after commit and submit the same key again | … |
| Acceptance | One booking, same receipt, no duplicate charge | … |
| Owner and stop rule | Booking owner suspends writes if reconciliation fails | … |

---

[← Previous](172-operating-a-multi-agent-enterprise-platform.md) · [Contents](../../README.md) · [Next →](appendix-b-problem-to-pattern-index.md)
