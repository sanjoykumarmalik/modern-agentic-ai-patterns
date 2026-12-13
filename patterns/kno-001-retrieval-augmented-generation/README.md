# KNO-001 · Retrieval-Augmented Generation

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Condition generation on passages fetched for the request. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict

class Passage(TypedDict):
    key: str
    tenant: str
    audience: str
    start: int
    end: int
    category: str
    text: str
```

Rows in `config.json` follow that order. Start is inclusive and end exclusive. A production packet also carries document revision, canonical source URI, index generation and section location. Record a digest of the exact text shown to the model for controlled replay.

A synthetic fixture supplies trusted context followed by the question. In production only the question is free text.

```json
["north","desk","inspection",3,"Are inspection reports eligible for expedited delivery?"]
```

```json
{"status":"answer","claim":"Inspection reports are eligible for expedited delivery after supervisor approval.","cite":"P1"}
```

Other valid outputs are `{"status":"abstain"}` and `{"status":"review"}`. Require a known source ID for every released claim. The lab accepts up to 240 characters and a narrow English delivery vocabulary. Its vocabulary check is a fixture guard, not a general intent classifier. Production should bind a selected question type or explicitly clarify ambiguous intent.

The companion checks 96 combinations of organization, role, category and day. It tests altered citations, dropped conditions, disallowed questions and deterministic ordering. The eleven replays include two conflicting clauses, an access restriction and an effective-date switch.

For a thirty-minute assessment, annotate the required passage and mandatory qualifier for ten real questions. Measure retrieval recall as answerable questions with required evidence in the packet divided by answerable questions. Measure support separately as fully supported released claims divided by released claims. Report empty denominators as unavailable. Inspect false abstentions and require zero unauthorized passages in model inputs. Compare against direct search with the same users and documents.
