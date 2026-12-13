# Enterprise Employee Onboarding

Coordinate access requests, suspend for decisions and reverse partial grants. EXE-006 SEC-003 EXE-007. A single synchronous call cannot span human waits. Measure — Complete and correct access by start date.

From the repository root, run

```bash
cd field-scenarios/enterprise-employee-onboarding
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Add a grant that was already present to the created list. Confirm the original grant is excluded from reversal. Then model another assignment that still needs desk.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
