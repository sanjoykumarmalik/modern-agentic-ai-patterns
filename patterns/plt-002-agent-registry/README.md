# PLT-002 · Agent Registry

Publish owned versioned agent contracts with deployment status.

From the repository root, run

```bash
cd patterns/plt-002-agent-registry
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Add a higher active revision in another region. It must have no effect. Duplicate version four under another owner to reproduce an ambiguous publication.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
