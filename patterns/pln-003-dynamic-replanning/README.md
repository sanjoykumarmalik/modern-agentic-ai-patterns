# PLN-003 · Dynamic Replanning

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/pln-003-dynamic-replanning`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The 12 cases cover stock withdrawal, simultaneous address change, duplicate, sequence gap, two effect states, depleted repair allowance, missing supply, quantity and date failures, malformed supply and duplicate fact. Expect two review proposals, seven new steps versus eight for rebuilding both, and 75 boundary combinations. The offer is a synthetic lead, not a reservation. The example is a pure proposal function for the A to B transition only. The optional summary prompt has no execution authority. In a copy change event to 11 and verify refresh.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
