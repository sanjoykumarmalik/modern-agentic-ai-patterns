# PLN-005 · Rolling-Horizon Planning

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/pln-005-rolling-horizon-planning`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Case 1 changes future slots, case 2 stops after a single window, cases 3 and 4 repeat a confirmed or a tentative delivery, case 5 supplies a malformed later window, case 6 starts idle, case 7 exceeds the tick cap, cases 8 and 9 are invalid and case 10 is stable. The evaluator compares assignments with the latest head in each of two fully occupied three-tick sequences. Expect 2 versus 0 disagreements in case 1 and 0 versus 0 in case 10. No route optimization, booking or message delivery occurs. Change ticks to 2 in a copy to see retained commitments.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
