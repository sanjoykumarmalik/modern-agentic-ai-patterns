# MEM-008 · State Checkpointing

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Persist a consistent execution snapshot at a recovery boundary. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict

class Head(TypedDict):
    run: str
    schema_id: int
    source: str
    cursor: int

class Receipt(TypedDict):
    run: str
    pos: int
    receipt: str
```

The primary key on evidence is the pair of run and position. The ordered step list is part of the schema. Changing its order requires a version change. In production include tenant, policy dependencies, evidence expiry and workflow build identifier. A lease generation prevents a former owner from advancing after reassignment.

The replay accepts attempted check count, interruption point on the final attempt, current source, permission and live preference availability.

```json
[2,"lost_ack","D4",true,true]
```

```json
{"next":"totals"}
```

The allowed interruptions are `none`, `gap` and `lost_ack`. Counts range from zero to three. Recovery returns a step name, `deny`, `review`, `revalidate`, `ask_channel` or `review_draft`. Consumers must reject unknown outputs. The lab models one prebound run and a separately supplied authorization decision.

The harness exercises 72 combinations of attempted position, failure point, source, permission and preference. It also exits a child process during an uncommitted SQLite update, reopens the database and verifies that identity is still due. Separate tests inject inconsistent receipts, stale writes and an unknown schema. These checks do not simulate storage hardware failure.

For a thirty-minute field assessment, time a clean restart and a restart after each boundary. Count repeated calls and inspect the evidence shown to the reviewer. Require no skipped checks, no access after withdrawal and no dispatch on resume. Include a source change during downtime.
