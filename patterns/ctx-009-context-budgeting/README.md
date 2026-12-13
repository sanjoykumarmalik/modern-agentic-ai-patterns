# CTX-009 · Context Budgeting

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-009-context-budgeting`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Case 1 reserves 25 units and keeps history and example. Cases 2–4 vary final framing overhead. Other cases cover mandatory overflow, missing exception, Boolean count, repeated item, no extras, oversized log, negative adjustment and priority order. Expect 861 capacity checks. The simulator uses additive counts and a fixed synthetic correction. Live use requires recounting the full provider request after every edit. Change window to 84 in a copy to observe overflow on case 1.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
