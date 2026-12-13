# Chapter 004 · Restart lab

Use Python 3.10+ with sqlite3 and a writable temporary directory. Run inside this chapter folder.

```bash
python src/restart.py
python -m unittest discover -s tests -v
```

The recorded output is in evaluations/results.txt. A temporary SQLite file outlives individual connections. The lab skips the first worker's completion and then advances a logical clock. It never kills a process. One row represents one run. The capability check is a local stub. No cloud, network or security isolation is involved. Rerunning creates a fresh job. Temporary files are automatically removed.

For the cancellation experiment insert cancel(path) just before the last complete transition. Expect PermissionError. Restore the file afterward. If imports fail, check that src and tests are in the working directory.
