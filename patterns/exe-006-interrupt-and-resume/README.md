# EXE-006 · Interrupt and Resume

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 084

Suspend work at an explicit wait and validate the resumption signal. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/exe-006-interrupt-and-resume
python3 main.py
sh verify.sh
```

The first case resumes. The second denies the obsolete revision and consumes the current one. The third expires. The fourth rejects the proposal and ignores the later approval. Change the expected revision to four and observe the first case remain waiting. Restore revision three before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
