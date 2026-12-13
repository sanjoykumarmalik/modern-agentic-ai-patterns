# REA-007 · Least-to-Most Reasoning

Solve simpler subproblems first and reuse their results in harder ones. Offline replay with synthetic data. Python 3.11+ and a POSIX shell for the wrapper. No cloud resources, keys or package installation.



```bash
cd patterns/rea-007-least-to-most-reasoning
sh scripts/check.sh
python3 src/main.py
```

The six statuses are `proposed`, `proposed`, `mismatch`, `proposed`, `unknown` and `mismatch`. The third case stops after the item call. Reduce `cap` to two in a copy and rerun the main program. The first case now retains two answers and returns `budget` without a route.



From this directory run `python3 src/main.py examples/input.json`. To experiment, pass a copy of that JSON array as the argument. Keep the original for regression tests. See config.json and schemas/contracts.md. The prompt is for a future model adapter. Fixture replay tests control flow only.



Evaluate the direct rule, a one-pass suggestion and the staged procedure on the same cases. Include day seven and eight for custom items and day thirty and thirty-one for standard items. Flip seal status without changing age. Inject a wrong first answer, numeric zero, a missing second answer and an incorrect final route.

Report stage accuracy among calls reaching that stage and end-to-end correct proposals among all eligible cases. Otherwise early rejection can make downstream quality look artificially high. Track referrals and total handling time. An illustrative gate requires no out-of-window desk proposals, no decrease in correct routes per hundred and lower median handling time than the current adviser workflow. The scripted cases establish control behavior only.



If imports or paths fail, run from the pattern directory. For replay mismatches compare the JSON with examples/expected.json and restore the original config. Keep the lab files in your clone.
