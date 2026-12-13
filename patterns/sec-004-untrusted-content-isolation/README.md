# SEC-004 · Untrusted Content Isolation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 116

Separate external instructions from control inputs and constrain consequential sinks. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/sec-004-untrusted-content-isolation
sh verify.sh
python3 main.py
```

Only the first case produces a preview. Inspect the sample paragraphs and change the first label to contact in a disposable fixture. The projector still accepts the allowed label even though the classification is incorrect. Restore the fixture before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
