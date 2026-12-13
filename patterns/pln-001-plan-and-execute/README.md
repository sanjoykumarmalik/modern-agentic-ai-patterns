# PLN-001 · Plan-and-Execute

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/pln-001-plan-and-execute`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The fixtures represent two successful rehearsals, an omitted mapping, absent and mismatched approvals, stale revision, adapter failure, dropped row, forbidden suffix and reordered plan. For drop_row the simulated preview returns incomplete content. The template baseline substitutes the deterministic sequence under the same pre-recorded review conditions. Expect 2 ready cases for the supplied proposals and 5 for templates. No approvals are created. Trusted fixtures simulate the review service. Never take approved from a user payload. To exercise drift, replace a live revision with v8 in a copy and run the demo.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
