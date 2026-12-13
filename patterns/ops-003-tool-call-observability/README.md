# OPS-003 · Tool Call Observability

Run from this directory with Python 3.10+ and a POSIX shell.

- Run `python3 main.py` to replay four synthetic closed calls.
- Run `sh verify.sh` to test the reducer and compare output with expected.jsonl.
- For Python alone, use `python3 -m unittest -v test_main`.

No network, model, credentials or real customer data are required. Fixtures in samples() represent a single run and one read-only operation. The independent count is an input assumption. The sample intentionally excludes dispatch, authorization, live instrumentation and durable storage. See the chapter for production boundaries.
