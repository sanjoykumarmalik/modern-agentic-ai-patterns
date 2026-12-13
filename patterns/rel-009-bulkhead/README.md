# REL-009 · Bulkhead

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 111

Partition capacity so a failing workload cannot exhaust all workers. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-009-bulkhead
sh verify.sh
python3 main.py
```

Inspect the first two reports together. The split protects a and b in the first but defers c in the second. In a temporary configuration change live to one and repair to two. Observe which request loses its protected slot. Restore the original before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
