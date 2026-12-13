---
id: enterprise-agent-fleet-platform-reference-architecture
title: "Enterprise Agent Fleet Platform — Reference Architecture"
sidebar_label: "010 · Enterprise Agent Fleet Platform — Reference Architecture"
sidebar_position: 10
description: "Map shared services, fleet administration, tenant boundaries and isolated run paths. Extract a single-team deployment from the reference model."
---

# Chapter 010 · Enterprise Agent Fleet Platform — Reference Architecture

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

A new scheduling agent release adds a directory lookup. The release team enables it for one tenant. A support investigation that began yesterday is still waiting for a reply. Meanwhile, the data owner withdraws access to the original scheduler for one group of operators.

Which version should the waiting investigation use? Which permissions should it have when it resumes?

If the investigation silently upgrades, it may interpret old evidence under a new contract. If it retains yesterday's permissions, it may perform a read the data owner has since prohibited. The answer requires two different lifetimes. Preserve the release that defines how the run behaves. Recheck the authority that determines what it may do now.

The **Enterprise Agent Fleet Platform** is the reference architecture used throughout this handbook to locate decisions like these. It is an author-defined model for operating a portfolio of agents across teams, tenants and environments. The smallest useful deployment can be one application with explicit boundaries.

## 1. Define what the fleet manages

A fleet includes agents with different owners, tasks, data access and consequences. A scheduling investigator, a policy assistant and a deployment reviewer may use the same model. The right to inspect an appointment does not follow from the right to inspect a code change.

Give each managed object a distinct identity.

| Object | What it represents | Why it changes |
|---|---|---|
| Agent definition | A named capability with a business owner and operating scope | The task or owner changes |
| Release | A tested combination of code, instructions, model settings and contracts | An implementation is promoted |
| Deployment | An assignment of a release to an environment and cohort | Rollout, failover or rollback |
| Run | One execution with a pinned release and a durable identity | A task is admitted |
| Session | A conversation or interaction channel | A user connects or reconnects |
| Business intent | The external decision or effect being pursued | The customer requests a distinct outcome |
| Grant | Current permission for an actor to perform a scoped operation | Approval, expiry or revocation |

The registry entry answers “Which capability is this?” The deployment record answers “Which release should a new run receive here?” The run record answers “Which release did this investigation actually use?” Losing any of these distinctions makes incident reconstruction harder.

A deployment can roll back while a run remains pinned to a newer release. If the release is unsafe, changing the deployment pointer alone will leave active work exposed. The platform needs a way to suspend or terminate affected runs and reconcile any outstanding external operations.

## 2. Separate administration from request execution

A **control plane** manages desired configuration and release decisions. A **data plane** handles live requests, model calls, tool invocations and state changes. The control plane distributes approved configuration to the execution path. The execution path reports evidence about actual behavior.

```mermaid
flowchart TD
  subgraph CP["Control plane"]
    R["Agent and tool registries"] --> B["Build and evaluate"]
    B --> G["Release decision"]
    G --> D["Deployment assignments"]
    P["Policy administration"] --> D
  end
  subgraph DP["Execution data plane"]
    A["Agent gateway"] --> E["Agent execution layer"]
    E --> C["Enterprise context layer"]
    C --> E
    E --> M["Model access"]
    M --> E
    E --> T["Tool gateway"]
    E --> S["Run state"]
  end
  D -.-> A
  D -.-> E
  P -.-> T
  T --> X["Business systems"]
  X --> E
  S --> O["Operational evidence"]
  O -.-> B
```

Solid arrows show requests, results and stored evidence. Dotted arrows show administrative configuration or feedback. The diagram omits several enforcement points for readability. Context retrieval, model routing, run admission and tool execution each require policy appropriate to their boundary.

A platform incident should have a defined effect on each plane. If the release catalogue is temporarily unavailable, an existing run might continue from an approved local release snapshot. If the system cannot establish current permission for a sensitive operation, retaining a release snapshot is insufficient. The operation must follow the customer's policy for unavailable authorization evidence.

### Avoid turning the control plane into a hidden dependency

An early implementation often reads the current prompt, model, tool schema and policy from four administrative endpoints on every iteration. A partial rollout can then combine an old tool adapter with a new schema. A temporary outage can halt every investigation.

