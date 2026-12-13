# KNO-003 · Corrective Retrieval

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Grade retrieved evidence and trigger a repair route when inadequate. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict, Literal

class Clause(TypedDict):
    tenant: str
    schedule: str
    revision: int
    approver: Literal["supervisor", "manager"] | None
    timing: Literal["before_release"] | None
```

The configuration uses arrays in this field order. Each identifier resolves to one synthetic row. Track target, first grade, route, final grade, source IDs, rule version and remaining attempts in the production trace. A null field means unknown, never “no approval needed.”

The replay supplies an initial list of IDs, simulated responses keyed by route and a repair budget. A missing route simulates timeout. A successful empty retrieval returns an empty list.

```json
[["d"],{"parent":["a"]},1]
```

```json
{"trace":["partial","parent","ready"],"cite":"a"}
```

Only a final `ready` permits a citation. Other grades are `miss`, `partial`, `conflict` and `blocked`. A failed adapter adds `timeout`. Reject packets larger than eight records, unregistered identifiers and budgets outside zero or one. The application binds the target independently from the returned evidence.

The twelve fixtures exercise direct acceptance, two repair routes, scope failure, conflicting values, an empty registry, a timeout and exhausted budget. The suite also explores 162 initial-row, replacement-row and budget combinations. It checks that terminal grades trigger no read and that an unauthorized or contradictory replacement cannot yield the tested citation.

For a thirty-minute review, have a policy specialist label each initial packet before seeing the repair. Compare a no-repair baseline, unconditional registry lookup and targeted repair. Count valid recoveries, unsupported releases, additional reads and delays. Inspect every change from a partial packet to a released answer. Require zero scope violations and no acceptance of known contradictions.
