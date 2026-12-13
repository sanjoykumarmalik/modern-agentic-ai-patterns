# Insurance Claims Intake

Assemble evidence, flag omissions and send a case pack to an adjuster. KNO-009 HUM-001 SEC-008. An autonomous decision exceeds intake authority. Measure — Complete packs on first review.

From the repository root, run

```bash
cd field-scenarios/insurance-claims-intake
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Supply two readable forms in place of the inventory. Then provide a complete pack without an audit receipt. Verify the distinct dispositions.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
