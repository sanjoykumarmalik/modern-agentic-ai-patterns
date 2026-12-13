# SEC-001 · Policy-Enforced Execution

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 113

Evaluate the precise action and current context at the enforcement point. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/sec-001-policy-enforced-execution
sh verify.sh
python3 main.py
```

Expect permit, mismatch, expired, conflict, scope, policy and unavailable. Remove F9 from the allowed list in a disposable copy while leaving the original approval untouched. The first case should now return policy with the desk unchanged. Restore the configuration before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