Resolve a compatible release manifest at admission. Verify its identity and retain the references needed for recovery. Keep revocable authority separate. The design must establish which configuration may be cached, how long each decision remains valid and what happens when an update cannot be obtained.

## 3. Assign the shared services narrow responsibilities

### Enterprise Agent Gateway

The entry gateway authenticates or verifies the upstream identity, resolves tenant membership, checks permission to invoke the requested capability and applies admission controls. It routes a new request to an eligible deployment. A request to resume a run must be bound to its existing scope.

A client-provided agent name is a request for a capability. A client-provided tenant string is insufficient to establish membership. Use the verified identity context and the customer's tenancy rules to resolve the effective scope.

### Agent and tool registries

An agent registry records purpose, owner, release history, operating risk and deployment status. A tool registry records operations, schemas, destinations, compatibility and the owner of each external effect.

Keep discovery and permission separate. A directory lookup can exist in the registry, appear in a release manifest and still be unavailable to a particular actor. Removing a tool from search results does not revoke a previously cached grant or invalidate a direct invocation.

### Enterprise Context Layer

The context layer obtains eligible evidence and prepares a task-specific view. It can combine retrieval, working state, session history and approved durable memory. It must preserve source identity and freshness where the business decision depends on them.

A useful response contract includes source references, observation times, relevant version identifiers and an indication of missing coverage. If a collection is unavailable, the harness needs to know whether it received a complete search or partial evidence.

For the appointment investigator, the context layer may expose a provider hint. The business system remains responsible for the booking receipt. For a policy assistant, the context layer may supply an effective-dated passage. The application still needs to verify whether that passage supports the answer.

### Agent Execution Layer

Chapter 004 introduced three logical responsibilities.

- The **harness** interprets task state, selects the next step, validates observations and decides whether further work is useful.
- The **runtime** coordinates admission, scheduling, reservations, cancellation, durable waits and recovery.
- The **runtime environment** supplies process isolation, credentials, storage boundaries, network access and resource limits.

In a shared platform these responsibilities may belong to different teams. Write a contract for each handoff. The harness requests a step. The runtime decides whether a worker may spend the allowance. The environment limits what the worker can reach even when the application contains a defect.

### Model access

The model boundary selects an eligible endpoint from the release's permitted routes. It can handle routing, rate limits, cost attribution and request shaping. A fallback must satisfy the applicable data and processing restrictions. An unavailable approved model does not automatically authorize transmission to another provider.

Record the actual model route used for each invocation. A release may permit several models. Knowing only the default route is insufficient when investigating a quality regression after failover.

### Tool execution gateway

The tool gateway validates operation identity, input contract, current authority and destination. A write may also require approval evidence, a stable intent key and a way to reconcile an uncertain result. The domain adapter translates the approved operation into the provider's interface.

A shared gateway can enforce exact parameter matching. The scheduling domain must define which parameters make two appointments materially different. A generic platform should not infer that a changed slot, practitioner or location is harmless.

## 4. Trace one run through the platform

```mermaid
sequenceDiagram
  participant G as Agent gateway
  participant R as Runtime
  participant H as Harness
  participant T as Tool gateway
  participant B as Booking service
  G->>R: Admit scoped request with release v1
  R->>H: Restore task and allowance
  H->>R: Propose original booking lookup
  R->>T: Submit scoped operation
  T->>T: Verify current permission
  alt Access withdrawn
    T-->>R: Denied without dispatch
    R-->>H: Stop or escalate
  else Access valid
    T->>B: Query original intent
    B-->>T: Provider record
    T-->>R: Validated result envelope
    R-->>H: Observation
    H-->>R: Business verdict
  end
  R-->>G: Return permitted outcome
```

The gateway establishes the caller's starting scope. The runtime restores the release and existing allowance. The tool gateway checks current permission when the action is attempted. The harness interprets the receipt according to the domain contract.

The response to a denied lookup should reveal only what the caller is authorized to know. An internal audit record can preserve the policy reference and decision code. Keep the existence of other tenants' records out of the customer's error message.

### Understand the two clocks

A release manifest is a historical record. An authorization decision has a validity interval. A workflow suspended for two days may retain the historical manifest while requiring a completely new permission check.

A practical admission rule is to take the intersection of three sets.

1. Operations supported by the pinned release.
2. Operations currently granted to the actor in the tenant and business scope.
3. Operations permitted under current emergency restrictions and run limits.

