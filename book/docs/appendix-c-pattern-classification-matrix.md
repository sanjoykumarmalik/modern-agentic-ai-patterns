---
id: appendix-c-pattern-classification-matrix
title: "Appendix C · Pattern Classification Matrix"
sidebar_label: "C · Pattern Classification Matrix"
sidebar_position: 175
---

# Appendix C · Pattern Classification Matrix

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Classify a design before staffing it

Use the layer to locate the first owner. Read maturity as the catalogue’s assessment of the mechanism in its stated setting. Read complexity as the implementation burden under that chapter’s assumptions. A mature mechanism can be difficult to integrate. The autonomy column describes supported uses, never an authorization.

The layer comes from the pattern register. The other classifications retain the chapter wording so that qualifications survive extraction. The type labels include conventional adaptations (A), documented practice (P), research-derived structures (E) and editorial design proposals (D). Where a chapter uses a descriptive type, read that description directly.

| Maturity | Evidence to request at the customer site |
| --- | --- |
| Established | Integration contract, load test and recovery record |
| Practiced | Local comparison against the incumbent process and a named operator |
| Emerging | Controlled reproduction, matched baseline and negative examples |
| Proposed | Falsifiable hypothesis and a reversible experiment with a stop condition |

### Worked staffing decision

A manual assistant reads one curated corpus today. The next iteration adds two business units with distinct permissions. KNO-001 still describes the retrieval step. Its implementation complexity rises because the team must preserve grants through indexing, caches and answer assembly. Assign a corpus owner and an identity owner. Require a denied fixture from each unit before comparing answer quality. Adding those owners does not raise the assistant’s authority to act.

For each row used in a proposal, copy the assumptions into the engagement record. If the local scope exceeds the chapter’s operating range, open a new decision. Do not average the autonomy levels of several components.

## Foundational Agent Architecture

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [ARC-001 · Single Agent](012-arc-001-single-agent.md) | Harness | Agent architecture | Practiced | Medium for scoped enterprise integrations | A0 through A3, subject to operation-level grants |
| [ARC-002 · Autonomous Agent Loop](013-arc-002-autonomous-agent-loop.md) | Harness | Agent architecture | Practiced | Medium for a bounded read-only loop, high for durable external actions | A0 to A3 according to the admitted operations |
| [ARC-003 · Workflow with Agent Steps](014-arc-003-workflow-with-agent-steps.md) | Harness | Workflow-controlled agent architecture | Practiced | Medium, higher when the step spans durable waits | A0–A3 by operation, commonly A1 for the embedded step |
| [ARC-004 · Reactive Agent](015-arc-004-reactive-agent.md) | Harness | Agent architecture | Practiced | Low for a local response, medium for durable ordered delivery | A0 through A3 within a predefined response set |
| [ARC-005 · Goal-Driven Agent](016-arc-005-goal-driven-agent.md) | Harness | Agent architecture | Emerging for model-directed enterprise recovery | Medium for scoped readiness checks, high for external commitments | A0 for advice through A3 for authorized actions |
| [ARC-006 · Deterministic Fast Path](017-arc-006-deterministic-fast-path.md) | Harness | Hybrid agent architecture | Practiced | Low for stable rules, medium when several authorities supply evidence | A0–A3 with independent permissions per route |
| [ARC-007 · Bounded Autonomy](018-arc-007-bounded-autonomy.md) | Harness | Agent architecture adapted from capability restriction | Practiced | Medium for read or draft, high for consequential external effects | A0–A3, assigned separately to each operation |


