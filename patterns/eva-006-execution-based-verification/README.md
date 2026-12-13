# EVA-006 · Execution-Based Verification

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 099

Run a candidate against controlled fixtures and inspect outcomes. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-006-execution-based-verification
sh verify.sh
python3 main.py
```

Expect one passing candidate and three failing controls. In a temporary copy replace the edge minute with 241 while leaving its expected action unchanged. The late candidate now fails only history. Restore the fixture before checking expected output.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
