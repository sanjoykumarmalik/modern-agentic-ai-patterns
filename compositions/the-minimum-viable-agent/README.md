# The Minimum Viable Agent

Design one controller with restricted reads, a terminal result and a hard budget. Identify the first justified extension. ARC-001 REL-007

From the repository root, run

```bash
cd compositions/the-minimum-viable-agent
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Simulate a carrier error after the adapter spends the second reservation. Check that the controller cannot obtain a third read by discarding the failed observation. Add a terminal unavailable state.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
