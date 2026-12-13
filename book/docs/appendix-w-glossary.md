---
id: appendix-w-glossary
title: "Appendix W · Glossary"
sidebar_label: "W · Glossary"
sidebar_position: 195
---

# Appendix W · Glossary

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Reading conventions

These definitions specify how the handbook uses each term. The Architecture Envelope, family identifiers and A0–A3 and R1–R4 scales are conventions for this catalogue. For the execution boundary see [Chapter 004 · Agent Harness, Agent Runtime and Runtime Environment](004-agent-harness-agent-runtime-and-runtime-environment.md). For constraints see [Chapter 009 · The Architecture Envelope for Agentic AI Systems](009-the-architecture-envelope-for-agentic-ai-systems.md). Use Appendix Y to locate individual patterns.

## A–D

| Term | Meaning in the field |
| --- | --- |
| Acceptance criterion | Observable condition agreed before the team evaluates a result. Include population, threshold and evidence source. |
| Action | An operation the system attempts. An attempted action may have no effect or an effect the caller cannot yet confirm. |
| Agent | A system that chooses a next step in light of an objective and observations within an assigned boundary. |
| Agent harness | Code that supplies context, presents allowed tools, interprets proposals and enforces the decision loop. |
| Agent runtime | Execution machinery that manages runs, scheduling, suspension, recovery and lifecycle. |
| Approval | A decision by an authorized party about a specific proposal under stated conditions. |
| Architecture Decision Record (ADR) | Versioned explanation of a consequential choice, alternatives, evidence and consequences. |
| Architecture Envelope | Constraints within which a particular solution is acceptable to its owners. |
| Attempt | One dispatch or execution try within a logical operation. Several attempts may share one intent. |
| Authority | Permission to perform an operation for a subject, target and scope at a particular time. |
| Autonomy | Discretion granted for one operation, from informing through bounded execution. |
| Baseline | The incumbent or simplest viable process evaluated on the same workload. |
| Canary | A limited live release whose outcomes guide expansion or withdrawal. |
| Checkpoint | Saved local execution state from which work can resume. Provider effects need independent evidence. |
| Cohort | Cases grouped under a declared inclusion rule for exposure or measurement. |
| Compensation | A subsequent business action intended to counter a prior effect. It can itself fail. |
| Context | Information made available for a particular decision, subject to selection and access controls. |
| Deadline | Latest acceptable completion time for an operation. Downstream calls inherit the remaining allowance. |
| Delegation | Assignment of work to another participant while the caller retains responsibility for the result. |
| Durable execution | Execution that uses persistent history and recovery rules to continue after interruption. |

## E–M

| Term | Meaning in the field |
| --- | --- |
| Effect | Change in a business or external system, such as creation of a reservation. |
| Escalation | Transfer of an unresolved decision to a responsible person or queue with evidence. |
| Evaluation | Measurement against explicit criteria using fixtures, observations or adjudicated judgments. |
| Evidence | A permitted record that supports a claim, decision or observed outcome. |
| Execution budget | Enforced allowance for time, calls, tokens, spend or another finite resource. |
| Fallback | An alternate dependency or route that still satisfies applicable constraints. |
| Forward Deployed Engineer (FDE) | Engineer working with a customer’s operators and systems to turn a field problem into a supported solution. |
| Gate | Enforced condition for proceeding, such as a verified approval before dispatch. |
| Grounding | Connecting generated claims to supplied evidence that can be checked. |
| Handoff | Transfer of case ownership with explicit acceptance and a path for refusal. |
| Idempotency key | Identifier used under a defined contract to recognize repeat submissions of the same logical operation. |
| Intent | The business operation the requester wants accomplished, independent of individual attempts. |
| Invariant | Property that must remain true across normal execution, failures and recovery. |
| Maturation window | Time allowed for delayed outcomes, such as reopenings, before a case receives its final score. |
| Memory | Information retained for use beyond the immediate decision. It needs an owner, scope and lifecycle. |
| Model Context Protocol (MCP) | Protocol used to expose tools, resources and prompts to applications. The host remains responsible for its access decisions. |

## O–Z

| Term | Meaning in the field |
| --- | --- |
| Observation | A result or event available to the next decision. Its authority and freshness still require assessment. |
| Outcome | Customer-relevant result established through an agreed record and observation window. |
| p95 | The 95th percentile of a specified distribution. State the population, interval and handling of timeouts. |
| Pattern | Reusable arrangement of responsibilities that addresses recurring forces and carries explicit trade-offs. |
| Preference | A criterion for ranking candidates that already meet mandatory constraints. |
| Prompt | Instructions and task material supplied to a model for an invocation. |
| Provenance | Record of where information came from, which revision was used and how it was transformed. |
| Receipt | Evidence issued by an authoritative participant. Check whether it confirms acceptance, completion or another stage. |
| Reconciliation | Resolving local and external state against authoritative evidence for the same operation. |
| Regression | Previously acceptable behavior that fails under a changed implementation or configuration. |
| Retrieval-augmented generation (RAG) | Generation conditioned on evidence retrieved for the request. |
| Risk | Potential harm associated with an operation, including disclosure, scale and difficulty of reversal. |
| Rollback | Return to a previously approved operating configuration. Earlier effects may still need compensation. |
| Run | One tracked execution that can include multiple steps, attempts and suspensions. |
| Runtime environment | Compute, storage, network and isolation boundary in which execution occurs. |
| Service-level objective (SLO) | Target for a measured service indicator over a defined interval. |
| Shadow | Candidate execution observed alongside the serving route without authority to produce live business effects. |
| Tenant | Customer or organizational partition with an explicitly enforced data and execution boundary. |
| Tool | Callable operation with a contract for inputs, permissions, effects, results and failures. |
| Trace | Related execution observations across components. A trace alone may lack the business receipt. |
| Trajectory | Ordered record of observable steps, tool calls, results and state transitions for a run. |
| Workflow | Defined coordination of tasks and transitions, potentially including steps delegated to an agent. |

## Resolve ambiguous words in a workshop

When a participant says “success,” ask whether the record proves acceptance, completion or a lasting customer outcome. When someone says “retry,” ask whether they mean another transport attempt, a resumed run or a new business intent. Write the selected meaning beside the metric or contract that uses it.

---

[← Previous](appendix-v-troubleshooting-guide.md) · [Contents](../../README.md) · [Next →](appendix-x-bibliography.md)
