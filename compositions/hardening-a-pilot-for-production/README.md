# Hardening a Pilot for Production

Add isolation, replay tests, telemetry and staged release gates. Agree on rollback evidence. SEC-006 OPS-001 OPS-008

From the repository root, run

```bash
cd compositions/hardening-a-pilot-for-production
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Set coverage to 100 while forcing replay failure. Confirm the release still blocks. Then run a traffic freeze drill and inspect existing sessions after the route changes.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
