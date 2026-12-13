# MAC-005 · Agent Delegation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 075

Lend a specialist a scoped task while retaining responsibility. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-005-agent-delegation
python3 main.py
sh verify.sh
```

Only the first replay succeeds. The second expires and the third carries a stale version. Change the configured version to nine and inspect why the first replay now requires review. Restore eight before running the comparison script.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
