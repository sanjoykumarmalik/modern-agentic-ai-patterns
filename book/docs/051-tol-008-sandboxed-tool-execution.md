---
id: tol-008-sandboxed-tool-execution
title: "TOL-008 · Sandboxed Tool Execution"
sidebar_label: "051 · Sandboxed Tool Execution"
sidebar_position: 51
description: "Run generated operations inside a disposable restricted environment."
---

# Chapter 051 · TOL-008 · Sandboxed Tool Execution

*Modern Agentic AI Patterns*  
*Part II · The Agentic AI Pattern Catalogue*  
Sanjoy Kumar Malik

## 1. Pattern Name & Classification

| Attribute | Value |
|---|---|
| Pattern ID | TOL-008 |
| Name | Sandboxed Tool Execution |
| Alternative names | Isolated worker, disposable execution environment |
| Primary type | A · Adaptation of process isolation |
| Category | Tool Use and Enterprise Integration |
| Secondary classifications | Capability restriction, bounded computation |
| Technical lineage | Operating-system isolation, resource limits and controlled workers |
| Maturity | Established |
| Implementation complexity | High for untrusted workloads across independent tenants |
| Architecture layer | Runtime environment and execution gateway |
| Supported autonomy | A1 proposed transformation, scoped A3 local computation |
| Typical latency | Worker startup, execution, result checking and cleanup |
| Typical cost | Per-job compute and isolation overhead |

**Five-minute assessment.** Ask what the generated transformation needs besides its input numbers. Does it need the customer's working directory, model credentials or a network client? If the answer is nothing, build an execution interface that supplies nothing else.

Chapter 050 controlled duplicate effects. This chapter restricts the environment in which an approved computation runs. A correctly deduplicated job can still have excessive access.

## 2. Intent (The "Why")

Execute a narrowly defined transformation in a disposable environment with explicit limits on inputs, available capabilities, runtime and exported results. Keep the parent responsible for admission and acceptance.

A model can generate a plausible transformation without understanding the permissions of the host process. Prompt instructions cannot restrict the operating system. The execution boundary must be enforced independently. The companion deliberately accepts a small declarative transformation and runs fixed trusted code. It is unsuitable for arbitrary generated Python.

## 3. Motivation & Use Cases (The "When")

A field team prepares a data-quality report from a small sample of record counts. The customer wants the assistant to propose either a total or a peak. The application host also has access to private project files.

### Real-World Scenario

The existing prototype executes analysis in the same environment used for connector development. A simple arithmetic request therefore shares a process with unrelated credentials and filesystem access. The customer's platform lead asks for evidence that the calculation can operate with less authority.

The FDE separates the proposal from the worker program. The assistant supplies only an operation and bounded integers. The parent validates that object, starts a fresh worker with a restricted filesystem view and checks the returned scalar independently. The worker has no business reason to contact a service.

For the actual arithmetic a direct function is sufficient. The tiny workload makes isolation overhead and error behavior easy to inspect before the team considers a more complex approved transformation. Measure containment checks, rejected jobs, correct results and startup time separately.

### When to Use

Use a disposable worker when a tool needs dependencies or resource behavior that should be separated from the main application. Examples include a fixed document converter, an approved calculation engine or a narrowly defined data transformation over customer-specific inputs.

### When Not to Use

Avoid a process per request for simple trusted arithmetic when a small local function meets the risk envelope. Do not treat the demonstration worker as a general code execution service. Arbitrary programs and hostile multi-tenant workloads require a separately reviewed isolation design appropriate to the threat model.

### Preconditions and Dependencies

Require an approved worker image or binary, a closed input grammar, a controlled runtime, enforced resource limits and a result validator. Identify which service owns cleanup after timeouts. Verify kernel support and runtime permissions on the actual deployment host.

### Simpler Alternatives

Prefer a deterministic function or a restricted expression evaluator when the operations are known. A managed transformation service can also provide a narrow business interface. Only add a separate worker when it changes an identified operational or security risk.

