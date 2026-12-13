# Chapter 005 · Lifecycle replay

Use Python 3.10+ from this directory. No packages, cloud resources or network required.

```bash
python src/lifecycle.py
python -m unittest discover -s tests -v
```

Compare with evaluations/results.txt. Inspect examples/traces.json and insert a second identical receipt at the end of late. The state should stay unchanged. Change its ID to B4 and expect ValueError. Restore the examples before running tests.

This is a pure transition model for one intent. Events are assumed authenticated, ordered and validated upstream. Handoff represents a committed transfer of responsibility. No messages are sent and no durable store or external booking system is involved. If imports fail, run inside the directory containing src and tests. Delete this folder to clean up.
