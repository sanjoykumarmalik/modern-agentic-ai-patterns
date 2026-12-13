# EVA-009 · Outcome-Based Evaluation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 102

Join run records to confirmed business events before counting success. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/eva-009-outcome-based-evaluation
sh verify.sh
python3 main.py
```

Expect A and F durable, B and E rework, C and G late_or_open and D pending. Move F's reopening from hour 97 to 96 in a temporary copy. The durable count falls from two to one. Restore the input before comparing expected results.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
