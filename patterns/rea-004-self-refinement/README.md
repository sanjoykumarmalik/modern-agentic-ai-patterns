# REA-004 · Self-Refinement

Have the generator critique and revise its own draft within a fixed budget. Offline replay with synthetic data. Python 3.11+ and a POSIX shell for the wrapper. No cloud resources, keys or package installation.



```bash
cd patterns/rea-004-self-refinement
sh scripts/check.sh
python3 src/main.py
```

The six rows yield `ready`, `unsupported`, `regression`, `stalled`, `limit` and `ready`. Inspect the final trace for the single draft call. Set `rounds` to zero in a copy and rerun the main program to isolate first-pass performance. Restore the config before checking the saved replay.



From this directory run `python3 src/main.py examples/input.json`. To experiment, pass a copy of that JSON array as the argument. Keep the original for regression tests. See config.json and schemas/contracts.md. The prompt is for a future model adapter. Fixture replay tests control flow only.



Run complete-first, recovered, unsupported, destructive, unchanged and exhausted cases. Then create two owner excerpts with different effective times. A type-correct reference to the older one passes this structural guard. Score current-owner accuracy against a human label and test a deterministic effective-date filter before adding a stronger critic.

Compare a direct join, one draft and bounded revision on identical incident snapshots. Count lost correct fields per attempted edit and verified complete handovers per eligible incident. An illustrative pilot gate requires zero released unsupported references, no regression in current-owner accuracy and a 15% reduction in median handling time without breaching the desk’s p95 target.



If imports or paths fail, run from the pattern directory. For replay mismatches compare the JSON with examples/expected.json and restore the original config. Keep the lab files in your clone.
