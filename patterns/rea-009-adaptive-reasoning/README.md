# REA-009 · Adaptive Reasoning

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/rea-009-adaptive-reasoning`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Case order covers disagreement, early agreement, missing note, persistent ambiguity, failed call, wrong agreement, a new unsupported label and recovery of a rule label. Gold labels appear only in evaluations/check.py. Case 6 demonstrates a shared error. Expect first 4 correct, 1 wrong, 3 held at 8 units and adaptive 3 correct, 1 wrong, 4 held at 18 units. Change units to 2 in a copy and run the demo to see the budget gate. The original oracle intentionally fails for altered policy.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
