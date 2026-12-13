# MAC-008 · Agent Voting

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 078

Apply a voting rule and abstention threshold to independent decisions. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-008-agent-voting
python3 main.py
sh verify.sh
```

The first batch suggests contracts. The second and third go to review. The final batch suggests technical despite the charge example's human label. Change the margin to one and observe the second batch become eligible. Restore two before comparing expected results.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
