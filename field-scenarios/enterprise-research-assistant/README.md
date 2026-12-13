# Enterprise Research Assistant

Divide research, reconcile conflicting sources and stop at the agreed budget. MAC-001 KNO-007 REL-007. Unbounded debate has no predictable cost. Measure — Verified findings per research hour.

From the repository root, run

```bash
cd field-scenarios/enterprise-research-assistant
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Add a third source copied from the first. Build an origin map and show why the extra task consumes budget without adding independent evidence.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
