# FIN-007 · Request Batching

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 128

Group compatible independent requests within a waiting limit. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-007-request-batching
python3 main.py
sh verify.sh
```

Seven output rows describe five batches and two intake exceptions. Run `python3 -m unittest test_main.Batch.test_order` to exercise the shuffled result join. Change the waiting limit in a disposable copy and inspect the first group to flush before restoring the configuration.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. The output groups records by logical flush time and reports intake exceptions. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
