---
id: appendix-d-pattern-comparison-matrix
title: "Appendix D · Pattern Comparison Matrix"
sidebar_label: "D · Pattern Comparison Matrix"
sidebar_position: 176
---

# Appendix D · Pattern Comparison Matrix

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Compare one decision at a time

Hold the workload, evidence snapshot, grants, deadline and outcome definition constant. Run the incumbent first. Exclude any design that violates a hard constraint. Compare the surviving designs on paired outcomes, then on the cost and delay of obtaining those outcomes. A row can identify two responsibilities that coexist. It need not force an exclusive choice.

### Discriminating experiments

| Pair | Change exactly one condition | What the result tells you |
| --- | --- | --- |
| ARC-003 and ARC-006 | Replace an ambiguous ticket with a complete structured one | If all model steps can disappear for that case, measure the value of a fast path |
| REA-003 and MAC-008 | Give each voter identical incorrect source data | Agreement can persist under shared error. Record correctness against independent truth |
| PLN-003 and PLN-005 | Withdraw stock before the planning horizon expires | If continuing would oversell, invalidate immediately even when periodic planning remains useful |
| CTX-005 and CTX-006 | Require the original wording of an omitted exception | If exact reconstruction matters, retain an authorized original and verify its digest on fetch |
| KNO-008 and KNO-007 | Keep the same search algorithms and add a separately governed corpus | Source-specific permissions and partial failures introduce federation concerns |
| MAC-004 and MAC-005 | Stop the caller after the recipient accepts | A transfer needs a new accountable owner. Delegation still needs someone to join the result |
| MEM-008 and EXE-005 | Stop after provider commit and before checkpoint | Recovery needs a record of the effect as well as the local state |
| HUM-003 and HUM-006 | Let the proposer approve their own action | A valid confirmation can still violate separation of duties |
| REL-005 and FIN-002 | Return a quick, valid but inadequate answer | A quality escalation can fire while dependency health stays green |
| FIN-003 and FIN-004 | Change the final question after an identical prefix | Shared prefix work may remain useful even when the old answer is invalid |
| OPS-007 and OPS-008 | Ask which response a customer received | A shadow produces comparison evidence. A canary changes live exposure |

### A paired result

Suppose 100 matched tickets produce 75 correct outcomes on both routes, 11 on the incumbent alone, 9 on the candidate alone and 5 on neither. The candidate resolves 84 and the incumbent 86. Reviewing only the nine wins hides eleven regressions. If spend is 42 and 51.60 currency units respectively, cost per correct outcome is 0.50 and 0.60. At a minimum of 85 correct outcomes, the cheaper candidate fails. Investigate the eleven losses by channel before changing the threshold.

## Neighbor matrix

Read across for the closest question to test next. The first and second task columns are examples of fit. The table is directional because the most useful comparison for the second pattern may be a third pattern. Follow the links for operating assumptions, failure modes and cost drivers.

