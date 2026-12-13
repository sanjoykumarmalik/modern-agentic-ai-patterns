# ARC-004 · Reactive Agent

From the chapter folder with Python 3.10+, run the following.

```bash
python src/reactive.py
python -m unittest discover -s tests -v
```

See evaluations/results.txt for expected output. Each run processes a synthetic snapshot stream at logical time 100. Events are already decoded. No model endpoint, external dependencies, equipment or external notification is involved. The keyword double is deliberately limited. Duplicate state is process-local and unbounded. Production needs a durable concurrency and retention policy. Run inside the folder containing src if imports fail. Keep the lab files in your clone.
