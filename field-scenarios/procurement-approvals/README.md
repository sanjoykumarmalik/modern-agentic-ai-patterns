# Procurement Approvals

Collect bids, apply a comparison rubric and separate proposal from approval. EXE-008 HUM-006 SEC-008. A single proposer cannot satisfy dual control. Measure — Compliant purchase orders per request.

From the repository root, run

```bash
cd field-scenarios/procurement-approvals
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Change the checker to the maker, then restore independence and create a tie. Verify both routes stop before submission.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
