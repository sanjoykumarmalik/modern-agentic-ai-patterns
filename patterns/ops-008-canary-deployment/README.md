# OPS-008 · Canary Deployment

Expose a small cohort and expand only while release criteria hold.

From the repository root, run

```bash
cd patterns/ops-008-canary-deployment
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Give both arms six failures per hundred. Relative excess disappears while absolute failure still breaches the ceiling. Now inject a critical event before the floor is reached.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
