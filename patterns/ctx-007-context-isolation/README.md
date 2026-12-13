# CTX-007 · Context Isolation

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-007-context-isolation`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Cases exercise normal and reversed assignments, ambiguity, raw text export, an invalid enum, tenant or release mismatch, duplicates, missing work, timeout, a worker-supplied ID and a blank sheet. Expect 2 foreign markers in the deliberately shared baseline and 0 in scoped payloads. One hundred changes use fixed responses. This proves properties of the local message builder, not model independence, sandbox isolation or semantic accuracy. The optional worker prompt uses one sheet at a time.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
