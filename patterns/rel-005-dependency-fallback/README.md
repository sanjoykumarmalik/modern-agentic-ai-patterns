# REL-005 · Dependency Fallback

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 107

Switch to a compatible authorized backup after failure. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-005-dependency-fallback
sh verify.sh
python3 main.py
```

Expect primary, secondary, stop, policy, incompatible, deadline, stale, isolate and unavailable. Change the second response revision from 41 to 40. The call still occurs but its value must disappear. Restore the fixture before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
