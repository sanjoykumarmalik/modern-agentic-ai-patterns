# Chapter 002 · The Anatomy of an AI Agent

Open a terminal in the directory containing this README. Python 3.10+ is sufficient. The local selector is a deterministic stand-in. No model, network, credentials, database or AWS account is required.

```bash
python src/agent.py
python src/agent.py stale
python -m unittest discover -s tests -v
```

Compare the full run with `evaluations/expected.jsonl`. Each line is an independent fixture. The two-read budget starts after the initial index lookup. The ledger is a local fixture, not an access-controlled production connector. The permission hook models a decision before each read. No durable recovery or real translation is implemented.

Use the chapter exercises to inject a repeated proposal and revoke access. Edit only a copy of the fixtures when experimenting. Restore the originals before regression testing. If Python cannot find src, start in the directory containing this README. Replace python with python3 where needed.

The optional prompt in prompts is for a future model adapter. The simulator does not load it. The diagrams directory contains the manuscript's Mermaid sources. Keep the lab files in your clone.
