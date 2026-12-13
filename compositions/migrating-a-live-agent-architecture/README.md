# Migrating a Live Agent Architecture

Pin versions for active runs, test state migration and retire the old contract after a safe drain. PLT-006 OPS-007

From the repository root, run

```bash
cd compositions/migrating-a-live-agent-architecture
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Submit a delayed v1 callback after the count reaches zero but before the fence. The reader must stay available. Repeat with a revoked reader and a changed target to force the hold branch.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
