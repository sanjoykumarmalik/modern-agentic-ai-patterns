# MAC-007 · Multi-Agent Debate

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 077

Exchange counterarguments before an adjudicated choice. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-007-multi-agent-debate
python3 main.py
sh verify.sh
```

The first pair yields confirmed on one surviving reference. The second holds despite agreement. The third holds because two decisive claims conflict. Swap the two submissions in case one. The verdict order changes while the conclusion remains stable. Restore the fixture before checking expected results.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
