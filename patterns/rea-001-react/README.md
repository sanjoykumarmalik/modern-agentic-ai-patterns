# REA-001 · ReAct interface replay

Use Python 3.10+ inside the chapter folder.

```bash
python src/react.py
python -m unittest discover -s tests -v
```

The reference selector is deterministic. It replays a sequence of public actions and validated observations, not an inference benchmark or a reproduction of model internals. The schema and optional prompt specify the model adapter. Compare evaluations/results.txt. Test 500 and 501 hours to inspect the threshold. Restore fixtures before regression testing.

All data are synthetic, already scoped to C9. The meter freshness flag represents a trusted upstream check. No external dependencies, cloud credentials, model service or actual warranty decisions are involved. If imports fail, verify you are in the directory containing src. Keep the lab files in your clone.