## Reasoning and Deliberation

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [REA-001 · ReAct](019-rea-001-react.md) | Harness | Reasoning and deliberation | Emerging research-derived structure with documented implementations | Medium for bounded reads | A0–A3 subject to separately enforced operation policy |
| [REA-002 · Reflection](020-rea-002-reflection.md) | Harness | Reasoning and deliberation | Emerging | Medium for one task, high for reuse across sessions | A0–A2 for proposed lessons, bounded automatic reuse within an approved scope |
| [REA-003 · Self-Consistency](021-rea-003-self-consistency.md) | Harness | E · Research-derived decoding technique | Emerging | Low locally, medium with concurrent inference | A0 for diagnostics, A1 for quantity proposals |
| [REA-004 · Self-Refinement](022-rea-004-self-refinement.md) | Harness | E · Research-derived revision procedure | Emerging | Low for local revision, medium with evidence versioning | A1 report proposal, human publication |
| [REA-005 · Tree of Thoughts](023-rea-005-tree-of-thoughts.md) | Harness | E · Research-derived inference structure | Emerging | Medium for bounded search with a domain evaluator | A0 exploration, A1 scheduling proposal |
| [REA-006 · Graph of Thoughts](024-rea-006-graph-of-thoughts.md) | Harness | E · Research-derived reasoning structure | Emerging | Medium for a fixed graph, high across independent evidence owners | A0 investigation, A1 report proposal |
| [REA-007 · Least-to-Most Reasoning](025-rea-007-least-to-most-reasoning.md) | Harness | E · Research-derived prompting technique | Emerging | Low with fixed questions, medium with generated decomposition | A0 policy interpretation, A1 routing proposal |
| [REA-008 · Generate and Verify](026-rea-008-generate-and-verify.md) | Harness | P · Documented agent engineering practice | Emerging | Medium when verification needs another system of record | A1 reconciliation proposal, separate approval for downstream action |
| [REA-009 · Adaptive Reasoning](027-rea-009-adaptive-reasoning.md) | Harness | D · Editorial synthesis | Proposed | Medium with evidence retrieval and metering | A0 assessment, A1 queue proposal in this example |


## Planning and Task Decomposition

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [PLN-001 · Plan-and-Execute](028-pln-001-plan-and-execute.md) | Harness | E · Research-derived structure | Emerging | Medium for a persisted plan with review | A1 plan proposal, A2 approved rehearsal |
| [PLN-002 · Hierarchical Planning](029-pln-002-hierarchical-planning.md) | Harness | A · Adaptation of conventional planning | Practiced | Medium with a controlled method library | A0 coverage reporting, A1 proposed work breakdown |
| [PLN-003 · Dynamic Replanning](030-pln-003-dynamic-replanning.md) | Harness | D · Editorial synthesis | Proposed | Medium for proposals, high across independent reservation systems | A1 change proposal, separate A2 approval for a replacement |
| [PLN-004 · Dependency-Aware Planning](031-pln-004-dependency-aware-planning.md) | Harness | A · Adaptation of conventional planning | Practiced | Low for a closed catalog, medium with versioned data contracts | A0 dependency analysis, A1 proposed schedule |
| [PLN-005 · Rolling-Horizon Planning](032-pln-005-rolling-horizon-planning.md) | Harness | A · Adaptation of conventional control and planning | Practiced | Medium with a durable commitment ledger | A1 forecast, A2 approved commitment or A3 within delegated limits |
| [PLN-006 · Plan Validation](033-pln-006-plan-validation.md) | Harness | A · Adaptation of conventional engineering checks | Practiced | Medium with a versioned action catalog | A0 findings, A1 plan recommendation, separate approval for execution |


## Prompt and Context Engineering

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [CTX-001 · Prompt Chaining](034-ctx-001-prompt-chaining.md) | Context | P · Documented agent engineering practice | Practiced | Low for two local stages, medium with durable checkpoints | A0 extraction, A1 draft for review |
| [CTX-002 · Prompt Routing](035-ctx-002-prompt-routing.md) | Context | P · Documented agent engineering practice | Practiced | Low with a local registry and a small taxonomy | A0 classification, A1 internal follow-up proposal |
| [CTX-003 · Dynamic Prompt Assembly](036-ctx-003-dynamic-prompt-assembly.md) | Context | P · Documented agent engineering practice | Practiced | Low for a local manifest, medium across release services | A0 assembled request, A1 downstream reminder draft |
| [CTX-004 · Context Selection](037-ctx-004-context-selection.md) | Context | P · Documented agent engineering practice | Practiced | Low for a bounded typed history | A0 evidence pack, A1 downstream draft |
| [CTX-005 · Context Compression](038-ctx-005-context-compression.md) | Context | P · Documented agent engineering practice | Practiced | Medium when corrections and provenance must survive | A0 current-state summary, A1 downstream note |
| [CTX-006 · Context Offloading](039-ctx-006-context-offloading.md) | Context | P · Documented agent engineering practice | Practiced | Medium with scoped access, range reads and expiry | A0 inspection, A1 diagnosis proposal |
| [CTX-007 · Context Isolation](040-ctx-007-context-isolation.md) | Context | P · Documented agent engineering practice | Practiced | Medium across model sessions, tools and caches | A0 independent findings, A1 human review recommendations |
| [CTX-008 · Progressive Context Disclosure](041-ctx-008-progressive-context-disclosure.md) | Context | P · Documented agent engineering practice | Practiced | Medium with permission-aware outlines and versioned references | A0 evidence navigation, A1 supported answer proposal |
| [CTX-009 · Context Budgeting](042-ctx-009-context-budgeting.md) | Context | P · Documented agent engineering practice | Practiced | Low for a fixed request shape, medium across model adapters | A0 capacity decision, A1 downstream answer draft |
| [CTX-010 · Structured Output Enforcement](043-ctx-010-structured-output-enforcement.md) | Context | P · Documented agent engineering practice | Practiced | Low for a flat record, medium across schema versions and providers | A1 ticket candidate, separate authorization for any write |


