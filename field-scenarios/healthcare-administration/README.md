# Healthcare Administration

Check referral completeness and route missing paperwork to authorized staff. SEC-007 EVA-003 HUM-004. Shared conversational memory risks context leakage. Measure — Referrals accepted without rework.

From the repository root, run

```bash
cd field-scenarios/healthcare-administration
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Remove one local category and add the same category under another token. Confirm it remains missing. Change the destination and verify that even the category list is withheld.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
