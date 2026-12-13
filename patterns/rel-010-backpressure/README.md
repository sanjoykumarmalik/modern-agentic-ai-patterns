# REL-010 · Backpressure

Sanjoy Kumar Malik • Modern Agentic AI Patterns • Chapter 112

Signal producers to slow or defer work as downstream capacity falls. Offline simulation using synthetic data. Python 3.11 and POSIX shell with diff and mktemp. No packages, credentials, network, AWS charges or model inference.

From the repository root use Python 3.11 or later and a POSIX shell.

```bash
cd patterns/rel-010-backpressure
sh verify.sh
python3 main.py
```

The first trace completes seven jobs. The second completes none and leaves four in the receiver and seven upstream. Change the low watermark to three in a disposable configuration. The first trace now pulls another item as soon as one slot becomes free. Compare the grant frequency before restoring the fixture.

Read main.py for the contract and test_main.py for rejection cases. The runner reads cases.json and config.json from the current directory. Each output position corresponds to the same input position. The optional prompt.txt is for a separate model experiment. Inspect architecture.mmd with a Mermaid viewer.

If file lookup fails, run from the directory containing main.py. On a comparison failure inspect the first changed record against expected.json and restore pristine fixtures before rerunning. Run python3 -m unittest -v to isolate a failing assertion. Keep the lab files in your clone.
