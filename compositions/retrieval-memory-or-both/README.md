# Retrieval, Memory or Both

Decide which facts expire, which need provenance and which require a fresh lookup. Produce a retention map. MEM-003 KNO-001

From the repository root, run

```bash
cd compositions/retrieval-memory-or-both
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Change only the policy revision flag at age zero. Add a rule that records whether a preference was explicitly stated or inferred. Explain which form your customer permits.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
