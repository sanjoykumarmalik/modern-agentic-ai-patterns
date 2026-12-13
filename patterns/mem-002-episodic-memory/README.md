# MEM-002 · Episodic Memory

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/mem-002-episodic-memory`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Case 1 chooses E1 despite a newer wrong-build event. The other cases exercise build mismatch, age boundaries, future, foreign, unreviewed, failed, tied conflict, duplicate, newer valid and empty data. The evaluator expects two eligible records among 96 combinations. Change max_age to 9 in a copy to exclude E1. Historical actions are labels only. No incident action runs. The optional prompt is downstream of selection.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
