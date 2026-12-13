# MEM-001 · Session Memory

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/mem-001-session-memory`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Run each synthetic history in a fresh dictionary. Cases cover ordinary reference, fixed expiry, actor, tenant and session separation, replacement, explicit clearing, denied selection, missing history, time reversal, malformed use and unknown principal. The evaluator checks 56 follow-ups and expects five resolutions. Set ttl to 2 in a copy to see the first follow-up expire. The scope and clock would come from authenticated services. No live order data are accessed.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
