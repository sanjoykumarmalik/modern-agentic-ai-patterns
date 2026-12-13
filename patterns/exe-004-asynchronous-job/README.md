# EXE-004 · Asynchronous Job

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 082

Return a job handle while workers process queued work. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/exe-004-asynchronous-job
python3 main.py
sh verify.sh
```

The first case shows the handle before the result. The second returns J1 twice but runs one job. The fourth exhausts retries. Change attempts to one and observe the third case fail on its first attempt. Restore two before checking expected outputs.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
