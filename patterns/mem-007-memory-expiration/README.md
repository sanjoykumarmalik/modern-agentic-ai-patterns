# MEM-007 · Memory Expiration

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Retire records and derived copies according to explicit lifecycle rules. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict

class Retirement(TypedDict):
    version: int
    pending: set[str]
    tries: dict[str, int]
```

Production storage also needs the absolute deadline, retirement time, reason code, scope, sink inventory revision and a task receipt per generation and destination. Store just enough identity to prevent resurrection during replay. Put a separate retention policy on those markers.

Each lab case specifies current time, principal permission, record withdrawal, cached generation and an array of unavailable destinations for each cleanup pass. The authoritative generation is 7 and the deadline is 100.

```json
[90,true,true,7,[["index"]]]
```

```json
{"hit":false,"state":"pending","pending":["index"],"remaining":{"index":7}}
```

`hit` means usable by this caller. `active` describes record lifecycle even when this caller is denied. `pending`, `escalate` and `cleared` describe cleanup of the target generation only. Empty pass lists simulate delayed dispatch. Fixtures accept nonnegative integer time, positive integer versions, actual booleans and registered sink names.

Test the second before expiry, the exact deadline, a revoked principal, early withdrawal, a newer cache generation and a persistent sink outage. The companion explores 128 combinations of time, permission, retirement, version and adapter availability.

In a thirty-minute customer exercise, warm all three paths, suspend deletion, withdraw the record and inspect the actual model input. Require zero retired values in that input. Restore one destination and verify progress without reopening visibility. In staging, inject a late summary publication and a backup restore. Retain evidence of both checks.
