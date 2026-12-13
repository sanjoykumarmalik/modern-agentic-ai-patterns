# PLN-002 · Hierarchical Planning

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/pln-002-hierarchical-planning`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Case 1 lacks B/map_groups despite both comparison receipts. Expect blocked for B. Remaining records exercise full and empty coverage, duplicate and foreign receipts, repeated workspaces, an empty region, unknown method, over-budget expansion and one local workspace. The evaluator enumerates every receipt subset and prints [31, 0, 0]. Edit limit to 6 in a copy to exercise admission. The optional briefing prompt plays no part in trusted method selection. Receipt provenance and ordering are assumptions of this offline coverage exercise.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
