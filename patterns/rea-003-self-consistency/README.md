# REA-003 · Self-Consistency

Aggregate independent samples by normalized final answer. Offline replay with synthetic data. Python 3.11+ and a POSIX shell for the wrapper. No cloud resources, keys or package installation.



Start at the repository root.

```bash
cd patterns/rea-003-self-consistency
sh scripts/check.sh
python3 src/main.py
```

Expect proposals of 24, null, 24 and null. The third is deliberately incorrect. The fourth has three supporters but leads by only one. In a disposable copy reduce `gap` to one and rerun the main program. The fourth now passes. The original regression suite should flag the changed behavior.



From this directory run `python3 src/main.py examples/input.json`. To experiment, pass a copy of that JSON array as the argument. Keep the original for regression tests. See config.json and schemas/contracts.md. The prompt is for a future model adapter. Fixture replay tests control flow only.



Run the same adjudicated lines through the rule, first draw and gated batch. Stratify by amended quantity, quoted history, pack changes and language. Keep related email threads in the same split. Report coverage as displayed proposals divided by eligible lines. Report error among displayed proposals separately, marking it undefined when none are displayed.

An illustrative release gate requires no increase in incorrect displays per eligible line, at least ten additional correct displays per hundred ambiguous lines over one draw, and p95 below two seconds. Review uncertainty on paired cases before rollout. The small fixture demonstrates a counterexample and cannot establish these targets.



If imports or paths fail, run from the pattern directory. For replay mismatches compare the JSON with examples/expected.json and restore the original config. Keep the lab files in your clone.