## 4. Structure & Participants (The "Who/What")

| Component | Responsibility | Inputs | Outputs | Owned state | Failure effect |
|---|---|---|---|---|---|
| Proposer | Select allowed reduction | Request and values | Job candidate | Prompt version | Unsupported action |
| Parent validator | Enforce grammar and bounds | Candidate | Accepted job | Input policy | Invalid job starts |
| Launcher | Create disposable environment | Trusted command | Worker process | Deadline | Isolation failure |
| Worker | Apply limits and compute | One input object | Scalar | Private process state | Resource or computation error |
| Result checker | Verify exact value | Original job, scalar | Approved result | Validation verdict | Incorrect report |
| Supervisor | Reclaim resources | Process outcome | Cleanup evidence | Job lifecycle | Stranded work |

```mermaid
flowchart TD
  A["Transformation proposal"] --> B{"Closed grammar and bounds?"}
  B -->|No| X["Reject before launch"]
  B -->|Yes| C["Start disposable worker"]
  C --> D{"Restrictions and self-checks succeed?"}
  D -->|No| H["Withhold result"]
  D -->|Yes| E["Read bounded data and compute"]
  E -->|Timeout or failure| H
  E -->|Scalar| F{"Independent check passes?"}
  F -->|No| H
  F -->|Yes| G["Return verified number"]
  H --> R["Reclaim worker"]
  G --> R
```

The worker program is selected by the parent and mounted read-only. No user field becomes a command or path. The parent checks the result after process exit. The diagram's cleanup node represents lifecycle accounting, including any production resources outside the local process.

## 5. Collaboration & Execution Flow (The "How")

Consider the three sample counts 4, 6 and 3. The user requests the total. The accepted job contains sum and the three integers.

### Successful Execution

1. The parent rejects unexpected keys and checks the operation name, list length and every input type and range.
2. It constructs a fixed command with a new process view, read-only runtime files, a temporary directory and a cleared environment. The input goes through standard input.
3. The trusted worker loads its libraries, checks that the workspace and home paths are absent and applies resource limits and a system-call filter.
4. Before consuming the job it checks that new socket creation and opening its own source file raise permission errors. Failed checks terminate the worker.
5. The worker selects the fixed sum function and writes 13. The parent requires a successful exit, a small parseable integer and agreement with its independent calculation.
6. The parent returns ok and 13. The process exits without retaining a workspace for another request.

### Failure and Recovery Path

A proposal containing an additional path field fails before launch. A configured runner that is unavailable produces isolated_failure. There is no direct-execution fallback. Treat missing isolation capability as a deployment issue and keep the affected job type disabled.

The timeout test injects a deadline exception into the launcher. The parent returns no value. A separate test substitutes 14 for 13. The checker returns mismatch. These exercise parent behavior without claiming a real runaway process or a compromised worker.

### Termination Conditions

The job contains at most twenty integers from zero through 1,000. The worker reads at most 1,024 input bytes. The example sets a one-second CPU limit, 128 MiB address-space limit and zero ordinary file growth. The parent uses a three-second wall deadline by default.

The parent stops on launch failure, failed restriction checks, timeout, invalid output or disagreement. It does not retry a failed environment. Production supervisors must cancel the entire workload on revocation, operator takeover or exhausted quota. Any model proposal has a separate token and spending allowance.

## 6. Implementation & Prompt Mechanics

Design the interface first. Reducing the language of accepted jobs makes the isolation task more tractable and makes exhaustive boundary tests practical.

### Implementation Strategy

Use a parent that owns the worker command and a child that implements a finite operation table. The parent passes data through a pipe and closes unrelated file descriptors. The example uses Bubblewrap to provide a restricted mount view and separate user, process, IPC and host-name namespaces. It does not create a network namespace. A separate worker filter denies new socket creation after the trusted runtime initializes.

