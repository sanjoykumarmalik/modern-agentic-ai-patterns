# Financial Document Processing

Extract fields, reconcile totals and queue exceptions before posting. CTX-010 EVA-003 HUM-004. Model voting cannot establish arithmetic equality. Measure — Correct postings per invoice.

From the repository root, run

```bash
cd field-scenarios/financial-document-processing
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Replace the second line with a credit and observe the field review. Describe the separate contract needed before supporting signed lines.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
