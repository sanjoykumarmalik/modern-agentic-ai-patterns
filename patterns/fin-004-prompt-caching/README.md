# FIN-004 · Prompt Caching

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 125

Reuse supported processing of a stable prefix across distinct requests. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/fin-004-prompt-caching
python3 main.py
sh verify.sh
```

Expect five writes, one read and one ordinary request. All seven incur output charges. Run `python3 -m unittest test_main.Prefix.test_reuse` for the contrasting burst of seven requests with one stable prefix. Change the second question and observe that prefix identity remains unchanged.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
