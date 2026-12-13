# REL-007 · Execution Budget

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 109

Reserve and debit finite step, token, time and spend allowances before dispatch. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-007-execution-budget
sh verify.sh
python3 main.py
```

The first case ends with one step and ten microcredits. The second stops pending. The seventh records a negative balance of ten microcredits. Raise the second proposed charge in the first case from 120 to 121. It should be denied even though its simulated actual charge is lower. Restore the fixture before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
