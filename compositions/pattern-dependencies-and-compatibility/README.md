# Pattern Dependencies and Compatibility

Draw a dependency graph with required, optional and incompatible edges. Test for missing state owners. EXE-006 MEM-008 HUM-003

From the repository root, run

```bash
cd compositions/pattern-dependencies-and-compatibility
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Draw a new reminder edge as optional. Enable reminders without a receipt and observe the failure. Extend the checker to reject dependency cycles if the graph becomes user-configurable.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
