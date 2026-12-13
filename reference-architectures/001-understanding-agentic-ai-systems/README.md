# Chapter 001 · Understanding Agentic AI Systems

An offline Python lab for *Modern Agentic AI Patterns* by Sanjoy Kumar Malik.

The lab is included in this repository. From the repository root, run `cd reference-architectures/001-understanding-agentic-ai-systems` before running the commands below. Use Python 3.10 or newer. The lab was tested with Python 3.12. No installation, keys, AWS account, configuration or network access are required. On Windows, substitute the Python launcher if needed.

## Reproduce the chapter

```bash
python src/lab.py
python src/lab.py --case new --policy routed
python src/lab.py --case stale --policy fixed
python src/lab.py --case stale --policy routed
python src/lab.py --limit 3
python -m unittest discover -s tests -v
```

Compare the aggregate output with `evaluations/limit-2.txt` and `evaluations/limit-3.txt`. The default case trace for `new` is in `evaluations/new.json`. A one-read control is available with `--limit 1`. All reads are local dictionary lookups. No agent, language model or booking API is invoked.

## Change the workload

Back up `examples/cases.json` before editing. In the migrated case, change the index hint to legacy while keeping the current receipt. Run the two-read evaluation and check the tie. Restore the backup before running regression tests.

Each case is independent. The expected value is the correct receipt ID or null when no matching verified receipt exists. Omitted sources return missing. Only the harness reads the simulated sources. Selectors receive a copy of earlier observations. This is a teaching interface, not a process boundary for untrusted code.

## Worked extension

After attempting the fourth policy, run the following command from this directory.

```bash
python -m evaluations.solution
```

Compare with `evaluations/solution.txt`. The solution reuses the routed policy interface and orders remaining authorized sources by hint. Without a recognized hint it tries legacy first. Invalid responses still stop execution. The experiment changes only the selector. Compare the read count and the recovered cases with the fixed search.

## Troubleshooting and limits

- If module discovery fails, confirm that the current directory contains src, evaluations and tests. Run the solution with the module command shown above.
- If counts differ, restore the original JSON and check the read limit. Each fixture begins with a fresh budget.
- A review result records an unresolved disposition. No queue, persistence, authentication or SLA is simulated.
- The source files in diagrams reproduce the chapter's Mermaid blocks. Render them with a Mermaid-enabled viewer.
- Keep the lab files in your clone. No remote resources are created.
