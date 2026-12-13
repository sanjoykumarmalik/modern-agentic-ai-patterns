# KNO-005 · GraphRAG

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Build entity communities and aggregate their summaries to answer global questions. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict

class ReportEdge(TypedDict):
    report: str
    tenant: str
    left: str
    right: str
    theme: str

CommunityReport = dict[str, list[str]]
```

Each fixture row represents one source report with one edge and one label. Real documents can supply multiple claims. Use a separate edge identifier and retain the original report ID for counting. Store source span, entity resolution version, community level, effective grants and a summary input digest.

The driver accepts organization, maximum community reads and a list of synthetic source IDs excluded before rebuilding. Production exclusions must come from an authorized manifest.

```json
["north",2,[]]
```

```json
{"covered":2,"total":2,"status":"complete","recurring":{"approval":["A","B","D"],"timeout":["E","F"]}}
```

A complete result with no recurring themes means no theme met the rule in the indexed population. An insufficient result with an empty map makes no such claim. The fixture budget is an integer from zero to five. Identical deliveries collapse by ID. A changed row under an existing ID is rejected.

The suite enumerates 128 subsets of seven reports with three query budgets each. It checks 384 combinations against direct distinct-report counts when coverage permits, plus duplicate and reversed ingestion. Separate tests inject a bridge, an ID collision, a deletion and an empty population.

For a thirty-minute field assessment, compare nearest passages, a direct full scan and community findings on one adjudicated question. Calculate theme recall against the labeled set and inspect every supporting ID. Remove a report that supplies the second occurrence of a theme and rebuild. Require its disappearance from the recurring list. Evaluate extraction errors separately because the simulator starts with labels.