## Tool Use and Enterprise Integration

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [TOL-001 · Typed Tool Invocation](044-tol-001-typed-tool-invocation.md) | Integration | P · Documented agent engineering practice | Practiced | Low for a single local operation, medium for a live authorized lookup | A1 proposed action, A3 scoped read in this example |
| [TOL-002 · Dynamic Tool Selection](045-tol-002-dynamic-tool-selection.md) | Integration | P · Documented agent engineering practice | Practiced | Medium when a shared catalog spans teams | A1 proposed tool identity only |
| [TOL-003 · Tool Registry and Discovery](046-tol-003-tool-registry-and-discovery.md) | Integration | A · Adaptation of service discovery | Established | Medium for versioned publication and filtered reads | A0 listing, A1 subsequent selection |
| [TOL-004 · Tool Adapter](047-tol-004-tool-adapter.md) | Integration | A · Adaptation of a conventional design pattern | Established | Medium for provider-specific identity and state mapping | A0 translation, A3 authorized read |
| [TOL-005 · Tool Execution Gateway](048-tol-005-tool-execution-gateway.md) | Integration | P · Documented agent engineering practice | Practiced | Medium for a single service, high for distributed writes | A1 proposed label, A2 change after matching approval |
| [TOL-006 · Tool Result Validation](049-tol-006-tool-result-validation.md) | Integration | A · Adaptation of contract validation | Established | Medium with independent request and time bindings | A0 checked observation, separate authority for downstream effects |
| [TOL-007 · Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) | Integration | A · Adaptation of conventional distributed systems practice | Established | Medium in one database, high across independent effect owners | A2 approved appointment booking in this example |
| [TOL-008 · Sandboxed Tool Execution](051-tol-008-sandboxed-tool-execution.md) | Integration | A · Adaptation of process isolation | Established | High for untrusted workloads across independent tenants | A1 proposed transformation, scoped A3 local computation |


## Memory and State Management

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [MEM-001 · Session Memory](052-mem-001-session-memory.md) | State | P · Documented agent engineering practice | Practiced | Low for local demonstration, medium across service instances | A0 reference resolution, A1 follow-up proposal |
| [MEM-002 · Episodic Memory](053-mem-002-episodic-memory.md) | State | E · Research-derived structure | Emerging | Medium with outcome confirmation and eligibility checks | A0 historical evidence, A1 proposed diagnostic question |
| [MEM-003 · Semantic Memory](054-mem-003-semantic-memory.md) | State | P · Documented agent engineering practice | Practiced | Medium with provenance and revision rules | A0 preference recall, A1 suggested channel |
| [MEM-004 · Procedural Memory](055-mem-004-procedural-memory.md) | State | E · Research-derived structure | Emerging | Medium with controlled releases and step receipts | A0 procedure lookup, A1 next-step guidance |
| [MEM-005 · Shared Working State](056-mem-005-shared-working-state.md) | State | A · Adaptation of conventional distributed systems practice | Practiced | Medium for one case, higher across stores | A0 inspection, A1 proposals, bounded writes by authorized workers |
| [MEM-006 · Memory Consolidation](057-mem-006-memory-consolidation.md) | State | E · Research-derived structure | Emerging | Medium with trusted identities, high with inferred identity | A0 inspection, A1 recommendation, bounded service writes under separate authority |
| [MEM-007 · Memory Expiration](058-mem-007-memory-expiration.md) | State | A · Adaptation of conventional lifecycle management | Practiced | Medium for one store, high for derived content | A0 inspection, A1 recommendation, bounded service writes under separate authority |
| [MEM-008 · State Checkpointing](059-mem-008-state-checkpointing.md) | State | A · Conventional engineering adaptation | Established | Medium locally, high across services | A0 inspection, A1 recommendation, bounded service writes under separate authority |


