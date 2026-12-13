# TOL-001 · Typed Tool Invocation

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-001-typed-tool-invocation`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The first two calls return packed and shipped. Cases 3–10 cover abstention, denial, type, non-ASCII digits, whitespace, unknown operation and two scope overrides. The last four simulate timeout, wrong tenant, wrong order and unknown state. The evaluator exercises every three-digit suffix against a local dictionary. Expect 2 authorized reads. Set enabled to false in a copy and confirm zero calls. No remote endpoint, account or credential is involved.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
