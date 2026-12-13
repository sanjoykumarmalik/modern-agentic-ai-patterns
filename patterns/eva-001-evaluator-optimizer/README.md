# EVA-001 · Evaluator-Optimizer

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 094

Feed criterion-specific feedback to a generator until a threshold or limit is reached. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Use Python 3.11 or later and a POSIX shell from the repository root.

```bash
cd patterns/eva-001-evaluator-optimizer
sh verify.sh
python3 main.py
```

Read the six statuses in order. Expect pass, budget, pass, ask_owner, stalled and pass. Reduce max_reviews to two in a disposable copy. The first case now ends at budget with fallback unresolved. Restore the configuration before comparing against the packaged results.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
