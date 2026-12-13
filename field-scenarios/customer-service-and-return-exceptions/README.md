# Customer Service and Return Exceptions

Check the order, apply return rules and route disputed cases to staff. ARC-006 KNO-001 HUM-004. Full autonomy cannot settle disputed eligibility. Measure — Resolved without reopening.

From the repository root, run

```bash
cd field-scenarios/customer-service-and-return-exceptions
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Move the delivery event back one day, then mark it disputed. Show which input changes the arithmetic and which one overrides the arithmetic.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
