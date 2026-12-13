# FIN-005 · Cost-Aware Planning

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 126

Compare feasible plans by expected total spend before committing. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-005-cost-aware-planning
python3 main.py
sh verify.sh
```

The first case selects lookup. The next three select direct comparison. The fifth holds, the sixth uses manual review and the last two use direct comparison. Change the first probability from 25 to 51 and verify the planned switch before restoring the fixture.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
