# HUM-006 · Maker-Checker

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 093

Require an independent reviewer distinct from the proposer. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root run with Python 3.11 and a POSIX shell.

```bash
cd patterns/hum-006-maker-checker
sh verify.sh
python3 main.py
```

Expect ready, self_review, wrong_tenant, stale, rejected, expired and stale. In a temporary fixture, change the first checker to alt. The first result should become self_review despite its valid role. Restore the input before rerunning verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
