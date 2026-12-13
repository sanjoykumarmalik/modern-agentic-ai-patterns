# CTX-002 · Prompt Routing

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/ctx-002-prompt-routing`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Case 5 contains an intentional semantic misroute even though the answer satisfies the template. Case 6 returns a field from the wrong template. Other cases cover both classes, mixed and unsupported complaints, a failed adapter, a prompt-name attempt, blank text and unused responses. Expect route counts 6 correct, 1 wrong and 5 held. The keyword comparator holds case 5 and the draft gate holds cases 6 and 7. Disable late in a copy to test per-template rollback. In a live adapter use only the selected role block from prompts/system.txt. No text is sent.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
