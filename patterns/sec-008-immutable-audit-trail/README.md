# SEC-008 · Immutable Audit Trail

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 120

Retain protected action evidence under a defined retention policy. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/sec-008-immutable-audit-trail
python3 main.py
sh verify.sh
```

Expect count four and only `original` to verify among six histories. Inspect `test_trust_limit` to see why an independently retained checkpoint matters. No protected bucket or cloud trail is created.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. The output includes a checkpoint and six history checks for the supplied four events. Keep at least two records when experimenting. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
