# Chapter 008 · Interaction lab

From this folder run the following with Python 3.10+.

```bash
python src/compose.py
python -m unittest discover -s tests -v
```

Each output row reports configuration, success position (None means persistent failure), terminal reason and physical attempts. Compare evaluations/results.txt. Set a smaller shared limit and inspect how many attempts reach the simulated provider. Restore the original before rerunning the tests. No network, real retry delays, external identities or cloud resources are involved. The lock is process-local only. The approval example assumes a trusted ticket already bound to one action and principal. If imports fail, change to the directory with src and tests. Delete this folder to clean up.
