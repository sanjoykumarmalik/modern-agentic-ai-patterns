# HUM-005 · Progressive Autonomy

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 092

Expand permitted actions only after evidence meets release thresholds. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root with Python 3.11 and a POSIX shell, run

```bash
cd patterns/hum-005-progressive-autonomy
sh verify.sh
python3 main.py
```

The seven independent decisions are supervised, draft, draft, limited, draft, supervised and supervised. Change the first error count to two in a disposable copy and run the Python command again. The first answer should remain draft. Restore the fixture before checking the reference output.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
