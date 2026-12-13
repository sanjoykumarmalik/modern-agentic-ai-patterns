# TOL-006 · Tool Result Validation

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-006-tool-result-validation`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Only cases 1 and 2 export a record. The other fixtures test scope, correlation, staleness, future time, Boolean timestamps, unknown state, extra content, failed envelope, numeric success and null body. Expect 11 accepted observations out of 120 generated replies. Change age to 4 in a copy to see case 1 expire. The return is a projection, never an account authorization. Provider authentication and source truth are outside the fixture.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
