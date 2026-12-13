# MAC-001 · Orchestrator-Worker

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 071

Create request-specific assignments and synthesize returned results. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-001-orchestrator-worker
python3 main.py
sh verify.sh
```

The first replay selects one specialist. The second returns three ordered entries. The third holds on a contract outage. Lower the limit to two and observe that the full request now requires clarification before dispatch. Restore three before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
