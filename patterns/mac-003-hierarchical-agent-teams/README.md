# MAC-003 · Hierarchical Agent Teams

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 073

Delegate control through nested teams with local decision rights. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-003-hierarchical-agent-teams
python3 main.py
sh verify.sh
```

The first case reserves five units. The third holds because technical support cannot perform the scope check. The fifth reserves three units. Reduce the regional budget to four and replay. The first case now holds while the fifth remains feasible. Restore five before comparing the expected file.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
