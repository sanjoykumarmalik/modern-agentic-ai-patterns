# TOL-005 · Tool Execution Gateway

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-005-tool-execution-gateway`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

A pure gateway simulation. Fixtures cover a matching approval, edited label, missing or mismatched approval, expiry, quota, policy outage, uncertain effect, wrong ticket, injected approval, malformed counter, abstention and the final allowed slot. Expect 4 attempts over 72 decision combinations. The code increments counters in a single call only. It neither persists approvals nor performs a write. Disable enabled in a copy to test revocation. Never pass trusted replay fields from an actual caller.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
