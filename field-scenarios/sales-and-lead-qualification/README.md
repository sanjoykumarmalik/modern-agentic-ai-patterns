# Sales and Lead Qualification

Resolve account context, validate qualification fields and transfer ownership. MEM-001 EVA-003 MAC-004. Free-form delegation leaves case ownership unclear. Measure — Qualified leads accepted by sales.

From the repository root, run

```bash
cd field-scenarios/sales-and-lead-qualification
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Replay an old acknowledgement after a window change. Then remove consent and show why a current acknowledgement still cannot permit contact.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
