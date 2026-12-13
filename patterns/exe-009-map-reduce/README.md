# EXE-009 · Map-Reduce

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 087

Partition a large input and reduce partial outputs into a final result. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/exe-009-map-reduce
python3 main.py
sh verify.sh
```

The first replay reports 0.6667. The second is incomplete. The third detects a repeated case. Compare the fourth case's null rate with the fifth case's zero rate. Set size to three and observe how the first result stays constant while the simulated lost index in the second case no longer exists. Restore size two before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
