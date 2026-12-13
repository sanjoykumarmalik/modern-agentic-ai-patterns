# OPS-002 · Trajectory Monitoring

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 131

Compare observed action sequences with expected paths and bounds. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/ops-002-trajectory-monitoring
python3 main.py
sh verify.sh
```

The eight outcomes begin with answered, unexpected and gap. The fourth crosses the read limit. The fifth is a valid referral. Change the configured maximum to one and observe the last two-read example become a bound violation. Restore the two-read contract before running the full language test.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
