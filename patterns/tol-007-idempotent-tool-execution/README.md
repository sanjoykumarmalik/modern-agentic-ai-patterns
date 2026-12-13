# TOL-007 · Idempotent Tool Execution

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-007-idempotent-tool-execution`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Run the demo for 12 scenarios, each with a fresh SQLite database. Cases include lost response, replay, payload conflict, separate intent, slot collision, pre-dispatch loss and invalid key. Case 12 demonstrates that an occupied failure is not persisted as a successful key binding. The test suite includes two connections racing for one key and a reopen after commit. All 27 three-attempt fault sequences end with one clean retry. The after fault applies to the insert only. Existing receipts are immediately replayable. No external bookings or paid resources exist.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
