# Software Engineering Agent

Plan a change, run isolated tests and submit a reviewable patch. PLN-001 TOL-008 EVA-006. Direct merge removes reviewer control. Measure — Accepted changes without regression.

From the repository root, run

```bash
cd field-scenarios/software-engineering-agent
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Keep the test results green and change only the submitted digest. Then advance the base. Describe the different reruns needed for each failure.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
