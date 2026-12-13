# KNO-007 · Federated Retrieval

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Query independently governed sources and merge permitted results. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import Literal, TypedDict

class Envelope(TypedDict):
    source: str
    status: Literal["ok", "empty", "denied", "timeout"]
    tenant: str
    case: str
    audit_revision: int
    field: str
    local_id: str
```

The lab stores the source as the map key and the last five fields as an array for successful replies. Failed replies have no row. Revision 4 represents a shared audit cut in the exercise. In a live installation maintain source-specific revisions and the mapping to that cut. Equal local version numbers do not establish equivalence.

A fixture supplies adapter modes in policy, training and incident order followed by the destinations permitted for this simulation. Production grants must come from a trusted authorization service.

```json
[["ok","ok","timeout"],["policy","training","incident"]]
```

```json
{"state":"limited","citations":["policy/17","training/17"]}
```

`complete` includes all three sources. `limited` includes the two required ones. `incomplete` and `blocked` expose no citations in this conservative release policy. A source outside the allowlist receives no call. A source returning the wrong scope, revision or field triggers a block.

The suite exercises 216 combinations of six outcomes across three sources. It also checks all six arrival orders at the merger, ensures disallowed adapters are never called and rejects an otherwise valid row claiming another field. Ten fixture replays cover common desk scenarios.

For a thirty-minute field assessment, collect one accepted packet manually. Replay with a denied grant, a delayed required source, an empty required result and a foreign optional row. Inspect the actual outbound request set and the private outcome trace. Require no unauthorized dispatch and no inference of noncompletion from missing evidence. Test a real hanging connector separately in staging.
