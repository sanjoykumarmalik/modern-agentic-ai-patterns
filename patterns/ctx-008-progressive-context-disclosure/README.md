# CTX-008 · Progressive Context Disclosure

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-008-progressive-context-disclosure`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The demo returns root IDs for inspection. The adapter uses TITLES to render their labels. X becomes visible only after R and only for authorized readers. The reference to X inside the R body is internal catalog data. The final pack is withheld on failure. Cases cover returns, delivery, direct child requests, incomplete paths, repetition, restricted access, stale versions, wrong topic, abstention, duplicate policy data, surplus choices and empty access. Expect one complete path among 16 pairs. Set reads to 1 to see the exception gate. The recorded selector is optional because the two known topics admit a deterministic route.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
