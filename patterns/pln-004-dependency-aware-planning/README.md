# PLN-004 · Dependency-Aware Planning

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/pln-004-dependency-aware-planning`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Expect two valid supplied orders and 24 valid compiled orders across every permutation. Fixtures cover reverse and valid order, absent input, duplicate producer, duplicate ID, self-cycle, disconnected cycle, external collision, empty plan, repeated input and a singleton. Change limit to 3 in a copy to see admission fail. The planner does no actual data processing. The optional prompt selects a draft. A production catalog must independently verify the exact task signatures and required goal.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
