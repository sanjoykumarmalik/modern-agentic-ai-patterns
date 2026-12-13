# PLN-006 · Plan Validation

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/pln-006-plan-validation`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Cases cover two safe orderings, wrong scope, stale revision, forbidden suffix, missing restoration, missing backup, repeated probe, self-approval, empty plan, Boolean revision and early restoration. The evaluator checks 120 permutations against an independent positional rule. Expect 2 admissions and 118 rejections. Lower window to 11 in a copy to test the margin. The synthetic staging simulator projects only success transitions. It never touches a service or grants permission.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