## Foundational Agent Architecture

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [ARC-001 · Single Agent](012-arc-001-single-agent.md) | One desk resolves a ticket | [MAC-001 · Orchestrator-Worker](071-mac-001-orchestrator-worker.md) | Prepare a multidomain assessment |
| [ARC-002 · Autonomous Agent Loop](013-arc-002-autonomous-agent-loop.md) | Investigate an unfamiliar outage | [REA-001 · ReAct](019-rea-001-react.md) | Inspect records before selecting a diagnostic step |
| [ARC-003 · Workflow with Agent Steps](014-arc-003-workflow-with-agent-steps.md) | Classify mail inside a fixed intake process | [EXE-001 · State Machine](079-exe-001-state-machine.md) | Track a claims case |
| [ARC-004 · Reactive Agent](015-arc-004-reactive-agent.md) | Interpret incoming equipment alerts | [EXE-003 · Event-Driven Execution](081-exe-003-event-driven-execution.md) | Respond to stock changes |
| [ARC-005 · Goal-Driven Agent](016-arc-005-goal-driven-agent.md) | Recover an incomplete order | [PLN-001 · Plan-and-Execute](028-pln-001-plan-and-execute.md) | Prepare a migration checklist |
| [ARC-006 · Deterministic Fast Path](017-arc-006-deterministic-fast-path.md) | Standard versus exceptional returns | [ARC-003 · Workflow with Agent Steps](014-arc-003-workflow-with-agent-steps.md) | Classify mail inside a fixed intake process |
| [ARC-007 · Bounded Autonomy](018-arc-007-bounded-autonomy.md) | Permit drafts but restrict dispatch | [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Cap open-ended research |


## Reasoning and Deliberation

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [REA-001 · ReAct](019-rea-001-react.md) | Inspect records before selecting a diagnostic step | [ARC-002 · Autonomous Agent Loop](013-arc-002-autonomous-agent-loop.md) | Investigate an unfamiliar outage |
| [REA-002 · Reflection](020-rea-002-reflection.md) | Avoid repeating a failed repair | [REA-004 · Self-Refinement](022-rea-004-self-refinement.md) | Repair missing report fields |
| [REA-003 · Self-Consistency](021-rea-003-self-consistency.md) | Resolve ambiguous numerical extraction | [MAC-008 · Agent Voting](078-mac-008-agent-voting.md) | Combine specialist labels |
| [REA-004 · Self-Refinement](022-rea-004-self-refinement.md) | Repair missing report fields | [EVA-001 · Evaluator-Optimizer](094-eva-001-evaluator-optimizer.md) | Improve specification completeness |
| [REA-005 · Tree of Thoughts](023-rea-005-tree-of-thoughts.md) | Search feasible scheduling choices | [REA-006 · Graph of Thoughts](024-rea-006-graph-of-thoughts.md) | Combine compatible partial summaries |
| [REA-006 · Graph of Thoughts](024-rea-006-graph-of-thoughts.md) | Combine compatible partial summaries | [EXE-002 · DAG Execution](080-exe-002-dag-execution.md) | Run independent data checks |
| [REA-007 · Least-to-Most Reasoning](025-rea-007-least-to-most-reasoning.md) | Interpret nested business rules | [PLN-002 · Hierarchical Planning](029-pln-002-hierarchical-planning.md) | Break down a regional rollout |
| [REA-008 · Generate and Verify](026-rea-008-generate-and-verify.md) | Check proposed invoice totals | [EVA-001 · Evaluator-Optimizer](094-eva-001-evaluator-optimizer.md) | Improve specification completeness |
| [REA-009 · Adaptive Reasoning](027-rea-009-adaptive-reasoning.md) | Review conflicting classifications | [FIN-002 · Model Cascading](123-fin-002-model-cascading.md) | Reprocess ambiguous forms |


## Planning and Task Decomposition

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [PLN-001 · Plan-and-Execute](028-pln-001-plan-and-execute.md) | Prepare a migration checklist | [ARC-005 · Goal-Driven Agent](016-arc-005-goal-driven-agent.md) | Recover an incomplete order |
| [PLN-002 · Hierarchical Planning](029-pln-002-hierarchical-planning.md) | Break down a regional rollout | [MAC-003 · Hierarchical Agent Teams](073-mac-003-hierarchical-agent-teams.md) | Coordinate regional reviews |
| [PLN-003 · Dynamic Replanning](030-pln-003-dynamic-replanning.md) | Supplier withdraws stock | [PLN-005 · Rolling-Horizon Planning](032-pln-005-rolling-horizon-planning.md) | Plan shifting delivery slots |
| [PLN-004 · Dependency-Aware Planning](031-pln-004-dependency-aware-planning.md) | Build a dataset refresh plan | [EXE-002 · DAG Execution](080-exe-002-dag-execution.md) | Run independent data checks |
| [PLN-005 · Rolling-Horizon Planning](032-pln-005-rolling-horizon-planning.md) | Plan shifting delivery slots | [PLN-003 · Dynamic Replanning](030-pln-003-dynamic-replanning.md) | Supplier withdraws stock |
| [PLN-006 · Plan Validation](033-pln-006-plan-validation.md) | Check prerequisites for a service change | [SEC-001 · Policy-Enforced Execution](113-sec-001-policy-enforced-execution.md) | Block an out-of-scope update |


## Prompt and Context Engineering

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [CTX-001 · Prompt Chaining](034-ctx-001-prompt-chaining.md) | Extract terms then draft a summary | [MAC-004 · Agent Handoff](074-mac-004-agent-handoff.md) | Move a support case to billing |
| [CTX-002 · Prompt Routing](035-ctx-002-prompt-routing.md) | Select a complaint template | [FIN-001 · Model Routing](122-fin-001-model-routing.md) | Assign simple labeling to a smaller model |
| [CTX-003 · Dynamic Prompt Assembly](036-ctx-003-dynamic-prompt-assembly.md) | Assemble a locale-specific response | [CTX-004 · Context Selection](037-ctx-004-context-selection.md) | Choose ticket history excerpts |
| [CTX-004 · Context Selection](037-ctx-004-context-selection.md) | Choose ticket history excerpts | [KNO-001 · Retrieval-Augmented Generation](060-kno-001-retrieval-augmented-generation.md) | Answer product policy questions |
| [CTX-005 · Context Compression](038-ctx-005-context-compression.md) | Shorten a long service transcript | [CTX-006 · Context Offloading](039-ctx-006-context-offloading.md) | Inspect a large build log |
| [CTX-006 · Context Offloading](039-ctx-006-context-offloading.md) | Inspect a large build log | [MEM-002 · Episodic Memory](053-mem-002-episodic-memory.md) | Reuse a previous resolution path |
| [CTX-007 · Context Isolation](040-ctx-007-context-isolation.md) | Separate independent document reviews | [SEC-006 · Tenant Isolation](118-sec-006-tenant-isolation.md) | Prevent cross-customer recall |
| [CTX-008 · Progressive Context Disclosure](041-ctx-008-progressive-context-disclosure.md) | Navigate a policy manual | [CTX-004 · Context Selection](037-ctx-004-context-selection.md) | Choose ticket history excerpts |
| [CTX-009 · Context Budgeting](042-ctx-009-context-budgeting.md) | Prevent a long attachment displacing instructions | [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Cap open-ended research |
| [CTX-010 · Structured Output Enforcement](043-ctx-010-structured-output-enforcement.md) | Emit a machine-readable ticket | [EVA-003 · Deterministic Validation](096-eva-003-deterministic-validation.md) | Reconcile invoice line sums |


## Tool Use and Enterprise Integration

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [TOL-001 · Typed Tool Invocation](044-tol-001-typed-tool-invocation.md) | Look up order status | [CTX-010 · Structured Output Enforcement](043-ctx-010-structured-output-enforcement.md) | Emit a machine-readable ticket |
| [TOL-002 · Dynamic Tool Selection](045-tol-002-dynamic-tool-selection.md) | Navigate hundreds of connectors | [TOL-003 · Tool Registry and Discovery](046-tol-003-tool-registry-and-discovery.md) | Discover newly onboarded operations |
| [TOL-003 · Tool Registry and Discovery](046-tol-003-tool-registry-and-discovery.md) | Discover newly onboarded operations | [PLT-002 · Agent Registry](139-plt-002-agent-registry.md) | Find an approved specialist |
| [TOL-004 · Tool Adapter](047-tol-004-tool-adapter.md) | Support two CRM systems | [TOL-005 · Tool Execution Gateway](048-tol-005-tool-execution-gateway.md) | Control access to write APIs |
| [TOL-005 · Tool Execution Gateway](048-tol-005-tool-execution-gateway.md) | Control access to write APIs | [PLT-001 · Enterprise Agent Gateway](138-plt-001-enterprise-agent-gateway.md) | Unify access to internal agents |
| [TOL-006 · Tool Result Validation](049-tol-006-tool-result-validation.md) | Reject a mismatched account response | [EVA-003 · Deterministic Validation](096-eva-003-deterministic-validation.md) | Reconcile invoice line sums |
| [TOL-007 · Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) | Retry a booking after a lost reply | [REL-001 · Bounded Retry](103-rel-001-bounded-retry.md) | Recover a throttled lookup |
| [TOL-008 · Sandboxed Tool Execution](051-tol-008-sandboxed-tool-execution.md) | Run a proposed data transformation | [SEC-003 · Delegated Authorization](115-sec-003-delegated-authorization.md) | Grant temporary case access |


## Memory and State Management

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [MEM-001 · Session Memory](052-mem-001-session-memory.md) | Resolve follow-up references | [CTX-007 · Context Isolation](040-ctx-007-context-isolation.md) | Separate independent document reviews |
| [MEM-002 · Episodic Memory](053-mem-002-episodic-memory.md) | Reuse a previous resolution path | [MEM-003 · Semantic Memory](054-mem-003-semantic-memory.md) | Recall approved contact preferences |
| [MEM-003 · Semantic Memory](054-mem-003-semantic-memory.md) | Recall approved contact preferences | [KNO-001 · Retrieval-Augmented Generation](060-kno-001-retrieval-augmented-generation.md) | Answer product policy questions |
| [MEM-004 · Procedural Memory](055-mem-004-procedural-memory.md) | Apply a reviewed support playbook | [CTX-003 · Dynamic Prompt Assembly](036-ctx-003-dynamic-prompt-assembly.md) | Assemble a locale-specific response |
| [MEM-005 · Shared Working State](056-mem-005-shared-working-state.md) | Merge separate checks on a case | [MAC-006 · Blackboard](076-mac-006-blackboard.md) | Correlate incomplete incident evidence |
| [MEM-006 · Memory Consolidation](057-mem-006-memory-consolidation.md) | Resolve duplicate preferences | [MEM-003 · Semantic Memory](054-mem-003-semantic-memory.md) | Recall approved contact preferences |
| [MEM-007 · Memory Expiration](058-mem-007-memory-expiration.md) | Forget obsolete contact data | [CTX-009 · Context Budgeting](042-ctx-009-context-budgeting.md) | Prevent a long attachment displacing instructions |
| [MEM-008 · State Checkpointing](059-mem-008-state-checkpointing.md) | Resume a long review | [EXE-005 · Durable Execution](083-exe-005-durable-execution.md) | Survive a worker restart |


## Knowledge Retrieval and Grounding

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [KNO-001 · Retrieval-Augmented Generation](060-kno-001-retrieval-augmented-generation.md) | Answer product policy questions | [KNO-002 · Agentic Retrieval](061-kno-002-agentic-retrieval.md) | Investigate a cross-system discrepancy |
| [KNO-002 · Agentic Retrieval](061-kno-002-agentic-retrieval.md) | Investigate a cross-system discrepancy | [KNO-006 · Multi-Hop Retrieval](065-kno-006-multi-hop-retrieval.md) | Trace a part to its vendor policy |
| [KNO-003 · Corrective Retrieval](062-kno-003-corrective-retrieval.md) | Recover from irrelevant hits | [KNO-004 · Self-RAG](063-kno-004-self-rag.md) | Experiment with selective grounding |
| [KNO-004 · Self-RAG](063-kno-004-self-rag.md) | Experiment with selective grounding | [KNO-003 · Corrective Retrieval](062-kno-003-corrective-retrieval.md) | Recover from irrelevant hits |
| [KNO-005 · GraphRAG](064-kno-005-graphrag.md) | Find recurring issues across reports | [KNO-006 · Multi-Hop Retrieval](065-kno-006-multi-hop-retrieval.md) | Trace a part to its vendor policy |
| [KNO-006 · Multi-Hop Retrieval](065-kno-006-multi-hop-retrieval.md) | Trace a part to its vendor policy | [KNO-009 · Query Decomposition](068-kno-009-query-decomposition.md) | Compare two warranty policies |
| [KNO-007 · Federated Retrieval](066-kno-007-federated-retrieval.md) | Search departmental indexes | [KNO-011 · Knowledge Source Routing](070-kno-011-knowledge-source-routing.md) | Send entitlement questions to the contract index |
| [KNO-008 · Hybrid Retrieval](067-kno-008-hybrid-retrieval.md) | Find exact error codes and related symptoms | [KNO-007 · Federated Retrieval](066-kno-007-federated-retrieval.md) | Search departmental indexes |
| [KNO-009 · Query Decomposition](068-kno-009-query-decomposition.md) | Compare two warranty policies | [PLN-002 · Hierarchical Planning](029-pln-002-hierarchical-planning.md) | Break down a regional rollout |
| [KNO-010 · Citation Verification](069-kno-010-citation-verification.md) | Audit a policy summary | [EVA-002 · LLM-as-a-Judge](095-eva-002-llm-as-a-judge.md) | Score response relevance |
| [KNO-011 · Knowledge Source Routing](070-kno-011-knowledge-source-routing.md) | Send entitlement questions to the contract index | [KNO-007 · Federated Retrieval](066-kno-007-federated-retrieval.md) | Search departmental indexes |


## Multi-Agent Collaboration

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [MAC-001 · Orchestrator-Worker](071-mac-001-orchestrator-worker.md) | Prepare a multidomain assessment | [EXE-008 · Fan-Out and Fan-In](086-exe-008-fan-out-and-fan-in.md) | Gather regional quotes |
| [MAC-002 · Supervisor Agent](072-mac-002-supervisor-agent.md) | Recover a stalled investigation | [MAC-001 · Orchestrator-Worker](071-mac-001-orchestrator-worker.md) | Prepare a multidomain assessment |
| [MAC-003 · Hierarchical Agent Teams](073-mac-003-hierarchical-agent-teams.md) | Coordinate regional reviews | [PLN-002 · Hierarchical Planning](029-pln-002-hierarchical-planning.md) | Break down a regional rollout |
| [MAC-004 · Agent Handoff](074-mac-004-agent-handoff.md) | Move a support case to billing | [MAC-005 · Agent Delegation](075-mac-005-agent-delegation.md) | Request a language review |
| [MAC-005 · Agent Delegation](075-mac-005-agent-delegation.md) | Request a language review | [MAC-004 · Agent Handoff](074-mac-004-agent-handoff.md) | Move a support case to billing |
| [MAC-006 · Blackboard](076-mac-006-blackboard.md) | Correlate incomplete incident evidence | [MEM-005 · Shared Working State](056-mem-005-shared-working-state.md) | Merge separate checks on a case |
| [MAC-007 · Multi-Agent Debate](077-mac-007-multi-agent-debate.md) | Stress-test competing interpretations | [MAC-008 · Agent Voting](078-mac-008-agent-voting.md) | Combine specialist labels |
| [MAC-008 · Agent Voting](078-mac-008-agent-voting.md) | Combine specialist labels | [REA-003 · Self-Consistency](021-rea-003-self-consistency.md) | Resolve ambiguous numerical extraction |


## Workflow and Execution Control

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [EXE-001 · State Machine](079-exe-001-state-machine.md) | Track a claims case | [ARC-003 · Workflow with Agent Steps](014-arc-003-workflow-with-agent-steps.md) | Classify mail inside a fixed intake process |
| [EXE-002 · DAG Execution](080-exe-002-dag-execution.md) | Run independent data checks | [PLN-004 · Dependency-Aware Planning](031-pln-004-dependency-aware-planning.md) | Build a dataset refresh plan |
| [EXE-003 · Event-Driven Execution](081-exe-003-event-driven-execution.md) | Respond to stock changes | [EXE-004 · Asynchronous Job](082-exe-004-asynchronous-job.md) | Submit a long report request |
| [EXE-004 · Asynchronous Job](082-exe-004-asynchronous-job.md) | Submit a long report request | [EXE-005 · Durable Execution](083-exe-005-durable-execution.md) | Survive a worker restart |
| [EXE-005 · Durable Execution](083-exe-005-durable-execution.md) | Survive a worker restart | [MEM-008 · State Checkpointing](059-mem-008-state-checkpointing.md) | Resume a long review |
| [EXE-006 · Interrupt and Resume](084-exe-006-interrupt-and-resume.md) | Wait for missing evidence | [HUM-003 · Approval Gate](090-hum-003-approval-gate.md) | Approve a contract revision |
| [EXE-007 · Saga and Compensation](085-exe-007-saga-and-compensation.md) | Release a reservation after failed fulfillment | [TOL-007 · Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) | Retry a booking after a lost reply |
| [EXE-008 · Fan-Out and Fan-In](086-exe-008-fan-out-and-fan-in.md) | Gather regional quotes | [MAC-001 · Orchestrator-Worker](071-mac-001-orchestrator-worker.md) | Prepare a multidomain assessment |
| [EXE-009 · Map-Reduce](087-exe-009-map-reduce.md) | Summarize many reports | [EXE-008 · Fan-Out and Fan-In](086-exe-008-fan-out-and-fan-in.md) | Gather regional quotes |


## Human-Agent Collaboration

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [HUM-001 · Human-in-the-Loop](088-hum-001-human-in-the-loop.md) | Resolve an ambiguous record match | [HUM-003 · Approval Gate](090-hum-003-approval-gate.md) | Approve a contract revision |
| [HUM-002 · Human-on-the-Loop](089-hum-002-human-on-the-loop.md) | Supervise a reversible batch update | [SEC-009 · Emergency Stop](121-sec-009-emergency-stop.md) | Suspend a faulty connector |
| [HUM-003 · Approval Gate](090-hum-003-approval-gate.md) | Approve a contract revision | [HUM-006 · Maker-Checker](093-hum-006-maker-checker.md) | Review vendor master changes |
| [HUM-004 · Human Escalation](091-hum-004-human-escalation.md) | Escalate disputed returns | [HUM-001 · Human-in-the-Loop](088-hum-001-human-in-the-loop.md) | Resolve an ambiguous record match |
| [HUM-005 · Progressive Autonomy](092-hum-005-progressive-autonomy.md) | Graduate from draft to limited dispatch | [OPS-008 · Canary Deployment](137-ops-008-canary-deployment.md) | Roll out a prompt revision |
| [HUM-006 · Maker-Checker](093-hum-006-maker-checker.md) | Review vendor master changes | [HUM-003 · Approval Gate](090-hum-003-approval-gate.md) | Approve a contract revision |


## Verification, Evaluation and Quality

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [EVA-001 · Evaluator-Optimizer](094-eva-001-evaluator-optimizer.md) | Improve specification completeness | [REA-004 · Self-Refinement](022-rea-004-self-refinement.md) | Repair missing report fields |
| [EVA-002 · LLM-as-a-Judge](095-eva-002-llm-as-a-judge.md) | Score response relevance | [EVA-003 · Deterministic Validation](096-eva-003-deterministic-validation.md) | Reconcile invoice line sums |
| [EVA-003 · Deterministic Validation](096-eva-003-deterministic-validation.md) | Reconcile invoice line sums | [CTX-010 · Structured Output Enforcement](043-ctx-010-structured-output-enforcement.md) | Emit a machine-readable ticket |
| [EVA-004 · Confidence-Based Routing](097-eva-004-confidence-based-routing.md) | Triage uncertain field extraction | [FIN-001 · Model Routing](122-fin-001-model-routing.md) | Assign simple labeling to a smaller model |
| [EVA-005 · Cross-Model Verification](098-eva-005-cross-model-verification.md) | Check translation fidelity | [MAC-008 · Agent Voting](078-mac-008-agent-voting.md) | Combine specialist labels |
| [EVA-006 · Execution-Based Verification](099-eva-006-execution-based-verification.md) | Test generated code | [TOL-008 · Sandboxed Tool Execution](051-tol-008-sandboxed-tool-execution.md) | Run a proposed data transformation |
| [EVA-007 · Continuous Evaluation](100-eva-007-continuous-evaluation.md) | Detect declining answer usefulness | [EVA-008 · Regression Evaluation](101-eva-008-regression-evaluation.md) | Gate a prompt update |
| [EVA-008 · Regression Evaluation](101-eva-008-regression-evaluation.md) | Gate a prompt update | [OPS-007 · Shadow Deployment](136-ops-007-shadow-deployment.md) | Compare a new planner offline from user decisions |
| [EVA-009 · Outcome-Based Evaluation](102-eva-009-outcome-based-evaluation.md) | Measure durable ticket resolution | [FIN-008 · Cost per Successful Outcome](129-fin-008-cost-per-successful-outcome.md) | Choose a support automation policy |


## Reliability and Resilience

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [REL-001 · Bounded Retry](103-rel-001-bounded-retry.md) | Recover a throttled lookup | [TOL-007 · Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) | Retry a booking after a lost reply |
| [REL-002 · Deadline Propagation](104-rel-002-deadline-propagation.md) | Keep an interactive response within budget | [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Cap open-ended research |
| [REL-003 · Circuit Breaker](105-rel-003-circuit-breaker.md) | Protect an overloaded search service | [REL-001 · Bounded Retry](103-rel-001-bounded-retry.md) | Recover a throttled lookup |
| [REL-004 · Graceful Degradation](106-rel-004-graceful-degradation.md) | Offer source links during model failure | [REL-005 · Dependency Fallback](107-rel-005-dependency-fallback.md) | Replace an unavailable model endpoint |
| [REL-005 · Dependency Fallback](107-rel-005-dependency-fallback.md) | Replace an unavailable model endpoint | [FIN-002 · Model Cascading](123-fin-002-model-cascading.md) | Reprocess ambiguous forms |
| [REL-006 · Loop Detection](108-rel-006-loop-detection.md) | Stop repeated empty searches | [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Cap open-ended research |
| [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Cap open-ended research | [CTX-009 · Context Budgeting](042-ctx-009-context-budgeting.md) | Prevent a long attachment displacing instructions |
| [REL-008 · Dead-Letter Queue](110-rel-008-dead-letter-queue.md) | Isolate malformed intake events | [REL-001 · Bounded Retry](103-rel-001-bounded-retry.md) | Recover a throttled lookup |
| [REL-009 · Bulkhead](111-rel-009-bulkhead.md) | Protect interactive work from batch tasks | [SEC-006 · Tenant Isolation](118-sec-006-tenant-isolation.md) | Prevent cross-customer recall |
| [REL-010 · Backpressure](112-rel-010-backpressure.md) | Control a queue surge | [REL-009 · Bulkhead](111-rel-009-bulkhead.md) | Protect interactive work from batch tasks |


## Security, Safety and Governance

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [SEC-001 · Policy-Enforced Execution](113-sec-001-policy-enforced-execution.md) | Block an out-of-scope update | [PLN-006 · Plan Validation](033-pln-006-plan-validation.md) | Check prerequisites for a service change |
| [SEC-002 · Identity Propagation](114-sec-002-identity-propagation.md) | Attribute a delegated lookup | [SEC-003 · Delegated Authorization](115-sec-003-delegated-authorization.md) | Grant temporary case access |
| [SEC-003 · Delegated Authorization](115-sec-003-delegated-authorization.md) | Grant temporary case access | [SEC-002 · Identity Propagation](114-sec-002-identity-propagation.md) | Attribute a delegated lookup |
| [SEC-004 · Untrusted Content Isolation](116-sec-004-untrusted-content-isolation.md) | Process an untrusted attachment | [CTX-007 · Context Isolation](040-ctx-007-context-isolation.md) | Separate independent document reviews |
| [SEC-005 · Input and Output Guardrails](117-sec-005-input-and-output-guardrails.md) | Filter unsuitable generated messages | [SEC-001 · Policy-Enforced Execution](113-sec-001-policy-enforced-execution.md) | Block an out-of-scope update |
| [SEC-006 · Tenant Isolation](118-sec-006-tenant-isolation.md) | Prevent cross-customer recall | [REL-009 · Bulkhead](111-rel-009-bulkhead.md) | Protect interactive work from batch tasks |
| [SEC-007 · Sensitive Data Redaction](119-sec-007-sensitive-data-redaction.md) | Sanitize trace payloads | [SEC-005 · Input and Output Guardrails](117-sec-005-input-and-output-guardrails.md) | Filter unsuitable generated messages |
| [SEC-008 · Immutable Audit Trail](120-sec-008-immutable-audit-trail.md) | Reconstruct approval history | [OPS-001 · Distributed Agent Tracing](130-ops-001-distributed-agent-tracing.md) | Localize tail latency |
| [SEC-009 · Emergency Stop](121-sec-009-emergency-stop.md) | Suspend a faulty connector | [REL-003 · Circuit Breaker](105-rel-003-circuit-breaker.md) | Protect an overloaded search service |


## Model Routing, Performance and AI FinOps

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [FIN-001 · Model Routing](122-fin-001-model-routing.md) | Assign simple labeling to a smaller model | [FIN-002 · Model Cascading](123-fin-002-model-cascading.md) | Reprocess ambiguous forms |
| [FIN-002 · Model Cascading](123-fin-002-model-cascading.md) | Reprocess ambiguous forms | [REL-005 · Dependency Fallback](107-rel-005-dependency-fallback.md) | Replace an unavailable model endpoint |
| [FIN-003 · Semantic Caching](124-fin-003-semantic-caching.md) | Serve recurring public questions | [FIN-004 · Prompt Caching](125-fin-004-prompt-caching.md) | Repeat a long instruction set |
| [FIN-004 · Prompt Caching](125-fin-004-prompt-caching.md) | Repeat a long instruction set | [FIN-003 · Semantic Caching](124-fin-003-semantic-caching.md) | Serve recurring public questions |
| [FIN-005 · Cost-Aware Planning](126-fin-005-cost-aware-planning.md) | Select a research depth | [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Cap open-ended research |
| [FIN-006 · Latency-Aware Scheduling](127-fin-006-latency-aware-scheduling.md) | Return a timely quote | [REL-002 · Deadline Propagation](104-rel-002-deadline-propagation.md) | Keep an interactive response within budget |
| [FIN-007 · Request Batching](128-fin-007-request-batching.md) | Classify overnight correspondence | [EXE-009 · Map-Reduce](087-exe-009-map-reduce.md) | Summarize many reports |
| [FIN-008 · Cost per Successful Outcome](129-fin-008-cost-per-successful-outcome.md) | Choose a support automation policy | [OPS-005 · Cost Attribution](134-ops-005-cost-attribution.md) | Report tenant spend |


## Observability and Production Operations

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [OPS-001 · Distributed Agent Tracing](130-ops-001-distributed-agent-tracing.md) | Localize tail latency | [SEC-008 · Immutable Audit Trail](120-sec-008-immutable-audit-trail.md) | Reconstruct approval history |
| [OPS-002 · Trajectory Monitoring](131-ops-002-trajectory-monitoring.md) | Flag abnormal tool repetition | [REL-006 · Loop Detection](108-rel-006-loop-detection.md) | Stop repeated empty searches |
| [OPS-003 · Tool Call Observability](132-ops-003-tool-call-observability.md) | Find a slow connector | [OPS-001 · Distributed Agent Tracing](130-ops-001-distributed-agent-tracing.md) | Localize tail latency |
| [OPS-004 · Context Provenance Tracking](133-ops-004-context-provenance-tracking.md) | Explain a stale response | [KNO-010 · Citation Verification](069-kno-010-citation-verification.md) | Audit a policy summary |
| [OPS-005 · Cost Attribution](134-ops-005-cost-attribution.md) | Report tenant spend | [FIN-008 · Cost per Successful Outcome](129-fin-008-cost-per-successful-outcome.md) | Choose a support automation policy |
| [OPS-006 · Production Feedback Loop](135-ops-006-production-feedback-loop.md) | Prevent recurrence of disputed answers | [EVA-007 · Continuous Evaluation](100-eva-007-continuous-evaluation.md) | Detect declining answer usefulness |
| [OPS-007 · Shadow Deployment](136-ops-007-shadow-deployment.md) | Compare a new planner offline from user decisions | [OPS-008 · Canary Deployment](137-ops-008-canary-deployment.md) | Roll out a prompt revision |
| [OPS-008 · Canary Deployment](137-ops-008-canary-deployment.md) | Roll out a prompt revision | [HUM-005 · Progressive Autonomy](092-hum-005-progressive-autonomy.md) | Graduate from draft to limited dispatch |


## Enterprise Agent Platform Architecture

| First candidate | Task A | Neighbor | Task B |
| --- | --- | --- | --- |
| [PLT-001 · Enterprise Agent Gateway](138-plt-001-enterprise-agent-gateway.md) | Unify access to internal agents | [TOL-005 · Tool Execution Gateway](048-tol-005-tool-execution-gateway.md) | Control access to write APIs |
| [PLT-002 · Agent Registry](139-plt-002-agent-registry.md) | Find an approved specialist | [TOL-003 · Tool Registry and Discovery](046-tol-003-tool-registry-and-discovery.md) | Discover newly onboarded operations |
| [PLT-003 · Agent Factory](140-plt-003-agent-factory.md) | Onboard a new product team | [PLT-002 · Agent Registry](139-plt-002-agent-registry.md) | Find an approved specialist |
| [PLT-004 · Enterprise Context Layer](141-plt-004-enterprise-context-layer.md) | Reuse governed customer context | [KNO-007 · Federated Retrieval](066-kno-007-federated-retrieval.md) | Search departmental indexes |
| [PLT-005 · Control Plane and Data Plane Separation](142-plt-005-control-plane-and-data-plane-separation.md) | Keep runs isolated from administrative changes | [PLT-006 · Agent Lifecycle Management](143-plt-006-agent-lifecycle-management.md) | Retire an incompatible tool contract |
| [PLT-006 · Agent Lifecycle Management](143-plt-006-agent-lifecycle-management.md) | Retire an incompatible tool contract | [OPS-008 · Canary Deployment](137-ops-008-canary-deployment.md) | Roll out a prompt revision |
| [PLT-007 · Federated Agent Architecture](144-plt-007-federated-agent-architecture.md) | Coordinate independently governed business units | [MAC-003 · Hierarchical Agent Teams](073-mac-003-hierarchical-agent-teams.md) | Coordinate regional reviews |


## Comparison record

Record the paired counts for both, first only, second only and neither. Include the number of unscorable cases and the reason each was excluded. Report elapsed time at the agreed percentile for the entire request, including timeouts. Include failed attempts, evaluation and human effort in spend. Mark cost per success undefined when no case succeeds.

Have the owner sign one disposition. Keep the baseline, substitute the candidate, combine the two under a named handoff contract, or defer until the missing evidence arrives. Preserve a failing fixture that would reverse the decision.

---

[← Previous](appendix-c-pattern-classification-matrix.md) · [Contents](../../README.md) · [Next →](appendix-e-pattern-composition-matrix.md)
