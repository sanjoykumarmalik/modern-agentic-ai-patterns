# EVA-007 · Continuous Evaluation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 100

Sample live outputs and assess them against a stable rubric. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-007-continuous-evaluation
sh verify.sh
python3 main.py
```

Expect within, within, alert, pending, within and insufficient. In the fourth cohort replace the null for 3-13 with fail. The decision becomes alert. Change it to pass and the decision becomes within. Restore the original data before comparing with the packaged results.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
