# OPS-006 · Production Feedback Loop

Convert reviewed field failures into versioned regression cases.

From the repository root, run

```bash
cd patterns/ops-006-production-feedback-loop
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Flip the scrubbed flag after a successful replay. Then restore it and mark the case as seen. The first change blocks use. The second links frequency evidence to the existing case.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
