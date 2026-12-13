# TOL-004 · Tool Adapter

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-004-tool-adapter`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Alpha and Beta are fictional. The first two fixtures project the same lead. Negative cases cover unknown codes, type drift, identity mismatch, timeout, unauthorized account, malformed identifier, unexpected fields and unknown adapter. Case 14 returns closed. Expect 12 provider mappings across two customers and three stages. The trusted adapter is explicit in each fixture to test both bindings. Never accept it from the model. No CRM is contacted. Remove C01 from accounts in a copy to verify early denial.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
