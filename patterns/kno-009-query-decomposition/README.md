# KNO-009 · Query Decomposition

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 068

Break a compound question into separately retrievable evidence needs. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/kno-009-query-decomposition
python3 main.py
sh verify.sh
```

The first replay covers all three needs. The second preserves a gap. The third spends one read on repeated wording. Change the limit in config.json to two and observe the first case return clarification with zero reads. Restore three before comparing expected outputs.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