## Knowledge Retrieval and Grounding

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [KNO-001 · Retrieval-Augmented Generation](060-kno-001-retrieval-augmented-generation.md) | Context | P · Documented LLM practice | Practiced | Low for curated extracts, high across permission domains | A0 retrieval and A1 suggestions only |
| [KNO-002 · Agentic Retrieval](061-kno-002-agentic-retrieval.md) | Context | E · Research-derived structure | Emerging | Medium for typed references, high for open search | A0 retrieval and A1 suggestions only |
| [KNO-003 · Corrective Retrieval](062-kno-003-corrective-retrieval.md) | Context | E · Research-derived structure | Emerging | Medium for typed clauses, high for semantic grading | A0 retrieval and A1 suggestions only |
| [KNO-004 · Self-RAG](063-kno-004-self-rag.md) | Context | E · Research-derived structure | Emerging | High for model training and serving, medium for signal replay | A0 retrieval and A1 suggestions only |
| [KNO-005 · GraphRAG](064-kno-005-graphrag.md) | Context | E · Research-derived structure | Emerging | High for large changing collections | A0 retrieval and A1 suggestions only |
| [KNO-006 · Multi-Hop Retrieval](065-kno-006-multi-hop-retrieval.md) | Context | A · Adaptation of iterative retrieval | Practiced | Medium with stable identifiers, high with ambiguous entities | A0 retrieval and A1 suggestions only |
| [KNO-007 · Federated Retrieval](066-kno-007-federated-retrieval.md) | Context | A · Adaptation of distributed query processing | Practiced | Medium for stable adapters, high across independent policy domains | A0 retrieval and A1 suggestions only |
| [KNO-008 · Hybrid Retrieval](067-kno-008-hybrid-retrieval.md) | Context | A · Adaptation of information retrieval methods | Practiced | Medium for aligned indexes, high during migrations | A0 retrieval and A1 suggestions only |
| [KNO-009 · Query Decomposition](068-kno-009-query-decomposition.md) | Context | A · Adaptation | Practiced | Medium for independent clauses, high for conditional comparisons | A0 evidence lookup and A1 advisory drafting |
| [KNO-010 · Citation Verification](069-kno-010-citation-verification.md) | Context | E · Research-derived structure | Emerging | Low for structured fields, high for unrestricted prose | A0 automated checks and A1 reviewed drafts |
| [KNO-011 · Knowledge Source Routing](070-kno-011-knowledge-source-routing.md) | Context | A · Adaptation | Practiced | Medium with curated sources, high across independent owners | A0 selection and A1 evidence assistance |


## Multi-Agent Collaboration

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [MAC-001 · Orchestrator-Worker](071-mac-001-orchestrator-worker.md) | Coordination | P · Documented agent practice | Practiced | Medium for read-only assignments, high across autonomous services | A1 drafts with bounded read-only delegation |
| [MAC-002 · Supervisor Agent](072-mac-002-supervisor-agent.md) | Coordination | E · Research-derived structure | Emerging | Medium for one observed worker, high for concurrent interventions | A1 advisory work with bounded read-only redirection |
| [MAC-003 · Hierarchical Agent Teams](073-mac-003-hierarchical-agent-teams.md) | Coordination | A · Adaptation | Practiced | High when teams control independent execution environments | A1 advisory outputs with scoped local planning |
| [MAC-004 · Agent Handoff](074-mac-004-agent-handoff.md) | Coordination | P · Documented agent practice | Practiced | Medium in one runtime, high across service boundaries | A1 advisory case management with controlled owner changes |
| [MAC-005 · Agent Delegation](075-mac-005-agent-delegation.md) | Coordination | P · Documented agent practice | Practiced | Medium within one runtime, high across trust boundaries | A1 advisory findings under parent responsibility |
| [MAC-006 · Blackboard](076-mac-006-blackboard.md) | Coordination | A · Adaptation | Practiced | Medium in one process, high with concurrent writers | A1 advisory assembly and bounded evidence reads |
| [MAC-007 · Multi-Agent Debate](077-mac-007-multi-agent-debate.md) | Coordination | E · Research-derived structure | Emerging | Medium for a fixed pair, high for open-ended panels | A1 reviewed recommendations |
| [MAC-008 · Agent Voting](078-mac-008-agent-voting.md) | Coordination | A · Adaptation | Practiced | Low for the tally, medium for isolated trusted voters | A1 queue suggestions with an explicit abstention path |


