# CTX-003 · Dynamic Prompt Assembly

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-003-dynamic-prompt-assembly`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The first three cases exercise English, Kannada and literal placeholder text. Remaining cases cover tenant, release, locale, dates, blank input, extra fields, oversized Unicode and a null note. The evaluator checks six note variations per locale. The exact compiled instructions live in src/demo.py. prompts/system.txt documents the design. Change bytes to 100 in a copy and run the demo to see size rejection. No model quality or language fluency is tested.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
