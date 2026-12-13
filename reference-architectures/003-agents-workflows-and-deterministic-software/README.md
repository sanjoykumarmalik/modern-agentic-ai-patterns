# Chapter 003 · Three controllers, one contract

From this directory using Python 3.10+ run the following commands.

```bash
python src/compare.py
python -m unittest discover -s tests -v
```

Compare with evaluations/results.txt. Each synthetic case has an optional hint, a note, a prerecorded extraction, provider records, scripted proposals and an expected receipt. Keys in proposals are prior observations joined with a slash. The empty key is the initial choice. No model inference, network or AWS account is required. Try changing the second repeat proposal to current. Restore the fixtures before testing. If imports fail, check that the working directory contains src and tests. Delete this folder to clean up.
