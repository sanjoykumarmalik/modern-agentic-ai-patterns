# Appointment Scheduling

Offer slots, confirm intent and reconcile a timeout against the booking record. HUM-003 TOL-007 EXE-005. Blind retries can duplicate reservations. Measure — Unique confirmed bookings per intent.

From the repository root, run

```bash
cd field-scenarios/appointment-scheduling
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Change the selected slot to 12 after approval for 11. Then replay k1 with two matching provider records. Explain the difference between a fresh approval and incident investigation.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
