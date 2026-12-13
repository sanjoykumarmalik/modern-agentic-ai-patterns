# SEC-005 · Input and Output Guardrails

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 117

Check content at ingress and egress with explicit block or review outcomes. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```bash
cd patterns/sec-005-input-and-output-guardrails
python3 main.py
sh verify.sh
```

The seven rows begin with `release` and `block_input` and end with `await_approval`. Change the sixth output verdict from null to `allow` in a disposable copy. The comparison should report a difference. Restore the fixture before verifying again.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
