# CTX-001 · Prompt Chaining

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-001-prompt-chaining`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Cases include two approved orders, unavailable extraction, wrong value, duplicate label, Boolean citation, added promise, unavailable draft, stale source, empty source, altered number and extra field. Expect 15 calls versus 20 eager calls on admitted inputs or 10 with one extraction and a renderer. The exact-label grammar is deliberately narrow. Only synthetic fixture outputs are consumed. Set calls to 1 in a copy and observe budget on case 1. The two stage prompts are separated by role headings in prompts/system.txt. Send each stage only its own section.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