The worker loads dependencies before installing its filter, then reads the supplied job. This order limits the code processing the data after setup. It also means the interpreter, bootstrap, mounted libraries and launcher remain trusted. Production packaging should replace broad runtime directories with a minimal reviewed image.

### State Model

```python
from typing import NamedTuple

class ExecutionRecord(NamedTuple):
    job_id: str
    input_digest: str
    worker_digest: str
    policy_version: str
    deadline_ms: int
    outcome: str
```

Keep this record outside the worker. Persist the exact approved job and worker version when replay is permitted. Avoid storing customer data in general logs. A terminal outcome should distinguish rejected input, unavailable isolation, timeout, incorrect result and verified completion.

### Input and Output Contracts

The only accepted transformation is a closed object with op equal to sum or maximum and values containing one through twenty integers between zero and 1000 inclusive. The harness owns the time limit and the fixed worker program. The result contains status and value. Only ok releases a bounded integer. Invalid, timeout, isolated_failure and mismatch carry null.

```json
{
  "op": "sum",
  "values": [
    4,
    6,
    3
  ]
}
```

The expected result follows.

```json
{
  "status": "ok",
  "value": 13
}
```

The largest permitted sum is 20,000. The maximum operation requires a nonempty array. Boolean values are explicitly excluded. The parent accepts neither a program string nor a request for additional environment capabilities.

### Prompt Design

```text
System
Return one declarative transformation with exactly op and values.
Use sum for a total or maximum for a peak. Copy one to twenty supplied
whole numbers between zero and 1000. Return null if unsupported.
Never supply Python, shell text, paths or resource settings.
Task
Transformation request: {{request_json}}
```

The prompt limits the model to proposing the transformation. The parent independently enforces the grammar. A production application should bind the input values to an approved dataset instead of trusting model transcription. The example checks the transformation of supplied values, not their correspondence to an original report.

### Control Logic

```text
reject anything outside the approved transformation grammar
launch the fixed worker under an isolated filesystem view
apply resource limits and restrict available system calls
stop if mandatory environment checks fail
read one bounded object and execute one approved reduction
require successful exit and independently verify the scalar
return only the checked result
```

A production implementation also needs live output limits and process-tree accounting. The local parent checks stdout length after capture because its fixed worker emits a single small integer. That check would be inadequate for an unrestricted producer.

### Reference Implementation

The parent below is executable with the companion's `src/worker.py`. The child contains the Linux resource and system-call policy. Keeping it in a separate source file makes the actual runtime boundary inspectable.

```python
import json
import subprocess
from pathlib import Path

def run(x, cfg):
    def stop(status):
        return dict(status=status, value=None)

    if type(cfg["seconds"]) is not int or not 1 <= cfg["seconds"] <= 5:
        raise ValueError("bad deadline")
    if (type(x) is not dict or set(x)!={"op","values"}
            or x["op"] not in ("sum","maximum") or type(x["values"]) is not list
            or not 1 <= len(x["values"]) <= 20
            or any(type(n) is not int or not 0 <= n <= 1000 for n in x["values"])):
        return stop("invalid")
    worker = str(Path(__file__).resolve().with_name("worker.py"))
    command = ["/usr/bin/bwrap","--unshare-user","--unshare-pid",
               "--unshare-ipc","--unshare-uts","--die-with-parent","--new-session",
               "--ro-bind","/usr/bin/python3","/python",
               "--ro-bind","/usr/lib","/usr/lib","--symlink","usr/lib","/lib",
               "--ro-bind","/lib64","/lib64","--ro-bind",worker,"/worker.py",
               "--tmpfs","/tmp","--clearenv","--setenv","PYTHONHOME","/usr",
               "--","/python","-I","-S","-B","/worker.py"]
    try:
        r = subprocess.run(command, input=json.dumps(x).encode(),
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                           env={}, close_fds=True, timeout=cfg["seconds"],check=True)
        if len(r.stdout)>32:
            return stop("mismatch")
        value = json.loads(r.stdout)
    except subprocess.TimeoutExpired:
        return stop("timeout")
    except (OSError, subprocess.CalledProcessError, ValueError):
        return stop("isolated_failure")
    expected = sum(x["values"]) if x["op"]=="sum" else max(x["values"])
    if type(value) is not int or value!=expected:
        return stop("mismatch")
    return dict(status="ok",value=value)
```

