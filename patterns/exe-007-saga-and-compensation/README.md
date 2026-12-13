# EXE-007 · Saga and Compensation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 085

Coordinate local commits and define recovery for completed steps. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/exe-007-saga-and-compensation
python3 main.py
sh verify.sh
```

The fourth replay returns the kit and releases the slot. The fifth leaves both open. The sixth leaves only the slot. The seventh identifies an unknown confirmation and requests a probe. Compare the latter with a definite rejection before changing any recovery rule.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
