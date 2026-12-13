# CTX-004 · Context Selection

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-004-context-selection`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Fixtures cover chatter, older status, absent, denied, foreign, superseded and other-case records, a tie, duplicate ID, Boolean sequence, denied high rank and empty history. Expect [0, 24] complete pairs across permutations of one four-row history. This is an invariance test, not 24 independent tickets. The downstream prompt is optional. Use the same scoped snapshot to materialize selected IDs. No retrieval service or model is invoked.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