## Workflow and Execution Control

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [EXE-001 · State Machine](079-exe-001-state-machine.md) | Runtime | A · Adaptation | Established | Low for a local reducer, high for distributed effects | A0 deterministic transitions around A1 proposals |
| [EXE-002 · DAG Execution](080-exe-002-dag-execution.md) | Runtime | A · Adaptation | Practiced | Medium for local graphs, high for distributed recovery | A0 scheduling of bounded A1 evidence tasks |
| [EXE-003 · Event-Driven Execution](081-exe-003-event-driven-execution.md) | Runtime | A · Adaptation | Practiced | Medium for one producer, high across independently operated systems | A0 event processing around A1 evidence work |
| [EXE-004 · Asynchronous Job](082-exe-004-asynchronous-job.md) | Runtime | A · Adaptation | Practiced | Medium for read-only jobs, high with external effects | A0 dispatch with A1 draft preparation |
| [EXE-005 · Durable Execution](083-exe-005-durable-execution.md) | Runtime | A · Adaptation | Established | Medium for one local store, high for external effects | A0 recovery of bounded A1 work |
| [EXE-006 · Interrupt and Resume](084-exe-006-interrupt-and-resume.md) | Runtime | A · Adaptation | Established | Medium for one wait, high across long-lived approvals | A1 preparation with an externally controlled continuation |
| [EXE-007 · Saga and Compensation](085-exe-007-saga-and-compensation.md) | Runtime | A · Adaptation | Established | High across independent systems of record | A0 recovery rules around approved actions |
| [EXE-008 · Fan-Out and Fan-In](086-exe-008-fan-out-and-fan-in.md) | Runtime | A · Adaptation | Established | Medium with independent reads, high across external services | A0 orchestration for A1 preparation |
| [EXE-009 · Map-Reduce](087-exe-009-map-reduce.md) | Runtime | A · Adaptation | Established | Low for local counts, high for distributed replay | A0 aggregation of reviewed or model-produced labels |


## Human-Agent Collaboration

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [HUM-001 · Human-in-the-Loop](088-hum-001-human-in-the-loop.md) | Governance | P · Documented agent practice | Practiced | Medium for a staffed queue, high for specialist referrals | A1 assistance with a required human finding |
| [HUM-002 · Human-on-the-Loop](089-hum-002-human-on-the-loop.md) | Governance | A · Adaptation | Practiced | Medium for reversible batches, high across distributed writers | A1 recommendations or explicitly authorized reversible updates |
| [HUM-003 · Approval Gate](090-hum-003-approval-gate.md) | Governance | A · Adaptation | Established | Medium within a single store, high across service boundaries | A1 proposal with explicit human authority for the next action |
| [HUM-004 · Human Escalation](091-hum-004-human-escalation.md) | Governance | P · Documented agent practice | Practiced | Medium within one desk, high across organizational boundaries | A1 evidence preparation with human responsibility for resolution |
| [HUM-005 · Progressive Autonomy](092-hum-005-progressive-autonomy.md) | Governance | D · Editorial synthesis | Proposed | Medium for a single action, high across channels | A1 draft, A2 approved dispatch, A3 restricted dispatch |
| [HUM-006 · Maker-Checker](093-hum-006-maker-checker.md) | Governance | A · Adaptation of a conventional engineering pattern | Practiced | Medium with one directory, high with delegation across companies | A1 assisted preparation and A2 execution after independent approval |


