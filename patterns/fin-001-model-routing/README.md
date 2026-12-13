# FIN-001 · Model Routing

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 122

Select an eligible model before inference using task and service constraints. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-001-model-routing
python3 main.py
sh verify.sh
```

Expect compact, three wide selections, three holds and compact. Increase the last row's size by one token. The compact limit now fails and wide exceeds the budget. Restore the fixture after examining the changed result.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
