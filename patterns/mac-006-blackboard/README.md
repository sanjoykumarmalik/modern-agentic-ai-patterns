# MAC-006 · Blackboard

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 076

Allow independent specialists to react to gaps in a shared solution. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-006-blackboard
python3 main.py
sh verify.sh
```

The first case skips reconciliation. The second selects B after four operations. The third returns review. Move assemble to the front of the priority list and observe that eligibility still prevents early assembly. Restore the original configuration before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