## Verification, Evaluation and Quality

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [EVA-001 · Evaluator-Optimizer](094-eva-001-evaluator-optimizer.md) | Evaluation | P · Documented agent practice | Practiced | Medium for explicit checks, high for subjective rubrics | A1 proposal preparation with no publication authority |
| [EVA-002 · LLM-as-a-Judge](095-eva-002-llm-as-a-judge.md) | Evaluation | E · Emerging or research-derived structure | Emerging | Medium for offline comparison, high for consequential routing | A0 evaluation evidence and A1 recommendations |
| [EVA-003 · Deterministic Validation](096-eva-003-deterministic-validation.md) | Evaluation | A · Adaptation of a conventional engineering pattern | Practiced | Low for local sums, medium for versioned cross-record rules | A0 diagnostic or A1 recommendation, independent of posting rights |
| [EVA-004 · Confidence-Based Routing](097-eva-004-confidence-based-routing.md) | Evaluation | D · Editorial synthesis | Proposed | Medium with reliable labels, high under distribution shift | A1 recommendation or A3 forwarding within an explicitly approved scope |
| [EVA-005 · Cross-Model Verification](098-eva-005-cross-model-verification.md) | Evaluation | E · Emerging or research-derived structure | Emerging | Medium with comparable claims, high across languages and providers | A0 diagnostic evidence or A1 review recommendation |
| [EVA-006 · Execution-Based Verification](099-eva-006-execution-based-verification.md) | Evaluation | A · Adaptation of a conventional engineering pattern | Practiced | Medium for pure functions, high for external side effects | A0 evidence production with no release rights |
| [EVA-007 · Continuous Evaluation](100-eva-007-continuous-evaluation.md) | Evaluation | A · Adaptation of a conventional engineering pattern | Practiced | Medium for a single cohort, high for delayed multi-tenant outcomes | A0 monitoring with an accountable incident owner |
| [EVA-008 · Regression Evaluation](101-eva-008-regression-evaluation.md) | Evaluation | A · Adaptation of a conventional engineering pattern | Practiced | Medium for fixed inputs, high with changing external dependencies | A0 release evidence and A1 recommendation |
| [EVA-009 · Outcome-Based Evaluation](102-eva-009-outcome-based-evaluation.md) | Evaluation | D · Editorial synthesis | Proposed | High when records span multiple systems | A0 measurement with human ownership of resulting changes |


