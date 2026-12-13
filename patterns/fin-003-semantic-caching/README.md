# FIN-003 · Semantic Caching

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 124

Reuse an eligible prior answer when meaning, permissions and freshness match. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-003-semantic-caching
python3 main.py
sh verify.sh
```

The first three rows yield form R7, an inspection and form W1. The remaining six miss. Increase the threshold to one in a working copy and compare the first paraphrase with the original result. Restore the configuration before verifying.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
