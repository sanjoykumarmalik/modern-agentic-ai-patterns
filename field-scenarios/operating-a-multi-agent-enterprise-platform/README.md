# Operating a Multi-Agent Enterprise Platform

Register domain agents, enforce tenant scope and roll out a version by cohort. PLT-002 PLT-007 SEC-006 OPS-008. One shared identity defeats domain accountability. Measure — Successful isolated runs per tenant.

From the repository root, run

```bash
cd field-scenarios/operating-a-multi-agent-enterprise-platform
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Increase A to 99,000 successes out of 100,000 while leaving B unchanged. Show why the aggregate improves while the release decision for B cannot change.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
