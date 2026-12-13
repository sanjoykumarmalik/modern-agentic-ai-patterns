# EXE-005 · Durable Execution

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 083

Record progress so interrupted work can resume without blindly repeating effects. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/exe-005-durable-execution
python3 main.py
sh verify.sh
```

The first child exits normally. The other three exit with code 23. All four recover to two history rows and one receiver row. Temporary directories are removed after each experiment. If a check fails, inspect subprocess permissions and confirm that Python can create SQLite files in the temporary directory.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.

The versions array pins model, prompt and receiver schema in order. Run python3 -m unittest -v test_main.Recovery.test_retired_schema to exercise a retired record and attempted relabeling. Use fresh temporary databases. Older unversioned records require explicit migration.
