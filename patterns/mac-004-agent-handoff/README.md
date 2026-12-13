# MAC-004 · Agent Handoff

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 074

Transfer active ownership with a bounded case record. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-004-agent-handoff
python3 main.py
sh verify.sh
```

The first case transfers to contracts at version 8. The second leaves technical support responsible. The third expires. The fifth accepts once despite two events. Change the first tick to five to observe the expiry boundary, then restore the fixture before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
