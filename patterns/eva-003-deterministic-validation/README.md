# EVA-003 · Deterministic Validation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 096

Reject candidates violating explicit domain invariants. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-003-deterministic-validation
sh verify.sh
python3 main.py
```

Expect pass, sum_mismatch, duplicate, incomplete, source_mismatch, currency and pass. In a disposable fixture change the final L2 amount from 4501 to 4502. The last pass becomes sum_mismatch. Restore the file before replaying the packaged comparison.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
