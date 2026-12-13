# KNO-006 · Multi-Hop Retrieval

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Use one retrieved fact as the key for a subsequent lookup. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict

class Edge(TypedDict):
    evidence_id: str
    tenant: str
    source: str
    relation: str
    target: str
    start: int
    end: int
```

The fixture arrays use this order. Start is inclusive and end exclusive. Keep incident time, caller, source revision vector, current node, next predicate, remaining reads and proof in run state. An immutable evidence ID must resolve to the exact historical fact. A link to a mutable current page is inadequate.

The driver accepts incident, synthetic tenant, effective day, unavailable evidence IDs and read cap.

```json
["D","north",9,[],3]
```

```json
{"status":"resolved","result":"U4","proof":["A","B","C"]}
```

Other outcomes are `missing`, `ambiguous` and `budget`, each with a null result. The proof may contain a completed prefix for restricted troubleshooting. The unavailable list is a failure-injection aid. A real caller must never choose which contradictory records to suppress.

The companion exercises 512 combinations of eight dates, two tenants, four budgets and eight evidence-removal masks. An independent expected-result table checks staff identity. Other tests cover duplicate rows, reversed order, unavailable bridge facts and a misleading mention.

In a thirty-minute field review, label each required edge for a sample of historical cases. Score answer accuracy and complete-path accuracy separately. Repeat at exact assignment boundaries and with a stale current-only roster. Require no released identity after an inaccessible intermediate link and no declaration of actual approval without separate evidence.
