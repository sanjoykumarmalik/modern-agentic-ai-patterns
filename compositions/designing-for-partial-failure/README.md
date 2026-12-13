# Designing for Partial Failure

Choose retry, reconciliation or compensation for each effect. Run a lost-response exercise. TOL-007 EXE-007

From the repository root, run

```bash
cd compositions/designing-for-partial-failure
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Simulate a second lost response during release. Give the release a distinct key linked to the original hold. Verify that reconciliation never releases a replacement reservation.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
