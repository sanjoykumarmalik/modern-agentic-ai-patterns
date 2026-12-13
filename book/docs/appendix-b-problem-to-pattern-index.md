---
id: appendix-b-problem-to-pattern-index
title: "Appendix B · Problem-to-Pattern Index"
sidebar_label: "B · Problem-to-Pattern Index"
sidebar_position: 174
---

# Appendix B · Problem-to-Pattern Index

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Start with the incident

Ask the operator to finish this sentence. “I expected ___ after ___, but the system recorded ___.” Search the customer routes for the workflow or scan the alphabetical list for the task. Each entry gives a first candidate and an observable responsibility. A match starts an investigation. Run the current process on the same case before changing the design.

| Report from the field | Discriminating question | First check |
| --- | --- | --- |
| The answer is wrong | Did the permitted passage reach the draft? | Missing passage → KNO-001. Unsupported claim despite passage → KNO-010 |
| The tool failed | Did it reject the shape, return unusable data or commit without a reply? | TOL-001, TOL-006 or TOL-007 respectively |
| We lost the case | Did the process lose its position or did the recipient never accept ownership? | EXE-005 for recovery, MAC-004 for transfer |
| The agent is slow | Is time spent in queue, repeated calls or waiting after a deadline? | REL-010, REL-006 or REL-002 respectively |
| Costs doubled | Did volume rise or did completed outcomes fall? | Join OPS-005 spend to EVA-009 outcomes through FIN-008 |
| The wrong customer saw a result | Can a request retrieve another tenant’s artifact? | Suspend the affected route, preserve evidence and test SEC-006 before reopening |

## Customer routes

Each row points to a field exercise. Read the codes as a shortlist. An existing service may already fulfill one or more responsibilities.

| Scenario | Required work | Shortlist | Measure |
| --- | --- | --- | --- |
| [Customer Service and Return Exceptions](157-customer-service-and-return-exceptions.md) | Check the order, apply return rules and route disputed cases to staff | ARC-006, KNO-001, HUM-004 | Resolved without reopening. |
| [Enterprise Knowledge Assistant](158-enterprise-knowledge-assistant.md) | Search permitted manuals, verify citations and abstain on missing evidence | SEC-006, KNO-001, KNO-010 | Supported answers per eligible question. |
| [Software Engineering Agent](159-software-engineering-agent.md) | Plan a change, run isolated tests and submit a reviewable patch | PLN-001, TOL-008, EVA-006 | Accepted changes without regression. |
| [IT Incident Investigation and Remediation](160-it-incident-investigation-and-remediation.md) | Correlate signals, propose a runbook and check recovery after approved execution | REA-001, HUM-003, REL-002 | Time to verified restoration. |
| [Financial Document Processing](161-financial-document-processing.md) | Extract fields, reconcile totals and queue exceptions before posting | CTX-010, EVA-003, HUM-004 | Correct postings per invoice. |
| [Insurance Claims Intake](162-insurance-claims-intake.md) | Assemble evidence, flag omissions and send a case pack to an adjuster | KNO-009, HUM-001, SEC-008 | Complete packs on first review. |
| [Healthcare Administration](163-healthcare-administration.md) | Check referral completeness and route missing paperwork to authorized staff | SEC-007, EVA-003, HUM-004 | Referrals accepted without rework. |
| [Supply Chain Exceptions](164-supply-chain-exceptions.md) | Detect a shortage, refresh the supply plan and release obsolete reservations | EXE-003, PLN-003, EXE-007 | Orders fulfilled by commitment date. |
| [Procurement Approvals](165-procurement-approvals.md) | Collect bids, apply a comparison rubric and separate proposal from approval | EXE-008, HUM-006, SEC-008 | Compliant purchase orders per request. |
| [Regulatory Compliance Assistance](166-regulatory-compliance-assistance.md) | Select the applicable policy version, link evidence and request expert review | KNO-011, KNO-010, HUM-001 | Evidence packs accepted by reviewers. |
| [Enterprise Research Assistant](167-enterprise-research-assistant.md) | Divide research, reconcile conflicting sources and stop at the agreed budget | MAC-001, KNO-007, REL-007 | Verified findings per research hour. |
| [Sales and Lead Qualification](168-sales-and-lead-qualification.md) | Resolve account context, validate qualification fields and transfer ownership | MEM-001, EVA-003, MAC-004 | Qualified leads accepted by sales. |
| [Appointment Scheduling](169-appointment-scheduling.md) | Offer slots, confirm intent and reconcile a timeout against the booking record | HUM-003, TOL-007, EXE-005 | Unique confirmed bookings per intent. |
| [Data Engineering and Analytics](170-data-engineering-and-analytics.md) | Build a dependency graph, validate a query on fixtures and publish reviewed results | PLN-004, EXE-002, EVA-006 | Correct reports delivered on time. |
| [Enterprise Employee Onboarding](171-enterprise-employee-onboarding.md) | Coordinate access requests, suspend for decisions and reverse partial grants | EXE-006, SEC-003, EXE-007 | Complete and correct access by start date. |
| [Operating a Multi-Agent Enterprise Platform](172-operating-a-multi-agent-enterprise-platform.md) | Register domain agents, enforce tenant scope and roll out a version by cohort | PLT-002, PLT-007, SEC-006, OPS-008 | Successful isolated runs per tenant. |


