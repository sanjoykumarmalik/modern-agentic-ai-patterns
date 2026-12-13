# REL-001 · Bounded Retry

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 103

Retry transient faults with capped attempts, backoff and jitter. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-001-bounded-retry
sh verify.sh
python3 main.py
```

The first script returns at 120 milliseconds. The exhausted script starts at zero, 50 and 140 milliseconds. Reduce the first budget to 189 in a disposable copy. The second slot would finish at 190, so the controller stops after the first attempt. Restore the fixture before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
