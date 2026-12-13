# OPS-001 · Distributed Agent Tracing

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 130

Correlate model, tool and worker spans within a run. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/ops-001-distributed-agent-tracing
python3 main.py
sh verify.sh
```

Inspect `a` and `b` in the output. Expect 900 and 790 elapsed milliseconds respectively. Shorten the lookup from 300 ms to 100 ms within the model interval. The worker's uncovered time stays at 140 ms. Restore the recorded fixture afterward.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. The output maps span IDs to elapsed and uncovered milliseconds. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
