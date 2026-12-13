# HUM-004 · Human Escalation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 091

Route unresolved cases with evidence to a responsible queue. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/hum-004-human-escalation
python3 main.py
sh verify.sh
```

The first case transfers responsibility to contracts. The second remains pending. The third requires duty intervention. The fourth rejects the wrong queue. Change the second elapsed value to fifteen and observe the pending case switch to manual while intake remains responsible. Restore ten before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
