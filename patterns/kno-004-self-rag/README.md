# KNO-004 · Self-RAG

Sanjoy Kumar Malik — Modern Agentic AI Patterns

Use trained reflection tokens to decide retrieval and assess generation. Python 3.10+ with standard library only. Enter this directory and run:

```sh
python3 main.py
python3 -m unittest -v
sh verify.sh
```

Run from this project directory. main.py reads cases.json and config.json and prints a JSON array in fixture order. verify.sh compares the full output with expected.json after testing. Add an input to a copy of cases.json and review the change before updating the golden output. All data are synthetic. No network, cloud credentials, real writes to customer systems or model calls. prompt.txt is an optional interface specification. See architecture.mmd and the accompanying chapter for deployment boundaries.

```python
from typing import TypedDict, Literal

class Candidate(TypedDict):
    passage: str
    claim: str
    relevant: bool
    support: Literal["full", "partial", "none"]
    utility: int
```

Each candidate array follows this order. Bind real observations to model revision, tokenizer digest, segment number, passage version and decoding run. Store permitted signal summaries and references. Avoid retaining complete prompts merely to explain a branch.

The four inputs are two probability masses, the mandatory-evidence flag, remaining retrieval allowance and simulated candidates.

```json
[[0.3,0.2],false,1,[["P1","Approval before release",true,"full",4]]]
```

```json
["select","P1"]
```

Other dispositions are `skip`, `budget` or `review` with a null ID. The two masses must be finite, nonnegative and have a positive sum no greater than one apart from numerical tolerance. Utility is an integer from one to five. Scope and required status come from the application.

A pair of 0.03 and 0.02 also normalizes to 0.60. Most mass then lies outside the pair. Monitor total mass separately and establish an uncertainty fallback from validation data. The laboratory deliberately demonstrates the ratio without imposing a universal minimum.

The ten fixtures cover an exact threshold, mandatory override, missing budget, partial support, false full support, conflicting eligible candidates, irrelevant evidence and a high-utility unsupported alternative. The 360 combinations vary retrieval score, mandate, budget, relevance, support and utility. Tests assert the number of callback invocations and whether a selection is permitted.

For a thirty-minute assessment, inspect the model endpoint and compare replay decisions with hand labels. Before deployment, collect real token distributions on a separate calibration set, freeze thresholds and evaluate on held-out tasks. Compare always-retrieve, optional retrieval and mandatory overrides. Report false skips among evidence-required questions and unsupported answers among released responses. Synthetic tests provide no estimate of those live rates.
