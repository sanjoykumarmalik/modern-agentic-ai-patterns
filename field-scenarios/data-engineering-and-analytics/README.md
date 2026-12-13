# Data Engineering and Analytics

Build a dependency graph, validate a query on fixtures and publish reviewed results. PLN-004 EXE-002 EVA-006. Parallel execution without dependencies risks stale data. Measure — Correct reports delivered on time.

From the repository root, run

```bash
cd field-scenarios/data-engineering-and-analytics
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Keep the parent values unchanged but alter one snapshot ID. Then restore the IDs and omit the return from the calculation. Identify which check catches each defect.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
