# CTX-010 · Structured Output Enforcement

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-010-structured-output-enforcement`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Expect candidate cases 1, 2 and 14. Case 14 intentionally uses the wrong queue for the same two delayed parcels as case 1. The parser cannot detect that semantic error. Other fixtures cover abstention, truncation, extra text, duplicate keys, Boolean, decimal, NaN, range, wrong version, added owner, size and a noncomplete stop. Expect 100 candidates across 168 combinations. The JSON Schema is in schemas/contract.md. The local parser enforces a stricter integer representation. It does not implement provider decoding or create tickets.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
