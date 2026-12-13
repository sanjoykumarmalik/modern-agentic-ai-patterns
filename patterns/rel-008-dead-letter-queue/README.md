# REL-008 · Dead-Letter Queue

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 110

Quarantine exhausted messages for diagnosis and controlled redrive. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-008-dead-letter-queue
sh verify.sh
python3 main.py
```

Expect closed, closed, closed, held, held, closed and held. Remove receipt from the third history. The case remains held with one simulated effect. This distinction is the reason to retain a reconciliation path. Restore the fixture before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
