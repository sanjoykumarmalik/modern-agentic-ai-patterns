# Comparing Quality, Latency and Cost

Compare viable designs on the same workload with total spend, success rates and tail latency. Write an ADR. FIN-008 EVA-009

From the repository root, run

```bash
cd compositions/comparing-quality-latency-and-cost
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Add eight cents of reviewer time to B. Its unit cost becomes fourteen cents. Keep the 100 ms limit and verify that A now wins. Explain why changing the accounting boundary must be disclosed.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