An operation missing from any set is unavailable. New permissions cannot add an incompatible tool to an old release. A new release cannot create authority for a caller who lacks it.

## 5. Identify where shared state becomes dangerous

The following table separates stores by responsibility. A small deployment can use one database with appropriately separated records and controls.

| Store | Owner | Required distinction |
|---|---|---|
| Release manifests | Platform release team | Immutable version versus current deployment pointer |
| Run state | Runtime | Tenant, run, generation and step |
| Session history | Application | User, tenant and conversation |
| Durable memory | Domain data owner | Subject, purpose, provenance and expiry |
| Business effects | System of record | Original intent and committed effect |
| Authorization | Identity and policy authority | Actor, resource, action, scope and validity |
| Operational telemetry | Service owner | Diagnostic evidence and permitted retention |
| Audit evidence | Accountable control owner | Protected decision history and authorized access |

A tenant prefix on a database key is useful for partitioning. It becomes a security control only when every access path enforces the correct binding. Include background jobs, bulk exports, operator consoles, caches and restore procedures in the review.

Consider two tenants that each use a local run key named R1. The registry must resolve them independently. A trace join on R1 alone would merge their activity even if the underlying business queries were correctly isolated. Test observability and billing pipelines with colliding local identifiers.

## 6. Decide what to centralize

Centralization can reduce duplicated work. It can also turn a small design error into a fleet-wide outage. Ask which decisions can safely be made without understanding the local business process.

| Shared platform responsibility | Domain responsibility |
|---|---|
| Verify an approval's issuer, validity and binding | Define what the approver must see and which changes require fresh consent |
| Provide a reservation primitive | Decide which attempts count against the business allowance |
| Supply a versioned tool contract | Define whether the provider can safely repeat an operation |
| Publish a trace format | Identify sensitive fields and the evidence required for support |
| Run an evaluation pipeline | Supply representative cases and acceptance thresholds |
| Control a rollout cohort | Determine whether business outcomes remain acceptable |

For example, a platform can reject an expired approval. It cannot know whether changing a delivery address requires renewed approval unless the domain has supplied that rule. The platform should make the domain decision explicit and testable.

### Reduce the blast radius

Partition capacity by workload where contention would violate the envelope. Bound optional inference separately from mandatory business lookups. Provide a way to disable one agent, one tool or one tenant's activity without unnecessarily interrupting unrelated workloads.

An emergency stop requires a scope and a definition of completion. Closing admission prevents new runs. Fencing queued operations prevents work that has yet to dispatch. An already submitted provider action still needs reconciliation. A single switch on an administration page does not prove that all three occurred.

## 7. Run a two-tenant release experiment

Start at the repository root. The local simulator models release selection, grant checks, a scoped stop and a per-run allowance.

```bash
cd reference-architectures/010-enterprise-agent-fleet-platform-reference-architecture
python src/fleet.py
python -m unittest discover -s tests -v
```

The fixture begins with both tenants on v1. Each has a local run named R1. Tenant T7 then receives v2 for new runs. Version 2 includes a directory tool, but its operator initially has permission only for the original lookup.

| Event | Tenant and run | Pinned release | Observed result |
|---|---|---|---|
| Original lookup after promotion | T7, R1 | v1 | Admitted |
| New directory operation | T7, R2 | v2 | Denied because the actor lacks the grant |
| Original lookup after grant removal | T7, R1 | v1 | Denied |
| Other tenant performs its lookup | T8, R1 | v1 | Admitted |
| Scoped emergency stop applied | T7, R2 | v2 | Stopped |

The output records decisions at the tool boundary. An admitted read has not actually contacted a provider. The simulator assumes trusted identities, in-memory grants and a single process. It cannot demonstrate distributed consistency, actual tenant isolation or a provider's business outcome.

### Exercise A · Roll back a release

In the demo, immediately after R2 is admitted, publish the original release for T7 again. Inspect the release attached to R2. It remains v2. A new R3 would receive v1. The automated rollback test verifies the retained R2 assignment.

If v2 contains an unsafe adapter, identify active v2 runs before declaring rollback complete. Keep a migration or termination plan for those runs. A replacement may require compatible state conversion and a fresh policy check.

### Exercise B · Grant access to an old run

Give the T7 operator a directory grant, then request the directory from R1. The v1 manifest lacks the operation, so the request remains denied. Try the same operation on R2 before applying the stop. Its v2 manifest and current grant now agree.

