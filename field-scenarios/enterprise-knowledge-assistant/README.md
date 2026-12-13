# Enterprise Knowledge Assistant

Search permitted manuals, verify citations and abstain on missing evidence. SEC-006 KNO-001 KNO-010. Persistent memory can preserve withdrawn policy. Measure — Supported answers per eligible question.

From the repository root, run

```bash
cd field-scenarios/enterprise-knowledge-assistant
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Add a second unsupported assertion to a supported answer. Verify the whole answer is withheld. Then design a partial-answer policy that makes omissions explicit.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
