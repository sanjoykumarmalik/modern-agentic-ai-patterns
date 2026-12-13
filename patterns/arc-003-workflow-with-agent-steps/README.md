# ARC-003 · Workflow with Agent Steps

From this directory with Python 3.10+, run the following.

```bash
python src/intake.py
python -m unittest discover -s tests -v
```

Compare evaluations/results.txt. Rows report case, baseline queue and hybrid result. Fixtures contain trusted intake metadata and synthetic pre-scoped reference checks. The manual queue is a local hold status. Calls count decision reservations, conservatively charging two on timeout. No real message is sent, no queue is contacted and no credentials or package setup is needed. The selector double is deliberately simple. The prompt is for an optional live adapter. Run from the folder with src and tests to resolve imports. Keep the lab files in your clone.
