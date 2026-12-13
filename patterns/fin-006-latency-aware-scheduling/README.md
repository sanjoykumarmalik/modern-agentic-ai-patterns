# FIN-006 · Latency-Aware Scheduling

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 127

Schedule or omit optional work according to remaining time and critical path. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-006-latency-aware-scheduling
python3 main.py
sh verify.sh
```

The eight modes are parallel, core, core, defer, serial, core, defer and parallel. Compare the second and final rows. A single millisecond changes the choice at the optional boundary. Increase the margin in a disposable copy to see which other requests lose enrichment.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
