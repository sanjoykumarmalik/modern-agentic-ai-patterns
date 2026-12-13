# OPS-007 · Shadow Deployment

Mirror permitted inputs to a side-effect-free candidate.

From the repository root, run

```bash
cd patterns/ops-007-shadow-deployment
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Insert a send into both plans. Equal plans still trigger the effect check. Next disable isolation and verify that the harness skips execution entirely.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
