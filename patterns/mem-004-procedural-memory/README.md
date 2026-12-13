# MEM-004 · Procedural Memory

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/mem-004-procedural-memory`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Cases include every valid procedure position, skipped and repeated steps, stale epoch and method, negative integrity decision, foreign scope and malformed Boolean. Expect 5 valid prefixes across 341 histories. The version switch test compares historic policy behavior only. Changing active alone is not a production rollback. This lab assumes a trusted release and authenticated step receipts. It does not verify signatures or authorize contact.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
