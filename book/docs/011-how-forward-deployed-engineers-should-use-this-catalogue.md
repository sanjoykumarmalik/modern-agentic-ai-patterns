---
id: how-forward-deployed-engineers-should-use-this-catalogue
title: "How Forward Deployed Engineers Should Use This Catalogue"
sidebar_label: "011 · How Forward Deployed Engineers Should Use This Catalogue"
sidebar_position: 11
description: "Move from a discovery interview to a baseline, pilot, rollout, handover and verified value. Build the customer decision pack."
---

# Chapter 011 · How Forward Deployed Engineers Should Use This Catalogue

*Modern Agentic AI Patterns*  
*Part I · Foundations of Agentic AI Pattern Engineering*  
Sanjoy Kumar Malik

The sponsor has set aside twenty minutes. The support lead has brought two screenshots and a queue of unresolved appointments. The integration team cannot provide production access until next week. Someone has already proposed a multi-agent solution.

What should a Forward Deployed Engineer leave the room with?

A defensible first answer is a small set of cases, a measurable outcome, a boundary on what the software may do and an owner for the missing evidence. With those four things the team can build a meaningful experiment before production access arrives. Without them, a convincing demonstration can answer a question nobody needed to resolve.

This chapter shows how to use the catalogue during an engagement. It closes Part I by turning the scheduling investigation into a reusable field method.

## 1. Start the meeting with one difficult case

Ask the support lead to reconstruct the last appointment inquiry that could not be resolved on the first attempt. Record the sequence using neutral language. Separate what the operator saw from what the operator concluded.

| Observation | Interpretation to test | Evidence to request |
|---|---|---|
| Confirmation page timed out | The booking failed | Provider record for the original intent |
| Operator searched two calendars | An agent needs to choose among tools | Rule that determines the correct calendar |
| Customer called again the next day | The first answer was wrong | Case history and actual notification delivery |
| A second booking exists | A retry duplicated the first | Intent keys, submitted parameters and provider receipts |

Two similar appointments might be intentional. A repeat call might result from a missing email even when the booking was correctly confirmed. Before changing the system, ask which explanation the evidence supports.

A useful first question is “What record would make you comfortable closing this case?” The answer identifies the authoritative outcome. It often reveals that the proposed assistant lacks access to the one data source that matters.

### Use the remaining meeting time deliberately

One possible allocation for a short meeting is five minutes to replay the incident, five to identify evidence and constraints, five to agree on the comparison and five to name owners. Treat the allocation as a planning aid. Stay with an unresolved business question if the rest of the design depends on it.

End by reading the proposed scope aloud.

> We will investigate an existing booking using approved sources. We will confirm it only when the original intent and slot match an authoritative receipt. All unresolved cases remain with scheduling operations. The experiment cannot create or change an appointment.

Ask the sponsor what important outcome this leaves out. If they want to reduce abandoned bookings by offering a replacement slot, record that as a separate decision. It introduces new customer consent and a new external effect.

## 2. Enter the catalogue through the symptom

An engineer under delivery pressure rarely starts by asking which category a pattern belongs to. Use the problem index to find a candidate, then check the cause before committing to it.

| Customer symptom | First diagnostic question | Start here | Check alongside |
|---|---|---|---|
| Duplicate booking | Was the same intent submitted again? | TOL-007 | REL-001 |
| Repeated empty searches | Does the state change between attempts? | REL-006 | REL-007 |
| Wrong policy cited | Did retrieval return the right version? | KNO-010 | OPS-004 |
| Lost progress after restart | Was a consistent state committed? | MEM-008 | EXE-005 |
| Changed action after approval | Is the accepted proposal bound to its parameters? | HUM-003 | EXE-006 |
| Unexplained provider charges | Can each physical call be traced to a run? | OPS-005 | FIN-008 |
| One tenant affects another | Is the issue data access or resource contention? | SEC-006 | REL-009 |

The last row is a reminder to avoid diagnosis by vocabulary. One tenant seeing another tenant's record requires investigation of identity and access boundaries. One tenant consuming all worker capacity requires workload isolation. Both complaints may arrive as “tenant isolation is broken.”

### Choose a reading path

