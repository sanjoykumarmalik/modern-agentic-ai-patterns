# MEM-003 · Semantic Memory

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/mem-003-semantic-memory`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

The fixture models a profile-submitted service channel, not permission to send. Cases cover supersession, withdrawal, expiry, future activation, informal chat, pending approval, purpose, tenant and subject mismatches, duplicate revision, Boolean validation, empty state and an explicit later revision. Expect 366 timeline checks. Change day to 19 in a copy to observe the pre-withdrawal result. No contact data or message delivery is used.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
