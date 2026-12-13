# EXE-008 · Fan-Out and Fan-In

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 086

Dispatch independent work and join under a completeness rule. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/exe-008-fan-out-and-fan-in
python3 main.py
sh verify.sh
```

The first replay is ready without an estimate. The second reports missing terms. The third is blocked. The fourth holds conflicting terms replies. Increase the deadline to six and inspect the changed second result. Restore five before checking the expected file.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
