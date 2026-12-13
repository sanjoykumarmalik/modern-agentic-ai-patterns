# Conflicts and Anti-Patterns

Reproduce retry multiplication, approval bypass on resume and circular delegation. Assign a single controller to each limit. REL-001 EXE-005 MAC-005

From the repository root, run

```bash
cd compositions/conflicts-and-anti-patterns
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Interpret three retries as four attempts and recompute the product. Then introduce a legitimate return to the origin with a final result. Explain why a result message is distinct from another delegated request.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
