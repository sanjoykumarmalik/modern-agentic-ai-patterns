# FIN-002 · Model Cascading

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 123

Escalate a failed quality check to a more capable eligible model. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-002-model-cascading
python3 main.py
sh verify.sh
```

The nine rows consume ten simulated calls and 32 units. Inspect the last `first` result. The companion also implements the corrected normalized rule in `strict`. Run `python3 -m unittest test_main.Checks.test_repaired` to verify nine calls and 30 units. Keep the original fixtures as evidence of the earlier failure.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