For a quick architecture assessment, read the classification, intent, use conditions and architectural verdict. Identify the cheaper alternative and the largest unresolved dependency.

For an engineering review, trace one request through the participant table and execution sequence. Find the component that can change business state. Read the termination conditions and failure table before discussing frameworks.

For hands-on implementation, run the companion example unchanged. Save the output. Change one assumption that matters to the customer, repeat the experiment and compare the evidence. The most valuable second run is often a failure the team expects to handle.

These are the five-minute, thirty-minute and hands-on paths introduced in the book plan. They describe how to navigate the material. The time required for a real design decision depends on the evidence available.

## 3. Carry the decision through eight engagement stages

The following sequence is a field method for this handbook. Align the review points with the customer's governance and release process.

```mermaid
flowchart TD
  A["Frame the problem and value"] --> B["Design the solution boundary"]
  B --> C["Prepare environment and data"]
  C --> D["Test the hypothesis"]
  D --> E{"Evidence supports a pilot?"}
  E -->|No| A
  E -->|Yes| F["Run a controlled pilot"]
  F --> G["Harden and release by cohort"]
  G --> H["Transfer operating responsibility"]
  H --> I["Measure value and feed back lessons"]
  I -->|Unresolved gap| B
```

The diagram shows a successful path and two opportunities to revise the design. A failed test can also end the initiative. Continuing because a prototype exists is a poor substitute for an agreed business reason.

### Stage 1 · Problem framing and value discovery

Define the eligible population. Count distinct booking intents, repeat contacts and unresolved cases over an agreed period. Identify who can establish ground truth. Capture a process map, baseline, responsibility assignment, assumptions and expected value.

The exit decision is whether the problem is material enough to investigate. If duplicate confirmations are rare but notification failures dominate the queue, address notification delivery first.

### Stage 2 · Solution architecture and compliance design

Write the Architecture Envelope from Chapter 009. Separate read-only investigation from an authorized booking action. Review data handling, identity, failure consequences and support ownership. Record the simplest candidate and the strongest reason to reject it.

The exit evidence includes functional and non-functional requirements, acceptance criteria, a decision record and the applicable security or privacy review. Do not expand the scope merely because a platform offers additional tools.

### Stage 3 · Environment and data readiness

Obtain approved test access and representative examples. Confirm which records are synthetic, sanitized or available under customer controls. Check that a test identity can perform permitted operations and cannot perform excluded ones.

When production access is unavailable, prepare local fixtures and expected outcomes. Label assumptions about the external service. A mock returning the expected receipt proves the harness can process it. Only an integration check can establish that the real provider supplies it with the required semantics.

### Stage 4 · Hypothesis validation and prototyping

Run the deterministic baseline and the smallest useful challenger on identical cases. Include straightforward success, stale routing, conflicting evidence, missing records and loss of a reply. Record the first point where each pair of traces differs.

The decision to proceed should identify which customer cases improve, what the improvement costs and which failure remains unresolved. If the baseline satisfies the agreed outcome more simply, retain it.

### Stage 5 · Controlled operational pilot

Limit exposure by workload, tenant, operating hours or another meaningful boundary. Establish an intervention path and a named reviewer. Confirm how staff will correct an answer, stop activity and record the reason.

Measure the work that moves to people. A system that reduces first-line calls while creating more complex specialist investigations may increase total effort. Count the full handling time, including repeated reviews and follow-up.

### Stage 6 · Production hardening and controlled rollout

Verify the deployment package, pinned release, capacity plan, monitoring and rollback. Exercise the interaction between retry limits, human decisions and recovery. Expand only when the next cohort is covered by the same evidence or when the necessary additional checks are complete.

A rollback rehearsal should include active runs. Chapter 010 showed that reverting a deployment does not necessarily change the release attached to ongoing work.

### Stage 7 · Operational transition and service handover

Give the receiving team an unresolved case without the original engineer present. Ask them to locate the run, identify the business owner, determine whether any effect may have occurred and continue safely.

If they need a private explanation from the engineer who built the prototype, update the runbook and repeat the exercise. The test of handover is whether the receiving team can operate the service using the evidence it will actually have.

### Stage 8 · Value realization and field intelligence

Compare the pilot and baseline using the same eligibility rules. Explain changes in volume, case mix and staffing. Capture design gaps that should influence the product, platform or reusable pattern examples.

