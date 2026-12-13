# From Customer Symptoms to Pattern Candidates

Translate symptoms into hypotheses and discriminating tests. Produce a ranked shortlist. REL-006 OPS-002

From the repository root, run

```bash
cd compositions/from-customer-symptoms-to-pattern-candidates
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Reverse the order of the repeated call and repeated state. Explain how the ranking changes. Add a poll deadline and document which repeat is now justified.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
