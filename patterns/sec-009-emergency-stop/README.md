# SEC-009 · Emergency Stop

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 121

Revoke admission and fence pending actions within a specified scope. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/sec-009-emergency-stop
python3 main.py
sh verify.sh
```

The 13 commands produce two held outcomes, a west commit during the stop and a fenced east attempt after restart. The last two outcomes are `committed` and `already_done`. Swap the first east commit and stop in a disposable fixture and observe the changed outcome before restoring it.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
