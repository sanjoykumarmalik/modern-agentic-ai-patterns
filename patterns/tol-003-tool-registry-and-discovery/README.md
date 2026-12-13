# TOL-003 · Tool Registry and Discovery

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-003-tool-registry-and-discovery`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Test an immutable snapshot supplied as data. Cases cover first and second pages, stale epoch, conflicting releases, duplicate rows, no visible operations, invalid offsets, malformed metadata, an independent publication example and an empty catalog. The evaluator checks all 120 orderings of five records. No remote registry or external publication occurs. Case 11 is a separate fixture, never a live replacement under the same epoch. Set page_size to 2 in a copy and inspect the first page.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
