# KNO-002 · Agentic Retrieval

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Let the controller inspect evidence and choose subsequent searches. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict, Literal

class Result(TypedDict):
    status: Literal["supported", "review", "blocked", "cycle",
                    "budget", "unavailable", "unresolved"]
    fact: Literal["standard", "supervisor"] | None
    calls: int
    trace: list[str]
```

The ordered trace acts as the visited set for three calls. For wider searches, keep an ordered audit trail and a hash set of canonical source, object, revision and normalized query. Map aliases to canonical keys before testing for repetition.

The offline driver reads case ID, trusted tenant, budget and an optional failure-injection key.

```json
["R1","north",3]
```

```json
{"status":"supported","fact":"supervisor","calls":3,"trace":["case/R1","policy/P1","schedule/S1"]}
```

Only a supported result carries a fact. The trace is operator evidence and must be withheld from unprivileged callers. Case IDs match an uppercase R followed by digits. The source registry and tenant are supplied by trusted application configuration in deployment. The fourth test argument must never become a public API parameter.

The twelve fixtures cover early completion, a three-step answer, circular links, inaccessible data, a disallowed directory, conflict, budget exhaustion and a timeout. The suite enumerates 256 combinations of case, tenant, budget and injected outage. It checks call ceilings, unique attempts and suppression of unsupported facts.

For a thirty-minute comparison, run the same discrepancies through one fixed search, an unconditional three-source workflow and the controller. Label the minimum sufficient path before seeing the output. Measure exact requirement accuracy, extra reads and unresolved cases. Require zero cross-tenant facts and zero over-budget attempts. Review any case where an apparently cheaper path skipped a mandatory source.
