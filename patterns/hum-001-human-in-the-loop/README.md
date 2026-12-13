# HUM-001 · Human-in-the-Loop

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 088

Require human input to complete a decision that lacks machine-readable evidence. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

Start at the repository root.

```sh
cd patterns/hum-001-human-in-the-loop
python3 main.py
sh verify.sh
```

The first replay waits. The second resolves B with scan8. The third requests an evidence correction. The fifth escalates uncertainty. Replace B and scan8 in the second case with A and scan7. The validator still accepts the pair. Restore the fixture and discuss what independent evidence would distinguish the judgments.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
