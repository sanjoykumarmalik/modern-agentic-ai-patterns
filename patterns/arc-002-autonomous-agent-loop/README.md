# ARC-002 · Bounded investigation

Run from the directory containing src and tests with Python 3.10+.

```bash
python src/loop.py
python -m unittest discover -s tests -v
```

Compare evaluations/results.txt. All observations refer to the same synthetic service window. Decisions reserve 100 token units and one cent and take 80 simulated milliseconds. A read takes 100 simulated milliseconds. Fixed order is implemented as a selector under the same simulated budget for the comparison. These are controlled inputs, not measured latency, prices or real model calls.

Try changing deadline to 540 as in the chapter. The deterministic selector intentionally repeats an unproductive read in two fixtures to exercise enforcement. The optional prompt and schema are for a separate model adapter. No network, cloud resources or external dependencies are needed. If imports fail, check the working directory. Delete this directory to clean up.
