# SEC-006 · Tenant Isolation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 118

Scope storage, retrieval and execution to an independently verified tenant. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/sec-006-tenant-isolation
python3 main.py
sh verify.sh
```

Expect Dock A, Dock B, a Dock A hit, four holds and a fresh Dock A read for another session. Reverse the first two requests and confirm each label stays with its own account. Restore the order before comparing against the saved output.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