### Tool and Integration Contracts

Expose `transform(operation, values) -> CheckedNumber`. Resolve the installed worker from a trusted deployment manifest. Do not accept executable locations, environment variables or arbitrary mounts from the caller. Standard input carries a serialized job. Standard output carries one scalar. A nonzero return with no result is a failed invocation.

The companion requires Linux x86-64 with the documented Debian-style paths, Bubblewrap, Python and libseccomp. The worker's filter uses the system library through Python's standard foreign-function interface. A production service should verify the exact launcher and image versions before admission.

### Production Controls

Use a fresh job directory or ephemeral filesystem for each run. Limit CPU, memory, process count, writable storage, output bytes and wall time through independently enforced controls. Only a subset is demonstrated here. A production supervisor must verify cleanup of descendants and temporary resources even if the launching service crashes.

The test host did not permit creation of a separate network namespace. The successful lab configuration instead checks denial of new sockets inside the restricted worker. This does not establish complete network isolation during bootstrap. Require a separately verified network boundary before accepting workloads whose risk assessment depends on it.

Keep operational metrics for setup failures, resource exits, duration, output rejection and cleanup. Disable the worker release when a mandatory self-check fails. Do not relax controls automatically to improve completion rates.

### Testing and Evaluation

The four positive fixtures produce 13, 6, 20,000 and zero. Seven invalid jobs cover an unknown operation, empty input, Boolean, negative number, out-of-range value, excessive length and additional field. A spy verifies that invalid fixtures never invoke the launcher. Timeout, missing executable and altered output use fault injection.

**Thirty-minute engineering assessment.** Run the tests on a compatible host. Inspect which files are mounted and which restrictions take effect before the job is read. Compare worker time against direct calculation. Review what happens when the runner is unavailable. Identify the production controls that still need a platform-specific test.

Require correct scalar results, zero starts on invalid jobs and no direct fallback after failed isolation. Before deployment separately test sustained concurrency, workload cleanup and the actual network and storage boundary. Passing the small self-checks is evidence about those checks only.

### Quick Start

Start at the repository root on a compatible Linux host. The verified environment used Bubblewrap 0.12.0 and system Python 3.13.5 for the worker.

```sh
cd patterns/tol-008-sandboxed-tool-execution
bwrap --version
/usr/bin/python3 --version
python3 -m src.demo
sh scripts/check.sh
```

Expect four successful values and seven invalid jobs. If valid jobs return isolated_failure, check the runtime paths, system library and namespace support documented in the README. Keep the worker disabled on unsupported hosts. No cloud resources are provisioned.

## 7. Trade-offs & Consequences

An execution boundary is valuable when it removes unnecessary authority. It also creates platform dependencies that a direct function does not have.

### Advantages

The job vocabulary is inspectable. Worker state disappears at exit. The parent can reject a malformed job before allocating a process and withhold an unexpected result afterward. A dedicated runtime can carry dependencies that do not belong in the host application.

### Disadvantages

Startup can dominate a small computation. Kernel features and runtime paths vary across hosts. A broad image increases the trusted surface. Output capture, concurrency and cleanup require dedicated engineering. Local isolation does not establish suitability for arbitrary programs.

### Failure Modes and Mitigations

