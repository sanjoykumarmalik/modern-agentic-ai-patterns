# EVA-004 · Confidence-Based Routing

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 097

Use calibrated error estimates to choose acceptance or further review. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-004-confidence-based-routing
sh verify.sh
python3 main.py
```

Expect four accepted fields and one escaped error. Lower max_bps to 99 in a temporary copy. No band now qualifies. Observe how the workload changes and why zero escaped errors alone is a misleading success metric. Restore the configuration before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
