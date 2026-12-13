# REL-002 · Deadline Propagation

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 104

Pass remaining time to downstream calls and cancel stale work. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-002-deadline-propagation
sh verify.sh
python3 main.py
```

Expect complete, timeout, cancelled, cancelled, skip, timeout and complete. In the first trace increase composition queue time from 20 to 71. The allowance becomes 199, one millisecond short of the requested 200. Restore the input after observing the timeout.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
