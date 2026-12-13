# MEM-006 · Memory Consolidation

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Reconcile repeated observations into curated durable records. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import Literal, TypedDict

class Decision(TypedDict):
    epoch: int
    status: Literal["hold", "review", "suppress", "publish"]
    value: Literal["email", "paper"] | None
    evidence: list[str]
```

Retain the snapshot revision, policy version and scope alongside this result. Epoch zero denotes no evidence. A withdrawal dominates its generation. Only the trusted source can open a later generation after a renewed declaration. The lab assumes this check already succeeded.

Each array contains event ID, original capture channel, declaration generation and normalized choice. The lab operates on one preauthorized partition. The fifth fixture is:

```json
[["a","portal",2,"email"],["b","desk",2,"email"]]
```

```json
{"epoch":2,"status":"publish","value":"email","evidence":["a","b"]}
```

Accept positive integer generations, registered channels and enumerated choices only. Reusing an ID with different contents fails the batch. Every nonpublication has a null value. Empty input means a verified empty partition, never a failed query.

Replay the nine fixtures, then enumerate 341 ordered histories of length zero through four. Verify duplicate and reversal invariance, withdrawal precedence and suppression of older majorities. Inject a source outage separately in staging and verify that an unavailable snapshot cannot become an empty authoritative record.

For a thirty-minute assessment, compare latest-arrival, raw majority and this fold on adjudicated case histories. Stratify by imported copies and corrections. Require zero suggestions from withdrawn generations and review every disagreement with a steward before widening the pilot.
