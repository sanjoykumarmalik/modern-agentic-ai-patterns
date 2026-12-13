# KNO-008 · Hybrid Retrieval

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Fuse lexical and vector rankings for the same information need. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict

class RankedPacket(TypedDict):
    lexical: list[str]
    vector: list[str]
    fused: list[str]
```

A deployment also needs tenant, access-policy revision, manifest ID, query mode, exact fields, encoder version, branch status and cutoff. Use a canonical passage ID plus version. Distinguish multiple copies of the same passage from independent passages in a long manual.

The four fields are synthetic organization, question, supplied query vector and an optional normalized mandatory token. Empty string means exploratory search.

```json
["north","E17 scanner",[1,0],""]
```

```json
{"lexical":["A","B"],"vector":["C","A"],"fused":["A","C","B"]}
```

The lab accepts nonzero two-dimensional vectors with finite components between negative and positive one. A mandatory token must appear in the normalized query. A real product should bind mandatory constraints to the case and approved user controls. The simple tokenizer handles alphanumeric E17 but needs adaptation for codes containing punctuation.

For three IDs there are 16 possible ordered lists without repetition, including the empty list. The companion checks all 256 ordered list pairs for branch symmetry, duplicate invariance and candidate preservation. Additional tests cover tie ordering, E17 versus E170, zero vectors, tenant scope and invalid constants.

For a thirty-minute assessment, label a small balanced set of exact, descriptive and mixed queries. Run lexical-only, vector-only and fused search at the same display depth. Compare recall among known relevant passages and reciprocal rank of the first useful result. Inspect queries where fusion demotes a decisive exact match. Require zero exact-mode violations before rollout. Evaluate real embeddings separately.
