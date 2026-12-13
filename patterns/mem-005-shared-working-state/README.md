# MEM-005 · Shared Working State

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/mem-005-shared-working-state`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The first case replays stale concurrent reads followed by a refreshed write. Cases cover reversed order, missing refresh, negative outcome, duplicate field, valid sequential updates, invalid roles or values, stale versions and blocked correction. Expect 144 ordered update pairs. A file-backed test races two connections and retries the losing field after refresh. The sole case and trusted role inputs are fixtures. No live identity service or production database is involved.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