## Reliability and Resilience

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [REL-001 · Bounded Retry](103-rel-001-bounded-retry.md) | Runtime | A · Adaptation of a conventional engineering pattern | Established | Low for one read adapter, high across nested clients | A1 through A3 within the original operation's authority |
| [REL-002 · Deadline Propagation](104-rel-002-deadline-propagation.md) | Runtime | A · Adaptation of a conventional engineering pattern | Practiced | Medium for serial calls, high for fan-out and queued work | A0 through A3 subject to the original operation boundary |
| [REL-003 · Circuit Breaker](105-rel-003-circuit-breaker.md) | Runtime | A · Adaptation of a conventional engineering pattern | Established | Medium locally, high with distributed coordination | A0 through A3 with the original authorization unchanged |
| [REL-004 · Graceful Degradation](106-rel-004-graceful-degradation.md) | Runtime | A · Adaptation of a conventional engineering pattern | Established | Medium when response components can be separated | A0 information only in this design |
| [REL-005 · Dependency Fallback](107-rel-005-dependency-fallback.md) | Runtime | A · Adaptation of a conventional engineering pattern | Practiced | High across trust boundaries and replicated data | A0 or A1 reads here, mutations require a separate effect contract |
| [REL-006 · Loop Detection](108-rel-006-loop-detection.md) | Runtime | D · Editorial synthesis | Proposed | Medium for typed reads, high for open-ended tasks | A1 through A3 within an already authorized task |
| [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Runtime | D · Editorial synthesis | Proposed | Medium for one worker, high with shared concurrent budgets | A1 through A3 within separately granted action permissions |
| [REL-008 · Dead-Letter Queue](110-rel-008-dead-letter-queue.md) | Runtime | A · Adaptation of a conventional engineering pattern | Established | Medium for one queue, high across effects and ordered streams | A1 diagnosis and A2 approved replay in this example |
| [REL-009 · Bulkhead](111-rel-009-bulkhead.md) | Runtime | A · Adaptation of a conventional engineering pattern | Established | Medium for fixed pools, high across shared downstream quotas | A0 through A3 with unchanged application permissions |
| [REL-010 · Backpressure](112-rel-010-backpressure.md) | Runtime | A · Adaptation of a conventional engineering pattern | Practiced | Medium for one producer, high across independent publishers | A0 through A3 without changing the permitted action |


## Security, Safety and Governance

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [SEC-001 · Policy-Enforced Execution](113-sec-001-policy-enforced-execution.md) | Governance | A · Adaptation of a conventional engineering pattern | Practiced | Medium at one service boundary, high across distributed writers | A1 proposals, A2 approved actions and A3 scoped operations |
| [SEC-002 · Identity Propagation](114-sec-002-identity-propagation.md) | Governance | A · Adaptation of a conventional engineering pattern | Established | Medium within one trust domain, high across intermediaries | A0 through A3 with a distinct actor for delegated operations |
| [SEC-003 · Delegated Authorization](115-sec-003-delegated-authorization.md) | Governance | A · Adaptation of a conventional engineering pattern | Established | High across independent identity and resource domains | A1 evidence gathering or A2 and A3 actions under separately defined grants |
| [SEC-004 · Untrusted Content Isolation](116-sec-004-untrusted-content-isolation.md) | Governance | D · Editorial synthesis | Proposed | Medium for read-only previews, high across multi-step workflows | A0 preview and A1 candidate annotations with no effect authority |
| [SEC-005 · Input and Output Guardrails](117-sec-005-input-and-output-guardrails.md) | Governance | P · Documented agent practice | Practiced | Medium with two inspection points and an exception queue | A1 draft, A2 release following approval in this example |
| [SEC-006 · Tenant Isolation](118-sec-006-tenant-isolation.md) | Governance | A · Adaptation of conventional engineering | Practiced | High across independent stores and asynchronous workers | A0–A3 wherever a tenant owns resources, A0 lookup here |
| [SEC-007 · Sensitive Data Redaction](119-sec-007-sensitive-data-redaction.md) | Governance | A · Conventional engineering adaptation | Established | Low for fixed fields, high for free text and reversible mappings | A0–A3 as a constraint on information flow |
| [SEC-008 · Immutable Audit Trail](120-sec-008-immutable-audit-trail.md) | Governance | A · Adaptation of conventional engineering | Established | High across independent writers, retention owners and reviewers | A0–A3 where evidence is required, A2 in the example |
| [SEC-009 · Emergency Stop](121-sec-009-emergency-stop.md) | Governance | A · Conventional engineering adaptation | Practiced | High when several systems can commit effects | A1–A3 for affected capabilities, A2 controlled restart here |


## Model Routing, Performance and AI FinOps

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [FIN-001 · Model Routing](122-fin-001-model-routing.md) | Model gateway | E · Research-derived structure | Emerging for learned selection, mature rule mechanisms | Medium with approved profiles and a gateway | A0–A3 within the authority of the calling operation |
| [FIN-002 · Model Cascading](123-fin-002-model-cascading.md) | Model gateway | E · Research-derived structure | Emerging | Medium for two models with a deterministic acceptance test | A0 extraction or A1 proposal here, downstream effects separately authorized |
| [FIN-003 · Semantic Caching](124-fin-003-semantic-caching.md) | Model gateway | E · Research-derived structure | Emerging | Medium for a curated FAQ, high for changing permissions | A0 informational answers in this example |
| [FIN-004 · Prompt Caching](125-fin-004-prompt-caching.md) | Model gateway | P · Documented model-serving practice | Practiced | Medium for supported managed inference | A0–A3 under the original request permissions |
| [FIN-005 · Cost-Aware Planning](126-fin-005-cost-aware-planning.md) | Model gateway | D · Editorial synthesis | Proposed | Medium for finite alternatives and shared reservations | A1 recommendation, A2 or A3 execution under separate permission |
| [FIN-006 · Latency-Aware Scheduling](127-fin-006-latency-aware-scheduling.md) | Model gateway | D · Editorial synthesis | Proposed | Medium for independent reads, high across heterogeneous queues | A0 status response here, A1–A3 with all required gates preserved |
| [FIN-007 · Request Batching](128-fin-007-request-batching.md) | Model gateway | A · Adaptation of conventional engineering | Established | Medium for a local queue, high with durable job recovery | A0 classification in this example, separate authority for later actions |
| [FIN-008 · Cost per Successful Outcome](129-fin-008-cost-per-successful-outcome.md) | Model gateway | D · Editorial synthesis | Proposed | Medium for case-level costing, high across delayed business systems | A0 decision support, independent of execution autonomy |


## Observability and Production Operations

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [OPS-001 · Distributed Agent Tracing](130-ops-001-distributed-agent-tracing.md) | Operations | A · Conventional engineering adaptation | Established | Medium across synchronous services, high across detached jobs | A0–A3 as an observation mechanism |
| [OPS-002 · Trajectory Monitoring](131-ops-002-trajectory-monitoring.md) | Operations | D · Editorial synthesis | Proposed | Medium for ordered events, high for concurrent workflows | A0–A3 with a separate contract for each operation |
| [OPS-003 · Tool Call Observability](132-ops-003-tool-call-observability.md) | Operations | D · Editorial synthesis | Proposed | Medium with one adapter, high with nested retries or parallel dispatch | A0–A3 wherever a runtime invokes a tool |
| [OPS-004 · Context Provenance Tracking](133-ops-004-context-provenance-tracking.md) | Operations | D · Editorial synthesis | Proposed | Medium | A0–A3, subject to the operation’s grant |
| [OPS-005 · Cost Attribution](134-ops-005-cost-attribution.md) | Operations | A · Adaptation | Practiced | Medium | A0–A3, subject to the operation’s grant |
| [OPS-006 · Production Feedback Loop](135-ops-006-production-feedback-loop.md) | Operations | A · Adaptation | Established | Medium | A0–A3, subject to the operation’s grant |
| [OPS-007 · Shadow Deployment](136-ops-007-shadow-deployment.md) | Operations | A · Adaptation | Established | High | A0–A3, subject to the operation’s grant |
| [OPS-008 · Canary Deployment](137-ops-008-canary-deployment.md) | Operations | A · Adaptation | Established | Medium | A0–A3, subject to the operation’s grant |


## Enterprise Agent Platform Architecture

| Pattern | First layer | Type | Maturity | Implementation effort | Supported use |
| --- | --- | --- | --- | --- | --- |
| [PLT-001 · Enterprise Agent Gateway](138-plt-001-enterprise-agent-gateway.md) | Platform | A · Adaptation | Practiced | High | A0–A3, subject to the operation’s grant |
| [PLT-002 · Agent Registry](139-plt-002-agent-registry.md) | Platform | A · Adaptation | Practiced | Medium | A0–A3, subject to the operation’s grant |
| [PLT-003 · Agent Factory](140-plt-003-agent-factory.md) | Platform | D · Editorial synthesis | Proposed | Medium | A0–A3, subject to the operation’s grant |
| [PLT-004 · Enterprise Context Layer](141-plt-004-enterprise-context-layer.md) | Platform | D · Editorial synthesis | Proposed | High | A0–A3, subject to the operation’s grant |
| [PLT-005 · Control Plane and Data Plane Separation](142-plt-005-control-plane-and-data-plane-separation.md) | Platform | A · Adaptation | Practiced | High | A0–A3, subject to the operation’s grant |
| [PLT-006 · Agent Lifecycle Management](143-plt-006-agent-lifecycle-management.md) | Platform | D · Editorial synthesis | Proposed | High | A0–A3, subject to the operation’s grant |
| [PLT-007 · Federated Agent Architecture](144-plt-007-federated-agent-architecture.md) | Platform | D · Editorial synthesis | Proposed | High | A0–A3, subject to the operation’s grant |


## Local override record

| Field | Example |
| --- | --- |
| Pattern and version | KNO-001, pilot 2 |
| New condition | Separate permission domains and a shared result cache |
| Revised effort and owner | High, retrieval lead and identity lead |
| Highest permitted effect | Present an attributed draft to the requester |
| Measured constraints | Record tail latency, per-answer spend and stale-grant failures separately |
| Release evidence | Revoke access between retrieval and display, then demonstrate suppression |
| Review trigger | New corpus, new audience or a write-capable tool |

Attach a measured load profile and the operation-level grant to this record. A passing load test cannot compensate for a permission failure.

---

[← Previous](appendix-b-problem-to-pattern-index.md) · [Contents](../../README.md) · [Next →](appendix-d-pattern-comparison-matrix.md)
