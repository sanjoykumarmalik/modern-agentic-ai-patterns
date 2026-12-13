# ARC-005 · Goal-driven order readiness

Run from the folder containing src with Python 3.10 or later.

```bash
python src/goal.py
python -m unittest discover -s tests -v
```

The eight rows in examples/orders.json are alternative histories for the same synthetic order. Compare evaluations/results.txt. State is trusted fixture data. The reservation result is an acknowledgement and observed_hold is a simulated subsequent read. Held reports the last established value, which may be stale when reconciliation is needed. No real inventory, models or network services are involved.

Change observed_hold to zero on the repair case, rerun, and restore the file before tests. No packages or credentials are required. If imports fail, check the working directory. Keep the lab files in your clone.
