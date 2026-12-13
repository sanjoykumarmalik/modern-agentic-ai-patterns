# ARC-001 · Single Agent

Use Python 3.10+ in this directory. No cloud services, packages or credentials required.

```bash
python src/agent.py
python -m unittest discover -s tests -v
```

Compare evaluations/results.txt. The replay selector is an offline substitute for the instruction template. The schema describes allowed proposals. Python checks the shape and separately checks grants and repetition. The sample assumes the caller, case and topic have been validated and all tool responses are local. Tool reads count as trace entries. Calls are decision steps, not actual inference requests.

Try changing the limit to two on C3 as in the chapter. Restore original fixtures before testing. If imports fail, verify your working directory. Keep the lab files in your clone.
