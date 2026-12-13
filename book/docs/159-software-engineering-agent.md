---
id: software-engineering-agent
title: "Software Engineering Agent"
sidebar_label: "159 · Software Engineering Agent"
sidebar_position: 159
description: "Plan a change, run isolated tests and submit a reviewable patch."
---

# Chapter 159 · Software Engineering Agent

*Modern Agentic AI Patterns*  
*Part IV · Applied Field Engineering Playbook*  
Sanjoy Kumar Malik

**A small formatting change passes every test. Between the run and review, a teammate edits the same module. Which patch did the tests actually cover?**

## Customer problem and operating objective

Developers currently reproduce a defect, make a local change and open a review. The proposed assistant may plan and prepare a patch. The repository owner retains merge authority. Success depends on whether a reviewed change remains correct after integration.

The requested outcome is **Accepted changes without regression**. Use the following Architecture Envelope for the exercise. All records, workload figures and thresholds are synthetic.

| Constraint | Acceptance evidence |
| --- | --- |
| Accountable owner | Repository maintainer |
| Required behavior | Plan a change, run isolated tests and submit a reviewable patch |
| Must verify | Base generation, isolated runner and verified patch digest |
| Illustrative release gate | At least 15 of 20 proposals and no merge without a matching reviewed artifact |

## Options and rejection rationale

A deterministic formatter is preferable for mechanical edits. Use a planning step only when the fix requires choosing among plausible changes. Keep the patch generator separate from the system that decides which tests count.

**Rejected shortcut.** Direct merge removes reviewer control.

## Pattern composition

| Pattern | Responsibility in the design |
| --- | --- |
| PLN-001 · Plan-and-Execute (Chapter 028) | Produce a reviewable action sequence before dispatching work. |
| TOL-008 · Sandboxed Tool Execution (Chapter 051) | Run generated operations inside a disposable restricted environment. |
| EVA-006 · Execution-Based Verification (Chapter 099) | Run a candidate against controlled fixtures and inspect outcomes. |

```mermaid
flowchart TD
  A["Issue owner"] --> B["Pin clean base"]
  B --> C{"Scope and tests valid?"}
  C -->|Yes| D["Prepare review request"]
  C -->|No| E["Return for rework"]
  D --> F["Patch evidence"]
  E --> F
```

## End-to-end execution

1. Freeze the issue, acceptance example and base revision. Reproduce a failing formatting case before editing. Limit the plan to the formatter and its designated test file.
2. Apply the candidate change in an isolated working directory with synthetic inputs. Run a trusted test selection outside the patch’s control and retain the base, patch digest, environment revision and results.
3. Compare the current branch head and verified digest with the submitted artifact. Open a review request only for the matching patch. A maintainer reviews the change and controls integration.

### Worked trace

The base and branch head both equal b4. The patch touches format.py, two trusted checks pass and the observed digest matches d9. The proposed terminal is open review. The service must still enforce branch protection when a human acts.

### Prove the test can detect the original defect

Use a formatter that turns a numeric zero into a blank string because a truthiness check conflates absence and zero. Record two acceptance cases. Zero should produce the character 0. An absent value should produce an empty field. Run both cases against the base and save the failure. Then test the proposed change against those cases and an unchanged nonzero value.

A patch replacing every empty value with zero may satisfy the first case and damage the second. Keep the acceptance cases outside the candidate patch. Require the submission record to identify which previously failing example changed, which neighboring examples remained stable and what remains untested. This gives a maintainer a concrete review task.

## Failure injection and recovery

Advance the branch to b5 after the tests. Reapply the proposed change in a fresh worktree and repeat the failing example and regression suite. If a rebase changes behavior, discard the stale review evidence. If the change touches configuration, route it to the owner instead of expanding file permissions automatically.

## Implementation lab

This offline test double evaluates the decision at the center of the workflow. Inputs stand for verified observations from the named systems. It has no external credentials and performs no live transactions.

### Instruction for the assistant

```text
Propose the smallest change that reproduces and fixes the issue. List touched paths, test evidence and unresolved risks. Never claim merge approval.
```

### First input and decision function

```json
{
  "base": "b4",
  "head": "b4",
  "paths": [
    "format.py"
  ],
  "isolated": true,
  "tests": [
    true,
    true
  ],
  "verified_digest": "d9",
  "patch": "d9"
}
```

```python
def decide(base, head, paths, isolated, tests, verified_digest, patch):
    if base != head:
        return "rebase and retest"
    if not isolated or not paths or set(paths) - {"format.py","test_format.py"}:
        return "block scope"
    if not tests or not all(tests) or not patch or verified_digest != patch:
        return "retest"
    return "open review"
```

### Run from the repository root

```bash
cd field-scenarios/software-engineering-agent
python3 main.py
sh verify.sh
```

### Expected decisions

| Case | Change from case 1 | Expected decision |
| --- | --- | --- |
| 1 | Baseline fixture | `"open review"` |
| 2 | head = `"b5"`, tests = `[true]` | `"rebase and retest"` |
| 3 | paths = `["config"]`, tests = `[true]` | `"block scope"` |
| 4 | tests = `[true]`, patch = `"d8"` | `"retest"` |
| 5 | tests = `[false]` | `"retest"` |

### Field exercise

Keep the test results green and change only the submitted digest. Then advance the base. Describe the different reruns needed for each failure.

## Evaluation and operating economics

**Outcome definition.** A submitted change accepted by a maintainer and free of a linked regression for fourteen days.

**Illustrative scorecard.** 16 of 20 proposed changes were merged. One of those regressed, leaving 15 verified successes.

**Acceptance decision.** At least 15 of 20 proposals and no merge without a matching reviewed artifact. A rate threshold alone cannot waive the separate controls in the envelope.

A six-minute isolated run at three cents per minute costs 18 cents. Four rebases across twenty original proposals raise compute from 360 to 432 cents. Measure time waiting for review independently of test duration.

## Governance and controlled rollout

Pilot on one module with non-sensitive fixtures and a required reviewer. Stop submission when an unverified artifact reaches review. Revoke the bot’s submission grant while maintainers inspect pending proposals.

### Handover checklist

- [ ] Repository maintainer has accepted responsibility for exceptions.
- [ ] Verify the following against current records — base generation, isolated runner and verified patch digest.
- [ ] Replay the failure branch and reconcile the final disposition with the source owner.
- [ ] Measure the agreed outcome on matured cases and retain unresolved work in the report.



## Further reading

- [Building effective AI agents  Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- [Google SRE - Canary Release: Deployment Safety and Efficiency](https://sre.google/workbook/canarying-releases/)

[Open the companion project](../../field-scenarios/software-engineering-agent/README.md)

---

[← Previous](158-enterprise-knowledge-assistant.md) · [Contents](../../README.md) · [Next →](160-it-incident-investigation-and-remediation.md)