The intersection test demonstrates both sides. The admission decision depends on current authority and release compatibility. Neither condition alone is sufficient.

### Exercise C · Find the missing failure case

The local grant set changes instantly. A real deployment may distribute permission updates across regions. Suppose the primary region revokes access while another region retains an old cached decision. How long may that region continue operating?

Record a maximum acceptable delay, the operation classes that require fresh decisions and the fallback when the policy authority cannot be reached. Test with delayed distribution. A passing in-memory test cannot establish a fleet-wide revocation bound.

## 8. Map the reference model to AWS

The following mapping presents implementation candidates. Choose each service against the customer's deployment region, integration contract, operating model and tested limits.

| Responsibility | AWS implementation candidate | Question to resolve |
|---|---|---|
| Request entry | Amazon API Gateway with a configured identity integration | How does verified user identity become tenant scope? |
| Agent or tool hosting | Amazon Bedrock AgentCore Runtime | Which run state must outlive a runtime session? |
| Workflow coordination | AWS Step Functions | Which transitions, waits and retries belong to the workflow? |
| Model access | Amazon Bedrock through a controlled application interface | Which models and processing routes are eligible? |
| Tool integration | Amazon Bedrock AgentCore Gateway with domain adapters | Where are business intent and approval binding enforced? |
| Run and reservation records | Amazon DynamoDB with conditional writes | Which condition rejects a stale generation or duplicate debit? |
| Artifacts and approved evidence | Amazon S3 with scoped access and lifecycle settings | Which data can be retained and who can retrieve it? |
| Operational telemetry | Amazon CloudWatch with appropriately instrumented workloads | Can support reconstruct an authorized run without exporting raw prompts? |

AWS documents [AgentCore capabilities](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html), [Gateway](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html), [Step Functions workflows](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html) and [DynamoDB condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html). Check the intended service integration and version before deployment. The Python lab does not provision or validate AWS resources.

A deployment that uses both a workflow service and a framework runtime needs an explicit owner for resumptions and retries. For example, a workflow can own the business process while a bounded harness handles one investigation step. Pin the boundary so both layers cannot independently restart the same effect.

## 9. Extract the smallest useful deployment

For a single team with one read-only investigation, start with the following structure.

```mermaid
flowchart TD
  A["Authenticated application"] --> H["Bounded Python harness"]
  H --> R["Run and release records"]
  H --> P["Scoped read adapter"]
  P --> S["Booking service"]
  S --> H
  H --> V["Validated response"]
  H --> E["Minimal diagnostic events"]
```

The application can load a versioned manifest from its release package. The scoped adapter can be a local module. The run records can live in a database the team already operates. The platform responsibilities remain visible even when the deployment contains few components.

Introduce a shared registry when independent teams need discovery and release governance. Introduce a shared execution gateway when several integrations must satisfy the same enforcement contract. Introduce dedicated capacity boundaries when measured contention or data isolation requires them. Each addition should resolve an observed problem.

## 10. Review the platform before onboarding another agent

Ask the next team to bring a proposed operation, an expected business result and one realistic failure. Walk the operation through identity, context, model selection, execution, evidence and recovery. Identify which boundaries already satisfy the new workload and which require a domain extension.

The onboarding decision should result in a release manifest, a documented Architecture Envelope, an evaluation suite, a named service owner and a tested way to suspend the capability. For a consequential action, require evidence that the receiving system can distinguish a retry from a new business decision.

A fleet succeeds when teams can reuse a tested responsibility without losing sight of the customer outcome they still own. Chapter 011 turns this reference model into a field method for moving from discovery to measured value.

## Catalogue routes

- **PLT-001**, **PLT-002** and **PLT-006** cover gateway admission, registry design and release lifecycle.
- **PLT-004** covers shared context. **PLT-005** separates administration from live execution.
- **TOL-005** covers tool dispatch. **SEC-006** establishes tenant boundaries. **SEC-009** scopes emergency intervention.
- **OPS-007** and **OPS-008** cover shadow evaluation and controlled live exposure.

[Open the companion project](../../reference-architectures/010-enterprise-agent-fleet-platform-reference-architecture/README.md)

---

[← Previous](009-the-architecture-envelope-for-agentic-ai-systems.md) · [Contents](../../README.md) · [Next →](011-how-forward-deployed-engineers-should-use-this-catalogue.md)
