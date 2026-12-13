# PLT-007 · Federated Agent Architecture

Allow domain-owned agents to cooperate under shared contracts and local policy.

From the repository root, run

```bash
cd patterns/plt-007-federated-agent-architecture
python3 main.py
sh verify.sh
```

Python 3.10+ with standard library only. No live model, external service, credentials or charges. cases.json contains synthetic inputs in contract.json order. The first case is the example configuration. expected.jsonl holds independent expected decisions. Run python3 -m unittest -v test_main in the lab folder for detailed results.

Ask for write while sales offers it and the local policy grants read. Then allow read but put the target in the path. Observe how authority and termination differ.

If comparison fails, check field order and JSON types before editing expectations. To reset the fixtures, copy the original files from the same revision on GitHub. flow.mmd matches the chapter diagram. prompt.txt is an illustrative instruction only.