## Task lookup

Use the verb and object from the task. For a failure in a larger workflow, search for the smallest failed step.

| Task or symptom | Investigate | Evidence of fit |
| --- | --- | --- |
| Answer product policy questions | [KNO-001 · Retrieval-Augmented Generation](060-kno-001-retrieval-augmented-generation.md) | Condition generation on passages fetched for the request. |
| Apply a reviewed support playbook | [MEM-004 · Procedural Memory](055-mem-004-procedural-memory.md) | Retrieve approved task methods as reusable instructions. |
| Approve a contract revision | [HUM-003 · Approval Gate](090-hum-003-approval-gate.md) | Bind expiring consent to the exact proposed operation before commit. |
| Assemble a locale-specific response | [CTX-003 · Dynamic Prompt Assembly](036-ctx-003-dynamic-prompt-assembly.md) | Bind versioned instructions to validated runtime fields. |
| Assign simple labeling to a smaller model | [FIN-001 · Model Routing](122-fin-001-model-routing.md) | Select an eligible model before inference using task and service constraints. |
| Attribute a delegated lookup | [SEC-002 · Identity Propagation](114-sec-002-identity-propagation.md) | Carry verified user and actor identities across service boundaries. |
| Audit a policy summary | [KNO-010 · Citation Verification](069-kno-010-citation-verification.md) | Check each claim against the passage it cites and flag unsupported text. |
| Avoid repeating a failed repair | [REA-002 · Reflection](020-rea-002-reflection.md) | Retain a critique of a failed attempt to guide the next trial. |
| Block an out-of-scope update | [SEC-001 · Policy-Enforced Execution](113-sec-001-policy-enforced-execution.md) | Evaluate the precise action and current context at the enforcement point. |
| Break down a regional rollout | [PLN-002 · Hierarchical Planning](029-pln-002-hierarchical-planning.md) | Refine abstract objectives into executable tasks at successive levels. |
| Build a dataset refresh plan | [PLN-004 · Dependency-Aware Planning](031-pln-004-dependency-aware-planning.md) | Derive prerequisite edges from required inputs and produced outputs. |
| Cap open-ended research | [REL-007 · Execution Budget](109-rel-007-execution-budget.md) | Reserve and debit finite step, token, time and spend allowances before dispatch. |
| Check prerequisites for a service change | [PLN-006 · Plan Validation](033-pln-006-plan-validation.md) | Reject an infeasible or disallowed plan before admitting its first step. |
| Check proposed invoice totals | [REA-008 · Generate and Verify](026-rea-008-generate-and-verify.md) | Accept a candidate only after it passes an independent check. |
| Check translation fidelity | [EVA-005 · Cross-Model Verification](098-eva-005-cross-model-verification.md) | Use a separate model to challenge a proposed answer and surface disagreement. |
| Choose a support automation policy | [FIN-008 · Cost per Successful Outcome](129-fin-008-cost-per-successful-outcome.md) | Compare policies using total attributable cost divided by verified successes. |
| Choose ticket history excerpts | [CTX-004 · Context Selection](037-ctx-004-context-selection.md) | Rank eligible material for relevance to the current decision. |
| Classify mail inside a fixed intake process | [ARC-003 · Workflow with Agent Steps](014-arc-003-workflow-with-agent-steps.md) | Fix the process transitions and delegate only designated steps. |
| Classify overnight correspondence | [FIN-007 · Request Batching](128-fin-007-request-batching.md) | Group compatible independent requests within a waiting limit. |
| Combine compatible partial summaries | [REA-006 · Graph of Thoughts](024-rea-006-graph-of-thoughts.md) | Merge and transform intermediate candidates through a graph of operations. |
| Combine specialist labels | [MAC-008 · Agent Voting](078-mac-008-agent-voting.md) | Apply a voting rule and abstention threshold to independent decisions. |
| Compare a new planner offline from user decisions | [OPS-007 · Shadow Deployment](136-ops-007-shadow-deployment.md) | Mirror permitted inputs to a side-effect-free candidate. |
| Compare two warranty policies | [KNO-009 · Query Decomposition](068-kno-009-query-decomposition.md) | Break a compound question into separately retrievable evidence needs. |
| Control a queue surge | [REL-010 · Backpressure](112-rel-010-backpressure.md) | Signal producers to slow or defer work as downstream capacity falls. |
| Control access to write APIs | [TOL-005 · Tool Execution Gateway](048-tol-005-tool-execution-gateway.md) | Route calls through a common enforcement and dispatch boundary. |
| Coordinate independently governed business units | [PLT-007 · Federated Agent Architecture](144-plt-007-federated-agent-architecture.md) | Allow domain-owned agents to cooperate under shared contracts and local policy. |
| Coordinate regional reviews | [MAC-003 · Hierarchical Agent Teams](073-mac-003-hierarchical-agent-teams.md) | Delegate control through nested teams with local decision rights. |
| Correlate incomplete incident evidence | [MAC-006 · Blackboard](076-mac-006-blackboard.md) | Allow independent specialists to react to gaps in a shared solution. |
| Detect declining answer usefulness | [EVA-007 · Continuous Evaluation](100-eva-007-continuous-evaluation.md) | Sample live outputs and assess them against a stable rubric. |
| Discover newly onboarded operations | [TOL-003 · Tool Registry and Discovery](046-tol-003-tool-registry-and-discovery.md) | Publish versioned capabilities for runtime lookup. |
| Emit a machine-readable ticket | [CTX-010 · Structured Output Enforcement](043-ctx-010-structured-output-enforcement.md) | Constrain and validate generated records against a typed contract. |
| Escalate disputed returns | [HUM-004 · Human Escalation](091-hum-004-human-escalation.md) | Route unresolved cases with evidence to a responsible queue. |
| Experiment with selective grounding | [KNO-004 · Self-RAG](063-kno-004-self-rag.md) | Use trained reflection tokens to decide retrieval and assess generation. |
| Explain a stale response | [OPS-004 · Context Provenance Tracking](133-ops-004-context-provenance-tracking.md) | Record source versions and selection decisions without copying sensitive text. |
| Extract terms then draft a summary | [CTX-001 · Prompt Chaining](034-ctx-001-prompt-chaining.md) | Pass a checked intermediate artifact between fixed model stages. |
| Filter unsuitable generated messages | [SEC-005 · Input and Output Guardrails](117-sec-005-input-and-output-guardrails.md) | Check content at ingress and egress with explicit block or review outcomes. |
| Find a slow connector | [OPS-003 · Tool Call Observability](132-ops-003-tool-call-observability.md) | Record sanitized call outcomes, retries and dependency timings. |
| Find an approved specialist | [PLT-002 · Agent Registry](139-plt-002-agent-registry.md) | Publish owned versioned agent contracts with deployment status. |
| Find exact error codes and related symptoms | [KNO-008 · Hybrid Retrieval](067-kno-008-hybrid-retrieval.md) | Fuse lexical and vector rankings for the same information need. |
| Find recurring issues across reports | [KNO-005 · GraphRAG](064-kno-005-graphrag.md) | Build entity communities and aggregate their summaries to answer global questions. |
| Flag abnormal tool repetition | [OPS-002 · Trajectory Monitoring](131-ops-002-trajectory-monitoring.md) | Compare observed action sequences with expected paths and bounds. |
| Forget obsolete contact data | [MEM-007 · Memory Expiration](058-mem-007-memory-expiration.md) | Retire records and derived copies according to explicit lifecycle rules. |
| Gate a prompt update | [EVA-008 · Regression Evaluation](101-eva-008-regression-evaluation.md) | Replay fixed cases against candidate and baseline under a release rule. |
| Gather regional quotes | [EXE-008 · Fan-Out and Fan-In](086-exe-008-fan-out-and-fan-in.md) | Dispatch independent work and join under a completeness rule. |
| Graduate from draft to limited dispatch | [HUM-005 · Progressive Autonomy](092-hum-005-progressive-autonomy.md) | Expand permitted actions only after evidence meets release thresholds. |
| Grant temporary case access | [SEC-003 · Delegated Authorization](115-sec-003-delegated-authorization.md) | Issue narrowly scoped authority to act for a principal. |
| Improve specification completeness | [EVA-001 · Evaluator-Optimizer](094-eva-001-evaluator-optimizer.md) | Feed criterion-specific feedback to a generator until a threshold or limit is reached. |
| Inspect a large build log | [CTX-006 · Context Offloading](039-ctx-006-context-offloading.md) | Keep large artifacts outside the prompt and pass scoped handles. |
| Inspect records before selecting a diagnostic step | [REA-001 · ReAct](019-rea-001-react.md) | Alternate a proposed action with external evidence to update the next choice. |
| Interpret incoming equipment alerts | [ARC-004 · Reactive Agent](015-arc-004-reactive-agent.md) | Choose a local response from the current signal without maintaining a plan. |
| Interpret nested business rules | [REA-007 · Least-to-Most Reasoning](025-rea-007-least-to-most-reasoning.md) | Solve simpler subproblems first and reuse their results in harder ones. |
| Investigate a cross-system discrepancy | [KNO-002 · Agentic Retrieval](061-kno-002-agentic-retrieval.md) | Let the controller inspect evidence and choose subsequent searches. |
| Investigate an unfamiliar outage | [ARC-002 · Autonomous Agent Loop](013-arc-002-autonomous-agent-loop.md) | Reassess the next action after each observation until a stop rule fires. |
| Isolate malformed intake events | [REL-008 · Dead-Letter Queue](110-rel-008-dead-letter-queue.md) | Quarantine exhausted messages for diagnosis and controlled redrive. |
| Keep an interactive response within budget | [REL-002 · Deadline Propagation](104-rel-002-deadline-propagation.md) | Pass remaining time to downstream calls and cancel stale work. |
| Keep runs isolated from administrative changes | [PLT-005 · Control Plane and Data Plane Separation](142-plt-005-control-plane-and-data-plane-separation.md) | Distribute versioned operating policy independently of request processing. |
| Localize tail latency | [OPS-001 · Distributed Agent Tracing](130-ops-001-distributed-agent-tracing.md) | Correlate model, tool and worker spans within a run. |
| Look up order status | [TOL-001 · Typed Tool Invocation](044-tol-001-typed-tool-invocation.md) | Translate an action proposal into checked arguments for a named operation. |
| Measure durable ticket resolution | [EVA-009 · Outcome-Based Evaluation](102-eva-009-outcome-based-evaluation.md) | Join run records to confirmed business events before counting success. |
| Merge separate checks on a case | [MEM-005 · Shared Working State](056-mem-005-shared-working-state.md) | Coordinate concurrent updates through versioned common records. |
| Move a support case to billing | [MAC-004 · Agent Handoff](074-mac-004-agent-handoff.md) | Transfer active ownership with a bounded case record. |
| Navigate a policy manual | [CTX-008 · Progressive Context Disclosure](041-ctx-008-progressive-context-disclosure.md) | Expose an outline first and fetch detail on demand. |
| Navigate hundreds of connectors | [TOL-002 · Dynamic Tool Selection](045-tol-002-dynamic-tool-selection.md) | Shortlist suitable permitted tools before requesting a call. |
| Offer source links during model failure | [REL-004 · Graceful Degradation](106-rel-004-graceful-degradation.md) | Return an explicitly limited safe service when full completion is unavailable. |
| Onboard a new product team | [PLT-003 · Agent Factory](140-plt-003-agent-factory.md) | Generate deployable agent projects from tested templates and controls. |
| One desk resolves a ticket | [ARC-001 · Single Agent](012-arc-001-single-agent.md) | Give one controller ownership of tool choice and completion. |
| Permit drafts but restrict dispatch | [ARC-007 · Bounded Autonomy](018-arc-007-bounded-autonomy.md) | Constrain the permitted action space by scope and consequence. |
| Plan shifting delivery slots | [PLN-005 · Rolling-Horizon Planning](032-pln-005-rolling-horizon-planning.md) | Commit only near-term steps and revisit distant choices at each horizon. |
| Prepare a migration checklist | [PLN-001 · Plan-and-Execute](028-pln-001-plan-and-execute.md) | Produce a reviewable action sequence before dispatching work. |
| Prepare a multidomain assessment | [MAC-001 · Orchestrator-Worker](071-mac-001-orchestrator-worker.md) | Create request-specific assignments and synthesize returned results. |
| Prevent a long attachment displacing instructions | [CTX-009 · Context Budgeting](042-ctx-009-context-budgeting.md) | Reserve input capacity by content class and protect response headroom. |
| Prevent cross-customer recall | [SEC-006 · Tenant Isolation](118-sec-006-tenant-isolation.md) | Scope storage, retrieval and execution to an independently verified tenant. |
| Prevent recurrence of disputed answers | [OPS-006 · Production Feedback Loop](135-ops-006-production-feedback-loop.md) | Convert reviewed field failures into versioned regression cases. |
| Process an untrusted attachment | [SEC-004 · Untrusted Content Isolation](116-sec-004-untrusted-content-isolation.md) | Separate external instructions from control inputs and constrain consequential sinks. |
| Protect an overloaded search service | [REL-003 · Circuit Breaker](105-rel-003-circuit-breaker.md) | Stop repeated calls to a failing dependency until a probe succeeds. |
| Protect interactive work from batch tasks | [REL-009 · Bulkhead](111-rel-009-bulkhead.md) | Partition capacity so a failing workload cannot exhaust all workers. |
| Recall approved contact preferences | [MEM-003 · Semantic Memory](054-mem-003-semantic-memory.md) | Maintain sourced facts independent of individual exchanges. |
| Reconcile invoice line sums | [EVA-003 · Deterministic Validation](096-eva-003-deterministic-validation.md) | Reject candidates violating explicit domain invariants. |
| Reconstruct approval history | [SEC-008 · Immutable Audit Trail](120-sec-008-immutable-audit-trail.md) | Retain protected action evidence under a defined retention policy. |
| Recover a stalled investigation | [MAC-002 · Supervisor Agent](072-mac-002-supervisor-agent.md) | Inspect ongoing work and intervene or redirect specialists. |
| Recover a throttled lookup | [REL-001 · Bounded Retry](103-rel-001-bounded-retry.md) | Retry transient faults with capped attempts, backoff and jitter. |
| Recover an incomplete order | [ARC-005 · Goal-Driven Agent](016-arc-005-goal-driven-agent.md) | Test candidate actions against an explicit desired end state. |
| Recover from irrelevant hits | [KNO-003 · Corrective Retrieval](062-kno-003-corrective-retrieval.md) | Grade retrieved evidence and trigger a repair route when inadequate. |
| Reject a mismatched account response | [TOL-006 · Tool Result Validation](049-tol-006-tool-result-validation.md) | Check returned data for schema, scope and freshness before reuse. |
| Release a reservation after failed fulfillment | [EXE-007 · Saga and Compensation](085-exe-007-saga-and-compensation.md) | Coordinate local commits and define recovery for completed steps. |
| Repair missing report fields | [REA-004 · Self-Refinement](022-rea-004-self-refinement.md) | Have the generator critique and revise its own draft within a fixed budget. |
| Repeat a long instruction set | [FIN-004 · Prompt Caching](125-fin-004-prompt-caching.md) | Reuse supported processing of a stable prefix across distinct requests. |
| Replace an unavailable model endpoint | [REL-005 · Dependency Fallback](107-rel-005-dependency-fallback.md) | Switch to a compatible authorized backup after failure. |
| Report tenant spend | [OPS-005 · Cost Attribution](134-ops-005-cost-attribution.md) | Allocate model and shared execution charges to workload owners. |
| Reprocess ambiguous forms | [FIN-002 · Model Cascading](123-fin-002-model-cascading.md) | Escalate a failed quality check to a more capable eligible model. |
| Request a language review | [MAC-005 · Agent Delegation](075-mac-005-agent-delegation.md) | Lend a specialist a scoped task while retaining responsibility. |
| Resolve ambiguous numerical extraction | [REA-003 · Self-Consistency](021-rea-003-self-consistency.md) | Aggregate independent samples by normalized final answer. |
| Resolve an ambiguous record match | [HUM-001 · Human-in-the-Loop](088-hum-001-human-in-the-loop.md) | Require human input to complete a decision that lacks machine-readable evidence. |
| Resolve duplicate preferences | [MEM-006 · Memory Consolidation](057-mem-006-memory-consolidation.md) | Reconcile repeated observations into curated durable records. |
| Resolve follow-up references | [MEM-001 · Session Memory](052-mem-001-session-memory.md) | Retain conversational facts only within a scoped session. |
| Respond to stock changes | [EXE-003 · Event-Driven Execution](081-exe-003-event-driven-execution.md) | Start or advance work from a correlated event. |
| Resume a long review | [MEM-008 · State Checkpointing](059-mem-008-state-checkpointing.md) | Persist a consistent execution snapshot at a recovery boundary. |
| Retire an incompatible tool contract | [PLT-006 · Agent Lifecycle Management](143-plt-006-agent-lifecycle-management.md) | Promote, pin and retire complete agent versions with rollback rules. |
| Retry a booking after a lost reply | [TOL-007 · Idempotent Tool Execution](050-tol-007-idempotent-tool-execution.md) | Bind a business intent key to its payload and prior result. |
| Return a timely quote | [FIN-006 · Latency-Aware Scheduling](127-fin-006-latency-aware-scheduling.md) | Schedule or omit optional work according to remaining time and critical path. |
| Reuse a previous resolution path | [MEM-002 · Episodic Memory](053-mem-002-episodic-memory.md) | Recall prior events with their circumstances and outcomes. |
| Reuse governed customer context | [PLT-004 · Enterprise Context Layer](141-plt-004-enterprise-context-layer.md) | Provide permission-aware context assembly through shared interfaces. |
| Review conflicting classifications | [REA-009 · Adaptive Reasoning](027-rea-009-adaptive-reasoning.md) | Spend additional inference effort only on unresolved decisions. |
| Review vendor master changes | [HUM-006 · Maker-Checker](093-hum-006-maker-checker.md) | Require an independent reviewer distinct from the proposer. |
| Roll out a prompt revision | [OPS-008 · Canary Deployment](137-ops-008-canary-deployment.md) | Expose a small cohort and expand only while release criteria hold. |
| Run a proposed data transformation | [TOL-008 · Sandboxed Tool Execution](051-tol-008-sandboxed-tool-execution.md) | Run generated operations inside a disposable restricted environment. |
| Run independent data checks | [EXE-002 · DAG Execution](080-exe-002-dag-execution.md) | Dispatch ready nodes after their prerequisites succeed. |
| Sanitize trace payloads | [SEC-007 · Sensitive Data Redaction](119-sec-007-sensitive-data-redaction.md) | Remove or tokenize restricted values before crossing a boundary. |
| Score response relevance | [EVA-002 · LLM-as-a-Judge](095-eva-002-llm-as-a-judge.md) | Apply a calibrated model rubric to outputs requiring interpretation. |
| Search departmental indexes | [KNO-007 · Federated Retrieval](066-kno-007-federated-retrieval.md) | Query independently governed sources and merge permitted results. |
| Search feasible scheduling choices | [REA-005 · Tree of Thoughts](023-rea-005-tree-of-thoughts.md) | Explore alternative partial solutions and prune weak branches. |
| Select a complaint template | [CTX-002 · Prompt Routing](035-ctx-002-prompt-routing.md) | Dispatch a task to the instruction set suited to its class. |
| Select a research depth | [FIN-005 · Cost-Aware Planning](126-fin-005-cost-aware-planning.md) | Compare feasible plans by expected total spend before committing. |
| Send entitlement questions to the contract index | [KNO-011 · Knowledge Source Routing](070-kno-011-knowledge-source-routing.md) | Choose an authoritative collection by question type and scope. |
| Separate independent document reviews | [CTX-007 · Context Isolation](040-ctx-007-context-isolation.md) | Give each subtask a separate working context and export only agreed results. |
| Serve recurring public questions | [FIN-003 · Semantic Caching](124-fin-003-semantic-caching.md) | Reuse an eligible prior answer when meaning, permissions and freshness match. |
| Shorten a long service transcript | [CTX-005 · Context Compression](038-ctx-005-context-compression.md) | Replace verbose history with a compact representation preserving key facts. |
| Standard versus exceptional returns | [ARC-006 · Deterministic Fast Path](017-arc-006-deterministic-fast-path.md) | Resolve known cases in rules and divert ambiguous cases to an agent. |
| Stop repeated empty searches | [REL-006 · Loop Detection](108-rel-006-loop-detection.md) | Detect repeated action and state combinations without meaningful progress. |
| Stress-test competing interpretations | [MAC-007 · Multi-Agent Debate](077-mac-007-multi-agent-debate.md) | Exchange counterarguments before an adjudicated choice. |
| Submit a long report request | [EXE-004 · Asynchronous Job](082-exe-004-asynchronous-job.md) | Return a job handle while workers process queued work. |
| Summarize many reports | [EXE-009 · Map-Reduce](087-exe-009-map-reduce.md) | Partition a large input and reduce partial outputs into a final result. |
| Supervise a reversible batch update | [HUM-002 · Human-on-the-Loop](089-hum-002-human-on-the-loop.md) | Expose live activity with a practical intervention window. |
| Supplier withdraws stock | [PLN-003 · Dynamic Replanning](030-pln-003-dynamic-replanning.md) | Invalidate affected steps and replace them when assumptions change. |
| Support two CRM systems | [TOL-004 · Tool Adapter](047-tol-004-tool-adapter.md) | Translate a stable domain contract to provider-specific interfaces. |
| Survive a worker restart | [EXE-005 · Durable Execution](083-exe-005-durable-execution.md) | Record progress so interrupted work can resume without blindly repeating effects. |
| Suspend a faulty connector | [SEC-009 · Emergency Stop](121-sec-009-emergency-stop.md) | Revoke admission and fence pending actions within a specified scope. |
| Test generated code | [EVA-006 · Execution-Based Verification](099-eva-006-execution-based-verification.md) | Run a candidate against controlled fixtures and inspect outcomes. |
| Trace a part to its vendor policy | [KNO-006 · Multi-Hop Retrieval](065-kno-006-multi-hop-retrieval.md) | Use one retrieved fact as the key for a subsequent lookup. |
| Track a claims case | [EXE-001 · State Machine](079-exe-001-state-machine.md) | Enforce legal transitions and explicit terminal states. |
| Triage uncertain field extraction | [EVA-004 · Confidence-Based Routing](097-eva-004-confidence-based-routing.md) | Use calibrated error estimates to choose acceptance or further review. |
| Unify access to internal agents | [PLT-001 · Enterprise Agent Gateway](138-plt-001-enterprise-agent-gateway.md) | Admit and route run requests through a shared policy boundary. |
| Wait for missing evidence | [EXE-006 · Interrupt and Resume](084-exe-006-interrupt-and-resume.md) | Suspend work at an explicit wait and validate the resumption signal. |


## Close the investigation

A support lead says that search fails for recently transferred employees. Compare the same document and revision under the old and new authorized roles using synthetic accounts. If the new role has no grant, route to the entitlement owner. If the grant exists but the source router excludes that manual, inspect KNO-011. If retrieval succeeds and the answer cites a different edition, inspect KNO-010. Increasing the number of search results addresses none of those three observations directly.

Record the incident reference, affected cohort, failed invariant, smallest reproducer, proposed owner and a counterexample that would disprove the diagnosis. Keep a control case in which access must remain denied. Recheck both cases after the repair.

---

[← Previous](appendix-a-complete-pattern-quick-reference.md) · [Contents](../../README.md) · [Next →](appendix-c-pattern-classification-matrix.md)
