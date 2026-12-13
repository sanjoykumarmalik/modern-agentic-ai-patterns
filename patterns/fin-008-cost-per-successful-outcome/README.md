# FIN-008 · Cost per Successful Outcome

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 129

Compare policies using total attributable cost divided by verified successes. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-008-cost-per-successful-outcome
python3 main.py
sh verify.sh
```

Expect exact ratios `150` and `140/3`. Change the pending lean case to success in a disposable copy and rerun the report. Its ratio becomes 75 cents if no additional expense is recorded. Restore the original snapshot before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. The output aggregates verified outcomes by policy. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
