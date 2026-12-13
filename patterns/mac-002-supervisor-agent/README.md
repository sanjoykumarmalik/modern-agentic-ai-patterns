# MAC-002 · Supervisor Agent

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 072

Inspect ongoing work and intervene or redirect specialists. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/mac-002-supervisor-agent
python3 main.py
sh verify.sh
```

The first trace reaches ready after one redirect. The second ends in review. The third stops on an unapproved source. Reduce the observation budget to three and rerun the first case. Review now replaces the redirect because no step remains to use it. Restore five before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
