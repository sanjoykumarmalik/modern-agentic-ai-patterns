# TOL-008 · Sandboxed Tool Execution

Sanjoy Kumar Malik · Modern Agentic AI Patterns

Run from `patterns/tol-008-sandboxed-tool-execution`. Use Python 3.11 or newer. No dependencies, credentials, external writes or infrastructure.

```sh
python3 -m src.demo
sh scripts/check.sh
```

Linux x86-64 lab for the Debian-style runtime layout shown in src/demo.py. Requires /usr/bin/bwrap, /usr/bin/python3, /usr/lib, /lib64, libseccomp.so.2 and permitted unprivileged user namespaces. Inspect versions using bwrap --version and /usr/bin/python3 --version. The worker uses Linux seccomp and resource limits. The requirements file lists Python dependencies only. On unsupported systems valid examples fail closed with isolated_failure. Do not replace the sandbox with direct execution. The worker is fixed trusted source, never arbitrary code.

Four valid runs yield 13, 6, 20000 and 0. Seven invalid transformations are rejected. Timeout, missing runner and altered output are injected in tests. Each successful worker first checks that workspace paths are absent, then checks denial of a new socket and file open. No network namespace is requested. Only run the provided small declarative fixtures. A production system needs an independently hardened image, streaming output limits, process-tree cleanup and operating-system review.

The demo reads examples/input.json and config.json. The independent fixtures in examples/expected.json specify exact outputs. See schemas/contract.md for the boundary and prompts/system.txt for the live adapter template. The offline simulation makes no model calls. Diagrams are in diagrams/.

For missing files check the current directory. For replay differences restore the original configuration and compare the first differing case with its expected record before editing the oracle. Keep the lab files in your clone.
