# CTX-005 · Context Compression

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-005-context-compression`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The input is normalized event data, not raw prose. Case 1 preserves a rejection and an open trace. Cases 2 and 3 cover closure and proposal. Negative fixtures cover contradictory dates, unmatched transitions, missing status, bad dates and unsupported types. Case 11 has 60 chatter events. Case 12 leaves a trace open after delivery. Compare printed canonical byte lengths. Lower bytes to 20 to observe a hold. The prompt is for an optional downstream sentence, not for extracting reliable events from prose.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
