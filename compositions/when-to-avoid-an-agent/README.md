# When to Avoid an Agent

Compare rules, search, a single call and a workflow on identical cases. Record a stop decision. ARC-006 ARC-003

From the repository root, run

```bash
cd compositions/when-to-avoid-an-agent
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Add a fourth case that requires two observations in sequence. Give all four candidates the same additional case and test the workflow with a revised service budget. State whether its steps are still fixed.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
