# EXE-003 · Event-Driven Execution

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 081

Start or advance work from a correlated event. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/exe-003-event-driven-execution
python3 main.py
sh verify.sh
```

The second case records a duplicate and one intent. The third rejects the stale attempt. The fifth remains in review despite the later ready result. Change the configured attempt to one and inspect how the third trace changes. Restore two before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
