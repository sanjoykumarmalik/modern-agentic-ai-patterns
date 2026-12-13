---
id: appendix-g-pattern-selection-decision-trees
title: "Appendix G · Pattern Selection Decision Trees"
sidebar_label: "G · Pattern Selection Decision Trees"
sidebar_position: 179
---

# Appendix G · Pattern Selection Decision Trees

*Modern Agentic AI Patterns* · Sanjoy Kumar Malik

## Use the trees in sequence

Begin with the smallest operation a customer can observe. Record the decision at every fork and the test that supports it. When the answer is unknown, stop the affected operation and assign an evidence owner. These trees are editorial aids to the selection method in [Chapter 145 · From Customer Symptoms to Pattern Candidates](145-from-customer-symptoms-to-pattern-candidates.md).

## Tree 1 · Is a model useful here?

```mermaid
flowchart TD
 A{"Is the operation permitted?"} -->|No| B["Refuse or redefine scope"]
 A -->|Yes| C{"Do rules meet acceptance?"}
 C -->|Yes| D["Keep the deterministic baseline"]
 C -->|No| E{"Can routine cases bypass interpretation?"}
 E -->|Yes| F["ARC-006 for known cases"]
 E -->|No| G{"Are the transitions fixed?"}
 F -->|Exceptions| G
 G -->|Yes| H["ARC-003 for bounded model steps"]
 G -->|No| I{"Can one owner choose the next step?"}
 I -->|Yes| J["ARC-001 with an execution limit"]
 I -->|No| K["Inspect distinct roles and handoffs"]
```

First prove permission and compare the incumbent with the agreed outcome. Preserve a reliable rules path wherever it succeeds. Fix the workflow around interpretation when the transitions are known. When observations determine the next inquiry, try one accountable controller. Split ownership only after identifying a real boundary. A specialist returning a result suggests MAC-005. A recipient taking responsibility suggests MAC-004. Both need a refusal path.

## Tree 2 · What failed in the answer?

```mermaid
flowchart TD
 A{"Is external evidence required?"} -->|No| B["Check output shape and domain rules"]
 A -->|Yes| C{"Authorized source identified?"}
 C -->|No| D["Resolve scope or abstain"]
 C -->|Yes| E{"Relevant passage available?"}
 E -->|No| F{"Can another permitted query help?"}
 F -->|Yes| G["Bound a repair with KNO-003"]
 F -->|No| H["Abstain and record the gap"]
 E -->|Yes| I{"Does it support each claim?"}
 I -->|No| J["Remove or flag unsupported claims"]
 I -->|Yes| K["Check revision and release scope"]
```

Start with KNO-001 for a fixed search. Add KNO-011 if choosing the authority is itself the missing decision. After a repair, return to the passage check once in this exercise. A second miss ends the attempt. Apply KNO-010 before release. A correct quotation from an obsolete policy still fails the revision check. When a task requires only transformation of supplied data, CTX-010 and EVA-003 may suffice.

## Tree 3 · May the system act again?

```mermaid
flowchart TD
 A{"Is a prior effect possible?"} -->|Yes| B["Reconcile original intent"]
 B --> C{"Provider result"}
 C -->|Matches| D["Return existing receipt"]
 C -->|Unknown or conflict| E["Hold for review"]
 C -->|Confirmed absent| F{"Authority and intent current?"}
 A -->|No| F
 F -->|No| G["Stop and renew if permitted"]
 F -->|Yes| H{"Safe repetition and time left?"}
 H -->|No| E
 H -->|Yes| I["Dispatch under the original key"]
```

Check current read permission before revealing a receipt. Use TOL-007 to protect the business operation and REL-001 to limit attempts. A missing result in a delayed search index does not prove absence. Ask the provider which lookup is authoritative. Where approval is required, apply HUM-003 to the exact proposal. REL-002 bounds waiting even when the provider continues processing.

## Tabletop exercise

A customer asks to move a confirmed appointment. Tree 1 preserves a fixed availability lookup and uses interpretation only to resolve the requested time. Tree 2 requires the branch calendar for a phrase such as “next working day.” Tree 3 first reconciles any outstanding reschedule attempt. A confirmed old booking is a separate fact from a confirmed move.

| Injected observation | Decision | Evidence to keep |
| --- | --- | --- |
| No authoritative branch calendar | Ask for an explicit date | Missing source and question asked |
| Provider confirms the previous move | Return its permitted receipt | Intent and slot match |
| Proposed replacement slot differs | Require a fresh proposal | Changed slot and invalidated approval |
| Deadline expired after submission | Keep pending and reconcile | Attempt time and owner of follow-up |

Use [Chapter 169 · Appointment Scheduling](169-appointment-scheduling.md) to replay the booking boundary. Close the exercise by recording one pattern deliberately left out and the observation that would make it useful.

---

[← Previous](appendix-f-pattern-dependency-matrix.md) · [Contents](../../README.md) · [Next →](appendix-h-agentic-ai-anti-pattern-catalogue.md)
