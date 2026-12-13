# Chapter 009 · Architecture Envelope

Copy examples/envelope.csv for a workshop. Confirm actual owners and thresholds. The separate examples/runs.csv contains synthetic data. Use Python 3.10+ from the chapter folder.

```bash
python src/check.py
python -m unittest discover -s tests -v
```

The expected verdict is FAIL with two R20 violations. Compare evaluations/results.txt. Reserved amounts are thousandths of one US cent. Use 5000 for USD 0.05. Change R20 calls and reserved to 4 and 5000 for the boundary experiment. Restore the original before regression testing. The script evaluates fixed constants, not the workshop CSV. It cannot check source completeness, retention or enforcement and does not issue a deployment authorization.

If paths fail, run from the directory containing src and tests. No cloud setup or packages are required. Keep the lab files in your clone.
