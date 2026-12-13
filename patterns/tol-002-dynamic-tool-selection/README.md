# TOL-002 · Dynamic Tool Selection

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-002-dynamic-tool-selection`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The 12 examples cover three direct matches, ambiguous status, no match, out-of-list choices, a wrong in-list selection, boundary tie, repeated and malformed terms and abstention. Case 8 proves that membership does not guarantee a correct choice. Expect 64 grant combinations and 6 target inclusions versus 3 correct final picks. The catalog is a synthetic in-process mapping. No operation runs. Lower limit to 1 to study a tie across the boundary.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
