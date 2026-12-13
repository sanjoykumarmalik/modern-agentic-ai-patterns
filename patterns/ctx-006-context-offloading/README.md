# CTX-006 · Context Offloading

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-006-context-offloading`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Case 1 reads lines 2 and 3. Case 2 reads the last line. The rest exercise wrong tenant or run, missing handle, expiry, stale version, invalid range, overrun, Boolean and extra key. Expect 12 accepted ranges among 35 combinations. The in-process tuple stands in for a versioned object service. Handles are illustrative and never sufficient authority. Lower limit to 1 in a copy to see a bounded denial. The optional prompt reads returned excerpts only.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
