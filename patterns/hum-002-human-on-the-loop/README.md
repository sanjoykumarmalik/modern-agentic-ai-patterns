# HUM-002 · Human-on-the-Loop

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 089

Expose live activity with a practical intervention window. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/hum-002-human-on-the-loop
python3 main.py
sh verify.sh
```

The second case stops at four seconds after two changes. The fourth exceeds tolerance with six. The fifth misses detection entirely. Reduce the batch size to one and compare the fourth case. Restore two before checking the expected file.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
