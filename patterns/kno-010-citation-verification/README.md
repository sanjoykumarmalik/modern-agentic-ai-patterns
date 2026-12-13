# KNO-010 · Citation Verification

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 069

Check each claim against the passage it cites and flag unsupported text. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/kno-010-citation-verification
python3 main.py
sh verify.sh
```

The first report passes. The second holds despite the exact phrase match. The third reports a value mismatch. In the second replay change the predicate to `possible cause` and inspect the new result. Restore the original input before running the regression check.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
