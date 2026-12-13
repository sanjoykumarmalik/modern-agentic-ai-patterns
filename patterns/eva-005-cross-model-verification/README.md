# EVA-005 · Cross-Model Verification

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 098

Use a separate model to challenge a proposed answer and surface disagreement. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-005-cross-model-verification
sh verify.sh
python3 main.py
```

Expect agree, obligation, duration, basis, model_review, agree, source_review and unresolved. Compare rows six and seven. In a disposable copy set the sixth integrity flag to false. The missed count falls to zero because a defect was detected upstream. The model itself did not improve.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