| Failure | Cause | Symptom | Impact | Detection | Mitigation | Recovery |
|---|---|---|---|---|---|---|
| Missing runtime | Unsupported host | Valid jobs fail | Unavailable tool | Startup check | Pin compatible image | Withdraw deployment |
| Excess work | Unbounded input | Long runtime | Queue delay | Resource counters | Bound jobs and CPU | Cancel workload |
| Incorrect scalar | Worker defect | Wrong total | Bad report | Independent check | Typed output | Hold result |
| Residual artifacts | Reused writable state | Prior data visible | Exposure | Cleanup verification | Disposable storage | Quarantine worker pool |

### Cost and Performance Implications

Suppose an approved transformation takes 5 ms and isolated startup takes 45 ms. A thousand sequential jobs consume 50 aggregate seconds compared with five seconds of transformation alone. These assumed figures illustrate why the direct reduction is the right baseline. Measure actual startup and cleanup on the intended host.

At 128 MiB per worker, 32 concurrent workers have an aggregate address-space allowance of 4 GiB. That is neither a measured resident memory figure nor an enforced shared pool limit. Budget the supervisor and runtime separately. Compare cost per verified transformation including rejected launches and operator recovery.

### Security and Governance Implications

Keep credentials out of the worker. Verify deployment provenance, restrict input and output channels and separate tenant workloads according to the customer threat model. A process namespace is one control among several. The example deliberately limits computation to two trusted functions and offers no general code interpreter to the model.

### Production Readiness Checklist

- [ ] Approve a minimal job grammar and fixed worker release.
- [ ] Verify the actual filesystem view and inherited descriptors.
- [ ] Test network restrictions throughout the worker lifecycle.
- [ ] Bound output while streaming for any variable-output worker.
- [ ] Verify process-tree cleanup and aggregate resource controls.
- [ ] Demonstrate that isolation failure never falls back to direct execution.

### Architectural Verdict

Use the direct function for this arithmetic task. Retain the isolated worker as a practical platform test for narrowly approved transformations. Require stronger independently verified controls before broadening the executable workload.

## 8. Related Patterns

Runtime isolation complements authorization and result checking. None can replace the others.

### Complementary Patterns

[TOL-001 · Chapter 044](./044-tol-001-typed-tool-invocation.md) restricts arguments. [TOL-005 · Chapter 048](./048-tol-005-tool-execution-gateway.md) admits authorized work. [TOL-006 · Chapter 049](./049-tol-006-tool-result-validation.md) checks the returned value. [REL-007 · Chapter 109](./109-rel-007-execution-budget.md) bounds cumulative resource use across jobs.

### Alternative Patterns

A deterministic in-process function avoids process overhead. A managed job service can supply a separate runtime where the customer has already verified its isolation and cleanup properties.

### Conflicting Patterns

A shared writable worker directory can defeat [CTX-007 · Chapter 040](./040-ctx-007-context-isolation.md) even when prompts are separate. A permissive fallback after launch failure can negate the execution policy. Keep both paths within the same approved boundary.

### Pattern Variants

A short-lived process can handle a trusted narrow operation. A containerized job can package a reviewed toolchain. A separately isolated virtual environment can provide a different kernel trust boundary. Choose according to the workload and verified controls.

### Pattern Composition Example

A data assistant proposes a bounded reduction, the gateway checks its scope and the worker returns one number. The parent verifies it before creating an internal report. A subsequent session may retain the approved result under [MEM-001 · Chapter 052](./052-mem-001-session-memory.md) without retaining the worker filesystem.

### Further Reading

- [Bubblewrap project](https://github.com/containers/bubblewrap) describes the launcher and the responsibility of the caller to define a suitable sandbox policy.
- Python Software Foundation, [resource](https://docs.python.org/3/library/resource.html), documents process resource limits.
- [libseccomp rule interface](https://man7.org/linux/man-pages/man3/seccomp_rule_add.3.html) documents the policy rule API used by the fixed worker.

[Open the companion project](../../patterns/tol-008-sandboxed-tool-execution/README.md)

---

[← Previous](050-tol-007-idempotent-tool-execution.md) · [Contents](../../README.md) · [Next →](052-mem-001-session-memory.md)
