# REL-003 · Circuit Breaker

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 105

Stop repeated calls to a failing dependency until a probe succeeds. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-003-circuit-breaker
sh verify.sh
python3 main.py
```

Expected final states are open, closed, open, open, open and closed. In the fifth case move the success from 16 to 15. The probe now completes before expiry and should recover the circuit. Restore the original fixture before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
