# REA-008 · Generate and Verify

Accept a candidate only after it passes an independent check. Offline replay with synthetic data. Python 3.11+ and a POSIX shell for the wrapper. No cloud resources, keys or package installation.



```bash
cd patterns/rea-008-generate-and-verify
sh scripts/check.sh
python3 src/main.py
```

The seven rows produce `match`, `line_mismatch`, `arithmetic`, `revision`, `line_id`, `source` and `currency`. Inspect the second row for a true total-only comparison and a rejected full comparison. Reverse the first candidate’s line order in a copy of the input. The digest should remain unchanged.



From this directory run `python3 src/main.py examples/input.json`. To experiment, pass a copy of that JSON array as the argument. Keep the original for regression tests. See config.json and schemas/contracts.md. The prompt is for a future model adapter. Fixture replay tests control flow only.



Test row permutation, duplicate keys, invalid numbers, offsetting prices, missing sources, stale revisions and currency mismatch. Mutate a verified payload and confirm that the digest changes. A separate integration test should swap two order bindings with identical amounts to demonstrate why authenticated intake matters.

Compare the total-only check and full verification against adjudicated invoices. Report false acceptances among known bad cases, unnecessary rejections among valid cases and unknown outcomes among all requests. Never count an unavailable record as a correct rejection. An illustrative gate requires every seeded line mutation to be caught, every source outage to produce a hold and no unreviewed posting path. Measure the clerk’s time on the resulting exceptions.



If imports or paths fail, run from the pattern directory. For replay mismatches compare the JSON with examples/expected.json and restore the original config. Keep the lab files in your clone.