If three deployments independently need the same receipt reconciliation contract, the platform team has a candidate for reuse. If one customer uses a unique provider code, keep that translation in the local adapter unless further evidence supports a shared abstraction.

## 4. Build a customer decision pack

The companion folder contains five reusable templates. Copy them into the customer's approved working area and remove the illustrative rows before recording actual engagement evidence.

| File | When to use it | What it preserves |
|---|---|---|
| `templates/decision.md` | Initial discovery and design review | Scope, ownership, alternatives and revisit conditions |
| `templates/cases.csv` | Evaluation preparation | Evidence available at decision time and forbidden effects |
| `templates/options.csv` | Candidate comparison | Common denominator, cost, latency and review burden |
| `templates/stages.csv` | Engagement reviews | Accountable role, evidence and next action |
| `templates/value.md` | Post-release review | Benefits, harms, remaining uncertainty and reusable lessons |

Keep sensitive records in the customer's authorized system. Use controlled references in the decision pack. A shared workbook containing raw customer messages, unrestricted links and private identifiers can create a second data-handling problem.

### A worked comparison

Assume an illustrative baseline and pilot each contain 1,000 eligible inquiries. The baseline verifies 700 without staff involvement. The pilot verifies 820. The automation rate rises from 70 to 82 percent, a gain of 12 percentage points.

The baseline leaves 300 cases for staff at an average of four minutes each. The pilot leaves 180 at an average of seven minutes each. Manual effort moves from 1,200 to 1,260 minutes. The higher automation rate coincides with an extra hour of work.

This arithmetic does not establish why handling time increased. The remaining cases may be harder. The new interface may omit evidence. Reviewers may repeat checks because the system's explanation is incomplete. Inspect a sample of transferred cases before deciding what to change.

One practical follow-up is to improve the handoff record. Include the original intent reference, sources already checked, mismatches, time of last observation and a clear account of any possible external effect. Measure handling time again. An improvement in evidence delivery may be more valuable than another increase in automated routing.

## 5. Run a field exercise before moving into Part II

A procurement team wants to automate the classification and routing of supplier requests. Most requests arrive through structured forms. A smaller group arrives as free text. Updating the supplier master requires separate authorization.

Write a one-page decision record before reading the suggested approach.

1. Identify the operation that can safely remain deterministic.
2. Identify the smallest model-assisted decision.
3. Name one action excluded from the proposal.
4. Specify a failure that would prevent rollout.
5. Define the measure that would justify additional autonomy.

A reasonable starting design routes known form values through existing rules and asks a classifier to propose a queue for ambiguous messages. The application validates queue membership and escalates uncertain cases. The classifier has no permission to update supplier records. A proposed route to an unauthorized queue should be blocked and visible to the review team.

Measure correct first assignment, transfer rate, handling time and the cost of any misrouting. Introduce an investigating agent only if the team can show that successive observations regularly change the appropriate next inquiry and that the added discretion improves the complete outcome.

The scheduling example transfers to procurement because both require a distinction between interpretation and authority. The business rules, integration contracts and consequences remain local to the customer.

## 6. Leave a useful question for the next engineer

A strong field handover includes the condition under which the current design should change. In the scheduling case, the fixed search may cease to be sufficient when the customer adds regional providers. In procurement, a classifier may become inadequate when assignment depends on evidence gathered from several systems.

Record the trigger, the metric that reveals it and the next experiment. The receiving team can then challenge the original decision without rediscovering the entire engagement.

Part II begins with **ARC-001 · Single Agent**. The first architectural choice is how much work one controller can own before splitting responsibilities provides a measurable advantage.

## Field reference

The eight-stage method, examples and templates in this chapter are editorial guidance. The numerical comparison is hypothetical. Use Chapters 007–010 for the selection worksheet, interaction tests, Architecture Envelope and Enterprise Agent Fleet Platform reference architecture.

[Open the companion project](../../reference-architectures/011-how-forward-deployed-engineers-should-use-this-catalogue/README.md)

---

[← Previous](010-enterprise-agent-fleet-platform-reference-architecture.md) · [Contents](../../README.md) · [Next →](012-arc-001-single-agent.md)
