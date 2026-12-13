# REA-005 · Tree of Thoughts

Explore alternative partial solutions and prune weak branches. Offline replay with synthetic data. Python 3.11+ and a POSIX shell for the wrapper. No cloud resources, keys or package installation.



```bash
cd patterns/rea-005-tree-of-thoughts
sh scripts/check.sh
python3 src/main.py
```

Expect `proposal`, `empty`, `empty`, `empty` and `proposal`. The second and fourth cases are feasible despite the empty result. Change `width` to three in a copy and rerun the main program. The second recovers, while the missing response in the fourth still prevents completion.



From this directory run `python3 src/main.py examples/input.json`. To experiment, pass a copy of that JSON array as the argument. Keep the original for regression tests. See config.json and schemas/contracts.md. The prompt is for a future model adapter. Fixture replay tests control flow only.



Run the supplied greedy failure, narrow-beam failure, impossible shift, missing response and easy success. Compare feasibility against the exact baseline on small held-out shifts. Count misses among feasible cases and invalid proposals among all returned schedules. Score preference satisfaction separately.

An illustrative pilot requires zero double assignments, no out-of-window proposals and fewer manual repairs than the greedy workflow at equal review staffing. If an exact solver wins on coverage, cost and time, use it. Test cancellation mid-level and a revision change between proposal and approval in integration.



If imports or paths fail, run from the pattern directory. For replay mismatches compare the JSON with examples/expected.json and restore the original config. Keep the lab files in your clone.
