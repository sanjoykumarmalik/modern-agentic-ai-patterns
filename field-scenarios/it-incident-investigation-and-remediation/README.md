# IT Incident Investigation and Remediation

Correlate signals, propose a runbook and check recovery after approved execution. REA-001 HUM-003 REL-002. Open-ended retries can amplify an outage. Measure — Time to verified restoration.

From the repository root, run

```bash
cd field-scenarios/it-incident-investigation-and-remediation
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Change the final healthy probe to a failure with no remaining time. Verify the escalation. Then lose the receipt and explain why probe success alone cannot settle the effect history.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
