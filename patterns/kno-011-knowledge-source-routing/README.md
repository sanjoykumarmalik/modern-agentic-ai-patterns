# KNO-011 · Knowledge Source Routing

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 070

Choose an authoritative collection by question type and scope. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/kno-011-knowledge-source-routing
python3 main.py
sh verify.sh
```

The first three cases select terms25, terms26 and manual. The sixth reports unavailable. Move the end of the first entitlement interval to 2 January 2026. The second example now returns review because both editions match. Restore the original boundary before verification.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
