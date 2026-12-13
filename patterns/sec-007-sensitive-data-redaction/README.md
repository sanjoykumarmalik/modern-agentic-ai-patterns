# SEC-007 · Sensitive Data Redaction

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 119

Remove or tokenize restricted values before crossing a boundary. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/sec-007-sensitive-data-redaction
python3 main.py
sh verify.sh
```

The first two outputs are fast lookup and slow draft. Three nulls follow. The final two bands are slow and medium. Replace the error detail with another nested object and repeat verification. The expected output should remain unchanged.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
